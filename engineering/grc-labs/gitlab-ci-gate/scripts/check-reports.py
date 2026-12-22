"""Verify the two fixture commands and their reports before publishing artifacts."""

import csv
import json
import sys
from collections import Counter
from pathlib import Path

LABS = Path(__file__).resolve().parents[2]


def decisions(rows, fields):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Missing or empty decision list")
    return Counter(tuple(row[field] for field in fields) for row in rows)


def markdown_summary(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    summary, = [line for line in lines if line.startswith(("- Findings:", "- Controls:"))]
    return summary, sum(line.startswith("|") for line in lines)


def check_report(folder, demo, stem, csv_name, key, fields):
    """Compare decisions, ignoring changing evidence timestamps and row order."""
    reference = LABS / demo / "reports" / "demo"
    data = json.loads((folder / f"{stem}.json").read_bytes())
    expected = json.loads((reference / f"{stem}.json").read_bytes())
    if not isinstance(data, dict) or not isinstance(data.get("summary"), dict):
        raise ValueError(f"{stem} has no summary")
    if data["summary"] != expected["summary"] or any(type(n) is not int for n in data["summary"].values()):
        raise ValueError(f"{stem} summary differs from the fixture")
    for field in ("account_id", "source", "collector_errors", "evidence_rows"):
        if field in expected and data.get(field) != expected[field]:
            raise ValueError(f"{stem} {field} differs from the fixture")
    wanted = decisions(expected[key], fields)
    if decisions(data[key], fields) != wanted:
        raise ValueError(f"{stem} JSON decisions differ from the fixture")
    with (folder / csv_name).open(encoding="utf-8", newline="") as handle:
        if decisions(list(csv.DictReader(handle, strict=True)), fields) != wanted:
            raise ValueError(f"{stem} CSV decisions differ from the fixture")
    if markdown_summary(folder / f"{stem}.md") != markdown_summary(reference / f"{stem}.md"):
        raise ValueError(f"{stem} Markdown summary or row count differs from the fixture")
    return data


def verify(root: Path) -> None:
    iam = check_report(root / "iam", "iam-audit", "iam-audit", "iam-audit.csv",
                       "findings", ("check_id", "resource", "status", "severity"))
    reporter = check_report(root / "compliance", "compliance-reporter", "compliance-report",
                            "compliance-status.csv", "controls", ("control_id", "status"))
    # The reports must support the finding exit code.
    iam_high = sum(row["status"] == "FAIL" and row["severity"] in ("critical", "high") for row in iam["findings"])
    ctrl_fail = sum(row["status"] == "FAIL" for row in reporter["controls"])
    if not iam_high or not ctrl_fail or (iam_high, ctrl_fail) != (
            iam["summary"]["fail_high_or_worse"], reporter["summary"]["fail"]):
        raise ValueError("Missing expected fixture failures")
    if (root / "run.txt").read_text(encoding="utf-8").splitlines() != [
            "iam_audit_exit=1", "compliance_reporter_exit=1"]:
        raise ValueError("Command exit codes disagree with fixture findings")
    print(f"iam_fail={iam['summary']['fail']} control_fail={ctrl_fail}")


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "gitlab-ci-gate/reports/ci")
    try:
        verify(root)
    except (OSError, ValueError, TypeError, KeyError, csv.Error) as error:
        print(f"Invalid fixture reports: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
