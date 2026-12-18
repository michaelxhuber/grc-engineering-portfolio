from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

from grc_common import DATASETS, REPORTS, markdown_table, read_csv, write_markdown


REQ_COLUMNS = ["requirement_id", "framework", "requirement_text", "owner"]
MAP_COLUMNS = ["requirement_id", "control_id", "control_name", "control_type", "evidence", "owner", "status"]


def build_report(requirements_path: Path, mapping_path: Path, output_path: Path) -> dict:
    requirements = read_csv(requirements_path, REQ_COLUMNS)
    mappings = read_csv(mapping_path, MAP_COLUMNS)
    by_requirement = defaultdict(list)
    for mapping in mappings:
        by_requirement[mapping["requirement_id"]].append(mapping)

    summary_rows = []
    sections = []
    gaps = []
    for requirement in requirements:
        controls = by_requirement.get(requirement["requirement_id"], [])
        if not controls:
            gaps.append(requirement)
        summary_rows.append(
            {
                "requirement_id": requirement["requirement_id"],
                "framework": requirement["framework"],
                "controls": len(controls),
                "owner": requirement["owner"],
                "coverage": "Gap" if not controls else "Mapped",
            }
        )
        sections.append(
            f"""## {requirement['requirement_id']} - {requirement['framework']}

{requirement['requirement_text']}

{markdown_table(controls, ["control_id", "control_name", "control_type", "status", "evidence", "owner"])}
"""
        )

    content = f"""# Requirement-to-Control Mapping Report

## Summary

- Requirements reviewed: {len(requirements)}
- Control mappings: {len(mappings)}
- Requirements without mapped controls: {len(gaps)}

{markdown_table(summary_rows, ["requirement_id", "framework", "controls", "coverage", "owner"])}

{chr(10).join(sections)}
"""
    write_markdown(output_path, content)
    return {"requirements": len(requirements), "gaps": len(gaps), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Map framework requirements to implemented controls.")
    parser.add_argument("--requirements", default=str(DATASETS / "requirements.csv"))
    parser.add_argument("--mappings", default=str(DATASETS / "controls_mapping.csv"))
    parser.add_argument("--output", default=str(REPORTS / "week-07-requirement-control-mapping.md"))
    args = parser.parse_args()
    result = build_report(Path(args.requirements), Path(args.mappings), Path(args.output))
    print(f"Created {result['output']} with {result['gaps']} mapping gaps.")


if __name__ == "__main__":
    main()
