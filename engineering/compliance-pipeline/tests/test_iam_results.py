"""Check IAM plan verdicts and the links back to each Conftest run."""
from hashlib import sha256
from pathlib import Path
import json
import runpy
import tempfile
import unittest


MODULE = Path(__file__).resolve().parents[1] / "oscal" / "iam_results.py"
assessment_results = runpy.run_path(str(MODULE))["assessment_results"]


class IamResultsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.policy = self.root / "iam.rego"
        self.policy.write_bytes(b"package iam\n")
        self.runs = []
        for name, denials in [("broad", ["Wildcard grant"]), ("limited", [])]:
            plan = self.root / f"{name}.json"
            report = self.root / f"{name}-report.json"
            plan.write_text(json.dumps({"name": name}), encoding="utf-8")
            checks = {"failures": [{"msg": d} for d in denials]} if denials else {"successes": 1}
            report.write_text(json.dumps([checks]), encoding="utf-8")
            self.runs.append(dict(plan=plan, report=report, denials=denials,
                                  start="2026-12-20T12:00:00Z", end="2026-12-20T12:00:01Z"))

    def test_findings_follow_the_plan_and_link_to_hashed_inputs(self):
        ar = assessment_results(self.runs, self.policy)["assessment-results"]
        resources = {"#" + r["uuid"]: r for r in ar["back-matter"]["resources"]}
        self.assertIn(ar["import-ap"]["href"], resources)
        self.assertEqual(len(ar["results"]), 2)
        controls = {"A.5.15": "ART-931BFFED.iam-plan", "A.8.3": "ART-A8767683.iam-plan"}
        for result, run in zip(ar["results"], self.runs, strict=True):
            obs, = result["observations"]
            links = [resources[e["href"]]["rlinks"][0] for e in obs["relevant-evidence"]]
            self.assertCountEqual([link["href"] for link in links],
                                  [self.policy.name, run["plan"].name, run["report"].name])
            for link in links:
                digest = sha256((self.root / link["href"]).read_bytes()).hexdigest()
                self.assertEqual(link["hashes"], [{"algorithm": "SHA-256", "value": digest}])
            self.assertCountEqual([f["target"]["target-id"] for f in result["findings"]],
                                  controls.values())
            for finding in result["findings"]:
                props = {p["name"]: p["value"] for p in finding["props"]}
                self.assertEqual(props["coverage"], "partial")
                self.assertEqual(finding["target"]["target-id"], controls[props["control-id"]])
                state = "not-satisfied" if run["denials"] else "satisfied"
                self.assertEqual(finding["target"]["status"]["state"], state)
                self.assertEqual(finding["related-observations"], [{"observation-uuid": obs["uuid"]}])

    def test_rejects_missing_or_ambiguous_evidence(self):
        for runs in [self.runs[:1], self.runs[:1] * 2,
                     [self.runs[0], dict(self.runs[1], denials=None)]]:
            with self.assertRaises(ValueError):
                assessment_results(runs, self.policy)
        self.runs[0]["report"].unlink()
        with self.assertRaises(FileNotFoundError):
            assessment_results(self.runs, self.policy)
