from __future__ import annotations

import argparse
import sys
from datetime import datetime, timezone
from pathlib import Path

from compliance_reporter.load import cloudtrail_rows, iam_rows, read_json, security_hub_rows
from compliance_reporter.report import write_reports
from compliance_reporter.rollup import evidence_frame, fail_count, rollup

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_IAM = ROOT / "fixtures" / "iam-audit.json"
DEFAULT_HUB = ROOT / "fixtures" / "securityhub-findings.json"
DEFAULT_TRAIL = ROOT / "fixtures" / "cloudtrail-events.json"
DEFAULT_OUT = ROOT / "reports" / "demo"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Roll IAM audit, Security Hub, and CloudTrail evidence into a control-status report."
    )
    parser.add_argument("--iam", type=Path, default=DEFAULT_IAM, help="IAM audit JSON from iam-audit.")
    parser.add_argument("--security-hub", type=Path, default=DEFAULT_HUB, help="Security Hub get-findings JSON.")
    parser.add_argument("--cloudtrail", type=Path, default=DEFAULT_TRAIL, help="CloudTrail fixture JSON.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Output directory.")
    parser.add_argument(
        "--skip-missing",
        action="store_true",
        help="Skip an input file that does not exist instead of failing.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rows: list[dict] = []
    inputs: list[str] = []
    try:
        rows.extend(_load("--iam", args.iam, iam_rows, args.skip_missing, inputs))
        rows.extend(_load("--security-hub", args.security_hub, security_hub_rows, args.skip_missing, inputs))
        rows.extend(_load("--cloudtrail", args.cloudtrail, cloudtrail_rows, args.skip_missing, inputs))
        if not rows:
            print("No evidence in any input file, so there is nothing to report.", file=sys.stderr)
            return 1
        summary = rollup(rows)
    except (OSError, ValueError, OverflowError) as error:
        print(f"Invalid evidence: {error}", file=sys.stderr)
        return 2
    evidence = evidence_frame(rows)
    meta = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "inputs": inputs,
        "evidence_rows": int(len(evidence)),
    }
    paths = write_reports(summary, evidence, args.out, meta)
    failed = fail_count(summary)
    print(f"Wrote {paths['markdown']} ({failed} FAIL controls, {len(summary)} controls).")
    return 1 if failed else 0


def _load(label: str, path: Path, loader, skip_missing: bool, inputs: list[str]) -> list[dict]:
    if not path.exists():
        if skip_missing:
            return []
        raise FileNotFoundError(f"{label} file not found: {path}")
    inputs.append(f"{label}={path.name}")
    return loader(read_json(path))


if __name__ == "__main__":
    sys.exit(main())
