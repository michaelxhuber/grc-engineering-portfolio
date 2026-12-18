from __future__ import annotations

import argparse
import traceback
from pathlib import Path

from access_review_exception_reporter import build_report as access_report
from configurable_control_test_runner import build_report as control_test_report
from evidence_freshness_checker import build_report as evidence_report
from grc_common import DATASETS, REPORTS, display_path, write_markdown
from risk_register_scoring_tool import build_report as risk_report


def safe_run(name: str, action):
    try:
        result = action()
        detail = display_path(result["output"]) if "output" in result else result
        return {"name": name, "status": "Pass", "detail": detail}
    except Exception as error:  # Lesson 11 intentionally demonstrates defensive error handling.
        return {"name": name, "status": "Fail", "detail": f"{type(error).__name__}: {error}", "trace": traceback.format_exc()}


def build_report(output_path: Path) -> dict:
    checks = [
        safe_run("Evidence freshness", lambda: evidence_report(DATASETS / "evidence_register.csv", REPORTS / "week-11-evidence-check.md")),
        safe_run("Access review", lambda: access_report(DATASETS / "access_review.csv", REPORTS / "week-11-access-review.md")),
        safe_run("Risk scoring", lambda: risk_report(DATASETS / "risk_register.csv", REPORTS / "week-11-risk-scoring.md", None)),
        safe_run(
            "Configured control tests",
            lambda: control_test_report(
                DATASETS / "evidence_register.csv",
                DATASETS / "control_test_config.json",
                REPORTS / "week-11-control-tests.md",
                None,
            ),
        ),
    ]
    failures = [check for check in checks if check["status"] == "Fail"]
    lines = ["# Hardened GRC Toolkit Report", "", "## Summary", "", f"- Checks run: {len(checks)}", f"- Failures: {len(failures)}", "", "## Results", ""]
    for check in checks:
        lines.append(f"- **{check['name']}**: {check['status']} - `{check['detail']}`")
    write_markdown(output_path, "\n".join(lines))
    return {"checks": len(checks), "failures": len(failures), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Run multiple GRC tools with consistent error handling.")
    parser.add_argument("--output", default=str(REPORTS / "week-11-hardened-toolkit.md"))
    args = parser.parse_args()
    result = build_report(Path(args.output))
    print(f"Created {result['output']} with {result['failures']} failures.")


if __name__ == "__main__":
    main()
