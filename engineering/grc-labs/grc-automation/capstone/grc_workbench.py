from __future__ import annotations

import argparse
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from access_review_exception_reporter import build_report as access_report
from configurable_control_test_runner import build_report as control_test_report
from evidence_freshness_checker import build_report as evidence_report
from grc_common import DATASETS, REPORTS, bullet_list, display_path, write_markdown
from risk_register_scoring_tool import build_report as risk_report


def evidence_check(args) -> dict:
    return evidence_report(Path(args.input), Path(args.output), args.as_of)


def access_review(args) -> dict:
    return access_report(Path(args.input), Path(args.output), args.as_of)


def risk_score(args) -> dict:
    csv_output = Path(args.csv_output) if args.csv_output else None
    return risk_report(Path(args.input), Path(args.output), csv_output)


def control_test(args) -> dict:
    csv_output = Path(args.csv_output) if args.csv_output else None
    return control_test_report(Path(args.input), Path(args.config), Path(args.output), csv_output)


def assurance_report(args) -> dict:
    output = Path(args.output)
    output_dir = output.parent
    output_dir.mkdir(parents=True, exist_ok=True)
    results = {
        "evidence": evidence_report(DATASETS / "evidence_register.csv", output_dir / "capstone-evidence-check.md", args.as_of),
        "access": access_report(DATASETS / "access_review.csv", output_dir / "capstone-access-review.md", args.as_of),
        "risk": risk_report(DATASETS / "risk_register.csv", output_dir / "capstone-risk-score.md", output_dir / "capstone-risk-score.csv"),
        "control": control_test_report(
            DATASETS / "evidence_register.csv",
            DATASETS / "control_test_config.json",
            output_dir / "capstone-control-test.md",
            output_dir / "capstone-control-test.csv",
        ),
    }
    observations = [
        f"Evidence check found {results['evidence']['exceptions']} stale or missing evidence records.",
        f"Access review found {results['access']['exceptions']} access exceptions.",
        f"Risk scoring found {results['risk']['high']} high or critical residual risks.",
        f"Control testing found {results['control']['failures']} failed checks.",
    ]
    content = f"""# Capstone GRC Assurance Report

## Executive Summary

{bullet_list(observations)}

## Report Outputs

- Evidence report: `{display_path(results['evidence']['output'])}`
- Access review report: `{display_path(results['access']['output'])}`
- Risk score report: `{display_path(results['risk']['output'])}`
- Control test report: `{display_path(results['control']['output'])}`

## Use

Use this report as a local assurance snapshot. It is not a system of record; it is a repeatable analysis layer over exported GRC data.
"""
    write_markdown(output, content)
    return {"output": args.output, "sections": len(results)}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Local GRC automation workbench.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    evidence = subparsers.add_parser("evidence-check", help="Flag stale, missing, or weak evidence.")
    evidence.add_argument("input", nargs="?", default=str(DATASETS / "evidence_register.csv"))
    evidence.add_argument("--output", default=str(REPORTS / "capstone-evidence-check.md"))
    evidence.add_argument("--as-of", default=None)
    evidence.set_defaults(func=evidence_check)

    access = subparsers.add_parser("access-review", help="Detect access review exceptions.")
    access.add_argument("input", nargs="?", default=str(DATASETS / "access_review.csv"))
    access.add_argument("--output", default=str(REPORTS / "capstone-access-review.md"))
    access.add_argument("--as-of", default=None)
    access.set_defaults(func=access_review)

    risk = subparsers.add_parser("risk-score", help="Score and rank risks.")
    risk.add_argument("input", nargs="?", default=str(DATASETS / "risk_register.csv"))
    risk.add_argument("--output", default=str(REPORTS / "capstone-risk-score.md"))
    risk.add_argument("--csv-output", default=str(REPORTS / "capstone-risk-score.csv"))
    risk.set_defaults(func=risk_score)

    control = subparsers.add_parser("control-test", help="Run configured evidence control checks.")
    control.add_argument("input", nargs="?", default=str(DATASETS / "evidence_register.csv"))
    control.add_argument("--config", default=str(DATASETS / "control_test_config.json"))
    control.add_argument("--output", default=str(REPORTS / "capstone-control-test.md"))
    control.add_argument("--csv-output", default=str(REPORTS / "capstone-control-test.csv"))
    control.set_defaults(func=control_test)

    assurance = subparsers.add_parser("assurance-report", help="Run all capstone checks and summarize them.")
    assurance.add_argument("--output", default=str(REPORTS / "capstone-assurance-report.md"))
    assurance.add_argument("--as-of", default=None)
    assurance.set_defaults(func=assurance_report)
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    result = args.func(args)
    print(f"Created {result['output']}.")


if __name__ == "__main__":
    main()
