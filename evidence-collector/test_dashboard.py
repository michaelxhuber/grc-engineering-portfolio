"""Regression tests for evidence dashboard tokens, type floor, and asset hygiene."""
import json
import pathlib
import re
import tempfile
import unittest

import dashboard
import design_tokens

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


class DashboardTokensAndHygieneTests(unittest.TestCase):
    def test_dashboard_source_has_no_hardcoded_hex_colors(self):
        src = (REPO_ROOT / "evidence-collector" / "dashboard.py").read_text(encoding="utf-8")
        self.assertEqual(
            re.findall(r"#[0-9a-fA-F]{6}\b", src),
            [],
            "evidence-collector/dashboard.py must read colors from design_tokens.DARK",
        )

    def test_dashboard_enforces_12px_type_floor(self):
        src = (REPO_ROOT / "evidence-collector" / "dashboard.py").read_text(encoding="utf-8")
        sub_12 = re.findall(r"(?:font-size|font)\s*:\s*[^;}]*\b([1-9]|1[01])px\b", src)
        self.assertEqual(sub_12, [], f"Quiet Ledger type floor violated: {sub_12}")

    def test_dashboard_build_renders_tokens_and_history(self):
        with tempfile.TemporaryDirectory() as td:
            out = pathlib.Path(td)
            (out / "evidence-register.json").write_text(
                json.dumps(
                    {
                        "collected_at": "2026-12-04T08:00:00+00:00",
                        "controls": [
                            {
                                "control": "A.8.13",
                                "name": "Information backup",
                                "status": "pass",
                                "detail": "ok",
                                "evidence_time": "2026-12-04T07:00:00+00:00",
                                "freshness_window_hours": 30,
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )
            (out / "history.log").write_text("2026-12-04T08:00Z A.8.13=pass\n", encoding="utf-8")
            dashboard.build(out)
            html_out = (out / "dashboard.html").read_text(encoding="utf-8")
            self.assertIn(design_tokens.DARK["surface-2"], html_out)
            self.assertIn(design_tokens.DARK["ok"], html_out)
            self.assertIn("font:12px", html_out)
            self.assertNotIn("font:11px", html_out)

    def test_pinned_web_tokens_include_v0_4_0_additions(self):
        css = (REPO_ROOT / "site" / "assets" / "design-system" / "tokens.css").read_text(encoding="utf-8")
        for token in ("--d5:", "--d2-tint:", "--d4-tint:", "--d5-tint:", "--ink-2-on-tint:"):
            self.assertIn(token, css, f"Missing canonical v0.4.0 token {token}")

    def test_legacy_unreferenced_fonts_directory_removed(self):
        self.assertFalse(
            (REPO_ROOT / "site" / "assets" / "fonts").exists(),
            "Legacy unreferenced assets/fonts/ should stay removed (Geist lives in assets/design-system/fonts/)",
        )


if __name__ == "__main__":
    unittest.main()
