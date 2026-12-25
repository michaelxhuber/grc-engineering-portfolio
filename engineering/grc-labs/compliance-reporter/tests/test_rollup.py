from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from compliance_reporter.cli import main
from compliance_reporter.load import cloudtrail_rows, iam_rows, read_json, security_hub_rows
from compliance_reporter.rollup import fail_count, rollup


class RollupTests(unittest.TestCase):
    def test_worst_status_wins_across_sources(self) -> None:
        iam = iam_rows(read_json(ROOT / "fixtures" / "iam-audit.json"))
        hub = security_hub_rows(read_json(ROOT / "fixtures" / "securityhub-findings.json"))
        trail = cloudtrail_rows(read_json(ROOT / "fixtures" / "cloudtrail-events.json"))
        summary = rollup(iam + hub + trail)
        by_id = {row["control_id"]: row for row in summary.to_dict(orient="records")}
        self.assertEqual(by_id["AC-6"]["status"], "FAIL")
        self.assertGreater(by_id["AC-6"]["fail_count"], 0)
        self.assertGreater(by_id["AC-6"]["pass_count"], 0)
        self.assertEqual(by_id["S3.8"]["status"], "FAIL")
        self.assertEqual(by_id["S3.8"]["owner"], "Storage")
        self.assertEqual(by_id["SC-28"]["status"], "PASS")
        self.assertEqual(by_id["CloudTrail.1"]["status"], "FAIL")
        self.assertIn("cloudtrail", by_id["CloudTrail.1"]["sources"])
        self.assertGreater(fail_count(summary), 0)

    def test_logging_trail_passes_when_multi_region(self) -> None:
        rows = cloudtrail_rows(
            {
                "account_id": "1",
                "collected_at": "2026-08-18T00:00:00+00:00",
                "trail_status": {"Name": "org", "IsLogging": True, "IsMultiRegionTrail": True},
                "Events": [{"EventTime": "2026-08-18T00:00:00+00:00", "EventName": "AssumeRole"}],
            }
        )
        summary = rollup(rows)
        by_id = {row["control_id"]: row for row in summary.to_dict(orient="records")}
        self.assertEqual(by_id["CloudTrail.1"]["status"], "PASS")
        self.assertEqual(by_id["AU-2"]["status"], "PASS")

    def test_latest_event_time_does_not_depend_on_the_order(self) -> None:
        old, new = "2026-08-18T01:00:00+02:00", "2026-08-18T00:00:00Z"
        for events in ([old, new], [new, old], [1786932000, new]):
            with self.subTest(events=events):
                row, = cloudtrail_rows({"Events": [{"EventTime": value} for value in events]})
                self.assertEqual("2026-08-18T00:00:00+00:00", row["observed_at"])

    def test_missing_evidence_is_an_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "findings list"):
            iam_rows({"account_id": "1"})
        with tempfile.TemporaryDirectory() as directory, contextlib.redirect_stderr(io.StringIO()) as err:
            missing = str(Path(directory) / "missing.json")
            args = ["--iam", missing, "--security-hub", missing, "--cloudtrail", missing, "--skip-missing"]
            self.assertEqual(1, main([*args, "--out", directory]))
            self.assertIn("No evidence", err.getvalue())

    def test_logging_requires_two_true_booleans(self) -> None:
        for field in ("IsLogging", "IsMultiRegionTrail"):
            for value in (True, False, "false", "True", "true\n", 1, None, [True]):
                with self.subTest(field=field, value=value):
                    trail = {"IsLogging": True, "IsMultiRegionTrail": True, field: value}
                    row, = cloudtrail_rows({"trail_status": trail})
                    self.assertEqual("PASS" if value is True else "FAIL", row["status"])

    def test_damaged_or_incomplete_findings_cannot_disappear(self) -> None:
        for loader, key, good, invalid in (
            (iam_rows, "findings", {"check_id": "IAM-001", "status": "PASS"},
             [None, {"status": "FAIL"}, {"nist_800_53": "AC-6"}, {"check_id": "\n"}]),
            (security_hub_rows, "Findings", {"GeneratorId": "IAM.1", "Compliance": {"Status": "PASSED"}},
             [None, {"Compliance": {"Status": "FAILED"}}, {"Compliance": []}, {"Resources": ["bad"]}]),
        ):
            for bad in invalid:
                with self.subTest(key=key, bad=bad), self.assertRaises(ValueError):
                    loader({key: [good, bad]})
        with self.assertRaises(ValueError):
            iam_rows({"findings": []})
        with tempfile.TemporaryDirectory() as directory, contextlib.redirect_stderr(io.StringIO()) as err:
            path = Path(directory) / "hub.json"
            path.write_text('{"Findings": [], "NextToken": "more"}', encoding="utf-8")
            self.assertEqual(2, main(["--security-hub", str(path), "--out", directory]))
            self.assertIn("all pages", err.getvalue())
            self.assertFalse((path.parent / "compliance-report.json").exists())

    def test_compare_evidence_times_across_sources_in_utc(self) -> None:
        iam = iam_rows({"collected_at": "2026-08-18T01:00:00+02:00", "findings": [
            {"check_id": "IAM-001", "status": "PASS", "nist_800_53": ["IA-2"]}]})
        for newer in ("2026-08-18T00:00:00Z", "2026-08-17T20:00:00-04:00", "2026-08-18T00:00:00.500+00:00"):
            with self.subTest(newer=newer):
                hub = security_hub_rows({"Findings": [{"UpdatedAt": newer, "Compliance": {
                    "Status": " failed\n", "RelatedRequirements": ["NIST.800-53.r5 IA-2"]}}]})
                record = rollup(iam + hub).set_index("control_id").loc["IA-2"]
                self.assertEqual("FAIL", record["status"])
                self.assertEqual(newer, record["last_evidence_at"])

    def test_cli_writes_reports_and_fails_on_open_controls(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            code = main(["--out", directory])
            self.assertEqual(code, 1)
            out = Path(directory)
            self.assertTrue((out / "compliance-report.md").exists())
            self.assertTrue((out / "compliance-report.json").exists())
            self.assertTrue((out / "compliance-status.csv").exists())
            text = (out / "compliance-report.md").read_text(encoding="utf-8")
            self.assertIn("S3.8", text)
            self.assertIn("FAIL", text)

    def test_rollup_selects_worst_row_title_and_owner_regardless_of_input_order(self) -> None:
        # PASS/critical vs FAIL/low proves status outranks severity regardless of order.
        pass_row = {
            "source": "iam-audit",
            "account_id": "111122223333",
            "source_check": "IAM-001",
            "title": "Critical check passed",
            "status": "PASS",
            "severity": "critical",
            "resource": "user/alice",
            "owner": "Identity",
            "observed_at": "2026-09-17T00:00:00+00:00",
            "evidence": "MFA active",
            "controls": ["AC-2"],
        }
        fail_row = {
            "source": "securityhub",
            "account_id": "111122223333",
            "source_check": "IAM.6",
            "title": "Low finding failed",
            "status": "FAIL",
            "severity": "low",
            "resource": "root",
            "owner": "CloudSec",
            "observed_at": "2026-09-17T01:00:00+00:00",
            "evidence": "Root MFA disabled",
            "controls": ["AC-2"],
        }
        forward = rollup([pass_row, fail_row]).iloc[0]
        reverse = rollup([fail_row, pass_row]).iloc[0]
        self.assertEqual(forward["status"], "FAIL")
        self.assertEqual(forward["title"], "Low finding failed")
        self.assertEqual(forward["owner"], "CloudSec")
        self.assertEqual(forward["title"], reverse["title"])
        self.assertEqual(forward["owner"], reverse["owner"])

        # Tie-breaking across distinct owners is order-independent.
        tie_a = dict(fail_row, owner="AlphaTeam")
        tie_b = dict(fail_row, owner="BetaTeam")
        self.assertEqual(rollup([tie_a, tie_b]).iloc[0]["owner"], "AlphaTeam")
        self.assertEqual(rollup([tie_b, tie_a]).iloc[0]["owner"], "AlphaTeam")

    def test_rollup_handles_missing_keys_nan_and_empty_worst_owner_fallback(self) -> None:
        import json
        from compliance_reporter.report import render_markdown, write_reports
        from compliance_reporter.rollup import evidence_frame

        rows = [
            {
                "source": "securityhub",
                "status": "FAIL",
                "severity": "high",
                "title": "Missing owner on worst row",
                "controls": ["AC-3"],
            },
            {
                "source": "iam-audit",
                "status": "WARN",
                "severity": "medium",
                "owner": "PlatformSec",
                "resource": "role/admin",
                "observed_at": "2026-09-17T02:00:00+00:00",
                "title": "Sibling warning",
                "controls": ["AC-3"],
            },
        ]
        summary = rollup(rows)
        row = summary.iloc[0]
        self.assertEqual(row["status"], "FAIL")
        self.assertEqual(row["title"], "Missing owner on worst row")
        self.assertEqual(row["owner"], "PlatformSec")
        md = render_markdown(summary, {"generated_at": "2026-09-17", "inputs": ["test"]})
        self.assertNotIn("nan", md.lower())
        with tempfile.TemporaryDirectory() as directory:
            paths = write_reports(summary, evidence_frame(rows), Path(directory), {"generated_at": "2026-09-17", "inputs": ["test"]})
            parsed = json.loads(paths["json"].read_text(encoding="utf-8"))
            json.dumps(parsed, allow_nan=False)
            self.assertEqual(parsed["controls"][0]["owner"], "PlatformSec")

    def test_write_reports_neutralizes_csv_formula_injection_and_preserves_benign_fields(self) -> None:
        import csv
        from compliance_reporter.report import write_reports
        from compliance_reporter.rollup import evidence_frame

        payload_rows = [
            {
                "source": "securityhub",
                "account_id": "111122223333",
                "source_check": "SH-1",
                "title": "=HYPERLINK(\"https://example.invalid\",\"click\")",
                "status": "FAIL",
                "severity": "high",
                "resource": " +cmd|' /C calc'!A0",
                "owner": "@OpsTeam",
                "observed_at": "2026-09-17T00:00:00+00:00",
                "evidence": "ok",
                "controls": ["AC-6"],
            },
            {
                "source": "iam-audit",
                "account_id": "111122223333",
                "source_check": "SH-2",
                "title": "-1+1",
                "status": "FAIL",
                "severity": "medium",
                "resource": "\tplain-tab",
                "owner": "\ufeff=SUM(1,2)",
                "observed_at": "2026-09-17T00:00:00+00:00",
                "evidence": "ok",
                "controls": ["AC-7"],
            },
            {
                "source": "iam-audit",
                "account_id": "111122223333",
                "source_check": "SH-3",
                "title": "\nline-start",
                "status": "PASS",
                "severity": "low",
                "resource": "\rcr-start",
                "owner": "+bare-plus",
                "observed_at": "2026-09-17T00:00:00+00:00",
                "evidence": "ok",
                "controls": ["AC-8"],
            },
        ]
        summary = rollup(payload_rows)
        original_titles = list(summary["title"])
        evidence = evidence_frame(payload_rows)
        with tempfile.TemporaryDirectory() as directory:
            paths = write_reports(summary, evidence, Path(directory), {"generated_at": "2026-09-17", "inputs": ["test"]})
            with paths["csv"].open(newline="", encoding="utf-8") as handle:
                by_ctrl = {r["control_id"]: r for r in csv.DictReader(handle)}

        # Caller DataFrame must remain unmutated.
        self.assertEqual(list(summary["title"]), original_titles)

        self.assertEqual(by_ctrl["AC-6"]["title"], "'=HYPERLINK(\"https://example.invalid\",\"click\")")
        self.assertEqual(by_ctrl["AC-6"]["owner"], "'@OpsTeam")
        self.assertEqual(by_ctrl["AC-6"]["resources"], "' +cmd|' /C calc'!A0")
        self.assertEqual(by_ctrl["AC-6"]["status"], "FAIL")
        self.assertEqual(by_ctrl["AC-6"]["fail_count"], "1")

        self.assertEqual(by_ctrl["AC-7"]["title"], "'-1+1")
        self.assertEqual(by_ctrl["AC-7"]["resources"], "'\tplain-tab")
        self.assertEqual(by_ctrl["AC-7"]["owner"], "'\ufeff=SUM(1,2)")

        self.assertEqual(by_ctrl["AC-8"]["title"], "'\nline-start")
        self.assertEqual(by_ctrl["AC-8"]["resources"], "'\rcr-start")
        self.assertEqual(by_ctrl["AC-8"]["owner"], "'+bare-plus")

    def test_cell_renders_pandas_missing_scalars_as_empty_text(self) -> None:
        import pandas as pd
        from compliance_reporter.report import _cell

        for missing in (None, float("nan"), pd.NA, pd.NaT):
            self.assertEqual(_cell(missing), "")
        self.assertEqual(_cell("a|b\nc"), "a\\|b c")


if __name__ == "__main__":
    unittest.main()
