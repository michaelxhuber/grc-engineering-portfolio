from __future__ import annotations

import argparse
from pathlib import Path

from grc_common import DATASETS, REPORTS, days_old, markdown_table, parse_bool, read_csv, today_from_arg, write_csv, write_markdown


REQUIRED = [
    "supplier_id",
    "name",
    "criticality",
    "data_access",
    "iso27001",
    "soc2",
    "last_review",
    "next_review",
    "bia_dependency",
    "country",
    "owner",
]


def triage_suppliers(input_path: Path, as_of: str | None = None) -> list[dict]:
    today = today_from_arg(as_of)
    rows = read_csv(input_path, REQUIRED)
    triaged = []
    for row in rows:
        score = 0
        if row["criticality"].lower() == "critical":
            score += 5
        elif row["criticality"].lower() == "high":
            score += 4
        elif row["criticality"].lower() == "medium":
            score += 2
        if row["data_access"].lower() in {"confidential", "personal data", "employee data"}:
            score += 3
        if parse_bool(row["bia_dependency"]):
            score += 3
        if not parse_bool(row["iso27001"]):
            score += 1
        if not parse_bool(row["soc2"]):
            score += 1
        overdue_days = days_old(today, row["next_review"])
        if overdue_days is None:
            review_status = "Overdue (no review date)"
        else:
            review_status = f"Overdue by {overdue_days} days" if overdue_days > 0 else "Current"
        if review_status != "Current":
            score += 3
        tier = "Critical" if score >= 10 else "High" if score >= 7 else "Medium" if score >= 4 else "Low"
        triaged.append(
            {
                **row,
                "risk_score": score,
                "risk_tier": tier,
                "review_status": review_status,
            }
        )
    return sorted(triaged, key=lambda item: int(item["risk_score"]), reverse=True)


def build_report(input_path: Path, output_path: Path, csv_output: Path | None = None, as_of: str | None = None) -> dict:
    rows = triage_suppliers(input_path, as_of)
    high = [row for row in rows if row["risk_tier"] in {"Critical", "High"}]
    overdue = [row for row in rows if row["review_status"].startswith("Overdue")]
    content = f"""# Supplier Risk Triage Report

## Summary

- Suppliers triaged: {len(rows)}
- Critical or high suppliers: {len(high)}
- Overdue reviews: {len(overdue)}

## Priority Suppliers

{markdown_table(high, ["supplier_id", "name", "risk_tier", "risk_score", "review_status", "owner"])}

## All Suppliers

{markdown_table(rows, ["supplier_id", "name", "criticality", "data_access", "risk_tier", "review_status", "owner"])}
"""
    write_markdown(output_path, content)
    if csv_output:
        write_csv(
            csv_output,
            rows,
            REQUIRED + ["risk_score", "risk_tier", "review_status"],
        )
    return {"suppliers": len(rows), "priority": len(high), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Triage supplier risk from a CSV export.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "suppliers.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-10-supplier-risk-triage.md"))
    parser.add_argument("--csv-output", default=str(REPORTS / "week-10-supplier-risk-triage.csv"))
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output), Path(args.csv_output), args.as_of)
    print(f"Created {result['output']} with {result['priority']} priority suppliers.")


if __name__ == "__main__":
    main()
