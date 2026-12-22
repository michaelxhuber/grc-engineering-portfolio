from __future__ import annotations

import argparse
from pathlib import Path

from grc_common import DATASETS, REPORTS, markdown_table, parse_int, read_csv, read_json, today_from_arg, write_csv, write_markdown


REQUIRED = ["evidence_id", "control_id", "evidence_name", "collected_on", "max_age_days", "owner", "source", "quality"]


def run_checks(input_path: Path, config_path: Path) -> list[dict]:
    config = read_json(config_path)
    if not isinstance(config, dict) or not isinstance(config.get("checks"), list) or not config["checks"]:
        raise ValueError("Configure at least one control check")
    as_of = today_from_arg(str(config.get("as_of", "")) or None)
    rows = read_csv(input_path, REQUIRED)
    if not rows:
        raise ValueError("No evidence rows to check")
    results = []
    for row in rows:
        for check in config["checks"]:
            check_type = check["type"]
            passed = False
            reason = ""
            if check_type == "freshness":
                if not row[check["date_column"]]:
                    reason = "Missing collection date"
                elif not row[check["max_age_column"]]:
                    reason = "Missing age limit"
                else:
                    collected = today_from_arg(row[check["date_column"]])
                    max_age = parse_int(row[check["max_age_column"]])
                    age = (as_of - collected).days
                    passed = 0 <= age <= max_age
                    reason = f"age={age} max={max_age}"
            elif check_type == "required":
                passed = bool(row[check["column"]])
                reason = "value present" if passed else "value missing"
            elif check_type == "allowed_values":
                allowed = set(check["allowed"])
                passed = row[check["column"]] in allowed
                reason = f"value={row[check['column']] or '<blank>'} allowed={', '.join(sorted(allowed))}"
            else:
                reason = f"Unknown check type: {check_type}"
            results.append(
                {
                    "evidence_id": row["evidence_id"],
                    "control_id": row["control_id"],
                    "check": check["name"],
                    "result": "Pass" if passed else "Fail",
                    "reason": reason,
                    "owner": row["owner"],
                }
            )
    return results


def build_report(input_path: Path, config_path: Path, output_path: Path, csv_output: Path | None = None) -> dict:
    results = run_checks(input_path, config_path)
    failures = [row for row in results if row["result"] == "Fail"]
    content = f"""# Configurable Control Test Report

## Summary

- Test results: {len(results)}
- Failures: {len(failures)}

## Failures

{markdown_table(failures, ["evidence_id", "control_id", "check", "result", "reason", "owner"])}
"""
    write_markdown(output_path, content)
    if csv_output:
        write_csv(csv_output, results, ["evidence_id", "control_id", "check", "result", "reason", "owner"])
    return {"results": len(results), "failures": len(failures), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Run configured control checks against evidence data.")
    parser.add_argument("input", nargs="?", default=str(DATASETS / "evidence_register.csv"))
    parser.add_argument("--config", default=str(DATASETS / "control_test_config.json"))
    parser.add_argument("--output", default=str(REPORTS / "week-09-control-test-report.md"))
    parser.add_argument("--csv-output", default=str(REPORTS / "week-09-control-test-results.csv"))
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.config), Path(args.output), Path(args.csv_output))
    print(f"Created {result['output']} with {result['failures']} failed checks.")


if __name__ == "__main__":
    main()
