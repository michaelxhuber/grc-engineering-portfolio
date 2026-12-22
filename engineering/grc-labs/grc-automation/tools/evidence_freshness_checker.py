from __future__ import annotations

import argparse
from pathlib import Path

from grc_common import DATASETS, REPORTS, markdown_table, parse_int, read_csv, today_from_arg, write_markdown


REQUIRED = ["evidence_id", "control_id", "evidence_name", "collected_on", "max_age_days", "owner", "source", "quality"]


def evaluate_rows(input_path: Path, as_of: str | None = None) -> list[dict]:
    today = today_from_arg(as_of)
    rows = read_csv(input_path, REQUIRED)
    evaluated = []
    for row in rows:
        max_age = parse_int(row["max_age_days"])
        if not row["collected_on"]:
            age = ""
            status = "Missing"
            reason = "No collection date"
        else:
            collected = today_from_arg(row["collected_on"])
            age_days = (today - collected).days
            age = age_days
            if age_days < 0:
                status, reason = "Invalid", "Collection date is in the future"
            elif age_days <= max_age:
                status, reason = "Fresh", ""
            else:
                status, reason = "Stale", f"Age {age_days} exceeds limit {max_age}"
        evaluated.append({**row, "age_days": age, "freshness_status": status, "reason": reason})
    return evaluated


def build_report(input_path: Path, output_path: Path, as_of: str | None = None) -> dict:
    rows = evaluate_rows(input_path, as_of)
    stale = [row for row in rows if row["freshness_status"] != "Fresh"]
    content = f"""# Evidence Freshness Report

## Summary

- Evidence records checked: {len(rows)}
- Stale or missing evidence: {len(stale)}

## Exceptions

{markdown_table(stale, ["evidence_id", "control_id", "evidence_name", "owner", "age_days", "freshness_status", "reason"])}
"""
    write_markdown(output_path, content)
    return {"records": len(rows), "exceptions": len(stale), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Flag stale or missing audit evidence.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "evidence_register.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-02-evidence-freshness.md"))
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output), args.as_of)
    print(f"Created {result['output']} with {result['exceptions']} exceptions.")


if __name__ == "__main__":
    main()
