from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from design_tokens import DARK


ROOT = Path(__file__).resolve().parent
DEFAULT_SNAPSHOTS = ROOT / "fixtures"
DEFAULT_OUT = ROOT / "reports" / "demo"


def load_snapshots(directory: Path) -> list[dict[str, Any]]:
    files = sorted(directory.glob("snapshot-*.json"))
    if len(files) < 1:
        raise ValueError(f"No snapshot-*.json files in {directory}")
    snapshots = []
    for path in files:
        data = json.loads(path.read_text(encoding="utf-8"))
        data["_file"] = path.name
        data["_date"] = path.stem.replace("snapshot-", "")
        snapshots.append(data)
    return snapshots


def deltas(previous: dict[str, Any], current: dict[str, Any]) -> list[dict[str, str]]:
    before = {row["control_id"]: row for row in previous.get("controls") or []}
    after = {row["control_id"]: row for row in current.get("controls") or []}
    rows = []
    for control_id in sorted(set(before) | set(after)):
        old = before.get(control_id, {}).get("status", "—")
        new = after.get(control_id, {}).get("status", "—")
        if old == new:
            continue
        rows.append({"control_id": control_id, "from": old, "to": new})
    return rows


def render_html(snapshots: list[dict[str, Any]]) -> str:
    latest = snapshots[-1]
    previous = snapshots[-2] if len(snapshots) > 1 else None
    summary = latest.get("summary") or {}
    changed = deltas(previous, latest) if previous else []
    trend_points = [
        {
            "date": item["_date"],
            "fail": int((item.get("summary") or {}).get("fail") or 0),
            "pass": int((item.get("summary") or {}).get("pass") or 0),
        }
        for item in snapshots
    ]
    fail_delta = ""
    if previous:
        fail_delta = str(
            int(summary.get("fail") or 0) - int((previous.get("summary") or {}).get("fail") or 0)
        )
        if not fail_delta.startswith("-"):
            fail_delta = f"+{fail_delta}"

    freshness = latest.get("freshness")
    if freshness is None:
        stale_label = "n/a"
    else:
        stale_label = str(int(freshness.get("stale_count") or 0))
    responses = latest.get("open_responses") or []

    controls = latest.get("controls") or []
    table_rows = []
    stale_rows = []
    for row in controls:
        freshness_value = str(row.get("freshness") or "—")
        table_rows.append(
            "<tr>"
            f"<td>{_esc(row.get('control_id'))}</td>"
            f"<td><span class=\"pill pill--{_esc(str(row.get('status') or '').lower())}\">{_esc(row.get('status'))}</span></td>"
            f"<td><span class=\"pill pill--{_esc(freshness_value.lower())}\">{_esc(freshness_value)}</span></td>"
            f"<td>{_esc(row.get('worst_severity'))}</td>"
            f"<td>{_esc(row.get('owner'))}</td>"
            f"<td>{_esc(row.get('last_evidence_at'))}</td>"
            f"<td>{_esc(row.get('sources'))}</td>"
            "</tr>"
        )
        if row.get("freshness") == "stale":
            stale_rows.append(
                "<tr>"
                f"<td>{_esc(row.get('control_id'))}</td>"
                f"<td>{_esc(row.get('last_evidence_at'))}</td>"
                f"<td>{_esc(row.get('age_hours'))}</td>"
                f"<td>{_esc(row.get('sources'))}</td>"
                "</tr>"
            )
    if not stale_rows:
        stale_rows.append("<tr><td colspan=\"4\">No stale evidence in the latest snapshot.</td></tr>")
    change_rows = []
    for row in changed:
        change_rows.append(
            f"<tr><td>{_esc(row['control_id'])}</td><td>{_esc(row['from'])}</td><td>{_esc(row['to'])}</td></tr>"
        )
    if not change_rows:
        change_rows.append("<tr><td colspan=\"3\">No status changes between the last two snapshots.</td></tr>")
    response_rows = []
    for row in responses:
        breaches = row.get("breaches") or []
        if isinstance(breaches, list):
            breach_text = ", ".join(str(item) for item in breaches)
        else:
            breach_text = str(breaches)
        response_rows.append(
            "<tr>"
            f"<td>{_esc(row.get('source_filename'))}</td>"
            f"<td>{_esc(row.get('status'))}</td>"
            f"<td>{_esc(breach_text)}</td>"
            f"<td>{_esc(row.get('run_at'))}</td>"
            "</tr>"
        )
    if not response_rows:
        response_rows.append(
            "<tr><td colspan=\"4\">No open response cases. Closed runs stay silent.</td></tr>"
        )

    trend_json = (
        json.dumps(trend_points)
        .replace("&", "\\u0026")
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Assurance dashboard</title>
  <style>
    :root {{
      --bg: {DARK['bg']};
      --panel: {DARK['surface']};
      --ink: {DARK['ink']};
      --muted: {DARK['ink-2']};
      --fail: {DARK['bad']};
      --pass: {DARK['ok']};
      --warn: {DARK['warn']};
      --line: {DARK['line']};
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font: 15px/1.45 ui-sans-serif, system-ui, sans-serif;
      background: var(--bg);
      color: var(--ink);
    }}
    main {{ max-width: 1100px; margin: 0 auto; padding: 28px 20px 48px; }}
    h1 {{ font-size: 1.4rem; font-weight: 600; margin: 0 0 6px; }}
    p.lead {{ color: var(--muted); margin: 0 0 24px; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 12px; margin-bottom: 24px; }}
    .kpi {{ background: var(--panel); border: 1px solid var(--line); padding: 14px 16px; }}
    .kpi strong {{ display: block; font-size: 1.6rem; }}
    .kpi span {{ color: var(--muted); font-size: 0.85rem; }}
    h2 {{ font-size: 1rem; margin: 28px 0 10px; font-weight: 600; }}
    table {{ width: 100%; border-collapse: collapse; background: var(--panel); }}
    th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--line); font-size: 0.92rem; }}
    th {{ color: var(--muted); font-weight: 500; }}
    .pill {{ display: inline-block; padding: 1px 8px; font-size: 0.75rem; letter-spacing: 0.04em; }}
    .pill--fail {{ background: {DARK['bad-tint']}; color: var(--fail); }}
    .pill--pass {{ background: {DARK['ok-tint']}; color: var(--pass); }}
    .pill--warn {{ background: {DARK['warn-tint']}; color: var(--warn); }}
    .pill--stale {{ background: {DARK['warn-tint']}; color: var(--warn); }}
    .pill--fresh {{ background: {DARK['ok-tint']}; color: var(--pass); }}
    #trend {{ width: 100%; height: 120px; }}
    footer {{ margin-top: 32px; color: var(--muted); font-size: 0.8rem; }}
    #refresh-form {{ margin: 0 0 24px; }}
    #refresh-form button {{
      background: var(--panel);
      color: var(--ink);
      border: 1px solid var(--line);
      padding: 8px 12px;
      font: inherit;
      cursor: pointer;
    }}
  </style>
</head>
<body>
  <main>
    <h1>Assurance dashboard</h1>
    <p class="lead">Local fixture snapshots. Not published to the ISMS site. Latest: {_esc(latest.get('_date'))}. Response overlay is the response-gate fixture record. It is not recomputed from the control table.</p>
    <form id="refresh-form" method="post" action="/refresh">
      <button type="submit">Refresh snapshots</button>
    </form>
    <section class="kpis" aria-label="Latest snapshot">
      <div class="kpi"><span>FAIL</span><strong id="kpi-fail">{_esc(summary.get('fail', 0))}</strong></div>
      <div class="kpi"><span>PASS</span><strong id="kpi-pass">{_esc(summary.get('pass', 0))}</strong></div>
      <div class="kpi"><span>Controls</span><strong id="kpi-controls">{_esc(summary.get('controls', 0))}</strong></div>
      <div class="kpi"><span>FAIL delta</span><strong id="kpi-delta">{_esc(fail_delta or 'n/a')}</strong></div>
      <div class="kpi"><span>STALE</span><strong id="kpi-stale">{_esc(stale_label)}</strong></div>
      <div class="kpi"><span>Open responses</span><strong id="kpi-responses">{len(responses)}</strong></div>
    </section>
    <h2>FAIL count over snapshots</h2>
    <svg id="trend" viewBox="0 0 400 120" role="img" aria-label="FAIL count trend"></svg>
    <h2>Status changes since previous snapshot</h2>
    <table>
      <thead><tr><th>Control</th><th>From</th><th>To</th></tr></thead>
      <tbody>
        {''.join(change_rows)}
      </tbody>
    </table>
    <h2>Stale evidence</h2>
    <table>
      <thead><tr><th>Control</th><th>Last evidence</th><th>Age (hours)</th><th>Sources</th></tr></thead>
      <tbody>
        {''.join(stale_rows)}
      </tbody>
    </table>
    <h2>Open response cases</h2>
    <table>
      <thead><tr><th>Source</th><th>Status</th><th>Breaches</th><th>Run at</th></tr></thead>
      <tbody>
        {''.join(response_rows)}
      </tbody>
    </table>
    <h2>Latest control status</h2>
    <table>
      <thead><tr><th>Control</th><th>Status</th><th>Freshness</th><th>Severity</th><th>Owner</th><th>Last evidence</th><th>Sources</th></tr></thead>
      <tbody>
        {''.join(table_rows)}
      </tbody>
    </table>
    <footer>Generated from snapshot JSON. Do not commit live AWS account data.</footer>
  </main>
  <script>
    const points = {trend_json};
    const svg = document.getElementById("trend");
    if (points.length && svg) {{
      const max = Math.max(...points.map(p => p.fail), 1);
      const w = 400;
      const h = 120;
      const pad = 16;
      const step = points.length === 1 ? 0 : (w - pad * 2) / (points.length - 1);
      const coords = points.map((p, i) => {{
        const x = pad + i * step;
        const y = h - pad - (p.fail / max) * (h - pad * 2);
        return {{ x, y, label: p.date, fail: p.fail }};
      }});
      const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (ch) => ({{ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }}[ch]));
      const d = coords.map((c, i) => (i === 0 ? "M" : "L") + c.x + " " + c.y).join(" ");
      svg.innerHTML = '<polyline fill="none" stroke="{DARK['bad']}" stroke-width="2" points="' +
        coords.map(c => c.x + "," + c.y).join(" ") + '"></polyline>' +
        coords.map(c => '<circle cx="' + c.x + '" cy="' + c.y + '" r="3.5" fill="{DARK['bad']}"></circle>' +
          '<text x="' + c.x + '" y="' + (h - 2) + '" fill="{DARK['ink-2']}" font-size="12" text-anchor="middle">' + esc(c.label) + '</text>').join("");
      void d;
    }}
  </script>
</body>
</html>
"""


def write_dashboard(snapshots: list[dict[str, Any]], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "index.html"
    path.write_text(render_html(snapshots), encoding="utf-8")
    return path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a local assurance dashboard from snapshot JSON files.")
    parser.add_argument("--snapshots", type=Path, default=DEFAULT_SNAPSHOTS)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args(argv)
    snapshots = load_snapshots(args.snapshots)
    path = write_dashboard(snapshots, args.out)
    latest = snapshots[-1].get("summary") or {}
    print(f"Wrote {path} ({latest.get('fail', 0)} FAIL, {latest.get('pass', 0)} PASS).")
    return 0


def _esc(value: Any) -> str:
    return (
        str(value or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


if __name__ == "__main__":
    sys.exit(main())
