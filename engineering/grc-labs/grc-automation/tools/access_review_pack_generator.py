from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

from grc_common import (
    DATASETS,
    REPORTS,
    display_path,
    markdown_table,
    read_csv,
    unique_filename_stems,
    write_csv,
    write_markdown,
    write_simple_xlsx,
)
from access_review_exception_reporter import REQUIRED, find_exceptions


DEFAULT_PACK_DIR = REPORTS / "access-review-packs"


def build_pack(input_path: Path, output_dir: Path, as_of: str | None = None) -> dict:
    rows = read_csv(input_path, REQUIRED)
    exceptions = find_exceptions(input_path, as_of)
    by_manager = defaultdict(list)
    for row in rows:
        manager = row["manager"] or "Unassigned"
        by_manager[manager].append(row)

    output_dir.mkdir(parents=True, exist_ok=True)
    manager_stems = unique_filename_stems(by_manager)
    packet_filenames = {f"{stem}-access-review.csv" for stem in manager_stems.values()}
    stale_packets = [
        path
        for path in output_dir.glob("*-access-review.csv")
        if path.is_file() and path.name not in packet_filenames
    ]
    for path in stale_packets:
        path.unlink()

    packet_paths = []
    for manager, items in sorted(by_manager.items()):
        packet_path = output_dir / f"{manager_stems[manager]}-access-review.csv"
        write_csv(packet_path, items, REQUIRED)
        packet_paths.append(str(packet_path))

    workbook_path = output_dir / "access-review-pack.xlsx"
    write_simple_xlsx(workbook_path, rows, REQUIRED, sheet_name="Access Review")

    report_dir = REPORTS if output_dir == DEFAULT_PACK_DIR else output_dir
    report_path = report_dir / "week-08-access-review-pack.md"
    summary_rows = [{"manager": manager, "records": len(items)} for manager, items in sorted(by_manager.items())]
    content = f"""# Access Review Pack

## Summary

- Manager packets created: {len(by_manager)}
- Access records included: {len(rows)}
- Exceptions highlighted: {len(exceptions)}
- Excel workbook: `{display_path(workbook_path)}`

## Manager Packets

{markdown_table(summary_rows, ["manager", "records"])}

## Exceptions

{markdown_table(exceptions, ["user_id", "display_name", "manager", "role", "exception_reason"])}
"""
    write_markdown(report_path, content)
    return {
        "packets": len(by_manager),
        "packet_paths": packet_paths,
        "removed_stale_packets": len(stale_packets),
        "workbook": str(workbook_path),
        "report": str(report_path),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Create manager-ready access review packets and an XLSX workbook.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "access_review.csv"))
    parser.add_argument("--output-dir", default=str(DEFAULT_PACK_DIR))
    parser.add_argument("--as-of", default=None)
    args = parser.parse_args()
    result = build_pack(Path(args.input), Path(args.output_dir), args.as_of)
    print(f"Created {result['packets']} manager packets and {result['workbook']}.")


if __name__ == "__main__":
    main()
