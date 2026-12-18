"""Single-writer, local IAM-007 lab response records. No AWS or messaging calls."""
from __future__ import annotations

import argparse
from copy import deepcopy
from datetime import datetime, timedelta, timezone
import fcntl
import hashlib
import json
from pathlib import Path
import re
import tempfile

POLICY = {
    "id": "iam007-lab-v1",
    "owner": "Michael Huber",
    "acknowledge_hours": 1,
    "remediate_hours": 24,
    "evidence_max_age_hours": 1,
    "escalation_target": "Security risk owner (simulated by Michael Huber)",
}


def timestamp(value: str) -> datetime:
    if not isinstance(value, str):
        raise ValueError("Timestamp must be a string")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("Timestamps must include a timezone")
    return parsed.astimezone(timezone.utc)


def event(case: dict, kind: str, now: datetime, **details) -> None:
    case["events"].append({"type": kind, "at": now.isoformat(), **details})


def escalate(case: dict, now: datetime) -> None:
    if case["status"] == "closed":
        return
    for reason, deadline in (("acknowledgement_overdue", "acknowledge_by"),
                             ("remediation_overdue", "remediate_by")):
        if reason == "acknowledgement_overdue" and case["acknowledged_at"]:
            continue
        if now >= timestamp(case[deadline]) and reason not in case["breaches"]:
            case["breaches"].append(reason)
            event(case, "escalated", now, reason=reason,
                  target=POLICY["escalation_target"], delivery="simulated")


def transition(state: dict | None, now: datetime, report: dict | None = None,
               actor: str | None = None) -> dict:
    """Apply one observation, acknowledgement, or clock tick without mutating input."""
    if now.tzinfo is None:
        raise ValueError("Clock must include a timezone")
    now = now.astimezone(timezone.utc)
    result = deepcopy(state) if state is not None else {
        "schema_version": 1, "policy": dict(POLICY), "cases": [],
        "last_processed_at": None, "last_observation": None,
    }
    if result["schema_version"] != 1 or result["policy"] != POLICY:
        raise ValueError("Unsupported state schema or policy; do not silently migrate deadlines")
    if result["last_processed_at"] and now < timestamp(result["last_processed_at"]):
        raise ValueError("Processing clock cannot move backwards")
    if report is None and not result.get("account_id"):
        raise ValueError("Observe an audit report before using this record")
    observation = None
    if report is not None:
        account = report["account_id"]
        source = report["source"]
        if not isinstance(account, str) or not re.fullmatch(r"\d{12}", account):
            raise ValueError("Expected a 12-digit account ID")
        if not isinstance(source, str) or not source.strip():
            raise ValueError("Report source is required")
        if result.get("account_id") and (account, source) != (result["account_id"], result["source"]):
            raise ValueError("A record cannot mix accounts or evidence sources")
        observed = timestamp(report["collected_at"])
        if not timedelta(0) <= now - observed <= timedelta(hours=POLICY["evidence_max_age_hours"]):
            raise ValueError("Evidence must be no older than one hour and cannot be future-dated")
        if report.get("collector_errors"):
            raise ValueError("Resolve collection errors before using evidence; tick still tracks overdue work")
        findings = [f for f in report["findings"] if f["check_id"] == "IAM-007"]
        if len(findings) != 1:
            raise ValueError("Exactly one IAM-007 finding is required; absence is not PASS")
        finding = findings[0]
        status = finding["status"]
        if finding["resource"] != f"account/{account}/root" or status not in ("PASS", "FAIL"):
            raise ValueError("Invalid IAM-007 resource or result")
        expected = "AccountMFAEnabled=1" if status == "PASS" else "AccountMFAEnabled=0"
        if finding["evidence"] != expected:
            raise ValueError("IAM-007 result does not match its MFA evidence")
        digest = hashlib.sha256(json.dumps(report, sort_keys=True).encode()).hexdigest()
        observation = {"collected_at": observed.isoformat(), "sha256": digest,
                       "status": status, "evidence": finding["evidence"]}
        previous = result["last_observation"]
        if previous:
            old_time = timestamp(previous["collected_at"])
            if observed < old_time or (observed == old_time and digest != previous["sha256"]):
                raise ValueError("Evidence is older than, or conflicts with, the latest observation")
            if observed == old_time:
                observation = None
        result.update(account_id=account, source=source)
    case = result["cases"][-1] if result["cases"] else None
    if case:
        escalate(case, now)
    if observation:
        if observation["status"] == "FAIL" and (case is None or case["status"] == "closed"):
            first = timestamp(observation["collected_at"])
            case = {
                "id": f"{result['account_id']}:IAM-007:{len(result['cases']) + 1}",
                "owner": POLICY["owner"], "status": "open", "first_seen_at": first.isoformat(),
                "acknowledge_by": (first + timedelta(hours=POLICY["acknowledge_hours"])).isoformat(),
                "remediate_by": (first + timedelta(hours=POLICY["remediate_hours"])).isoformat(),
                "acknowledged_at": None, "closed_at": None, "breaches": [], "events": [],
            }
            result["cases"].append(case)
            event(case, "opened", now, observation=observation)
            escalate(case, now)
        elif case and case["status"] != "closed":
            event(case, "observed", now, observation=observation)
            if observation["status"] == "PASS":
                case.update(status="closed", closed_at=now.isoformat(), closure_evidence=observation)
                event(case, "closed", now, decision="Fresh root MFA PASS verified")
        result["last_observation"] = observation
    if actor is not None:
        if actor != POLICY["owner"]:
            raise ValueError("Acknowledgement must name the accountable lab owner")
        if not case or case["status"] == "closed":
            raise ValueError("There is no open case to acknowledge")
        if not case["acknowledged_at"]:
            case.update(status="acknowledged", acknowledged_at=now.isoformat())
            event(case, "acknowledged", now, actor=actor)
    result["last_processed_at"] = now.isoformat()
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("observe", "acknowledge", "tick"))
    parser.add_argument("--state", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--actor")
    parser.add_argument("--now", help="Explicit clock for fixture demonstrations; default is current UTC")
    args = parser.parse_args(argv)
    if (args.action == "observe") != (args.report is not None):
        parser.error("--report is required only for observe")
    if (args.action == "acknowledge") != (args.actor is not None):
        parser.error("--actor is required only for acknowledge")
    if args.report and args.report.resolve() == args.state.resolve():
        parser.error("State must not overwrite the input report")
    try:
        args.state.parent.mkdir(parents=True, exist_ok=True)
        # Lock the stable sidecar, because atomic replacement changes the state inode.
        with args.state.with_suffix(args.state.suffix + ".lock").open("a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            state = json.loads(args.state.read_text()) if args.state.exists() else None
            report = json.loads(args.report.read_text()) if args.report else None
            now = timestamp(args.now) if args.now else datetime.now(timezone.utc)
            result = transition(state, now, report, args.actor)
            with tempfile.NamedTemporaryFile(mode="w", dir=args.state.parent, delete=False) as output:
                temp = Path(output.name)
                output.write(json.dumps(result, indent=2) + "\n")
            try:
                temp.replace(args.state)
            finally:
                temp.unlink(missing_ok=True)
        case = result["cases"][-1] if result["cases"] else None
        print(json.dumps({"case": case["id"] if case else None,
                          "status": case["status"] if case else "no_case",
                          "breaches": case["breaches"] if case else []}))
        return 1 if case and case["status"] != "closed" else 0
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"Response error: {error}")
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
