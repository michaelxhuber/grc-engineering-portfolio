"""Run modes, the "no recent evidence" status and the published sample."""
import io
import json
import subprocess
import unittest
from pathlib import Path
from unittest.mock import patch

import build_sample
import collect
import oscal
from synthetic_host import SyntheticHost

SAMPLE = Path(__file__).resolve().parent / "sample"


def answer(value):
    return subprocess.CompletedProcess([], 0, json.dumps(value), "")


def files(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


class CheckModeTests(unittest.TestCase):
    def test_check_mode_writes_no_file(self):
        for arguments in (["--check"], ["--check", "--oscal"], ["--check", "--sbom"]):
            with self.subTest(arguments=arguments), SyntheticHost() as host, patch("sys.stdout", io.StringIO()):
                before = files(host.dir)
                self.assertEqual(0, collect.main(arguments))
                self.assertEqual(before, files(host.dir))
                self.assertEqual({"capacity-history.json", "history.log", "records"}, {p.name for p in (host.dir / "state").iterdir()})  # its input

    def test_normal_run_still_caches_the_package_check(self):
        with SyntheticHost() as host, patch("sys.stdout", io.StringIO()):
            self.assertEqual(0, collect.main([]))
            self.assertTrue((host.dir / "state" / "integrity-cache.json").is_file())


class NoRecentEvidenceTests(unittest.TestCase):
    """Nothing happened in the period: there is nothing to judge, so neither a pass nor a finding."""

    def row(self, control, command, value):
        with SyntheticHost() as host:
            host.break_command(command, answer(value))
            register = collect.collect()
        return register, {r["control"]: r for r in register["controls"]}[control]

    def test_quiet_repository_is_stale(self):
        for control, command, value in (("A.8.32", ("gh", "api commits"), [[]]),
                                        ("A.8.29", ("gh", "run list"), [])):
            with self.subTest(control=control):
                register, row = self.row(control, command, value)
                self.assertEqual("stale", row["status"])
                self.assertIsNone(row["evidence_time"])
                self.assertIn("nothing to assess", row["detail"])
                doc = oscal.build_assessment_results(register)
                self.assertEqual([], oscal.validate_document(doc))
                finding = next(f for f in doc["assessment-results"]["results"][0]["findings"]
                               if f["target"]["target-id"].startswith(control + "."))
                self.assertEqual("not-satisfied", finding["target"]["status"]["state"])
                self.assertIn("No evidence", finding["target"]["status"]["remarks"])
                self.assertNotIn("exceeded", finding["target"]["status"]["remarks"])

    def test_only_cancelled_runs_are_stale(self):
        run = {"status": "completed", "conclusion": "cancelled", "createdAt": "2026-01-15T09:00:00Z",
               "databaseId": 1, "displayTitle": "Example"}
        self.assertEqual("stale", self.row("A.8.29", ("gh", "run list"), [run])[1]["status"])


class PublishedSampleTests(unittest.TestCase):
    def test_sample_is_what_the_collector_writes_today(self):
        built = build_sample.build()
        self.assertEqual({p.name for p in SAMPLE.iterdir()}, set(built))
        for name, text in built.items():
            with self.subTest(file=name):
                self.assertEqual(text, (SAMPLE / name).read_text(encoding="utf-8"),
                                 "run python3 build_sample.py after changing the collector")

    def test_sample_says_that_it_is_synthetic(self):
        built = build_sample.build()
        document = json.loads(built["oscal-assessment-results.json"])["assessment-results"]
        self.assertIn("synthetic", document["metadata"]["title"].lower())
        self.assertEqual({"pass", "fail"}, {p["value"] for f in document["results"][0]["findings"]
                                            for p in f["props"] if p["name"] == "collector-status"})
        bom = json.loads(built["sbom.cdx.json"])
        self.assertIn("synthetic", bom["metadata"]["component"]["name"].lower())
        self.assertEqual("1.6", bom["specVersion"])


if __name__ == "__main__":
    unittest.main()
