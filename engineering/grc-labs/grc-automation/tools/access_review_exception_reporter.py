from __future__ import annotations

import argparse
from pathlib import Path

from grc_common import DATASETS, REPORTS, days_old, markdown_table, parse_bool, read_csv, today_from_arg, write_markdown


REQUIRED = [
    "user_id",
    "display_name",
    "department",
    "manager",
    "account_status",
    "last_login",
    "privileged",
    "review_decision",
    "reviewer",
    "reviewed_on",
    "role",
]


def find_exceptions(input_path: Path, as_of: str | None = None, stale_days: int = 90) -> list[dict]:
    today = today_from_arg(as_of)
    rows = read_csv(input_path, REQUIRED)
    exceptions = []
    for row in rows:
        reasons = []
        if not row["manager"]:
            reasons.append("missing manager")
        review_age = days_old(today, row["reviewed_on"])
        if not row["reviewer"] or review_age is None or not row["review_decision"]:
            reasons.append("review incomplete")
        elif review_age < 0:
            reasons.append("review date is in the future")
        if row["account_status"].lower() == "enabled":
            age = days_old(today, row["last_login"])
            if age is None:
                reasons.append("no recorded login")
            elif age < 0:
                reasons.append("login date is in the future")
            elif age > stale_days:
                reasons.append(f"stale login {age} days")
        if parse_bool(row["privileged"]):
            reasons.append("privileged access")
        if row["review_decision"].lower() in {"revoke", "remove", "reject", "review"}:
            reasons.append(f"decision: {row['review_decision']}")
        if reasons:
            exceptions.append({**row, "exception_reason": "; ".join(reasons)})
    return exceptions


def build_report(input_path: Path, output_path: Path, as_of: str | None = None) -> dict:
    exceptions = find_exceptions(input_path, as_of)
    content = f"""# Access Review Exception Report

## Summary

- Exceptions found: {len(exceptions)}

## Exceptions

{markdown_table(exceptions, ["user_id", "display_name", "department", "manager", "role", "exception_reason"])}
"""
    write_markdown(output_path, content)
    return {"exceptions": len(exceptions), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Detect stale and privileged access review exceptions.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "access_review.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-05-access-review-exceptions.md"))
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output), args.as_of)
    print(f"Created {result['output']} with {result['exceptions']} exceptions.")


if __name__ == "__main__":
    main()
