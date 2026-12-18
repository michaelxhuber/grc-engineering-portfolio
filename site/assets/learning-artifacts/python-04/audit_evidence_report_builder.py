from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

from grc_common import DATASETS, REPORTS, markdown_table, read_csv, write_markdown


REQUIRED = [
    "control_id",
    "control_title",
    "evidence_name",
    "source_system",
    "evidence_path",
    "collected_on",
    "owner",
    "auditor_context",
    "retention",
]


def build_report(input_path: Path, output_path: Path) -> dict:
    rows = read_csv(input_path, REQUIRED)
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["control_id"]].append(row)

    sections = []
    for control_id, items in sorted(grouped.items()):
        first = items[0]
        sections.append(
            f"""## {control_id} - {first['control_title']}

Owner: `{first['owner']}`

Auditor context: {first['auditor_context']}

{markdown_table(items, ["evidence_name", "source_system", "evidence_path", "collected_on", "retention"])}
"""
        )

    content = f"""# Audit Evidence Report

This report translates evidence records into auditor-readable context.

## Summary

- Controls covered: {len(grouped)}
- Evidence records: {len(rows)}

{chr(10).join(sections)}
"""
    write_markdown(output_path, content)
    return {"controls": len(grouped), "records": len(rows), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Build an auditor-facing evidence report from an evidence inventory.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "evidence_inventory.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-04-audit-evidence-report.md"))
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output))
    print(f"Created {result['output']} covering {result['controls']} controls.")


if __name__ == "__main__":
    main()
