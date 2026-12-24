#!/usr/bin/env python3
"""Push the ITGC workbook into KaitoSec through its public REST API.

Default is a dry run: every action is built and printed, no network is used.
`--apply` performs the calls. `--check` does authenticated read-only GETs to
verify the key and the activated framework.

Credentials come only from environment variables:
  KAITOSEC_API_KEY, KAITOSEC_ORG_ID  (required for --apply and --check; the API
  rejects a key without the x-organization-id header of its workspace)
  KAITOSEC_BASE_URL                  (optional, default below)
  KAITOSEC_SCOPE_ID                  (optional, same as --scope-id)

Spec facts this relies on (KaitoSec public API, version 2026-10-01):
  * Upserts key on the server record `id`, not on an external id. Reruns are
    kept idempotent by looking records up first (title prefix / customFields)
    and sending that `id`.
  * Control status and effectiveness are not writable through the public API;
    the intended values are recorded in the description (and in itgc_* customFields
    with --custom-fields, once those fields exist in the workspace).
  * Evidence documents are kind "file"; "control" is the link subject kind.
    New documents wait for review (pending_review) on their own.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import mimetypes
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

DEFAULT_BASE_URL = "https://demo.kaitosec.app/v2/public"
API_VERSION = "2026-10-01"
USER_AGENT = "itgc-workbook-kaitosec-push/1"
API_TIMEOUT = 30
UPLOAD_TIMEOUT = 120
BODY_LIMIT = 500
ROOT = Path(__file__).resolve().parents[1]

EFFECTIVENESS = {
    "PASS": "effective",
    "EXCEPTION": "partially_effective",
    "FAIL": "ineffective",
}

# transport(method, url, headers, body, timeout) -> (status, response_bytes)
Transport = Callable[[str, str, dict, "bytes | None", float], "tuple[int, bytes]"]


class PushError(Exception):
    """A fatal, user-facing error."""


class ApiError(PushError):
    pass


def effectiveness_for(result: str) -> str | None:
    return EFFECTIVENESS.get((result or "").strip().upper())


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Only send API credentials and evidence to the originally selected endpoint."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise PushError(f"refusing HTTP redirect ({code})")


def urllib_transport(method, url, headers, body, timeout):
    if urllib.parse.urlsplit(url).scheme != "https":
        raise PushError("refusing a non-https URL")
    req = urllib.request.Request(url, data=body, method=method, headers=headers)  # noqa: S310 - https only, checked above
    try:
        with urllib.request.build_opener(_NoRedirect).open(req, timeout=timeout) as resp:  # nosec B310
            return resp.status, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read()
    except urllib.error.URLError as exc:
        raise PushError(f"network error: {exc.reason}") from None


# --------------------------------------------------------------------------
# Workbook model
# --------------------------------------------------------------------------
@dataclass
class EvidenceFile:
    control_id: str
    path: Path
    rel: str
    title: str
    kind: str  # test result | exception


@dataclass
class ControlSpec:
    control_id: str
    title: str
    description: str
    result: str
    effectiveness: str | None
    annex: list[str]
    custom: dict
    mapped: list[tuple[str, str]] = field(default_factory=list)
    files: list[EvidenceFile] = field(default_factory=list)
    missing: list[str] = field(default_factory=list)


@dataclass
class FindingSpec:
    finding_id: str
    control_id: str
    title: str
    due: str | None
    note: str
    closed: bool


def _short(statement: str, n: int = 90) -> str:
    s = statement.strip().rstrip(".")
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def _read_csv(path: Path) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def split_annex(value: str) -> list[str]:
    return [p.strip() for p in re.split(r"[;,]", value or "") if p.strip()]


def load_workbook(root: Path = ROOT) -> tuple[list[ControlSpec], list[FindingSpec]]:
    controls: list[ControlSpec] = []
    mappings = load_mappings(root)
    for row in _read_csv(root / "workbook" / "controls.csv"):
        cid = row["control_id"].strip()
        result = (row.get("result") or "").strip()
        eff = effectiveness_for(result)
        desc = "\n\n".join(
            [
                f"Statement: {row['control_statement'].strip()}",
                f"Objective: {row['objective'].strip()}",
                f"ISO/IEC 27001:2022 Annex A: {row['annex_a'].strip()}",
                f"ISMS criteria: {row['isms_criteria'].strip()}",
                f"Test procedure: {row['procedure'].strip()}",
                f"Pass/fail rule: {row['pass_fail_rule'].strip()}",
                f"Latest workbook result: {result or 'not recorded'}",
                f"Effectiveness to set after review: {eff or 'not assessed'}",
            ]
        )[:5000]
        custom = {
            "itgc_control_id": cid,
            "itgc_result": result,
            "itgc_target_status": "implemented",
            "itgc_target_effectiveness": eff or "not_assessed",
            "itgc_automation": row.get("automation", "").strip(),
        }
        spec = ControlSpec(
            control_id=cid,
            title=f"{cid} {_short(row['control_statement'])}"[:300],
            description=desc,
            result=result,
            effectiveness=eff,
            annex=split_annex(row["annex_a"]),
            custom=custom,
        )
        _collect_files(root, row, spec)
        spec.mapped = mappings.get(cid, [])
        controls.append(spec)

    findings: list[FindingSpec] = []
    fpath = root / "workbook" / "findings-log.csv"
    for row in _read_csv(fpath):
        status = (row.get("status") or "").strip()
        parts = [
            f"Severity: {row['severity']}",
            f"Status: {status}",
            f"Found: {row['date_found']}",
            f"Owner: {row['owner']}",
        ]
        writeup = WRITEUP_SECTIONS
        ref = (row.get("exception_ref") or "").strip()
        if ref and (root / ref).is_file():
            writeup = exception_note((root / ref).read_text(encoding="utf-8"))
        findings.append(
            FindingSpec(
                finding_id=row["finding_id"].strip(),
                control_id=row["control_id"].strip(),
                title=f"{row['finding_id']} {row['control_id']}: {row['condition'].strip()}"[:200],
                due=(row.get("due_date") or "").strip() or None,
                note=("; ".join(parts) + "\n\n" + writeup)[:2000],
                closed=status.lower().startswith("closed"),
            )
        )
    return controls, findings


WRITEUP_SECTIONS = "\n\n".join(
    f"## {h}\n" for h in ("Condition", "Criteria", "Cause", "Effect", "Management response and remediation")
).rstrip()


def exception_note(md: str) -> str:
    """Turn an exception template into a task note: facts as lines, empty sections to fill in KaitoSec."""
    facts = []
    for line in md.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cells) == 2 and cells[0] not in ("Field", "---"):
            facts.append(f"{cells[0]}: {cells[1].replace('`', '')}")
    return "\n".join(facts) + "\n\n" + WRITEUP_SECTIONS


def _collect_files(root: Path, row: dict, spec: ControlSpec) -> None:
    cid = spec.control_id
    cands: list[tuple[str, str]] = []
    for ref in re.split(r"[;\n]", row.get("evidence_ref") or ""):
        if ref.strip():
            cands.append((ref.strip(), "test result"))
    sheet = f"workbook/testing/{cid}.csv"
    if (root / sheet).is_file():
        cands.append((sheet, "test result"))
    seen: set[Path] = set()
    for rel, kind in cands:
        path = (root / rel).resolve()
        try:
            path.relative_to(root.resolve())
        except ValueError:
            spec.missing.append(rel)
            continue
        if path in seen:
            continue
        seen.add(path)
        if not path.is_file():
            spec.missing.append(rel)
            continue
        label = "test result" if kind == "test result" else "exception write-up"
        spec.files.append(
            EvidenceFile(cid, path, rel, f"{cid} {label}: {path.name}", kind)
        )
    titles = [f.title for f in spec.files]
    for f in spec.files:
        if titles.count(f.title) > 1:
            f.title = f"{cid} test result: {f.rel}"


# --------------------------------------------------------------------------
# Dry-run plan
# --------------------------------------------------------------------------
def build_plan(controls: list[ControlSpec], findings: list[FindingSpec]) -> list[str]:
    lines: list[str] = []
    for c in controls:
        lines.append(
            f"control   upsert {c.control_id} | match on title prefix"
            f" | target status=implemented effectiveness={c.effectiveness or 'not assessed'}"
        )
    for c in controls:
        for a in c.annex:
            lines.append(f"link      {c.control_id} <-> ISO/IEC 27001:2022 requirement {a}")
        for fw, code in c.mapped:
            lines.append(f"link      {c.control_id} <-> {fw} requirement {code}")
    for c in controls:
        for f in c.files:
            lines.append(
                f"evidence  upload '{f.title}' ({f.rel}) -> new document or new version;"
                f" link to {c.control_id} (purpose=verification); status pending_review"
            )
        for m in c.missing:
            lines.append(f"skip      {c.control_id} evidence file not found: {m}")
    for f in findings:
        if f.closed:
            lines.append(f"skip      finding {f.finding_id} is closed")
        else:
            lines.append(
                f"task      upsert {f.finding_id} '{f.title[:80]}' due={f.due or '-'}"
                f" subject=control {f.control_id}"
            )
    return lines


# --------------------------------------------------------------------------
# API client
# --------------------------------------------------------------------------
class Client:
    def __init__(self, base_url: str, api_key: str, org_id: str, transport: Transport):
        self.base = base_url.rstrip("/")
        self._key = api_key
        self._org = org_id
        self.transport = transport

    def _headers(self, body: bool) -> dict:
        h = {
            "Authorization": f"Bearer {self._key}",
            "KaitoSec-Version": API_VERSION,
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        }
        if self._org:
            h["x-organization-id"] = self._org
        if body:
            h["Content-Type"] = "application/json"
        return h

    def scrub(self, text: str) -> str:
        for secret in (self._key, self._org):
            if secret:
                text = text.replace(secret, "<redacted>")
        return text

    def call(self, method: str, path: str, query: dict | None = None, body: Any = None) -> Any:
        url = self.base + path
        if query:
            url += "?" + urllib.parse.urlencode(query)
        data = json.dumps(body).encode("utf-8") if body is not None else None
        status, raw = self.transport(method, url, self._headers(data is not None), data, API_TIMEOUT)
        if not 200 <= status < 300:
            text = self.scrub(raw.decode("utf-8", "replace"))[:BODY_LIMIT]
            raise ApiError(f"HTTP {status} on {method} {path}: {text}")
        if not raw:
            return None
        try:
            return json.loads(raw)
        except ValueError:
            raise ApiError(f"non-JSON response on {method} {path}") from None

    def list_all(self, path: str, query: dict | None = None, max_pages: int = 50) -> list[dict]:
        out: list[dict] = []
        cursor = None
        for _ in range(max_pages):
            q = dict(query or {})
            q.setdefault("limit", 200)
            if cursor:
                q["cursor"] = cursor
            page = self.call("GET", path, q)
            if (not isinstance(page, dict) or not isinstance(page.get("items"), list)
                    or not all(isinstance(item, dict) for item in page["items"])):
                raise ApiError(f"incomplete list on GET {path}")
            out.extend(page["items"])
            cursor = page.get("nextCursor")
            if cursor is not None and (not isinstance(cursor, str) or not cursor.strip()):
                raise ApiError(f"invalid cursor on GET {path}")
            if cursor is None:
                return out
        # A cut-off list would hide existing records, and the push would then create them again.
        raise ApiError(f"more than {max_pages} pages on GET {path}")

    def bulk_upsert(self, path: str, key: str, items: list[dict]) -> list[dict]:
        """Create or update records. The answer must contain one result for each item, in order."""
        res = self.call("POST", path + "/bulk-upsert", body={key: items})
        if not isinstance(res, list) or len(res) != len(items):
            raise ApiError(f"incomplete answer to POST {path}/bulk-upsert; check the records before you retry")
        seen = set()
        for item, result in zip(items, res, strict=True):
            record = result.get("record") if isinstance(result, dict) else None
            record_id = record.get("id") if isinstance(record, dict) else None
            if (not isinstance(record_id, str) or not record_id.strip() or record_id in seen
                    or result.get("outcome") not in ("created", "updated", "unchanged")
                    or ("id" in item and item["id"] != record_id)
                    or ("title" in record and record["title"] != item.get("title"))):
                raise ApiError(f"invalid result on POST {path}/bulk-upsert. Check records before retrying.")
            seen.add(record_id)
        return res

    def send_bytes(self, up: dict, data: bytes, media_type: str, file_name: str) -> None:
        """Send file bytes to the upload target. Auth headers only go to the API origin."""
        url = up["url"]
        if url.startswith("/"):
            url = self.base.split("/v2/")[0] + url
        same_origin = urllib.parse.urlsplit(url)[:2] == urllib.parse.urlsplit(self.base)[:2]
        headers: dict = dict(self._headers(False)) if same_origin else {"User-Agent": USER_AGENT}
        if up.get("method", "PUT").upper() == "POST":
            boundary = uuid.uuid4().hex
            parts = []
            for k, v in (up.get("fields") or {}).items():
                parts.append(
                    f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode()
                )
            safe = file_name.replace('"', "")
            parts.append(
                (
                    f'--{boundary}\r\nContent-Disposition: form-data; name="file"; filename="{safe}"\r\n'
                    f"Content-Type: {media_type}\r\n\r\n"
                ).encode()
                + data
                + b"\r\n"
            )
            parts.append(f"--{boundary}--\r\n".encode())
            body = b"".join(parts)
            headers["Content-Type"] = f"multipart/form-data; boundary={boundary}"
            method = "POST"
        else:
            body = data
            headers.update(up.get("headers") or {})
            method = "PUT"
        status, raw = self.transport(method, url, headers, body, UPLOAD_TIMEOUT)
        if not 200 <= status < 300:
            text = self.scrub(raw.decode("utf-8", "replace"))[:BODY_LIMIT]
            raise ApiError(f"HTTP {status} on file upload: {text}")


# --------------------------------------------------------------------------
# Apply
# --------------------------------------------------------------------------
class Counts(dict):
    def bump(self, key: str, n: int = 1) -> None:
        self[key] = self.get(key, 0) + n


def norm_code(code: str | None) -> str:
    c = (code or "").strip().upper()
    return c[2:] if c.startswith("A.") else c


def is_iso27001(req: dict) -> bool:
    cat = req.get("catalog") or {}
    return "27001" in (cat.get("title") or "")


def is_iso27002(req: dict) -> bool:
    cat = req.get("catalog") or {}
    return "27002" in (cat.get("title") or "")


def match_requirement(reqs: list[dict], annex_id: str) -> dict | None:
    want = norm_code(annex_id)
    exact = "A." + want
    # The scope can also hold ISO/IEC 27002, whose codes ("5.15") lack the "A."
    # prefix but share the titles. Prefer an exact 27001 Annex A code.
    iso = [r for r in reqs if is_iso27001(r) and not is_iso27002(r)]
    for r in iso:
        if (r.get("code") or "").strip().upper() == exact.upper():
            return r
    for r in iso:
        if norm_code(r.get("code")) == want:
            return r
        former = r.get("former") or {}
        if norm_code(former.get("code")) == want:
            return r
    return None


# KaitoSec accepts only office, text, mail and image types as evidence.
# JSON results and Markdown write-ups are plain text, so they go up as .txt.
ALLOWED_EVIDENCE_SUFFIXES = {
    ".pdf", ".docx", ".doc", ".xlsx", ".xls", ".pptx", ".odt", ".ods", ".odp",
    ".csv", ".txt", ".msg", ".eml", ".png", ".jpg", ".jpeg", ".heic", ".webp", ".gif", ".tif", ".tiff",
}


def upload_name_and_type(name: str) -> tuple[str, str]:
    suffix = Path(name).suffix.lower()
    if suffix not in ALLOWED_EVIDENCE_SUFFIXES:
        return f"{name}.txt", "text/plain"
    return name, mimetypes.guess_type(name)[0] or "application/octet-stream"


def load_mappings(root: Path) -> dict[str, list[tuple[str, str]]]:
    """Extra framework mappings: workbook/framework-mappings.csv (control_id, framework, code)."""
    path = root / "workbook" / "framework-mappings.csv"
    out: dict[str, list[tuple[str, str]]] = {}
    if not path.exists():
        return out
    for row in _read_csv(path):
        out.setdefault(row["control_id"].strip(), []).append((row["framework"].strip(), row["code"].strip()))
    return out


def match_mapped(reqs: list[dict], framework: str, code: str) -> dict | None:
    """Exact code inside the one catalog whose title contains the framework name."""
    want = code.strip().upper()
    fw = framework.strip().lower()
    for r in reqs:
        title = ((r.get("catalog") or {}).get("title") or "").lower()
        if fw in title and (r.get("code") or "").strip().upper() == want:
            return r
    return None


def catalog_summary(reqs: list[dict]) -> list[str]:
    cats: dict[str, list[str]] = {}
    for r in reqs:
        title = (r.get("catalog") or {}).get("title") or "(no catalog)"
        cats.setdefault(title, []).append((r.get("code") or "").strip())
    lines = []
    for title in sorted(cats):
        codes = [c for c in cats[title] if c]
        lines.append(f"catalog   {title}: {len(cats[title])} requirement(s), e.g. {', '.join(codes[:4]) or '-'}")
    return lines


def find_control(existing: list[dict], c: ControlSpec) -> dict | None:
    for rec in existing:
        if (rec.get("customFields") or {}).get("itgc_control_id") == c.control_id:
            return rec
        if (rec.get("title") or "").startswith(c.control_id + " "):
            return rec
    return None


def apply_push(
    client: Client,
    controls: list[ControlSpec],
    findings: list[FindingSpec],
    scope_id: str | None = None,
    skip_unchanged: bool = False,
    use_custom_fields: bool = False,
    reset_task_notes: bool = False,
    out: Callable[[str], None] = print,
) -> tuple[Counts, list[str]]:
    n = Counts()
    unmatched: list[str] = []

    # 1. controls
    existing = client.list_all("/controls")
    items = []
    for c in controls:
        item: dict = {"title": c.title, "description": c.description}
        if use_custom_fields:
            item["customFields"] = c.custom
        rec = find_control(existing, c)
        if rec:
            item["id"] = rec["id"]
            item["version"] = rec["version"]
        items.append(item)
    res = client.bulk_upsert("/controls", "controls", items)
    ids: dict[str, str] = {}
    scope = scope_id
    for c, r in zip(controls, res, strict=True):
        rec = r["record"]
        ids[c.control_id] = rec["id"]
        n.bump(r["outcome"] + " controls")
        scope = scope or rec.get("scopeId")
        out(f"control   {r['outcome']:9} {c.control_id}")

    # 2. requirements
    reqs: list[dict] = []
    if scope:
        reqs = client.list_all("/requirements", {"scopeId": scope})
        for line in catalog_summary(reqs):
            out(line)
    else:
        out("note      no scope id (set --scope-id or KAITOSEC_SCOPE_ID); requirements not matched")
    for c in controls:
        linked: set[tuple[str, str]] = set()
        have = client.call("GET", "/links", {"kind": "control", "id": ids[c.control_id]})
        for lk in (have or {}).get("links", []):
            linked.add((lk["kind"], lk["id"]))
        for a in c.annex:
            req = match_requirement(reqs, a) if reqs else None
            if not req:
                unmatched.append(f"{c.control_id} {a}")
                continue
            if ("requirement", req["id"]) in linked:
                n.bump("already linked")
                continue
            client.call(
                "POST",
                "/links",
                body={
                    "source": {"kind": "control", "id": ids[c.control_id]},
                    "target": {"kind": "requirement", "id": req["id"]},
                },
            )
            n.bump("linked requirements")
            out(f"link      {c.control_id} <-> {a}")
        for fw, code in c.mapped:
            req = match_mapped(reqs, fw, code) if reqs else None
            if not req:
                unmatched.append(f"{c.control_id} {fw} {code}")
                continue
            if ("requirement", req["id"]) in linked:
                n.bump("already linked")
                continue
            client.call(
                "POST",
                "/links",
                body={
                    "source": {"kind": "control", "id": ids[c.control_id]},
                    "target": {"kind": "requirement", "id": req["id"]},
                },
            )
            linked.add(("requirement", req["id"]))
            n.bump("linked requirements")
            out(f"link      {c.control_id} <-> {fw} {code}")

    # 3. evidence
    docs = {d["title"]: d for d in client.list_all("/documents")}
    for c in controls:
        n.bump("skipped missing files", len(c.missing))
        for m in c.missing:
            out(f"skip      {c.control_id} file not found: {m}")
        for f in c.files:
            data = f.path.read_bytes()
            digest = hashlib.sha256(data).hexdigest()
            upload_name, media = upload_name_and_type(f.path.name)
            doc = docs.get(f.title)
            if doc and skip_unchanged:
                # The list omits versions; the document itself carries them.
                full = doc if doc.get("versions") else (client.call("GET", f"/documents/{doc['id']}") or {})
                cur = next(
                    (v for v in full.get("versions", []) if v["id"] == full.get("currentVersionId")),
                    None,
                )
                remote_sha = cur.get("sha256") if cur else None
                if (cur and cur.get("sizeBytes") == len(data) and cur.get("fileName") == upload_name
                        and isinstance(remote_sha, str) and remote_sha.lower() == digest):
                    n.bump("skipped unchanged files")
                    out(f"skip      {f.title} unchanged (verified SHA-256)")
                    continue
            req_body: dict = {
                "fileName": upload_name,
                "mediaType": media,
                "sizeBytes": len(data),
                "sha256": digest,
                "subject": {"kind": "control", "id": ids[c.control_id], "purpose": "verification"},
            }
            if doc:
                req_body["evidenceId"] = doc["id"]
            else:
                req_body["title"] = f.title
            up = client.call("POST", "/documents/uploads", body=req_body)
            client.send_bytes(up["upload"], data, media, upload_name)
            done = client.call("POST", f"/documents/uploads/{up['versionId']}/complete", body={})
            n.bump("updated evidence" if doc else "created evidence")
            out(f"evidence  {'new version' if doc else 'created':11} {f.title}")
            have_ids = {lk.get("objectId") for lk in (done or {}).get("links", [])}
            if ids[c.control_id] not in have_ids:
                client.call(
                    "POST",
                    f"/documents/{up['evidenceId']}/links",
                    body={"subject": {"kind": "control", "id": ids[c.control_id], "purpose": "verification"}},
                )
            n.bump("linked evidence")

    # 4. findings
    plan = client.list_all("/plan-entries")
    entries = []
    labels = []
    for f in findings:
        if f.closed:
            n.bump("skipped closed findings")
            continue
        e: dict = {
            "kind": "task",
            "title": f.title,
            "note": f.note,
            "managementSystems": ["isms"],
            "subject": {"kind": "control", "recordId": ids[f.control_id]},
        }
        if f.due:
            e["dueOn"] = f.due
        old = next(
            (p for p in plan if (p.get("title") or "").startswith(f.finding_id + " ")), None
        )
        if old and not reset_task_notes:
            # The write-up is written in KaitoSec: never overwrite an existing task.
            n.bump("kept tasks")
            out(f"task      kept      {f.finding_id} (write-up lives in KaitoSec)")
            continue
        if old:
            e["id"] = old["id"]
            e["version"] = old["version"]
        entries.append(e)
        labels.append(f.finding_id)
    if entries:
        res = client.bulk_upsert("/plan-entries", "entries", entries)
        for lab, r in zip(labels, res, strict=True):
            n.bump(r["outcome"] + " tasks")
            out(f"task      {r['outcome']:9} {lab}")
    return n, unmatched


def run_check(
    client: Client, scope_id: str | None, out: Callable[[str], None] = print, list_codes: str | None = None
) -> bool:
    page = client.call("GET", "/controls", {"limit": 1})
    items = page.get("items", [])
    out(f"auth      OK (control.list answered, {len(items)} control(s) on first page)")
    scope = scope_id or next((i.get("scopeId") for i in items if i.get("scopeId")), None)
    if not scope:
        out("scope     unknown: set --scope-id or KAITOSEC_SCOPE_ID to count requirements")
        return True
    reqs = client.list_all("/requirements", {"scopeId": scope})
    annex = [
        r for r in reqs
        if is_iso27001(r) and re.fullmatch(r"(A\.)?\d+\.\d+", (r.get("code") or "").strip().upper())
    ]
    out(f"scope     found; {len(reqs)} requirement(s) visible")
    for line in catalog_summary(reqs):
        out(line)
    if list_codes:
        wanted = [w.strip().lower() for w in list_codes.split(",") if w.strip()]
        for r in sorted(reqs, key=lambda x: (((x.get("catalog") or {}).get("title") or ""), x.get("code") or "")):
            title = (r.get("catalog") or {}).get("title") or ""
            if any(w in title.lower() for w in wanted):
                out(f"code      {title[:30]} | {(r.get('code') or '').strip()} | {(r.get('title') or '').strip()[:90]}")
    out(f"framework ISO/IEC 27001 Annex A requirements visible: {len(annex)}")
    if not annex:
        out("          none found: activate the ISO 27001:2022 framework in the workspace first")
    return bool(annex)


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------
def main(argv: list[str] | None = None, env: dict | None = None, transport: Transport | None = None) -> int:
    env = os.environ if env is None else env
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--apply", action="store_true", help="perform the API calls (default: dry run)")
    ap.add_argument("--check", action="store_true", help="read-only auth and framework check")
    ap.add_argument("--list-codes", metavar="FRAMEWORK",
                    help="with --check: print every code and title of the catalogs whose title contains one of these comma-separated names")
    ap.add_argument("--workbook-dir", type=Path, default=ROOT)
    ap.add_argument("--reset-task-notes", action="store_true",
                    help="overwrite existing finding tasks with the workbook note (erases write-ups made in KaitoSec)")
    ap.add_argument("--scope-id", default=env.get("KAITOSEC_SCOPE_ID"))
    ap.add_argument("--skip-unchanged", action="store_true",
                    help="do not upload a new version when file name, size and SHA-256 match the current version")
    ap.add_argument(
        "--custom-fields",
        action="store_true",
        help="also send itgc_* customFields (they must exist in the workspace first)",
    )
    args = ap.parse_args(argv)

    try:
        controls, findings = load_workbook(args.workbook_dir)
        if not (args.apply or args.check):
            print("DRY RUN: no network calls. Use --apply to push.")
            for line in build_plan(controls, findings):
                print(line)
            files = sum(len(c.files) for c in controls)
            print(
                f"summary   {len(controls)} controls, {files} evidence files, "
                f"{sum(1 for f in findings if not f.closed)} open findings planned"
            )
            return 0
        key = env.get("KAITOSEC_API_KEY", "").strip()
        org = env.get("KAITOSEC_ORG_ID", "").strip()
        missing = [n for n, v in (("KAITOSEC_API_KEY", key), ("KAITOSEC_ORG_ID", org)) if not v]
        if missing:
            raise PushError("missing environment variable(s): " + ", ".join(missing))
        base = env.get("KAITOSEC_BASE_URL", "").strip() or DEFAULT_BASE_URL
        client = Client(base, key, org, transport or urllib_transport)
        if args.check:
            return 0 if run_check(client, args.scope_id, list_codes=args.list_codes) else 2
        n, unmatched = apply_push(
            client, controls, findings, args.scope_id,
            args.skip_unchanged, args.custom_fields, args.reset_task_notes,
        )
        print("summary")
        for k in sorted(n):
            print(f"  {k}: {n[k]}")
        print(f"  unmatched requirements: {len(unmatched)}")
        for u in unmatched:
            print(f"    {u}")
        return 0
    except PushError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
