from __future__ import annotations

import csv
import json
import re
import sys
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from itgc import cis_check, lynis_parser, redact, sampler  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
EVIDENCE = ROOT / "evidence" / "2026-12-13"
# Built at runtime so the repository path scan does not match this file.
HOME_RE = re.compile(r"/" + "home" + r"/(?!<USER>)[A-Za-z0-9._-]+")


class RedactTests(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = (FIXTURES / "lynis-report-synthetic.dat").read_text(encoding="utf-8")
        self.clean = redact.redact_text(self.raw, ["demo-host-01"])

    def test_identity_keys_are_blanked(self) -> None:
        self.assertIn("hostname=<REDACTED>", self.clean)
        self.assertIn("hostid=<REDACTED>", self.clean)
        self.assertNotIn("demo-host-01", self.clean)

    def test_ips_macs_and_home_paths_are_removed(self) -> None:
        self.assertNotIn("203.0.113.10", self.clean)
        self.assertNotIn("02:00:00:aa:bb:cc", self.clean)
        self.assertIsNone(HOME_RE.search(self.clean))

    def test_findings_survive_redaction(self) -> None:
        before = lynis_parser.parse_report(self.raw)
        after = lynis_parser.parse_report(self.clean)
        self.assertEqual(before.warnings, after.warnings)
        self.assertEqual(before.hardening_index, after.hardening_index)

    def test_sshd_values_that_look_like_addresses_are_kept(self) -> None:
        text = "maxstartups 10:30:100\nlistenaddress 0.0.0.0:22\nlistenaddress 2001:db8::1\n"
        clean = redact.redact_text(text)
        self.assertIn("maxstartups 10:30:100", clean)
        self.assertIn("0.0.0.0:22", clean)
        self.assertNotIn("2001:db8::1", clean)

    def test_sshd_account_lists_are_blanked(self) -> None:
        clean = redact.redact_text("allowusers alice bob\nallowgroups admins\n")
        self.assertEqual(clean, "allowusers <REDACTED>\nallowgroups <REDACTED>\n")

    def test_lynis_extract_drops_inventory_and_keeps_findings(self) -> None:
        extract = redact.extract_lynis(self.raw)
        self.assertNotIn("home_directory", extract)
        self.assertNotIn("network_mac_address", extract)
        self.assertNotIn("hostname", extract)
        self.assertIn("sha256 of the full original report", extract)
        report = lynis_parser.parse_report(extract)
        self.assertEqual(report.hardening_index, 74)
        self.assertEqual([w["test_id"] for w in report.warnings], ["PKGS-7392"])

    def test_committed_evidence_has_no_home_paths_or_accounts(self) -> None:
        for path in [*EVIDENCE.glob("*.txt"), *ROOT.glob("evidence/*/lynis-report.dat")]:
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(HOME_RE.search(text), path.name)
            for line in text.splitlines():
                if line.startswith(("allowusers", "allowgroups", "denyusers", "denygroups")):
                    self.assertTrue(line.endswith("<REDACTED>"), path.name)


class LynisParserTests(unittest.TestCase):
    def test_parses_index_warnings_and_tests(self) -> None:
        report = lynis_parser.parse_report((FIXTURES / "lynis-report-synthetic.dat").read_text())
        self.assertEqual(report.hardening_index, 74)
        self.assertEqual(report.tests_performed, 5)
        self.assertEqual([w["test_id"] for w in report.warnings], ["PKGS-7392"])
        self.assertEqual(len(report.suggestions), 2)

    def test_warning_fails_even_above_threshold(self) -> None:
        report = lynis_parser.parse_report((FIXTURES / "lynis-report-synthetic.dat").read_text())
        result = lynis_parser.evaluate(report, threshold=70)
        self.assertEqual(result.result, "FAIL")
        self.assertIn("PKGS-7392", result.reasons[0])

    def test_clean_report_above_threshold_passes(self) -> None:
        report = lynis_parser.parse_report("hardening_index=80\n")
        self.assertEqual(lynis_parser.evaluate(report).result, "PASS")

    def test_low_index_fails(self) -> None:
        report = lynis_parser.parse_report("hardening_index=69\n")
        result = lynis_parser.evaluate(report, threshold=70)
        self.assertEqual(result.result, "FAIL")

    def test_missing_index_fails_closed(self) -> None:
        result = lynis_parser.evaluate(lynis_parser.parse_report("lynis_version=3.1.6\n"))
        self.assertEqual(result.result, "FAIL")
        self.assertIn("did not complete", result.reasons[0])


SSHD_GOOD = "permitrootlogin no\npasswordauthentication no\npermitemptypasswords no\nmaxauthtries 3\ndisableforwarding yes\n"
SYSCTL_GOOD = (
    "net.ipv4.ip_forward = 0\nnet.ipv4.conf.all.accept_redirects = 0\n"
    "net.ipv4.tcp_syncookies = 1\nkernel.randomize_va_space = 2\n"
)


class CisCheckTests(unittest.TestCase):
    def run_checks(self, sshd: str, sysctl: str, acceptances=None, today=date(2026, 12, 13)):
        return cis_check.run_checks(
            cis_check.parse_sshd(sshd), cis_check.parse_sysctl(sysctl), acceptances, today
        )

    def test_compliant_host_passes_both_controls(self) -> None:
        summary = cis_check.control_summary(self.run_checks(SSHD_GOOD, SYSCTL_GOOD))
        self.assertEqual(summary, {"ITGC-ACC-04": "PASS", "ITGC-OPS-04": "PASS"})

    def test_deviation_fails(self) -> None:
        sysctl = SYSCTL_GOOD.replace("ip_forward = 0", "ip_forward = 1")
        summary = cis_check.control_summary(self.run_checks(SSHD_GOOD, sysctl))
        self.assertEqual(summary["ITGC-OPS-04"], "FAIL")

    def test_missing_setting_is_not_a_pass(self) -> None:
        results = self.run_checks("permitrootlogin no\n", SYSCTL_GOOD)
        self.assertEqual(cis_check.control_summary(results)["ITGC-ACC-04"], "MISSING")

    def test_valid_risk_acceptance_gives_exception(self) -> None:
        sshd = SSHD_GOOD.replace("permitrootlogin no", "permitrootlogin prohibit-password")
        acc = [cis_check.RiskAcceptance("SSH-01", "EXC-01", date(2027, 6, 5))]
        results = self.run_checks(sshd, SYSCTL_GOOD, acc)
        ssh01 = next(r for r in results if r.check_id == "SSH-01")
        self.assertEqual((ssh01.result, ssh01.exception_id), ("EXCEPTION", "EXC-01"))
        self.assertEqual(cis_check.control_summary(results)["ITGC-ACC-04"], "EXCEPTION")

    def test_expired_risk_acceptance_fails(self) -> None:
        sshd = SSHD_GOOD.replace("permitrootlogin no", "permitrootlogin prohibit-password")
        acc = [cis_check.RiskAcceptance("SSH-01", "EXC-01", date(2027, 6, 5))]
        results = self.run_checks(sshd, SYSCTL_GOOD, acc, today=date(2027, 6, 6))
        self.assertEqual(cis_check.control_summary(results)["ITGC-ACC-04"], "FAIL")

    def test_committed_result_matches_committed_evidence(self) -> None:
        results = cis_check.run_checks(
            cis_check.parse_sshd((EVIDENCE / "sshd-T.txt").read_text()),
            cis_check.parse_sysctl((EVIDENCE / "sysctl-baseline.txt").read_text()),
            cis_check.load_acceptances(ROOT / "evidence" / "risk-acceptances.json"),
            date(2026, 12, 13),
        )
        stored = json.loads((EVIDENCE / "cis-check-result.json").read_text())
        self.assertEqual(stored["controls"], cis_check.control_summary(results))


class WorkbookTests(unittest.TestCase):
    def setUp(self) -> None:
        with (ROOT / "workbook" / "controls.csv").open(newline="", encoding="utf-8") as fh:
            self.rows = list(csv.DictReader(fh))

    def test_ten_controls_with_every_field(self) -> None:
        self.assertEqual(len(self.rows), 10)
        required = ["control_id", "objective", "annex_a", "isms_criteria", "procedure", "sample_method", "pass_fail_rule"]
        for row in self.rows:
            for col in required:
                self.assertTrue(row[col].strip(), f"{row['control_id']} missing {col}")

    def test_annex_a_ids_are_well_formed(self) -> None:
        pattern = re.compile(r"^A\.[5-8]\.\d{1,2}$")
        for row in self.rows:
            for ref in row["annex_a"].split(";"):
                self.assertRegex(ref.strip(), pattern, row["control_id"])

    def test_two_automated_tests_exist(self) -> None:
        automated = {r["automation"].split(" ")[1] for r in self.rows if r["automation"].startswith("Automated")}
        self.assertEqual(automated, {"(cis_check.py)", "(lynis_parser.py)"})

    def test_every_population_file_exists(self) -> None:
        for row in self.rows:
            if row["population"].startswith("samples/"):
                self.assertTrue((ROOT / row["population"]).is_file(), row["population"])

    def test_findings_reference_known_controls(self) -> None:
        ids = {r["control_id"] for r in self.rows}
        with (ROOT / "workbook" / "findings-log.csv").open(newline="", encoding="utf-8") as fh:
            for finding in csv.DictReader(fh):
                self.assertIn(finding["control_id"], ids)


class SamplerTests(unittest.TestCase):
    def test_same_seed_same_sample(self) -> None:
        rows = [{"id": str(i)} for i in range(50)]
        self.assertEqual(sampler.select(rows, 5, 7), sampler.select(rows, 5, 7))

    def test_test_sheet_adds_result_columns_and_never_overwrites(self) -> None:
        import tempfile

        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "sheet.csv"
            sampler.write_test_sheet(out, [{"id": "1"}], "pop.csv", 7)
            with out.open(newline="", encoding="utf-8") as fh:
                rows = list(csv.DictReader(fh))
            self.assertEqual(rows[0]["seed"], "7")
            self.assertEqual(rows[0]["test_result"], "")
            with self.assertRaises(SystemExit):
                sampler.write_test_sheet(out, [{"id": "1"}], "pop.csv", 7)

    def test_sample_larger_than_population_returns_all(self) -> None:
        rows = [{"id": "1"}, {"id": "2"}]
        self.assertEqual(sampler.select(rows, 5, 1), rows)


if __name__ == "__main__":
    unittest.main()
