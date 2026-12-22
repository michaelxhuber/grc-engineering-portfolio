from __future__ import annotations

from typing import Any

from compliance_reporter.load import event_time

try:
    import pandas as pd
except ImportError as exc:  # pragma: no cover
    raise RuntimeError(
        "Install pandas first: python3 -m pip install -r requirements.txt"
    ) from exc

SEVERITY_RANK = {"critical": 0, "high": 1, "medium": 2, "low": 3, "informational": 4}
STATUS_RANK = {"FAIL": 0, "WARN": 1, "PASS": 2}


def evidence_frame(rows: list[dict[str, Any]]) -> pd.DataFrame:
    if not rows:
        return pd.DataFrame(
            columns=[
                "source",
                "account_id",
                "source_check",
                "title",
                "status",
                "severity",
                "resource",
                "owner",
                "observed_at",
                "evidence",
                "control_id",
            ]
        )
    frame = pd.DataFrame(rows)
    exploded = frame.explode("controls", ignore_index=True)
    exploded = exploded.rename(columns={"controls": "control_id"})
    exploded["control_id"] = exploded["control_id"].fillna("").astype(str)
    exploded = exploded[exploded["control_id"] != ""]
    return exploded


def _clean_text(value: Any) -> str:
    if value is None or pd.isna(value):
        return ""
    return str(value)


def rollup(rows: list[dict[str, Any]]) -> pd.DataFrame:
    frame = evidence_frame(rows)
    if frame.empty:
        return pd.DataFrame(
            columns=[
                "control_id",
                "status",
                "fail_count",
                "warn_count",
                "pass_count",
                "worst_severity",
                "owner",
                "last_evidence_at",
                "sources",
                "resources",
                "title",
            ]
        )

    def _reduce(group: pd.DataFrame) -> pd.Series:
        records = group.to_dict(orient="records")
        statuses = [_clean_text(row.get("status")) for row in records]
        status = min(statuses, key=lambda item: STATUS_RANK.get(item, 9))
        severities = [_clean_text(row.get("severity")).lower() for row in records]
        worst = min(severities, key=lambda item: SEVERITY_RANK.get(item, 9))
        times = [_clean_text(row.get("observed_at")) for row in records]
        times = [t for t in times if t]
        ranked_rows = sorted(
            records,
            key=lambda row: (
                STATUS_RANK.get(_clean_text(row.get("status")), 9),
                SEVERITY_RANK.get(_clean_text(row.get("severity")).lower(), 9),
                _clean_text(row.get("source_check")),
                _clean_text(row.get("title")),
                _clean_text(row.get("resource")),
                _clean_text(row.get("owner")),
                _clean_text(row.get("source")),
                _clean_text(row.get("observed_at")),
                _clean_text(row.get("account_id")),
                _clean_text(row.get("evidence")),
            ),
        )
        owner = next((_clean_text(r.get("owner")) for r in ranked_rows if _clean_text(r.get("owner"))), "")
        title = next((_clean_text(r.get("title")) for r in ranked_rows if _clean_text(r.get("title"))), "")
        sources = sorted({_clean_text(r.get("source")) for r in records if _clean_text(r.get("source"))})
        resources = sorted({_clean_text(r.get("resource")) for r in records if _clean_text(r.get("resource"))})[:5]
        return pd.Series(
            {
                "status": status,
                "fail_count": int((group["status"] == "FAIL").sum()),
                "warn_count": int((group["status"] == "WARN").sum()),
                "pass_count": int((group["status"] == "PASS").sum()),
                "worst_severity": worst,
                "owner": owner,
                "last_evidence_at": max(times, key=event_time) if times else "",
                "sources": ", ".join(sources),
                "resources": "; ".join(resources),
                "title": title,
            }
        )

    summary = (
        frame.groupby("control_id", sort=True, group_keys=False)
        .apply(_reduce, include_groups=False)
        .reset_index()
    )
    return summary.sort_values(
        by=["status", "worst_severity", "control_id"],
        key=lambda col: col.map(STATUS_RANK) if col.name == "status" else (
            col.map(SEVERITY_RANK) if col.name == "worst_severity" else col
        ),
    ).reset_index(drop=True)


def fail_count(summary: pd.DataFrame) -> int:
    if summary.empty:
        return 0
    return int((summary["status"] == "FAIL").sum())
