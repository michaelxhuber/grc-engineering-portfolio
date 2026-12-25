"""The QA gate decides correctly, and the documents describe the pipeline. pipeline_check.py tests the rest."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from pipeline_check import GATE_RULE

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
CHECKS = WORKFLOWS / "checks.yml"


class QaGateTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("jq"), "jq is installed on the CI runner")
    def test_gate_requires_positive_results(self):
        jobs_section = CHECKS.read_text(encoding="utf-8").split("\njobs:\n", 1)[1]
        gate = re.search(r"^  qa:\n(.*?)(?=^  [A-Za-z_][A-Za-z0-9_-]*:|\Z)", jobs_section, flags=re.M | re.S)[1]
        required = json.loads(re.search(r"REQUIRED_JOBS: '(\[[^\n']+\])'", gate)[1])
        passing = {job: {"result": "success"} for job in required}
        cases = [
            ("all mandatory jobs succeeded", passing, 0),
            ("empty results", {}, 1),
            ("single job only", {required[0]: {"result": "success"}}, 1),
            ("missing one mandatory job", {job: {"result": "success"} for job in required[:-1]}, 1),
            ("extra unlisted job", {**passing, "extra-job": {"result": "success"}}, 1),
            ("all skipped", {job: {"result": "skipped"} for job in required}, 1),
        ]
        for bad in ("failure", "skipped", "cancelled", "SUCCESS", None, "success\n", '"success"'):
            cases.append((f"one job {bad!r}", {**passing, required[0]: {"result": bad}}, 1))
        for label, data, want in cases:
            with self.subTest(case=label):
                result = subprocess.run(
                    ["jq", "-e", "--argjson", "req", json.dumps(required), GATE_RULE],
                    input=json.dumps(data), text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, want)

    def test_workflow_check_names_are_unique(self):
        names = [
            name
            for path in sorted([*WORKFLOWS.glob("*.yml"), *WORKFLOWS.glob("*.yaml")])
            for name in re.findall(r"^    name: (.+)$", path.read_text(encoding="utf-8"), flags=re.M)
        ]
        self.assertIn("QA gate", names)
        self.assertEqual(len(names), len(set(names)), f"Duplicate workflow check names: {names}")

    def test_qa_plan_lists_every_ci_job(self):
        jobs = re.findall(r"^    name: (.+)$", CHECKS.read_text(encoding="utf-8"), flags=re.M)
        self.assertGreater(len(jobs), 5)
        plan = (ROOT / "QA.md").read_text(encoding="utf-8")
        self.assertEqual([], [job for job in jobs if f"| {job} |" not in plan])


if __name__ == "__main__":
    unittest.main()
