from __future__ import annotations

import argparse
from pathlib import Path

from grc_common import DATASETS, REPORTS, markdown_table, parse_date, read_csv, today_from_arg, write_markdown


REQUIRED = ["control_id", "framework", "requirement", "owner", "status", "review_due", "evidence_required"]


def build_report(input_path: Path, output_path: Path, as_of: str | None = None) -> dict:
    today = today_from_arg(as_of)
    rows = read_csv(input_path, REQUIRED)
    actions = []
    for row in rows:
        due = parse_date(row["review_due"])
        days_until_due = (due - today).days if due else None
        status = row["status"].lower()
        reasons = []
        if status in {"needs review", "partially implemented", "planned"}:
            reasons.append(row["status"])
        if days_until_due is None:
            reasons.append("no review date")
        elif days_until_due < 0:
            reasons.append(f"overdue by {abs(days_until_due)} days")
        elif days_until_due <= 30:
            reasons.append(f"due in {days_until_due} days")
        if reasons:
            actions.append(
                {
                    "control_id": row["control_id"],
                    "framework": row["framework"],
                    "owner": row["owner"],
                    "action": "; ".join(reasons),
                    "evidence_required": row["evidence_required"],
                }
            )

    content = f"""# Control Checklist Report

Generated as of `{today}`.

## Summary

- Controls reviewed: {len(rows)}
- Action items: {len(actions)}

## Action List

{markdown_table(actions, ["control_id", "framework", "owner", "action", "evidence_required"])}
"""
    write_markdown(output_path, content)
    return {"controls": len(rows), "actions": len(actions), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a GRC control action checklist from CSV data.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "controls.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-01-control-checklist.md"))
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output), args.as_of)
    print(f"Created {result['output']} with {result['actions']} action items.")


if __name__ == "__main__":
    main()
