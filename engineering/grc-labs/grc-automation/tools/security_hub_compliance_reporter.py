from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, List

from grc_common import DATASETS, REPORTS, markdown_table, write_csv, write_markdown


MOCK_INPUT = DATASETS / "security_hub_findings_mock.json"
DEFAULT_REPORT = REPORTS / "security-hub-compliance-summary.md"
DEFAULT_CSV = REPORTS / "security-hub-compliance-findings.csv"


def load_findings(path: Path) -> List[Dict[str, Any]]:
    with path.open(encoding="utf-8") as handle:
        document = json.load(handle)
    if not isinstance(document, dict):
        raise ValueError("Input JSON must be a JSON object matching AWS Security Hub get-findings output.")
    if document.get("NextToken"):
        raise ValueError("Security Hub findings are incomplete (NextToken present). Collect all pages before reporting.")
    findings = document.get("Findings")
    if not isinstance(findings, list) or not all(isinstance(item, dict) for item in findings):
        raise ValueError("Input JSON must contain a top-level Findings list of JSON objects, matching AWS Security Hub get-findings output.")
    return findings


def first_resource(finding: Dict[str, Any]) -> Dict[str, Any]:
    resources = finding.get("Resources") or []
    return resources[0] if resources else {}


def standards_text(compliance: Dict[str, Any]) -> str:
    standards = compliance.get("AssociatedStandards") or []
    return "; ".join(item.get("StandardsId", "") for item in standards if item.get("StandardsId"))


def requirements_text(compliance: Dict[str, Any]) -> str:
    return "; ".join(compliance.get("RelatedRequirements") or [])


def normalize_findings(findings: Iterable[Dict[str, Any]], include_suppressed: bool = False) -> List[Dict[str, Any]]:
    rows = []
    for finding in findings:
        compliance = finding.get("Compliance") or {}
        workflow = finding.get("Workflow") or {}
        severity = finding.get("Severity") or {}
        resource = first_resource(finding)
        workflow_status = workflow.get("Status", "UNKNOWN")
        record_state = finding.get("RecordState", "UNKNOWN")
        if not include_suppressed and workflow_status == "SUPPRESSED":
            continue
        rows.append(
            {
                "account_id": finding.get("AwsAccountId", ""),
                "region": resource.get("Region", ""),
                "control_id": compliance.get("SecurityControlId", finding.get("GeneratorId", "")),
                "title": finding.get("Title", ""),
                "compliance_status": compliance.get("Status", "UNKNOWN"),
                "severity": severity.get("Label", "UNKNOWN"),
                "workflow_status": workflow_status,
                "record_state": record_state,
                "resource_type": resource.get("Type", ""),
                "resource_id": resource.get("Id", ""),
                "updated_at": finding.get("UpdatedAt", ""),
                "standards": standards_text(compliance),
                "related_requirements": requirements_text(compliance),
            }
        )
    return rows


def count_by(rows: Iterable[Dict[str, Any]], field: str) -> List[Dict[str, Any]]:
    counts = Counter(row.get(field, "UNKNOWN") or "UNKNOWN" for row in rows)
    return [{"value": key, "count": value} for key, value in sorted(counts.items())]


def priority_rows(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    severity_rank = {"CRITICAL": 4, "HIGH": 3, "MEDIUM": 2, "LOW": 1, "INFORMATIONAL": 0, "UNKNOWN": 0}
    actionable = [
        row
        for row in rows
        if row["record_state"] == "ACTIVE"
        and row["workflow_status"] != "SUPPRESSED"
        and row["compliance_status"] in {"FAILED", "WARNING", "NOT_AVAILABLE"}
    ]
    return sorted(actionable, key=lambda row: severity_rank.get(row["severity"], 0), reverse=True)


def account_rollup(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["account_id"]].append(row)
    rollup = []
    for account, items in sorted(grouped.items()):
        statuses = Counter(item["compliance_status"] for item in items)
        severities = Counter(item["severity"] for item in items)
        rollup.append(
            {
                "account_id": account,
                "findings": len(items),
                "failed": statuses.get("FAILED", 0),
                "warning": statuses.get("WARNING", 0),
                "passed": statuses.get("PASSED", 0),
                "critical": severities.get("CRITICAL", 0),
                "high": severities.get("HIGH", 0),
            }
        )
    return rollup


def build_report(input_path: Path, output_path: Path, csv_output: Path | None = None, include_suppressed: bool = False) -> Dict[str, Any]:
    findings = load_findings(input_path)
    rows = normalize_findings(findings, include_suppressed=include_suppressed)
    priorities = priority_rows(rows)
    failed = [row for row in rows if row["compliance_status"] == "FAILED"]

    content = f"""# AWS Security Hub Compliance Summary

## Summary

- Findings in input: {len(findings)}
- Findings included in report: {len(rows)}
- Failed findings: {len(failed)}
- Actionable failed/warning/not-available findings: {len(priorities)}

## Compliance Status

{markdown_table(count_by(rows, "compliance_status"), ["value", "count"])}

## Severity

{markdown_table(count_by(rows, "severity"), ["value", "count"])}

## Account Rollup

{markdown_table(account_rollup(rows), ["account_id", "findings", "failed", "warning", "passed", "critical", "high"])}

## Priority Findings

{markdown_table(priorities, ["account_id", "region", "control_id", "severity", "compliance_status", "workflow_status", "resource_type", "resource_id"])}

## GRC Interpretation

- `Compliance.Status` tells you whether the resource passed the control check.
- `Workflow.Status` tells you the investigation/remediation state.
- `RecordState=ACTIVE` plus `Workflow.Status` other than `SUPPRESSED` is the practical filter for an actionable compliance report.
- The report is evidence triage, not remediation proof.
"""
    write_markdown(output_path, content)
    if csv_output:
        write_csv(
            csv_output,
            rows,
            [
                "account_id",
                "region",
                "control_id",
                "title",
                "compliance_status",
                "severity",
                "workflow_status",
                "record_state",
                "resource_type",
                "resource_id",
                "updated_at",
                "standards",
                "related_requirements",
            ],
        )
    return {"findings": len(findings), "included": len(rows), "priority": len(priorities), "output": str(output_path)}


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize AWS Security Hub compliance findings from get-findings JSON.")
    parser.add_argument("input", nargs="?", default=str(MOCK_INPUT), help="Path to Security Hub get-findings JSON output.")
    parser.add_argument("--output", default=str(DEFAULT_REPORT), help="Markdown report path.")
    parser.add_argument("--csv-output", default=str(DEFAULT_CSV), help="CSV finding extract path.")
    parser.add_argument("--include-suppressed", action="store_true", help="Include Workflow.Status=SUPPRESSED findings.")
    args = parser.parse_args()
    result = build_report(Path(args.input), Path(args.output), Path(args.csv_output), args.include_suppressed)
    print(f"Created {result['output']} with {result['priority']} priority findings.")


if __name__ == "__main__":
    main()
