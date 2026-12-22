from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from csv import DictReader
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import access_review_exception_reporter
import configurable_control_test_runner
import control_checklist_generator
import evidence_freshness_checker
import finding_aging_sla_tracker
import hardened_grc_toolkit
import security_hub_compliance_reporter
import supplier_risk_triage_tool
from access_review_exception_reporter import REQUIRED as ACCESS_REVIEW_COLUMNS
from access_review_pack_generator import build_pack
from grc_common import markdown_table, parse_bool, parse_int, read_csv, write_csv

AS_OF = "2026-06-05"  # the date of the committed demo reports

# Build pattern at runtime so this test file does not match its own path check.
MACHINE_HOME_RE = re.compile(
    r"(?:/" + "Users" + r"|/" + "home" + r")/[A-Za-z0-9._-]+/"
)


class GrcToolTests(unittest.TestCase):
    def test_read_csv_rejects_missing_required_columns(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            path.write_text("control_id,owner\nAC-01,IAM\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_csv(path, ["control_id", "owner", "status"])

    def test_read_csv_rejects_duplicate_columns_and_extra_values(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            duplicate_path = root / "duplicate.csv"
            duplicate_path.write_text("owner,owner\nIAM,GRC\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate columns"):
                read_csv(duplicate_path, ["owner"])

            extra_value_path = root / "extra.csv"
            extra_value_path.write_text("owner\nIAM,unexpected\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "more values than columns"):
                read_csv(extra_value_path, ["owner"])

    def test_write_csv_neutralizes_spreadsheet_formulas(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "safe.csv"
            write_csv(path, [{"owner": "=HYPERLINK(\"https://example.invalid\")"}], ["owner"])

            with path.open(newline="", encoding="utf-8") as handle:
                row = next(DictReader(handle))

            self.assertEqual(row["owner"], "'=HYPERLINK(\"https://example.invalid\")")

    def test_scalar_parsers_reject_ambiguous_values(self) -> None:
        self.assertEqual(parse_int("4.0"), 4)
        self.assertFalse(parse_bool("no"))
        with self.assertRaisesRegex(ValueError, "Expected an integer"):
            parse_int("4.5")
        with self.assertRaisesRegex(ValueError, "Expected an integer"):
            parse_int("")
        with self.assertRaisesRegex(ValueError, "Expected a boolean"):
            parse_bool("truthy")

    def test_markdown_table_escapes_untrusted_cell_content(self) -> None:
        table = markdown_table([{"value": "A | B\n<script>"}], ["value"])

        self.assertIn(r"A \| B<br>&lt;script&gt;", table)

    def test_access_review_packets_do_not_overwrite_colliding_manager_names(self) -> None:
        rows = []
        for user_id, manager in (("u-1", "A/B"), ("u-2", "A-B")):
            row = dict.fromkeys(ACCESS_REVIEW_COLUMNS, "")
            row.update(
                {
                    "user_id": user_id,
                    "display_name": user_id,
                    "manager": manager,
                    "account_status": "disabled",
                }
            )
            rows.append(row)

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            input_path = root / "access.csv"
            output_dir = root / "packets"
            write_csv(input_path, rows, ACCESS_REVIEW_COLUMNS)
            stale_packet = output_dir / "former-manager-access-review.csv"
            stale_packet.parent.mkdir(parents=True)
            stale_packet.write_text("stale data\n", encoding="utf-8")

            result = build_pack(input_path, output_dir, as_of=AS_OF)
            self.assertEqual(output_dir, Path(result["report"]).parent)  # not into the committed reports

            packet_paths = [Path(path) for path in result["packet_paths"]]
            self.assertEqual(len(packet_paths), 2)
            self.assertEqual(len({path.name for path in packet_paths}), 2)
            self.assertTrue(all(path.exists() for path in packet_paths))
            self.assertEqual(result["removed_stale_packets"], 1)
            self.assertFalse(stale_packet.exists())

    def test_evidence_freshness_tool_creates_report(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "report.md"
            result = subprocess.run(
                [
                    sys.executable,
                    str(TOOLS / "evidence_freshness_checker.py"),
                    str(ROOT / "datasets" / "evidence_register.csv"),
                    "--output",
                    str(output),
                    "--as-of",
                    "2026-06-05",
                ],
                text=True,
                capture_output=True,
                check=True,
            )
            self.assertIn("Created", result.stdout)
            self.assertIn("Evidence Freshness Report", output.read_text(encoding="utf-8"))

    def test_capstone_assurance_report_creates_report(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "assurance.md"
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "capstone" / "grc_workbench.py"),
                    "assurance-report",
                    "--output",
                    str(output),
                    "--as-of",
                    "2026-06-05",
                ],
                text=True,
                capture_output=True,
                check=True,
            )
            self.assertIn("Created", result.stdout)
            report_text = output.read_text(encoding="utf-8")
            self.assertIn("Capstone GRC Assurance Report", report_text)
            self.assertIsNone(MACHINE_HOME_RE.search(report_text))

    def run_tool(self, name: str, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-B", str(ROOT / name), *args], text=True, capture_output=True, check=False)

    def test_missing_and_future_dates_never_look_good(self) -> None:
        base = {"max_age_days": "30", "sla_days": "30", "criticality": "low", "data_access": "public", "iso27001": "yes",
                "soc2": "yes", "bia_dependency": "no", "status": "Open", "manager": "m", "reviewer": "r",
                "reviewed_on": "2026-06-01", "account_status": "Enabled", "privileged": "no", "review_decision": "Approve",
                "quality": "Strong"}
        config = ROOT / "datasets" / "control_test_config.json"
        cases = (
            (evidence_freshness_checker, "collected_on", lambda m, p: m.evaluate_rows(p, AS_OF)[0]["freshness_status"],
             {"2026-06-01": "Fresh", "": "Missing", "2026-06-06": "Invalid", "2026-01-01": "Stale"}),
            (configurable_control_test_runner, "collected_on", lambda m, p: m.run_checks(p, config)[0]["result"],
             {"2026-06-01": "Pass", "": "Fail", "2026-06-06": "Fail", "2026-01-01": "Fail"}),
            (finding_aging_sla_tracker, "opened_on", lambda m, p: m.build_report(p, p.with_suffix(".md"), AS_OF)["overdue"],
             {"2026-06-01": 0, "": 1, "2026-01-01": 1}),
            (supplier_risk_triage_tool, "next_review", lambda m, p: m.triage_suppliers(p, AS_OF)[0]["review_status"],
             {"2026-07-01": "Current", "": "Overdue (no review date)", "2026-06-04": "Overdue by 1 days"}),
            (access_review_exception_reporter, "last_login", lambda m, p: len(m.find_exceptions(p, AS_OF)),
             {"2026-06-01": 0, "": 1, "2026-01-01": 1}),
            (control_checklist_generator, "review_due", lambda m, p: m.build_report(p, p.with_suffix(".md"), AS_OF)["actions"],
             {"2026-12-01": 0, "": 1, "2026-06-04": 1}),
        )
        for module, column, result, expected in cases:
            for value, want in expected.items():
                with self.subTest(tool=module.__name__, value=value), tempfile.TemporaryDirectory() as directory:
                    path = Path(directory) / "input.csv"
                    row = {**dict.fromkeys(module.REQUIRED, "x"), **{k: v for k, v in base.items() if k in module.REQUIRED}}
                    if module is control_checklist_generator:
                        row["status"] = "Implemented"
                    write_csv(path, [{**row, column: value}], module.REQUIRED)
                    self.assertEqual(want, result(module, path))

    def test_read_csv_accepts_the_byte_order_mark_that_excel_writes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "excel.csv"
            path.write_text("owner\nIAM\n", encoding="utf-8-sig")
            self.assertEqual([{"owner": "IAM"}], read_csv(path, ["owner"]))

    def test_open_findings_and_access_reviews_require_credible_dates(self) -> None:
        access = read_csv(ROOT / "datasets/access_review.csv", ACCESS_REVIEW_COLUMNS)[0]
        columns = finding_aging_sla_tracker.REQUIRED
        finding = read_csv(ROOT / "datasets/findings.csv", columns)[0]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "rows.csv"
            for value, expected in ((AS_OF, 0), ("2026-06-04", 0), ("2026-06-06", 1), ("", 1)):
                with self.subTest(opened_on=value):
                    write_csv(path, [{**finding, "opened_on": value}], columns)
                    report = finding_aging_sla_tracker.build_report(path, path.with_suffix(".md"), AS_OF)
                    self.assertEqual(expected, report["overdue"])
                for field in ("last_login", "reviewed_on"):
                    with self.subTest(field=field, value=value):
                        write_csv(path, [{**access, field: value}], ACCESS_REVIEW_COLUMNS)
                        self.assertEqual(expected, len(access_review_exception_reporter.find_exceptions(path, AS_OF)))
            write_csv(path, [{**access, "review_decision": ""}], ACCESS_REVIEW_COLUMNS)
            self.assertEqual(1, len(access_review_exception_reporter.find_exceptions(path, AS_OF)))

    def test_configured_checks_require_evidence_checks_and_age_limits(self) -> None:
        runner = configurable_control_test_runner
        config = ROOT / "datasets/control_test_config.json"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "evidence.csv"
            write_csv(path, [], runner.REQUIRED)
            with self.assertRaisesRegex(ValueError, "No evidence"):
                runner.run_checks(path, config)
            for age, expected in (("", "Fail"), (" ", "Fail"), ("0", "Pass"), ("1", "Pass"), ("2.0", "Pass")):
                with self.subTest(age=age):
                    write_csv(path, [{"collected_on": AS_OF, "max_age_days": age}], runner.REQUIRED)
                    self.assertEqual(expected, runner.run_checks(path, config)[0]["result"])
            invalid = Path(directory) / "invalid.json"
            for content in ('{}', '{"checks":[]}', '{"checks":"bad"}', '[]'):
                with self.subTest(config=content), self.assertRaisesRegex(ValueError, "at least one"):
                    invalid.write_text(content, encoding="utf-8")
                    runner.run_checks(path, invalid)

    def test_security_hub_reporter_rejects_paginated_or_malformed_input(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "hub.json"
            for payload, pattern in (
                ('{"Findings": [], "NextToken": "page-2"}', "NextToken"),
                ('[]', "JSON object"),
                ('{"Findings": [null]}', "Findings list"),
                ('{"Findings": ["bad"]}', "Findings list"),
            ):
                with self.subTest(payload=payload), self.assertRaisesRegex(ValueError, pattern):
                    path.write_text(payload, encoding="utf-8")
                    security_hub_compliance_reporter.load_findings(path)

    def test_toolkit_exit_code_reports_a_failed_tool(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "toolkit.md"
            self.assertEqual(0, self.run_tool("tools/hardened_grc_toolkit.py", "--output", str(output)).returncode)
            with patch("hardened_grc_toolkit.risk_report", side_effect=ValueError("bad")), \
                    patch.object(sys, "argv", ["toolkit", "--output", str(output)]), patch("sys.stdout"):
                self.assertEqual(1, hardened_grc_toolkit.main())

    def test_demo_reports_match_the_tools(self) -> None:
        """Every tool, run with its default input and the documented date, writes the committed reports."""
        tools = ("control_checklist_generator", "evidence_freshness_checker", "finding_aging_sla_tracker",
                 "audit_evidence_report_builder", "access_review_exception_reporter", "risk_register_scoring_tool",
                 "requirement_control_mapper", "access_review_pack_generator", "configurable_control_test_runner",
                 "supplier_risk_triage_tool", "hardened_grc_toolkit", "security_hub_compliance_reporter")
        with tempfile.TemporaryDirectory() as directory:
            copy = Path(directory) / "grc-automation"
            shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns("reports", "__pycache__"))
            commands = [[f"tools/{name}.py"] for name in tools] + [
                ["capstone/grc_workbench.py", "assurance-report"],
                ["tools/local_grc_workbench.py", "assurance-report", "--output", str(copy / "reports/week-12-local-workbench.md")]]
            for command in commands:
                accepts_date = "--as-of" in (copy / command[0]).read_text(encoding="utf-8") or "assurance-report" in command
                subprocess.run([sys.executable, "-B", *command, *(["--as-of", AS_OF] if accepts_date else [])],
                               cwd=copy, check=True, capture_output=True)
            files = {}
            for base in (ROOT, copy):
                files[base] = {path.relative_to(base).as_posix(): path for path in (base / "reports").rglob("*") if path.is_file()}
            self.assertEqual(set(files[ROOT]), set(files[copy]))
            for name, path in files[copy].items():
                with self.subTest(report=name):
                    if name.endswith(".xlsx"):  # the archive also stores the time
                        content = [{i.filename: z.read(i) for i in z.infolist()} for z in map(zipfile.ZipFile, (files[ROOT][name], path))]
                        self.assertEqual(content[0], content[1])
                    else:
                        self.assertEqual(files[ROOT][name].read_text(encoding="utf-8"), path.read_text(encoding="utf-8"))

    def test_committed_reports_contain_no_machine_home_paths(self) -> None:
        hits = []
        for path in sorted((ROOT / "reports").rglob("*.md")):
            if MACHINE_HOME_RE.search(path.read_text(encoding="utf-8")):
                hits.append(path.relative_to(ROOT).as_posix())
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
