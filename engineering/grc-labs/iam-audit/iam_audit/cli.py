from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from iam_audit.collect import collect_live, inventory_to_dict, load_fixture
from iam_audit.evaluate import evaluate, fail_count
from iam_audit.report import write_reports

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_FIXTURE = ROOT / "fixtures" / "demo-account.json"
DEFAULT_OUT = ROOT / "reports" / "demo"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Audit AWS IAM identities. Fixture mode needs no AWS rights. Live mode is read-only."
    )
    source = parser.add_mutually_exclusive_group()
    source.add_argument(
        "--fixture",
        type=Path,
        help=f"Path to an inventory JSON file. Default: {DEFAULT_FIXTURE}",
    )
    source.add_argument(
        "--live",
        action="store_true",
        help="Collect from AWS with the current credentials. Read-only plus GenerateCredentialReport.",
    )
    parser.add_argument("--profile", default=None, help="Named AWS profile for --live.")
    parser.add_argument("--region", default="us-east-1", help="AWS region for the session. Default: us-east-1.")
    parser.add_argument(
        "--out",
        type=Path,
        default=None,
        help="Output directory for iam-audit.md/json/csv. Default: reports/demo or reports/live.",
    )
    parser.add_argument(
        "--dump-inventory",
        type=Path,
        default=None,
        help="Write the collected inventory JSON to this path.",
    )
    parser.add_argument(
        "--fail-on",
        choices=("critical", "high", "medium", "low"),
        default="high",
        help="Exit 1 when a FAIL at this severity or worse exists. Default: high.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.live:
        inventory = collect_live(profile=args.profile, region=args.region)
        output_dir = args.out or (ROOT / "reports" / "live")
    else:
        fixture = args.fixture or DEFAULT_FIXTURE
        try:
            inventory = load_fixture(fixture)
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"Invalid IAM fixture: {error}", file=sys.stderr)
            return 2
        output_dir = args.out or DEFAULT_OUT
    findings = evaluate(inventory)
    paths = write_reports(inventory, findings, output_dir)
    if args.dump_inventory:
        args.dump_inventory.parent.mkdir(parents=True, exist_ok=True)
        args.dump_inventory.write_text(json.dumps(inventory_to_dict(inventory), indent=2) + "\n", encoding="utf-8")
    failed = fail_count(findings, args.fail_on)
    print(
        f"Wrote {paths['markdown']} ({sum(1 for item in findings if item.status == 'FAIL')} FAIL, "
        f"{failed} at {args.fail_on} or worse)."
    )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
