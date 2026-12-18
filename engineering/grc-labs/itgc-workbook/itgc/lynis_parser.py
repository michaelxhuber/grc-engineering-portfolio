"""Turn a saved lynis-report.dat into a pass/fail result for ITGC-OPS-03.

Pass/fail rule (see workbook/controls.csv):
  PASS when the hardening index is at or above the threshold AND the audit
  raised no warnings. Any warning is an exception that needs a write-up.

The parser reads a file. It never runs Lynis, so tests use fixtures only.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

CONTROL_ID = "ITGC-OPS-03"
DEFAULT_THRESHOLD = 70


@dataclass
class LynisReport:
    hardening_index: int | None
    lynis_version: str
    tests_performed: int
    warnings: list[dict[str, str]] = field(default_factory=list)
    suggestions: list[dict[str, str]] = field(default_factory=list)


@dataclass
class ControlResult:
    control_id: str
    result: str  # PASS or FAIL
    hardening_index: int | None
    threshold: int
    warning_count: int
    suggestion_count: int
    reasons: list[str]
    warnings: list[dict[str, str]]


def _split_finding(value: str) -> dict[str, str]:
    # Format: TEST-ID|message|details|solution|
    parts = value.split("|")
    return {
        "test_id": parts[0].strip(),
        "message": parts[1].strip() if len(parts) > 1 else "",
    }


def parse_report(text: str) -> LynisReport:
    values: dict[str, str] = {}
    warnings: list[dict[str, str]] = []
    suggestions: list[dict[str, str]] = []
    tests: set[str] = set()
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        if key == "warning[]":
            warnings.append(_split_finding(value))
        elif key == "suggestion[]":
            suggestions.append(_split_finding(value))
        elif key == "tests_executed":
            tests.update(t for t in value.split("|") if t)
        else:
            values[key] = value
    index_raw = values.get("hardening_index", "")
    return LynisReport(
        hardening_index=int(index_raw) if index_raw.isdigit() else None,
        lynis_version=values.get("lynis_version", "unknown"),
        tests_performed=len(tests),
        warnings=warnings,
        suggestions=suggestions,
    )


def evaluate(report: LynisReport, threshold: int = DEFAULT_THRESHOLD) -> ControlResult:
    reasons = []
    if report.hardening_index is None:
        reasons.append("hardening_index missing: the audit did not complete")
    elif report.hardening_index < threshold:
        reasons.append(f"hardening_index {report.hardening_index} is below {threshold}")
    if report.warnings:
        ids = ", ".join(w["test_id"] for w in report.warnings)
        reasons.append(f"{len(report.warnings)} warning(s): {ids}")
    return ControlResult(
        control_id=CONTROL_ID,
        result="FAIL" if reasons else "PASS",
        hardening_index=report.hardening_index,
        threshold=threshold,
        warning_count=len(report.warnings),
        suggestion_count=len(report.suggestions),
        reasons=reasons,
        warnings=report.warnings,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path, help="redacted lynis-report.dat")
    parser.add_argument("--threshold", type=int, default=DEFAULT_THRESHOLD)
    args = parser.parse_args(argv)
    report = parse_report(args.report.read_text(encoding="utf-8"))
    result = evaluate(report, args.threshold)
    print(json.dumps(asdict(result), indent=2))
    return 0 if result.result == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
