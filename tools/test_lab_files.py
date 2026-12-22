"""Tests for the shell scripts and data files of the labs. No AWS access: the commands are stand-ins."""
import csv
import json
import os
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGINEERING = ROOT / "engineering"


def tracked(*patterns):
    names = subprocess.check_output(["git", "ls-files", "-z", *patterns], cwd=ROOT, text=True).split("\0")
    return [ROOT / name for name in names if name and (ROOT / name).is_file()]


def stub(path, text):
    path.write_text("#!/bin/sh\n" + text)
    path.chmod(0o755)
    return path


class DataFileTests(unittest.TestCase):
    def test_json_files_are_valid(self):
        files = tracked("*.json")
        self.assertGreater(len(files), 20)
        for path in files:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                json.loads(path.read_text(encoding="utf-8"))

    def test_csv_rows_have_as_many_values_as_the_header(self):
        files = tracked("*.csv")
        self.assertGreater(len(files), 10)
        for path in files:
            with self.subTest(file=path.relative_to(ROOT).as_posix()), path.open(newline="", encoding="utf-8") as handle:
                rows = list(csv.reader(handle))
                self.assertEqual({len(rows[0])}, {len(row) for row in rows if row})


class FixtureReportTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        labs = Path(tmp.name)
        gate = labs / "gitlab-ci-gate"
        self.output = gate / "reports/ci"
        self.runner = gate / "scripts/run-ci.sh"
        shutil.copytree(ENGINEERING / "grc-labs/gitlab-ci-gate/scripts", gate / "scripts")
        for project, folder in (("iam-audit", "iam"), ("compliance-reporter", "compliance")):
            demo = Path(project) / "reports/demo"
            shutil.copytree(ENGINEERING / "grc-labs" / demo, labs / demo)
            shutil.copytree(labs / demo, self.output / folder)
        self.status = self.output / "run.txt"
        self.status.write_text("iam_audit_exit=1\ncompliance_reporter_exit=1\n")
        self.verify = runpy.run_path(str(gate / "scripts/check-reports.py"))["verify"]

    def run_gate(self, *args, stale="no"):
        python = stub(self.runner.parent / "python", """
case "$2" in
    unittest) echo "$*" >> tests.log ;;
    iam_audit)
        if [ "$STALE" = no ]; then cp iam-audit/reports/demo/* "$4"; fi
        exit 1 ;;
    compliance_reporter) cp compliance-reporter/reports/demo/* "$4"; exit 1 ;;
    iam_audit.response_demo) mkdir -p "$4"; echo demo > "$4/response-demo.md" ;;
    *) exec "$REAL_PYTHON" "$@" ;;
esac
""")
        env = {**os.environ, "PYTHON": str(python), "REAL_PYTHON": sys.executable, "STALE": stale}
        return subprocess.run(["bash", str(self.runner), *args], env=env, capture_output=True, text=True)

    def test_the_pipeline_does_not_pass_with_reports_of_an_earlier_run(self):
        result = self.run_gate("--reports-only", stale="yes")
        self.assertNotEqual(0, result.returncode, result.stdout)
        self.assertFalse((self.output / "iam/iam-audit.json").exists())

    def test_report_mode_runs_the_same_gate_without_repeating_tests(self):
        log = self.runner.parents[2] / "tests.log"
        reports = self.run_gate("--reports-only")
        self.assertEqual(0, reports.returncode, reports.stderr)
        self.assertIn("iam_fail=", reports.stdout)
        self.assertFalse(log.exists())
        standalone = self.run_gate()
        self.assertEqual(0, standalone.returncode, standalone.stderr)
        self.assertEqual(2, len(log.read_text().splitlines()))
        self.assertEqual(2, self.run_gate("--reports").returncode)

    def test_fixture_decisions_allow_reordering_and_encoding_variations(self):
        path = self.output / "compliance/compliance-report.json"
        data = json.loads(path.read_bytes())
        data["controls"].reverse()
        data["meta"]["generated_at"] = "2026-10-01T10:00:00+00:00"
        path.write_text(json.dumps(data, indent=4))
        self.status.write_bytes(self.status.read_bytes().replace(b"\n", b"\r\n"))
        csv_path = self.output / "iam/iam-audit.csv"
        with csv_path.open(newline="") as src:
            rows = list(csv.reader(src))
        with csv_path.open("w", newline="") as dst:
            csv.writer(dst, quoting=csv.QUOTE_ALL).writerows(rows)
        self.verify(self.output)

    def test_fixture_decisions_reject_missing_malformed_or_empty_output(self):
        for name in ("iam/iam-audit.json", "compliance/compliance-report.json", "iam/iam-audit.md",
                     "compliance/compliance-report.md", "iam/iam-audit.csv", "compliance/compliance-status.csv"):
            path = self.output / name
            original = path.read_bytes()
            path.unlink()
            with self.subTest(missing=name), self.assertRaises(FileNotFoundError):
                self.verify(self.output)
            for content in (b"", b"{", b"[]", b'{"account_id": "1", "controls": []}'):
                path.write_bytes(content)
                with self.subTest(name=name, content=content), self.assertRaises(ValueError):
                    self.verify(self.output)
            path.write_bytes(original)

    def test_fixture_decisions_reject_changed_results_and_invalid_counts(self):
        for name, key in (("iam/iam-audit.json", "findings"), ("compliance/compliance-report.json", "controls")):
            path = self.output / name
            original = path.read_bytes()
            for case in ("empty", "truncated", "wrong status", "wrong count"):
                data = json.loads(original)
                if case == "empty":
                    data[key].clear()
                elif case == "truncated":
                    data[key].pop()
                elif case == "wrong status":
                    data[key][0]["status"] = "PASS"
                else:
                    data["summary"]["fail"] = False
                path.write_text(json.dumps(data))
                with self.subTest(name=name, case=case), self.assertRaises(ValueError):
                    self.verify(self.output)
            path.write_bytes(original)

    def test_fixture_decisions_reject_inconsistent_exit_codes(self):
        for iam, reporter in [(0, 1), (1, 0), (2, 1), (1, 127), ('"1"', 1), (1, "1\nother=0")]:
            self.status.write_text(f"iam_audit_exit={iam}\ncompliance_reporter_exit={reporter}\n")
            with self.subTest(iam=iam, reporter=reporter), self.assertRaises(ValueError):
                self.verify(self.output)


class ScriptTests(unittest.TestCase):
    def test_teardown_uses_its_default_region_without_an_aws_configuration(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "monitoring/teardown.sh"
            script.parent.mkdir()
            shutil.copyfile(ENGINEERING / "compliance-pipeline/monitoring/teardown.sh", script)
            log = Path(tmp) / "log"
            stub(Path(tmp) / "aws", f'echo "$*" >> "{log}"\n[ "$1" != configure ] || exit 1\n')
            env = {k: v for k, v in os.environ.items() if k != "AWS_REGION"}
            subprocess.run(["bash", str(script)], env={**env, "PATH": f"{tmp}:{env['PATH']}"}, capture_output=True)
            self.assertIn("get-enabled-standards --region eu-central-1", log.read_text())


if __name__ == "__main__":
    unittest.main()
