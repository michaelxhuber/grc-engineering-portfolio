from __future__ import annotations

import argparse
from pathlib import Path

from grc_common import DATASETS, REPORTS, days_old, markdown_table, parse_int, read_csv, today_from_arg, write_markdown


REQUIRED = ["finding_id", "title", "severity", "status", "opened_on", "sla_days", "owner"]


def build_report(input_path: Path, output_path: Path, as_of: str | None = None) -> dict:
    today = today_from_arg(as_of)
    rows = read_csv(input_path, REQUIRED)
    open_findings = []
    for row in rows:
        if row["status"].lower() == "closed":
            continue
        sla = parse_int(row["sla_days"])
        age = days_old(today, row["opened_on"])
        if age is None or age < 0:
            issue = "no opening date" if age is None else "future opening date"
            open_findings.append({**row, "age_days": "", "days_remaining": "", "sla_status": f"Overdue ({issue})"})
            continue
        days_remaining = sla - age
        row_result = {
            **row,
            "age_days": age,
            "days_remaining": days_remaining,
            "sla_status": "Overdue" if days_remaining < 0 else "Within SLA",
        }
        open_findings.append(row_result)

    overdue = [row for row in open_findings if row["sla_status"].startswith("Overdue")]
    content = f"""# Finding Aging and SLA Report

## Summary

- Open findings: {len(open_findings)}
- Overdue findings: {len(overdue)}

## Overdue Findings

{markdown_table(overdue, ["finding_id", "severity", "owner", "age_days", "days_remaining", "title"])}

## All Open Findings

{markdown_table(open_findings, ["finding_id", "severity", "status", "owner", "age_days", "sla_status", "title"])}
"""
    write_markdown(output_path, content)
    return {"open": len(open_findings), "overdue": len(overdue), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Track audit finding age and SLA status.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "findings.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-03-finding-aging.md"))
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output), args.as_of)
    print(f"Created {result['output']} with {result['overdue']} overdue findings.")


if __name__ == "__main__":
    main()
