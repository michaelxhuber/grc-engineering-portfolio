from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from iam_audit.cli import main
from iam_audit.collect import load_fixture
from iam_audit.evaluate import evaluate
from iam_audit.report import render_markdown, write_reports


class CliAndReportTests(unittest.TestCase):
    def test_boolean_fields_cannot_be_strings_or_numbers(self) -> None:
        data = json.loads((ROOT / "fixtures" / "demo-account.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as directory:
            fixture = Path(directory) / "account.json"
            for value in ("false", "FALSE", '"false"', "true\n", 1, None):
                with self.subTest(value=value), contextlib.redirect_stderr(io.StringIO()) as err:
                    data["users"][0]["mfa_active"] = value
                    fixture.write_text(json.dumps(data), encoding="utf-8")
                    self.assertEqual(2, main(["--fixture", str(fixture), "--out", directory]))
                    self.assertIn("mfa_active must be a JSON boolean", err.getvalue())
                    self.assertFalse((Path(directory) / "iam-audit.json").exists())

    def test_fixture_run_writes_three_reports_and_fails_on_high(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            code = main(["--fixture", str(ROOT / "fixtures" / "demo-account.json"), "--out", str(out)])
            self.assertEqual(code, 1)
            self.assertTrue((out / "iam-audit.md").exists())
            self.assertTrue((out / "iam-audit.json").exists())
            self.assertTrue((out / "iam-audit.csv").exists())
            payload = json.loads((out / "iam-audit.json").read_text(encoding="utf-8"))
            self.assertEqual(payload["account_id"], "123456789012")
            self.assertGreater(payload["summary"]["fail_high_or_worse"], 0)

    def test_markdown_escapes_pipes_in_cells(self) -> None:
        inventory = load_fixture(ROOT / "fixtures" / "demo-account.json")
        findings = evaluate(inventory)
        findings[0].resource = "arn:aws:iam::1:user/a|b"
        text = render_markdown(inventory, findings)
        self.assertIn(r"a\|b", text)
        self.assertNotIn("| arn:aws:iam::1:user/a|b |", text)

    def test_write_reports_creates_parent_directory(self) -> None:
        inventory = load_fixture(ROOT / "fixtures" / "demo-account.json")
        findings = evaluate(inventory)
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "nested" / "reports"
            paths = write_reports(inventory, findings, out)
            self.assertTrue(paths["markdown"].is_file())

    def test_write_reports_neutralizes_csv_formula_injection(self) -> None:
        import csv

        inventory = load_fixture(ROOT / "fixtures" / "demo-account.json")
        findings = evaluate(inventory)
        findings[0].resource = "=HYPERLINK(\"https://example.invalid\",\"click\")"
        findings[0].evidence = " @SUM(1+1)"
        findings[0].remediation = "\tplain-tab"
        findings[0].title = "-2+3"
        findings[1].resource = "+bare-plus"
        findings[1].evidence = "\rcr-lead"
        findings[1].remediation = "\nnewline-lead"
        findings[1].title = "\ufeff=BOM"
        with tempfile.TemporaryDirectory() as directory:
            paths = write_reports(inventory, findings, Path(directory))
            with paths["csv"].open(newline="", encoding="utf-8") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["resource"], "'=HYPERLINK(\"https://example.invalid\",\"click\")")
            self.assertEqual(rows[0]["evidence"], "' @SUM(1+1)")
            self.assertEqual(rows[0]["remediation"], "'\tplain-tab")
            self.assertEqual(rows[0]["title"], "'-2+3")
            self.assertEqual(rows[0]["check_id"], findings[0].check_id)
            self.assertEqual(rows[0]["status"], findings[0].status)
            self.assertEqual(rows[1]["resource"], "'+bare-plus")
            self.assertEqual(rows[1]["evidence"], "'\rcr-lead")
            self.assertEqual(rows[1]["remediation"], "'\nnewline-lead")
            self.assertEqual(rows[1]["title"], "'\ufeff=BOM")


if __name__ == "__main__":
    unittest.main()
