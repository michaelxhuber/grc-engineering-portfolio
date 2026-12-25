#!/usr/bin/env python3
"""Build and validate NIST OSCAL 1.2.2 Assessment Results from evidence-register.json.

Zero external runtime dependencies (Python standard library only). Converts the
automated ISO/IEC 27001:2022 Annex A collector output produced by collect.py into
schema-conformant OSCAL 1.2.2 Assessment Results JSON suitable for continuous
assessment consumers and GRC pipelines.

Usage:
  python3 oscal.py evidence-register.json                  # print OSCAL JSON
  python3 oscal.py evidence-register.json -o out.json      # write OSCAL JSON
  python3 oscal.py --validate oscal-assessment-results.json
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
import uuid
from pathlib import Path
from typing import Any

from evidence_records import write_whole

OSCAL_VERSION = "1.2.2"
OUTPUT_NAME = "oscal-assessment-results.json"

# Fixed RFC 4122 v5 namespace for deterministic subject UUIDs within this collector.
_NAMESPACE = uuid.uuid5(uuid.NAMESPACE_URL, "https://github.com/michaelxhuber/grc-engineering-portfolio/evidence-collector/oscal")

PARTY_UUID = str(uuid.uuid5(_NAMESPACE, "party:applied-personal-isms"))
PLATFORM_UUID = str(uuid.uuid5(_NAMESPACE, "assessment-platform:evidence-collect-py"))
AP_RESOURCE_UUID = str(uuid.uuid5(_NAMESPACE, "resource:applied-isms-assessment-plan"))
REGISTER_RESOURCE_UUID = str(uuid.uuid5(_NAMESPACE, "resource:evidence-register-json"))

VALID_COLLECTOR_STATUSES = {"pass", "fail", "stale"}
VALID_OSCAL_METHODS = {"EXAMINE", "INTERVIEW", "TEST", "UNKNOWN"}
VALID_FINDING_STATES = {"satisfied", "not-satisfied"}

UUID_V45_RE = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[45][0-9a-fA-F]{3}-[89ABab][0-9a-fA-F]{3}-[0-9a-fA-F]{12}$"
)
TOKEN_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9._-]*$")
RFC3339_TZ_RE = re.compile(
    r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})$"
)

# Honest OSCAL assessment method mapping per Annex A control check in collect.py.
CONTROL_METHODS: dict[str, list[str]] = {
    "A.8.32": ["EXAMINE"],            # Git first-parent history + merge-audit inspection
    "A.8.29": ["EXAMINE"],            # CI test workflow history inspection
    "A.8.4": ["EXAMINE"],             # Rules on main + the owner's access review stamp
    "A.8.12": ["EXAMINE", "TEST"],    # CI secret-scan status / leak-gate run
    "A.8.20": ["EXAMINE", "TEST"],    # UFW config + live socket & VPN reverse-proxy probe
    "A.8.24": ["TEST"],               # Live TLS handshake & expiry probe
    "A.8.9": ["EXAMINE"],             # Config repo CI + installed systemd unit parity
    "A.8.16": ["EXAMINE"],            # Sync client metrics & systemd state inspection
    "A.8.13": ["EXAMINE", "TEST"],    # Backup status stamp + unit/timer verification
    "A.8.2": ["EXAMINE", "TEST"],     # privileges of the collector process + root access review stamp
    "A.8.18": ["EXAMINE"],            # sudo rights in the root access review stamp
    "A.8.19": ["EXAMINE"],            # software review stamp
    "A.8.15": ["EXAMINE"],            # journald active check + Sync heartbeat inspection
    "A.8.5": ["EXAMINE"],             # sshd_config & Match block evaluation
    "A.8.8": ["EXAMINE", "TEST"],     # apt pending updates + OSV vulnerability batch query
    "A.8.6": ["EXAMINE"],             # disk space, inodes, growth and memory
    "A.8.17": ["EXAMINE"],            # timedatectl NTP synchronization check
    "A.8.7": ["TEST"],                # dpkg --verify integrity + SUID/SGID package check
    "A.5.28": ["TEST"],               # hashes and linked index of the stored registers
    "A.5.7": ["TEST"],                # installed packages against known exploited vulnerabilities
    "A.5.30": ["EXAMINE"],            # measured restore time against the target
    "A.8.21": ["TEST"],               # TLS versions that the served endpoints accept
    "A.5.36": ["EXAMINE"],            # open checks of each policy over time
    "A.5.33": ["EXAMINE"],            # retention, gaps and write protection of the stored registers
}

# The part of each control that its check tests: objective name for the target ID, and a short description.
# A finding is about this part only, never about the whole control.
CONTROL_OBJECTIVES: dict[str, tuple[str, str]] = {
    "A.8.32": ("pull-request-records", "pull request records for commits on main"),
    "A.8.29": ("ci-test-runs", "results of the CI test workflow"),
    "A.8.4": ("main-rules-and-access-review", "rules on the main branch and the owner's access review"),
    "A.8.12": ("secret-scan-runs", "results of the secret scan"),
    "A.8.20": ("firewall-and-listeners", "firewall configuration and public listeners"),
    "A.8.24": ("tls-certificates", "trust and expiry of served TLS certificates"),
    "A.8.9": ("tracked-systemd-units", "configuration repository CI and names of installed systemd units"),
    "A.8.16": ("sync-client-health", "health of the sync client"),
    "A.8.13": ("backup-freshness", "result and age of the newest backup, and the last restore drill if one is configured"),
    "A.8.2": ("collector-privileges-and-root-access", "privileges of the collector process and the review of root access"),
    "A.8.18": ("sudo-rights", "sudo rights compared with an approved list"),
    "A.8.19": ("chosen-software", "chosen software and its sources compared with an approved list"),
    "A.8.15": ("journal-and-heartbeat", "journal service and metric writer heartbeat"),
    "A.8.5": ("ssh-key-only-login", "SSH server login settings"),
    "A.8.8": ("updates-and-advisories", "pending security updates and package advisories"),
    "A.8.6": ("host-capacity", "disk space, inodes and memory of the host against limits, with a growth forecast"),
    "A.8.17": ("clock-sync", "clock synchronization of the host"),
    "A.8.7": ("package-integrity", "integrity of installed packages and set-ID files"),
    "A.5.28": ("evidence-hashes", "hashes and linked index of the collector's stored evidence"),
    "A.5.7": ("known-exploited-vulnerabilities", "installed packages against the catalogue of known exploited vulnerabilities"),
    "A.5.30": ("restore-time", "measured restore time of the last drill against its target"),
    "A.8.21": ("tls-versions", "TLS versions that the served endpoints accept"),
    "A.5.36": ("open-checks-by-policy", "checks of each policy that have not passed, and for how long"),
    "A.5.33": ("evidence-retention", "retention, gaps and write protection of the collector's stored evidence"),
}


def _iso_utc(value: str) -> str:
    """Normalize an ISO-8601 timestamp string to RFC 3339 UTC with explicit timezone."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Timestamp must be a non-empty ISO-8601 string")
    parsed = dt.datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed.astimezone(dt.timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def _expires_utc(evidence_time: str, window_hours: int | float) -> str:
    parsed = dt.datetime.fromisoformat(evidence_time.strip().replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    expires = parsed.astimezone(dt.timezone.utc) + dt.timedelta(hours=float(window_hours))
    return expires.isoformat(timespec="seconds").replace("+00:00", "Z")


def _objective_for(control_id: str) -> tuple[str, str]:
    return CONTROL_OBJECTIVES.get(control_id, ("automated-check", "automated check"))


def _target_id(control_id: str) -> str:
    candidate = f"{control_id}.{_objective_for(control_id)[0]}"
    if not TOKEN_RE.fullmatch(candidate):
        raise ValueError(f"Control identifier cannot form a valid OSCAL token: {control_id!r}")
    return candidate


def _methods_for(control_id: str) -> list[str]:
    return list(CONTROL_METHODS.get(control_id, ["EXAMINE", "TEST"]))


def build_assessment_results(
    register: dict[str, Any],
    *,
    register_sha256: str | None = None,
    system_name: str = "Applied Personal ISMS",
    assessment_plan_href: str | None = None,
) -> dict[str, Any]:
    """Convert an evidence-register.json dict into a NIST OSCAL 1.2.2 Assessment Results dict."""
    if not isinstance(register, dict):
        raise ValueError("Register must be a JSON object")
    raw_collected = register.get("collected_at")
    if not raw_collected:
        raise ValueError("Register is missing 'collected_at'")
    collected_at = _iso_utc(raw_collected)

    controls = register.get("controls")
    if not isinstance(controls, list) or not controls:
        raise ValueError("Register must contain a non-empty 'controls' list")

    canonical_controls = json.dumps(controls, sort_keys=True, separators=(",", ":")).encode("utf-8")
    content_digest = hashlib.sha256(canonical_controls).hexdigest()
    doc_uuid = str(uuid.uuid5(_NAMESPACE, f"assessment-results:{collected_at}:{content_digest}"))
    result_uuid = str(uuid.uuid5(_NAMESPACE, f"result:{collected_at}:{content_digest}"))

    pass_count = 0
    fail_count = 0
    stale_count = 0
    include_controls: list[dict[str, str]] = []
    observations: list[dict[str, Any]] = []
    findings: list[dict[str, Any]] = []

    platform_origin = [
        {
            "actors": [
                {
                    "type": "assessment-platform",
                    "actor-uuid": PLATFORM_UUID,
                }
            ]
        }
    ]

    for entry in controls:
        if not isinstance(entry, dict):
            raise ValueError("Each control entry must be an object")
        cid = str(entry.get("control", "")).strip()
        name = str(entry.get("name", "")).strip()
        status = str(entry.get("status", "")).strip()
        detail = str(entry.get("detail", "")).strip()
        template = str(entry.get("template", "")).strip()
        window_hours = entry.get("freshness_window_hours")
        raw_ev_time = entry.get("evidence_time")

        if not cid or not TOKEN_RE.fullmatch(cid):
            raise ValueError(f"Invalid control identifier: {cid!r}")
        if not name:
            raise ValueError(f"Control {cid} is missing 'name'")
        if status not in VALID_COLLECTOR_STATUSES:
            raise ValueError(f"Control {cid} has invalid status: {status!r}")
        if status == "pass" and not raw_ev_time:
            raise ValueError(f"Control {cid} passes without an evidence time")
        if window_hours is None or float(window_hours) <= 0:
            raise ValueError(f"Control {cid} must have positive freshness_window_hours")

        if status == "pass":
            pass_count += 1
        elif status == "fail":
            fail_count += 1
        else:
            stale_count += 1

        include_controls.append({"control-id": cid})
        tested = _objective_for(cid)[1]

        obs_uuid = str(uuid.uuid5(_NAMESPACE, f"observation:{collected_at}:{cid}:{status}:{detail}"))
        finding_uuid = str(uuid.uuid5(_NAMESPACE, f"finding:{collected_at}:{cid}:{status}:{detail}"))

        obs_collected = _iso_utc(raw_ev_time) if raw_ev_time else collected_at
        obs_props: list[dict[str, str]] = [
            {"name": "control-id", "value": cid},
            {"name": "collector-status", "value": status},
            {"name": "freshness-window-hours", "value": str(window_hours)},
        ]
        if template:
            obs_props.append({"name": "applies-template", "value": template})
        looked_at = entry.get("looked_at")
        if looked_at:
            obs_props.append({"name": "items-checked", "value": str(looked_at["items"])})

        obs_obj: dict[str, Any] = {
            "uuid": obs_uuid,
            "title": f"{cid} {name} automated check",
            "description": detail or f"Automated check output for {cid} ({name}).",
            "props": obs_props,
            "methods": _methods_for(cid),
            "types": ["control-objective"],
            "origins": platform_origin,
            "relevant-evidence": [
                {
                    "href": f"#{REGISTER_RESOURCE_UUID}",
                    "description": (
                        f"Control {cid} ({name}) record in evidence-register.json"
                        + (f"; applies template {template}." if template else ".")
                    ),
                }
            ],
            "collected": obs_collected,
        }
        if looked_at and entry.get("list_from"):
            obs_obj["remarks"] = (f"Looked at {looked_at['items']} {looked_at['what']}. Source of the list: {entry['list_from']}. "
                                  f"Not in the list: {entry['not_in_list']}.")
        if raw_ev_time:
            obs_obj["expires"] = _expires_utc(raw_ev_time, window_hours)
        observations.append(obs_obj)

        is_satisfied = status == "pass"
        target_status: dict[str, str] = {
            "state": "satisfied" if is_satisfied else "not-satisfied",
            "reason": "pass" if status == "pass" else ("fail" if status == "fail" else "other"),
        }
        if status == "stale":
            target_status["remarks"] = (
                (f"Underlying evidence exceeded its {window_hours} h freshness window " if raw_ev_time
                 else "No evidence exists for the assessed period ")
                + "and is treated fail-closed as not-satisfied."
            )

        finding_props: list[dict[str, str]] = [
            {"name": "control-id", "value": cid},
            {"name": "collector-status", "value": status},
            {"name": "coverage", "value": "partial"},
        ]
        if template:
            finding_props.append({"name": "applies-template", "value": template})

        findings.append(
            {
                "uuid": finding_uuid,
                "title": f"{cid} {tested}: {status}",
                "description": (
                    f"Check result: {status}. The check covers one part of ISO/IEC 27001:2022 {cid} ({name}): "
                    f"{tested}. It does not show whether the whole control is effective. "
                    f"{detail or 'No detail provided.'}"
                ),
                "props": finding_props,
                "origins": platform_origin,
                "target": {
                    "type": "objective-id",
                    "target-id": _target_id(cid),
                    "title": f"{cid} {tested}",
                    "status": target_status,
                },
                "related-observations": [{"observation-uuid": obs_uuid}],
            }
        )

    register_rlink: dict[str, Any] = {
        "href": "evidence-register.json",
        "media-type": "application/json",
    }
    if register_sha256:
        register_rlink["hashes"] = [{"algorithm": "SHA-256", "value": register_sha256}]

    back_matter_resources: list[dict[str, Any]] = [
        {
            "uuid": AP_RESOURCE_UUID,
            "title": "Applied ISMS Evidence Automation Plan and Statement of Applicability",
            "description": (
                "Control definitions, check methods, freshness windows, and known limits "
                "for automated ISO/IEC 27001:2022 Annex A evidence collection."
            ),
            "rlinks": [
                {"href": "README.md", "media-type": "text/markdown"},
                {"href": "../portfolio/soa.md", "media-type": "text/markdown"},
            ],
        },
        {
            "uuid": REGISTER_RESOURCE_UUID,
            "title": "Applied ISMS Machine Evidence Register (JSON)",
            "description": (
                "Point-in-time machine-readable register emitted by collect.py "
                "from which this OSCAL Assessment Results document was generated."
            ),
            "rlinks": [register_rlink],
        },
    ]

    total = len(controls)
    summary_desc = (
        f"Automated checks for parts of ISO/IEC 27001:2022 Annex A controls at {collected_at}: "
        f"{pass_count} of {total} checks passed ({fail_count} fail, {stale_count} stale). "
        "A passed check does not show that the whole control is effective."
    )

    return {
        "assessment-results": {
            "uuid": doc_uuid,
            "metadata": {
                "title": f"{system_name} Automated Assessment Results (ISO/IEC 27001:2022)",
                "published": collected_at,
                "last-modified": collected_at,
                "version": collected_at,
                "oscal-version": OSCAL_VERSION,
                "roles": [
                    {"id": "assessor", "title": "Automated ISMS Evidence Collector"},
                    {"id": "system-owner", "title": "System Owner"},
                ],
                "parties": [
                    {
                        "uuid": PARTY_UUID,
                        "type": "organization",
                        "name": system_name,
                    }
                ],
                "responsible-parties": [
                    {
                        "role-id": "assessor",
                        "party-uuids": [PARTY_UUID],
                    }
                ],
                "remarks": (
                    "Generated automatically by collect.py and oscal.py. "
                    "Hostnames, IP addresses, and secrets are omitted by design."
                ),
            },
            "import-ap": {
                "href": assessment_plan_href or f"#{AP_RESOURCE_UUID}",
                "remarks": (
                    "References the documented evidence automation methodology and Statement "
                    "of Applicability in back-matter."
                ),
            },
            "results": [
                {
                    "uuid": result_uuid,
                    "title": "ISO/IEC 27001:2022 Annex A Automated Checks",
                    "description": summary_desc,
                    "start": collected_at,
                    "end": collected_at,
                    "props": [
                        {"name": "framework", "value": "ISO/IEC 27001:2022"},
                        {"name": "checks-total", "value": str(total)},
                        {"name": "checks-pass", "value": str(pass_count)},
                        {"name": "checks-fail", "value": str(fail_count)},
                        {"name": "checks-stale", "value": str(stale_count)},
                    ],
                    "local-definitions": {
                        "assessment-assets": {
                            "assessment-platforms": [
                                {
                                    "uuid": PLATFORM_UUID,
                                    "title": "ISMS Evidence Collector (collect.py)",
                                    "props": [
                                        {"name": "implementation", "value": "collect.py"},
                                        {"name": "oscal-bridge", "value": "oscal.py"},
                                        *_version_props(register.get("collector")),
                                    ],
                                }
                            ]
                        }
                    },
                    "reviewed-controls": {
                        "description": (
                            "ISO/IEC 27001:2022 Annex A controls that this collection run checked in part. "
                            "Each finding names the part."
                        ),
                        "control-selections": [
                            {
                                "include-controls": include_controls,
                            }
                        ],
                    },
                    "observations": observations,
                    "findings": findings,
                }
            ],
            "back-matter": {
                "resources": back_matter_resources,
            },
        }
    }


def _version_props(found: Any) -> list[dict[str, str]]:
    """Commit, program hash and changed files of the collector that wrote the register."""
    if not isinstance(found, dict):
        return []
    changed = found.get("changed_files")
    props = {"collector-commit": found.get("commit"), "collector-sha256": found.get("sha256"),
             "collector-changed-files": None if changed is None else str(len(changed))}
    return [{"name": name, "value": str(value)} for name, value in props.items() if value]


def write_assessment_results(
    out_dir: Path,
    register: dict[str, Any],
    *,
    register_bytes: bytes | None = None,
    system_name: str = "Applied Personal ISMS",
) -> Path:
    """Build and write oscal-assessment-results.json into out_dir."""
    digest = hashlib.sha256(register_bytes).hexdigest() if register_bytes is not None else None
    doc = build_assessment_results(register, register_sha256=digest, system_name=system_name)
    out_path = Path(out_dir) / OUTPUT_NAME
    write_whole(out_path, json.dumps(doc, indent=2) + "\n")
    return out_path


def validate_document(doc: dict[str, Any]) -> list[str]:
    """Zero-dependency structural and referential integrity check for OSCAL 1.2.2 AR JSON."""
    errors: list[str] = []
    if not isinstance(doc, dict) or set(doc.keys()) != {"assessment-results"}:
        return ["Root object must contain only the 'assessment-results' key"]
    ar = doc["assessment-results"]
    if not isinstance(ar, dict):
        return ["'assessment-results' must be an object"]

    for key in ("uuid", "metadata", "import-ap", "results"):
        if key not in ar:
            errors.append(f"Missing required field: assessment-results.{key}")

    if not UUID_V45_RE.fullmatch(str(ar.get("uuid", ""))):
        errors.append("assessment-results.uuid is not a valid RFC 4122 v4/v5 UUID")

    meta = ar.get("metadata") or {}
    for key in ("title", "last-modified", "version", "oscal-version"):
        if not meta.get(key):
            errors.append(f"Missing required metadata field: {key}")
    if meta.get("oscal-version") != OSCAL_VERSION:
        errors.append(f"Expected oscal-version {OSCAL_VERSION!r}, got {meta.get('oscal-version')!r}")
    for ts_field in ("published", "last-modified"):
        if ts_field in meta and not RFC3339_TZ_RE.fullmatch(str(meta[ts_field])):
            errors.append(f"metadata.{ts_field} is not a valid RFC 3339 timestamp with timezone")

    role_ids = {r.get("id") for r in meta.get("roles", []) if isinstance(r, dict)}
    party_uuids = {p.get("uuid") for p in meta.get("parties", []) if isinstance(p, dict)}
    for rp in meta.get("responsible-parties", []):
        if rp.get("role-id") not in role_ids:
            errors.append(f"Dangling responsible-party role-id: {rp.get('role-id')!r}")
        for pu in rp.get("party-uuids", []):
            if pu not in party_uuids:
                errors.append(f"Dangling responsible-party party-uuid: {pu!r}")

    resource_uuids = {
        res.get("uuid")
        for res in (ar.get("back-matter") or {}).get("resources", [])
        if isinstance(res, dict) and UUID_V45_RE.fullmatch(str(res.get("uuid", "")))
    }

    import_href = str((ar.get("import-ap") or {}).get("href", ""))
    if not import_href:
        errors.append("import-ap.href is required")
    elif import_href.startswith("#") and import_href[1:] not in resource_uuids:
        errors.append(f"Dangling import-ap fragment reference: {import_href}")

    results = ar.get("results")
    if not isinstance(results, list) or not results:
        errors.append("assessment-results.results must be a non-empty list")
        return errors

    for idx, res in enumerate(results):
        prefix = f"results[{idx}]"
        for key in ("uuid", "title", "description", "start", "reviewed-controls"):
            if not res.get(key):
                errors.append(f"Missing required field: {prefix}.{key}")
        if not UUID_V45_RE.fullmatch(str(res.get("uuid", ""))):
            errors.append(f"{prefix}.uuid is not a valid RFC 4122 v4/v5 UUID")
        if not RFC3339_TZ_RE.fullmatch(str(res.get("start", ""))):
            errors.append(f"{prefix}.start is not a valid RFC 3339 timestamp with timezone")

        platforms = (
            (res.get("local-definitions") or {})
            .get("assessment-assets", {})
            .get("assessment-platforms", [])
        )
        platform_uuids = {p.get("uuid") for p in platforms if isinstance(p, dict)}

        obs_uuids: set[str] = set()
        for obs in res.get("observations", []):
            ou = str(obs.get("uuid", ""))
            if not UUID_V45_RE.fullmatch(ou):
                errors.append(f"{prefix}.observations has invalid UUID: {ou!r}")
            obs_uuids.add(ou)
            if not obs.get("methods") or not set(obs["methods"]).issubset(VALID_OSCAL_METHODS):
                errors.append(f"Observation {ou} has invalid methods: {obs.get('methods')!r}")
            if not RFC3339_TZ_RE.fullmatch(str(obs.get("collected", ""))):
                errors.append(f"Observation {ou} has invalid collected timestamp")
            if "expires" in obs and not RFC3339_TZ_RE.fullmatch(str(obs["expires"])):
                errors.append(f"Observation {ou} has invalid expires timestamp")
            for ev in obs.get("relevant-evidence", []):
                href = str(ev.get("href", ""))
                if href.startswith("#") and href[1:] not in resource_uuids:
                    errors.append(f"Observation {ou} has dangling relevant-evidence href: {href}")
            for origin in obs.get("origins", []):
                for actor in origin.get("actors", []):
                    if actor.get("type") == "assessment-platform" and actor.get("actor-uuid") not in platform_uuids:
                        errors.append(f"Observation {ou} references unknown assessment-platform")

        for finding in res.get("findings", []):
            fu = str(finding.get("uuid", ""))
            if not UUID_V45_RE.fullmatch(fu):
                errors.append(f"{prefix}.findings has invalid UUID: {fu!r}")
            target = finding.get("target") or {}
            if target.get("type") not in {"statement-id", "objective-id"}:
                errors.append(f"Finding {fu} has invalid target.type: {target.get('type')!r}")
            if not TOKEN_RE.fullmatch(str(target.get("target-id", ""))):
                errors.append(f"Finding {fu} has invalid target-id: {target.get('target-id')!r}")
            state = (target.get("status") or {}).get("state")
            if state not in VALID_FINDING_STATES:
                errors.append(f"Finding {fu} has invalid target.status.state: {state!r}")
            for rel in finding.get("related-observations", []):
                if rel.get("observation-uuid") not in obs_uuids:
                    errors.append(f"Finding {fu} references unknown observation-uuid: {rel.get('observation-uuid')!r}")

    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build or validate OSCAL 1.2.2 Assessment Results.")
    parser.add_argument("input", type=Path, help="Path to evidence-register.json (or OSCAL JSON with --validate)")
    parser.add_argument("-o", "--output", type=Path, help="Write generated OSCAL JSON to this file")
    parser.add_argument("--validate", action="store_true", help="Validate an OSCAL Assessment Results JSON file")
    args = parser.parse_args(argv)

    raw = args.input.read_bytes()
    data = json.loads(raw.decode("utf-8"))

    if args.validate:
        errs = validate_document(data)
        if errs:
            for err in errs:
                print(f"INVALID: {err}", file=sys.stderr)
            return 1
        print(f"VALID: {args.input} (OSCAL {OSCAL_VERSION})")
        return 0

    doc = build_assessment_results(data, register_sha256=hashlib.sha256(raw).hexdigest())
    rendered = json.dumps(doc, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
