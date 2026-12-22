from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from generate import deltas, load_snapshots, main, render_html


class DashboardTests(unittest.TestCase):
    def test_fail_delta_and_status_changes(self) -> None:
        snapshots = load_snapshots(ROOT / "fixtures")
        by_date = {item["_date"]: item for item in snapshots}
        self.assertIn("2026-08-11", by_date)
        self.assertIn("2026-08-18", by_date)
        changed = {
            row["control_id"]: row
            for row in deltas(by_date["2026-08-11"], by_date["2026-08-18"])
        }
        self.assertEqual(changed["IAM-006"]["from"], "FAIL")
        self.assertEqual(changed["IAM-006"]["to"], "PASS")
        self.assertEqual(by_date["2026-08-11"]["summary"]["fail"], 7)
        self.assertEqual(by_date["2026-08-18"]["summary"]["fail"], 4)

    def test_html_contains_kpis_and_no_isms_site_path(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            code = main(["--out", directory])
            self.assertEqual(code, 0)
            html = (Path(directory) / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="kpi-fail">4<', html)
            self.assertIn('id="kpi-pass">4<', html)
            self.assertIn("IAM-006", html)
            self.assertIn('id="kpi-stale"', html)
            self.assertIn("Not published to the ISMS site", html)

    def test_generate_uses_design_tokens_without_hardcoded_hex(self) -> None:
        import re
        src = (ROOT / "generate.py").read_text(encoding="utf-8")
        self.assertEqual(
            re.findall(r"#[0-9a-fA-F]{6}\b", src),
            [],
            "assurance-dashboard/generate.py must pull colors from design_tokens.DARK",
        )
        self.assertNotIn('font-size="10"', src)

    def test_report_values_cannot_add_markup(self) -> None:
        payload = '"><script>alert(1)</script>'
        script_break = '</script><img src=x onerror=alert(1)>'
        fields = ("control_id", "status", "freshness", "worst_severity", "owner", "last_evidence_at", "sources")
        page = render_html([{
            "_date": script_break,
            "summary": {"fail": 0, "pass": 0, "controls": payload},
            "controls": [dict.fromkeys(fields, payload)],
        }])
        self.assertNotIn("<script>alert", page)
        self.assertNotIn("<img src=x", page)
        self.assertNotIn("</script><img", page)


if __name__ == "__main__":
    unittest.main()
