from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _object(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be a JSON object")
    return value


def _objects(value: Any, label: str) -> list[dict[str, Any]]:
    if not isinstance(value, list) or not all(isinstance(item, dict) for item in value):
        raise ValueError(f"{label} list must contain JSON objects")
    return value


def _controls(value: Any) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(item, str) and item.strip() for item in value):
        raise ValueError("Control references must be a list of non-empty strings")
    return list(value)


def iam_rows(document: dict[str, Any]) -> list[dict[str, Any]]:
    _object(document, "IAM audit")
    collected_at = document.get("collected_at") or ""
    account_id = str(document.get("account_id") or "")
    findings = _objects(document.get("findings"), "IAM findings")
    if not findings:
        raise ValueError("IAM audit contains no findings")
    rows: list[dict[str, Any]] = []
    for finding in findings:
        status = _norm_status(finding.get("status"))
        controls = _controls(finding.get("nist_800_53", []))
        if finding.get("check_id"):
            controls.extend(_controls([finding["check_id"]]))
        rows.append(
            {
                "source": "iam-audit",
                "account_id": account_id,
                "source_check": finding.get("check_id") or "",
                "title": finding.get("title") or "",
                "status": status,
                "severity": str(finding.get("severity") or "medium").lower(),
                "resource": finding.get("resource") or "",
                "owner": _owner_for(controls),
                "observed_at": collected_at,
                "evidence": finding.get("evidence") or "",
                "controls": _unique(controls),
            }
        )
    return rows


def security_hub_rows(document: dict[str, Any]) -> list[dict[str, Any]]:
    _object(document, "Security Hub")
    if document.get("NextToken"):
        raise ValueError("Security Hub findings are incomplete. Collect all pages before reporting.")
    findings = _objects(document.get("Findings"), "Security Hub Findings")
    rows: list[dict[str, Any]] = []
    for finding in findings:
        if finding.get("RecordState") == "ARCHIVED":
            continue
        if _object(finding.get("Workflow", {}), "Workflow").get("Status") == "SUPPRESSED":
            continue
        compliance = _object(finding.get("Compliance", {}), "Compliance")
        severity = _object(finding.get("Severity", {}), "Severity")
        resources = _objects(finding.get("Resources", []), "Resources")
        resource = resources[0] if resources else {}
        control_id = compliance.get("SecurityControlId") or finding.get("GeneratorId") or ""
        controls = _controls([control_id]) if control_id else []
        controls.extend(_related_controls(_controls(compliance.get("RelatedRequirements", []))))
        rows.append(
            {
                "source": "security-hub",
                "account_id": str(finding.get("AwsAccountId") or ""),
                "source_check": str(control_id),
                "title": finding.get("Title") or "",
                "status": _hub_status(compliance.get("Status")),
                "severity": str(severity.get("Label") or "medium").lower(),
                "resource": str(resource.get("Id") or ""),
                "owner": _owner_for(controls),
                "observed_at": finding.get("UpdatedAt") or finding.get("CreatedAt") or "",
                "evidence": finding.get("Description") or "",
                "controls": _unique(controls),
            }
        )
    return rows


def cloudtrail_rows(document: dict[str, Any]) -> list[dict[str, Any]]:
    _object(document, "CloudTrail")
    trail = _object(document.get("trail_status", {}), "trail_status")
    events = _objects(document.get("Events", []), "Events")
    account_id = str(document.get("account_id") or "")
    observed = document.get("collected_at") or ""
    # AWS returns the newest event first, other exports the oldest. Compare the times instead of the position.
    times = [event_time(event["EventTime"]) for event in events if event.get("EventTime") is not None]
    if times:
        observed = max(times).isoformat()
    is_logging = trail.get("IsLogging") is True
    multi = trail.get("IsMultiRegionTrail") is True
    event_count = len(events)
    rows = [
        {
            "source": "cloudtrail",
            "account_id": account_id,
            "source_check": "CloudTrail.1",
            "title": "CloudTrail multi-Region trail is logging",
            "status": "PASS" if is_logging and multi else "FAIL",
            "severity": "high",
            "resource": str(trail.get("Name") or "cloudtrail"),
            "owner": "Logging",
            "observed_at": observed,
            "evidence": f"IsLogging={is_logging} IsMultiRegionTrail={multi} events={event_count}",
            "controls": ["CloudTrail.1", "AU-2", "AU-3"],
        }
    ]
    return rows


def event_time(value: Any) -> datetime:
    if type(value) in (int, float):  # the AWS CLI can print times as seconds
        return datetime.fromtimestamp(value, timezone.utc)
    parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    return parsed.astimezone(timezone.utc) if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def _hub_status(value: Any) -> str:
    text = str(value or "").strip().upper()
    if text == "PASSED":
        return "PASS"
    if text == "FAILED":
        return "FAIL"
    if text in {"WARNING", "NOT_AVAILABLE"}:
        return "WARN"
    return "WARN"


def _norm_status(value: Any) -> str:
    text = str(value or "").strip().upper()
    if text in {"FAIL", "FAILED"}:
        return "FAIL"
    if text in {"PASS", "PASSED"}:
        return "PASS"
    return "WARN"


def _related_controls(values: list[Any]) -> list[str]:
    out: list[str] = []
    for item in values:
        text = str(item)
        if "NIST.800-53" in text:
            out.append(text.rsplit(" ", 1)[-1])
        elif text.startswith("ISO 27001"):
            out.append(text.rsplit(" ", 1)[-1])
        elif "CIS" in text:
            continue
        else:
            out.append(text)
    return out


def _owner_for(controls: list[str]) -> str:
    blob = " ".join(controls).upper()
    if any(token in blob for token in ("AU-", "CLOUDTRAIL")):
        return "Logging"
    if any(token in blob for token in ("S3", "RDS", "SC-28")):
        return "Storage"
    if "EC2" in blob:
        return "Compute"
    if any(token in blob for token in ("IAM", "IA-", "AC-")):
        return "Identity"
    return "Unassigned"


def _unique(values: list[str]) -> list[str]:
    seen: list[str] = []
    for value in values:
        text = str(value).strip()
        if text and text not in seen:
            seen.append(text)
    if not seen:
        raise ValueError("A finding without a control ID would be lost in the report")
    return seen
