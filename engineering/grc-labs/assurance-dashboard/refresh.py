from __future__ import annotations

import argparse
import json
import sys
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from generate import load_snapshots, write_dashboard

ROOT = Path(__file__).resolve().parent
DEFAULT_SNAPSHOTS = ROOT / "fixtures"
DEFAULT_OUT = ROOT / "reports" / "demo"
DEFAULT_SLA_HOURS = 168
OPEN_STATUSES = {"open", "acknowledged"}


def parse_time(value: str) -> datetime:
    text = str(value or "").replace("Z", "+00:00")
    if not text:
        raise ValueError("empty timestamp")
    moment = datetime.fromisoformat(text)
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=timezone.utc)
    return moment.astimezone(timezone.utc)


def age_hours(as_of: datetime, last_evidence_at: str | None) -> float | None:
    if not last_evidence_at:
        return None
    evidence = parse_time(last_evidence_at)
    return (as_of - evidence).total_seconds() / 3600.0


def annotate_report(
    report: dict[str, Any], as_of: datetime, sla_hours: float
) -> dict[str, Any]:
    snapshot = deepcopy(report)
    stale_count = 0
    controls = []
    for row in snapshot.get("controls") or []:
        item = dict(row)
        hours = age_hours(as_of, item.get("last_evidence_at"))
        if hours is None or not 0 <= hours <= sla_hours:  # a time in the future is no fresh evidence
            item["freshness"] = "stale"
            stale_count += 1
        else:
            item["freshness"] = "fresh"
        item["age_hours"] = None if hours is None else round(hours, 1)
        controls.append(item)
    snapshot["controls"] = controls
    summary = dict(snapshot.get("summary") or {})
    summary["stale"] = stale_count
    snapshot["summary"] = summary
    meta = dict(snapshot.get("meta") or {})
    meta["refreshed_at"] = as_of.isoformat()
    meta["sla_hours"] = sla_hours
    snapshot["meta"] = meta
    snapshot["freshness"] = {
        "sla_hours": sla_hours,
        "as_of": as_of.isoformat(),
        "stale_count": stale_count,
    }
    return snapshot


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_open_responses(path: Path | None) -> list[dict[str, Any]]:
    if path is None:
        return []
    payload = load_json(path)
    rows = payload if isinstance(payload, list) else [payload]
    open_rows = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        status = str(row.get("status") or "").strip().lower()
        if status in OPEN_STATUSES:
            open_rows.append(dict(row))
    return open_rows


def snapshot_path(snapshots_dir: Path, as_of: datetime) -> Path:
    return snapshots_dir / f"snapshot-{as_of.date().isoformat()}.json"


def write_snapshot(snapshot: dict[str, Any], path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(snapshot, indent=2) + "\n", encoding="utf-8")
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Refresh the local assurance dashboard from reporter JSON."
    )
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--responses", type=Path, default=None)
    parser.add_argument("--as-of", default=None, help="ISO-8601 time. Default: now UTC.")
    parser.add_argument("--sla-hours", type=float, default=DEFAULT_SLA_HOURS)
    parser.add_argument("--snapshots", type=Path, default=DEFAULT_SNAPSHOTS)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)

    if args.as_of:
        as_of = parse_time(args.as_of)
    else:
        as_of = datetime.now(timezone.utc)

    report = load_json(args.report)
    snapshot = annotate_report(report, as_of, args.sla_hours)
    snapshot["open_responses"] = load_open_responses(args.responses)
    path = write_snapshot(snapshot, snapshot_path(args.snapshots, as_of))
    snapshots = load_snapshots(args.snapshots)
    html = write_dashboard(snapshots, args.out)
    summary = snapshot.get("summary") or {}
    print(
        f"Wrote {path} and {html} "
        f"({summary.get('fail', 0)} FAIL, {summary.get('stale', 0)} STALE, "
        f"{len(snapshot['open_responses'])} open responses)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
