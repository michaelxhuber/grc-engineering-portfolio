"""Write dashboard.html from evidence-register.json and history.log (offline, dark tokens)."""
import html, json
from datetime import datetime, timezone
from pathlib import Path

if __package__:  # part of a package: only the files next to this one, never a package of the same name elsewhere
    from .design_tokens import DARK
    from .evidence_records import write_whole
else:
    from design_tokens import DARK
    from evidence_records import write_whole

HERE = Path(__file__).resolve().parent
COL = {"pass": DARK["ok"], "fail": DARK["bad"], "stale": DARK["warn"]}


def age(ts, now):
    try:
        h = (now - datetime.fromisoformat(ts)).total_seconds() / 3600
    except (TypeError, ValueError):
        return "unknown"
    return f"{h:.0f} h" if h < 48 else f"{h / 24:.0f} d"


def history(codes, out):
    rows = []
    p = out / "history.log"
    if p.exists():
        for line in p.read_text(encoding="utf-8", errors="replace").splitlines()[-48:]:
            parts = line.split()
            if parts:
                rows.append((parts[0], dict(x.split("=", 1) for x in parts[1:] if "=" in x)))
    if not rows:
        return "<p class=m>No history yet.</p>"
    out = ["<table class=h><tr><th></th>" + "".join(f"<th title='{html.escape(t)}'></th>" for t, _ in rows) + "</tr>"]
    empty_bg = DARK["surface-3"]
    for c in codes:
        cells = "".join(f"<td style='background:{COL.get(s.get(c), empty_bg)}' title='{html.escape(t)} {html.escape(s.get(c, '-'))}'></td>" for t, s in rows)
        out.append(f"<tr><th>{html.escape(c)}</th>{cells}</tr>")
    out.append(f"</table><p class=m>Last {len(rows)} runs, oldest left. Hover a cell for time and status.</p>")
    return "".join(out)


def build(out=HERE):
    out = Path(out)
    reg = json.loads((out / "evidence-register.json").read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc)
    cs = reg["controls"]
    n = {k: sum(c["status"] == k for c in cs) for k in COL}
    fallback_border = DARK["line-strong"]
    tiles = "".join(
        f"<div class=t style='border-color:{COL.get(c['status'], fallback_border)}'>"
        f"<div class=r><b class=mono>{html.escape(c['control'])}</b><span class=s style='color:{COL.get(c['status'], fallback_border)}'>{html.escape(c['status'])}</span></div>"
        f"<div class=n>{html.escape(c['name'])}</div><div class=d>{html.escape(c['detail'])}</div>"
        f"<div class=m>evidence age {age(c.get('evidence_time'), now)} · window {c['freshness_window_hours']} h</div></div>"
        for c in cs)
    page = f"""<!doctype html><html data-theme=dark lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>ISMS evidence dashboard</title><style>
body{{margin:0;background:{DARK['surface']};color:{DARK['ink']};font:15px/1.45 Geist,system-ui,sans-serif;padding:24px}}
.mono,b{{font-family:"Geist Mono",ui-monospace,monospace;font-variant-numeric:tabular-nums}}
h1{{font-size:22px;margin:0 0 4px}}.m{{color:{DARK['ink-2']};font-size:12px}}
.k{{display:flex;gap:12px;margin:16px 0}}.k div{{background:{DARK['surface-3']};border-radius:10px;padding:10px 16px}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px}}
.t{{background:{DARK['surface-2']};border:1.5px solid;border-radius:10px;padding:12px}}.r{{display:flex;justify-content:space-between}}
.s{{font-weight:700;text-transform:uppercase;font-size:12px}}.n{{font-weight:600;margin:4px 0}}.d{{font-size:13px;margin-bottom:6px}}
.h{{border-collapse:separate;border-spacing:2px;margin-top:8px}}.h td{{width:10px;height:14px;border-radius:2px}}.h th{{font:12px "Geist Mono",monospace;color:{DARK['ink-2']};text-align:left;padding-right:6px}}
</style></head><body>
<h1>ISMS evidence dashboard</h1><div class=m>Collected {html.escape(reg['collected_at'])} · ISO/IEC 27001:2022 Annex A</div>
<div class=m>Each check tests part of a control. A pass does not show that the whole control is effective.</div>
<div class=k><div><b style="color:{DARK['ok']}">{n['pass']}</b> checks pass</div><div><b style="color:{DARK['bad']}">{n['fail']}</b> fail</div><div><b style="color:{DARK['warn']}">{n['stale']}</b> stale</div></div>
<div class=g>{tiles}</div><h2 style="font-size:16px;margin-top:28px">History</h2>{history([c['control'] for c in cs], out)}
</body></html>
"""
    write_whole(out / "dashboard.html", page)


if __name__ == "__main__":
    build()
