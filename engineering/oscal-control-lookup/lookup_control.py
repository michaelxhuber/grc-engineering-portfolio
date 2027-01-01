#!/usr/bin/env python3
"""Fast local lookup for NIST SP 800-53 Rev 5 OSCAL controls and OLIR crosswalks."""

from __future__ import annotations

import argparse
import gzip
import json
import re
import sys
import zlib
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent / "data"
DEFAULT_CATALOG = DATA_DIR / "nist-800-53-rev5-oscal.json.gz"
DEFAULT_CROSSWALKS = DATA_DIR / "nist-olir-crosswalks.json"


def _read_json(path: Path, kind: str) -> dict[str, Any]:
    try:
        if path.suffix == ".gz":
            with gzip.open(path, "rt", encoding="utf-8") as fh:
                data = json.load(fh)
        else:
            data = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise FileNotFoundError(f"{kind} not found: {path}") from exc
    except (OSError, EOFError, zlib.error, ValueError) as exc:
        raise ValueError(f"Cannot read {kind} {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(f"Cannot read {kind} {path}: the top level is not a JSON object")
    return data


PARAM_RE = re.compile(r"\{\{\s*insert:\s*param,\s*([a-zA-Z0-9_.\-]+)\s*\}\}")
CONTROL_RE = re.compile(
    r"^\s*([a-zA-Z]{2})\s*[- ]?\s*0*(\d+)(?:\s*(?:\(\s*0*(\d+)\s*\)|[.\-]\s*0*(\d+)))?\s*$"
)


def normalize_control_id(raw: str) -> tuple[str, str]:
    """Return (oscal_id, display_id), e.g. ('ac-2.1', 'AC-2(1)') or raise ValueError."""
    if not raw or not isinstance(raw, str):
        raise ValueError("Control ID must be a non-empty string.")
    match = CONTROL_RE.match(raw)
    if not match:
        raise ValueError(
            f"Malformed NIST 800-53 control ID: {raw!r}. "
            "Expected formats like AC-2, ac-2, AC-2(1), or ac-2.1."
        )
    family = match.group(1).lower()
    num = str(int(match.group(2)))
    enh = match.group(3) or match.group(4)
    if enh is not None:
        enh_num = str(int(enh))
        return f"{family}-{num}.{enh_num}", f"{family.upper()}-{num}({enh_num})"
    return f"{family}-{num}", f"{family.upper()}-{num}"


def _build_param_map(params: list[dict[str, Any]]) -> dict[str, str]:
    result: dict[str, str] = {}
    for p in params or []:
        pid = p.get("id")
        if not pid:
            continue
        if p.get("select"):
            sel = p["select"]
            how_many = sel.get("how-many", "one")
            choices = sel.get("choice", [])
            label = f"[Selection ({how_many}): {'; '.join(choices)}]"
        elif p.get("label"):
            label = f"[Assignment: {p['label']}]"
        elif p.get("guidelines"):
            prose = " ".join(g.get("prose", "") for g in p["guidelines"]).strip()
            label = f"[Assignment: {prose}]"
        else:
            label = f"[{pid}]"
        result[pid] = label
        for prop in p.get("props", []):
            if prop.get("name") == "alt-identifier" and prop.get("value"):
                result[prop["value"]] = label
    return result


def _resolve_params(text: str, param_map: dict[str, str]) -> str:
    def _sub(match: re.Match[str]) -> str:
        pid = match.group(1)
        return param_map.get(pid, f"[{pid}]")

    # Resolve up to 3 passes in case parameter text embeds another parameter.
    out = text
    for _ in range(3):
        updated = PARAM_RE.sub(_sub, out)
        if updated == out:
            break
        out = updated
    return out


def _part_label(part: dict[str, Any]) -> str:
    for prop in part.get("props", []):
        if prop.get("name") == "label" and prop.get("value"):
            return str(prop["value"]).strip()
    return ""


def _render_parts(
    parts: list[dict[str, Any]],
    param_map: dict[str, str],
    indent: int = 0,
) -> list[str]:
    lines: list[str] = []
    prefix = "  " * indent
    for part in parts or []:
        label = _part_label(part)
        prose = _resolve_params(part.get("prose", "").strip(), param_map)
        if prose:
            if label:
                lines.append(f"{prefix}{label} {prose}")
            else:
                lines.append(f"{prefix}{prose}")
        elif label:
            lines.append(f"{prefix}{label}")
        child_parts = part.get("parts") or []
        if child_parts:
            lines.extend(_render_parts(child_parts, param_map, indent + 1))
    return lines


def find_control(catalog_path: Path, raw_id: str) -> dict[str, Any]:
    """Load catalog and return structured dict for one control or enhancement."""
    oscal_id, display_id = normalize_control_id(raw_id)
    data = _read_json(catalog_path, "OSCAL catalog")

    catalog = data.get("catalog", {})
    meta = catalog.get("metadata", {})
    groups = catalog.get("groups", [])

    for group in groups:
        group_id = group.get("id", "")
        group_title = group.get("title", "")
        for ctrl in group.get("controls", []):
            if ctrl.get("id") == oscal_id:
                base_params = _build_param_map(ctrl.get("params", []))
                return _format_control_record(
                    ctrl, display_id, group_id, group_title, base_params, meta
                )
            for enh in ctrl.get("controls", []):
                if enh.get("id") == oscal_id:
                    base_params = _build_param_map(ctrl.get("params", []))
                    merged_params = {}
                    for sibling in ctrl["controls"]:  # SC-42(2) uses a parameter of SC-42(1)
                        merged_params.update(_build_param_map(sibling.get("params", [])))
                    merged_params.update(base_params)
                    merged_params.update(_build_param_map(enh.get("params", [])))
                    rec = _format_control_record(
                        enh, display_id, group_id, group_title, merged_params, meta
                    )
                    rec["parent_id"] = ctrl.get("id", "").upper()
                    return rec

    raise LookupError(f"Control {display_id} ({oscal_id}) not found in {catalog_path.name}.")


def _format_control_record(
    ctrl: dict[str, Any],
    display_id: str,
    group_id: str,
    group_title: str,
    param_map: dict[str, str],
    meta: dict[str, Any],
) -> dict[str, Any]:
    statement_lines: list[str] = []
    guidance_lines: list[str] = []
    for part in ctrl.get("parts", []):
        name = part.get("name")
        if name == "statement":
            statement_lines.extend(_render_parts([part], param_map))
        elif name == "guidance":
            guidance_lines.extend(_render_parts([part], param_map))

    enhancements = []
    for enh in ctrl.get("controls", []):
        _, enh_disp = normalize_control_id(enh["id"])
        withdrawn = any(
            p.get("name") == "status" and p.get("value") == "withdrawn"
            for p in enh.get("props", [])
        )
        enhancements.append(
            {
                "id": enh_disp,
                "oscal_id": enh["id"],
                "title": enh.get("title", ""),
                "withdrawn": withdrawn,
            }
        )

    withdrawn = any(
        p.get("name") == "status" and p.get("value") == "withdrawn"
        for p in ctrl.get("props", [])
    )

    return {
        "id": display_id,
        "oscal_id": ctrl.get("id"),
        "title": ctrl.get("title", ""),
        "family": f"{group_id.upper()} - {group_title}",
        "catalog_version": meta.get("version", ""),
        "withdrawn": withdrawn,
        "statement": statement_lines,
        "guidance": guidance_lines,
        "enhancements": enhancements,
    }


def _nist_lookup_keys(display_id: str) -> list[str]:
    """Return unpadded and zero-padded NIST 800-53 key variants for crosswalk lookups."""
    oscal_id, canonical = normalize_control_id(display_id)
    keys = {canonical}
    if "." in oscal_id:
        base, enh = oscal_id.split(".", 1)
        fam, num = base.split("-", 1)
        fam_u = fam.upper()
        n_int = int(num)
        e_int = int(enh)
        keys.update(
            {
                f"{fam_u}-{n_int}({e_int})",
                f"{fam_u}-{n_int:02d}({e_int:02d})",
                f"{fam_u}-{n_int:02d}({e_int})",
                f"{fam_u}-{n_int}({e_int:02d})",
            }
        )
    else:
        fam, num = oscal_id.split("-", 1)
        fam_u = fam.upper()
        n_int = int(num)
        keys.update({f"{fam_u}-{n_int}", f"{fam_u}-{n_int:02d}"})
    return sorted(keys)


def lookup_crosswalks(crosswalk_path: Path, display_id: str) -> dict[str, Any]:
    """Return direct and NIST-CSF-bridged crosswalk IDs for a NIST 800-53 control."""
    data = _read_json(crosswalk_path, "Crosswalk file")

    pairs = data.get("pairs", [])
    direct: dict[str, set[str]] = {}
    csf_to_other: dict[str, dict[str, set[str]]] = {}
    candidate_keys = _nist_lookup_keys(display_id)

    for entry in pairs:
        if len(entry) == 4:
            fw_a, fw_b, a_to_b, b_to_a = entry
        elif len(entry) == 3:
            fw_a, fw_b, a_to_b = entry
            b_to_a = {}
            for src_id, targets in a_to_b.items():
                for tgt in targets:
                    b_to_a.setdefault(tgt, []).append(src_id)
        else:
            continue

        if fw_a == "nist-800-53-r5":
            for k in candidate_keys:
                targets = a_to_b.get(k, [])
                if targets:
                    direct.setdefault(fw_b, set()).update(targets)
        elif fw_b == "nist-800-53-r5":
            for k in candidate_keys:
                targets = b_to_a.get(k, [])
                if targets:
                    direct.setdefault(fw_a, set()).update(targets)

        if fw_a == "nist-csf-v2" and fw_b != "nist-800-53-r5":
            for csf_id, targets in a_to_b.items():
                csf_to_other.setdefault(fw_b, {}).setdefault(csf_id, set()).update(targets)
        elif fw_b == "nist-csf-v2" and fw_a != "nist-800-53-r5":
            for csf_id, targets in b_to_a.items():
                csf_to_other.setdefault(fw_a, {}).setdefault(csf_id, set()).update(targets)

    bridged: dict[str, list[str]] = {}
    csf_ids = direct.get("nist-csf-v2", set())
    for other_fw, csf_map in sorted(csf_to_other.items()):
        hits: set[str] = set()
        for csf_id in csf_ids:
            hits.update(csf_map.get(csf_id, set()))
        if hits:
            bridged[other_fw] = sorted(hits)

    return {
        "direct": {k: sorted(v) for k, v in sorted(direct.items())},
        "via_nist_csf_v2": bridged,
    }


def format_text(
    record: dict[str, Any],
    crosswalks: dict[str, Any] | None = None,
    include_guidance: bool = False,
    include_enhancements: bool = False,
) -> str:
    status = " [WITHDRAWN]" if record.get("withdrawn") else ""
    out = [
        f"{record['id']}: {record['title']}{status}",
        f"Family: {record['family']} | NIST SP 800-53 Rev {record['catalog_version']}",
        "",
        "Statement:",
    ]
    if record["statement"]:
        out.extend(record["statement"])
    else:
        out.append("(none)")

    if include_guidance and record["guidance"]:
        out.extend(["", "Guidance:"])
        out.extend(record["guidance"])

    enhs = record.get("enhancements") or []
    if include_enhancements and enhs:
        out.extend(["", f"Enhancements ({len(enhs)}):"])
        for e in enhs:
            tag = " [withdrawn]" if e["withdrawn"] else ""
            out.append(f"  - {e['id']}: {e['title']}{tag}")
    elif enhs:
        active_count = sum(1 for e in enhs if not e["withdrawn"])
        out.extend(["", f"Enhancements: {active_count} active ({len(enhs)} total; pass --enhancements to list)"])

    if crosswalks is not None:
        out.extend(["", "Crosswalks (direct):"])
        if crosswalks["direct"]:
            for fw, ids in crosswalks["direct"].items():
                out.append(f"  - {fw}: {', '.join(ids)}")
        else:
            out.append("  (none)")
        if crosswalks["via_nist_csf_v2"]:
            out.extend(["", "Crosswalks (bridged via nist-csf-v2):"])
            for fw, ids in crosswalks["via_nist_csf_v2"].items():
                out.append(f"  - {fw}: {', '.join(ids)}")

    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Fast offline lookup for NIST SP 800-53 Rev 5 OSCAL controls and OLIR crosswalks."
    )
    parser.add_argument("control_id", help="NIST 800-53 control ID (e.g. AC-2, ac-2, AC-2(1))")
    parser.add_argument("--crosswalk", action="store_true", help="Include direct and CSF-bridged crosswalk IDs")
    parser.add_argument("--guidance", action="store_true", help="Include supplemental guidance text")
    parser.add_argument("--enhancements", action="store_true", help="List all control enhancements")
    parser.add_argument("--json", dest="as_json", action="store_true", help="Emit JSON output")
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG, help="Path to OSCAL JSON catalog")
    parser.add_argument("--crosswalks", type=Path, default=DEFAULT_CROSSWALKS, help="Path to crosswalk JSON")
    args = parser.parse_args(argv)

    try:
        record = find_control(args.catalog, args.control_id)
        cw = lookup_crosswalks(args.crosswalks, record["id"]) if args.crosswalk else None
    except (ValueError, LookupError, FileNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.as_json:
        payload = dict(record)
        if cw is not None:
            payload["crosswalks"] = cw
        print(json.dumps(payload, indent=2))
    else:
        print(
            format_text(
                record,
                crosswalks=cw,
                include_guidance=args.guidance,
                include_enhancements=args.enhancements,
            )
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
