from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

from iam_audit.evaluate import fail_count
from iam_audit.models import Finding, Inventory


def write_reports(inventory: Inventory, findings: list[Finding], output_dir: Path) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    markdown_path = output_dir / "iam-audit.md"
    json_path = output_dir / "iam-audit.json"
    csv_path = output_dir / "iam-audit.csv"
    markdown_path.write_text(render_markdown(inventory, findings), encoding="utf-8")
    json_path.write_text(render_json(inventory, findings), encoding="utf-8")
    _write_csv(csv_path, findings)
    return {"markdown": markdown_path, "json": json_path, "csv": csv_path}


def render_markdown(inventory: Inventory, findings: list[Finding]) -> str:
    counts = Counter(item.status for item in findings)
    fail_by_severity = Counter(item.severity for item in findings if item.status == "FAIL")
    failed = [item for item in findings if item.status == "FAIL"]
    passed = [item for item in findings if item.status == "PASS"]
    lines = [
        "# IAM Audit Report",
        "",
        f"- Account: `{inventory.account_id}`",
        f"- Source: `{inventory.source}`",
        f"- Collected at: `{inventory.collected_at.isoformat()}`",
        f"- Caller: `{inventory.caller_arn or 'n/a'}`",
        f"- Users: {len(inventory.users)}",
        f"- Roles: {len(inventory.roles)}",
        f"- Groups: {len(inventory.groups)}",
        f"- Customer policies: {len(inventory.customer_policies)}",
        f"- Findings: {len(findings)} ({counts.get('FAIL', 0)} FAIL, {counts.get('PASS', 0)} PASS)",
        f"- High-or-worse FAIL: {fail_count(findings, 'high')}",
        "",
        "## FAIL by severity",
        "",
        "| Severity | Count |",
        "|---|---:|",
        f"| critical | {fail_by_severity.get('critical', 0)} |",
        f"| high | {fail_by_severity.get('high', 0)} |",
        f"| medium | {fail_by_severity.get('medium', 0)} |",
        f"| low | {fail_by_severity.get('low', 0)} |",
        "",
        "## Control map",
        "",
        "Each check maps to NIST SP 800-53 and ISO/IEC 27001:2022. CIS AWS Foundations IDs are listed when they apply.",
        "",
        "| Check | NIST SP 800-53 | ISO/IEC 27001 | CIS AWS |",
        "|---|---|---|---|",
    ]
    seen: set[str] = set()
    for item in findings:
        if item.check_id in seen:
            continue
        seen.add(item.check_id)
        lines.append(
            f"| {item.check_id} | {', '.join(item.nist_800_53)} | {', '.join(item.iso_27001)} | {item.cis_aws or '—'} |"
        )
    lines.extend(["", "## Failed findings", ""])
    if not failed:
        lines.append("No FAIL findings.")
    else:
        lines.extend(
            [
                "| Check | Severity | Resource | Evidence | Remediation |",
                "|---|---|---|---|---|",
            ]
        )
        for item in failed:
            lines.append(
                "| "
                + " | ".join(
                    [
                        item.check_id,
                        item.severity,
                        _cell(item.resource),
                        _cell(item.evidence),
                        _cell(item.remediation),
                    ]
                )
                + " |"
            )
    lines.extend(["", "## Passed checks", ""])
    if not passed:
        lines.append("No PASS findings.")
    else:
        lines.extend(["| Check | Resource | Evidence |", "|---|---|---|"])
        for item in passed:
            lines.append(f"| {item.check_id} | {_cell(item.resource)} | {_cell(item.evidence)} |")
    lines.append("")
    return "\n".join(lines)


def render_json(inventory: Inventory, findings: list[Finding]) -> str:
    payload = {
        "account_id": inventory.account_id,
        "source": inventory.source,
        "collected_at": inventory.collected_at.isoformat(),
        "caller_arn": inventory.caller_arn,
        "collector_errors": inventory.collector_errors,
        "summary": {
            "users": len(inventory.users),
            "roles": len(inventory.roles),
            "groups": len(inventory.groups),
            "customer_policies": len(inventory.customer_policies),
            "fail": sum(1 for item in findings if item.status == "FAIL"),
            "pass": sum(1 for item in findings if item.status == "PASS"),
            "fail_high_or_worse": fail_count(findings, "high"),
        },
        "findings": [item.to_dict() for item in findings],
    }
    return json.dumps(payload, indent=2) + "\n"


def _write_csv(path: Path, findings: list[Finding]) -> None:
    fieldnames = [
        "check_id",
        "title",
        "severity",
        "status",
        "resource",
        "evidence",
        "remediation",
        "nist_800_53",
        "iso_27001",
        "cis_aws",
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for item in findings:
            row = item.to_dict()
            row["nist_800_53"] = ";".join(item.nist_800_53)
            row["iso_27001"] = ";".join(item.iso_27001)
            row["cis_aws"] = item.cis_aws or ""
            writer.writerow({k: _spreadsheet_safe(v) for k, v in row.items()})


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\r\n", " ").replace("\r", " ").replace("\n", " ")


def _spreadsheet_safe(value: object) -> object:
    if not isinstance(value, str):
        return value
    stripped = value.lstrip(" \t\r\n\x00\ufeff")
    if value.startswith(("\t", "\r", "\n")) or stripped.startswith(("=", "+", "-", "@")):
        return f"'{value}"
    return value
