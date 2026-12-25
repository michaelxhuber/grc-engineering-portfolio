from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd

from compliance_reporter.rollup import fail_count


def write_reports(
    summary: pd.DataFrame,
    evidence: pd.DataFrame,
    output_dir: Path,
    meta: dict[str, Any],
) -> dict[str, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    markdown_path = output_dir / "compliance-report.md"
    json_path = output_dir / "compliance-report.json"
    csv_path = output_dir / "compliance-status.csv"
    markdown_path.write_text(render_markdown(summary, meta), encoding="utf-8")
    payload = {
        "meta": meta,
        "summary": {
            "controls": int(len(summary)),
            "fail": fail_count(summary),
            "warn": int((summary["status"] == "WARN").sum()) if not summary.empty else 0,
            "pass": int((summary["status"] == "PASS").sum()) if not summary.empty else 0,
        },
        "controls": summary.to_dict(orient="records"),
        "evidence_rows": int(len(evidence)),
    }
    json_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    if summary.empty:
        csv_path.write_text("control_id,status\n", encoding="utf-8")
    else:
        csv_frame = summary.copy()
        for column in csv_frame.columns:
            if pd.api.types.is_string_dtype(csv_frame[column]) or csv_frame[column].dtype == object:
                csv_frame[column] = csv_frame[column].map(_spreadsheet_safe)
        csv_frame.to_csv(csv_path, index=False)
    return {"markdown": markdown_path, "json": json_path, "csv": csv_path}


def render_markdown(summary: pd.DataFrame, meta: dict[str, Any]) -> str:
    fail = fail_count(summary)
    warn = int((summary["status"] == "WARN").sum()) if not summary.empty else 0
    passed = int((summary["status"] == "PASS").sum()) if not summary.empty else 0
    lines = [
        "# Compliance Report",
        "",
        f"- Generated at: `{meta.get('generated_at', '')}`",
        f"- Inputs: {', '.join(meta.get('inputs') or []) or 'none'}",
        f"- Controls: {len(summary)} ({fail} FAIL, {warn} WARN, {passed} PASS)",
        "",
        "Status is the worst evidence row for that control. FAIL beats WARN. WARN beats PASS.",
        "",
        "## Control status",
        "",
    ]
    if summary.empty:
        lines.append("No evidence rows.")
        lines.append("")
        return "\n".join(lines)
    lines.extend(
        [
            "| Control | Status | Fail | Warn | Pass | Severity | Owner | Last evidence | Sources |",
            "|---|---|---:|---:|---:|---|---|---|---|",
        ]
    )
    for row in summary.to_dict(orient="records"):
        lines.append(
            "| "
            + " | ".join(
                [
                    _cell(row.get("control_id")),
                    _cell(row.get("status")),
                    str(row.get("fail_count", 0)),
                    str(row.get("warn_count", 0)),
                    str(row.get("pass_count", 0)),
                    _cell(row.get("worst_severity")),
                    _cell(row.get("owner")),
                    _cell(row.get("last_evidence_at")),
                    _cell(row.get("sources")),
                ]
            )
            + " |"
        )
    failed = summary[summary["status"] == "FAIL"]
    lines.extend(["", "## Failed controls", ""])
    if failed.empty:
        lines.append("No FAIL controls.")
    else:
        lines.extend(["| Control | Owner | Title | Resources |", "|---|---|---|---|"])
        for row in failed.to_dict(orient="records"):
            lines.append(
                f"| {_cell(row.get('control_id'))} | {_cell(row.get('owner'))} | {_cell(row.get('title'))} | {_cell(row.get('resources'))} |"
            )
    lines.append("")
    return "\n".join(lines)


def _cell(value: Any) -> str:
    if value is None or (pd.api.types.is_scalar(value) and bool(pd.isna(value))):
        return ""
    return str(value).replace("|", "\\|").replace("\r\n", " ").replace("\r", " ").replace("\n", " ")


def _spreadsheet_safe(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    stripped = value.lstrip(" \t\r\n\x00\ufeff")
    if value.startswith(("\t", "\r", "\n")) or stripped.startswith(("=", "+", "-", "@")):
        return f"'{value}"
    return value
