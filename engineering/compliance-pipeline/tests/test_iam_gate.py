"""Protect the one-field mutation and distinguish a denial from a tool error."""
import json
from pathlib import Path
from subprocess import CompletedProcess
import sys
import shutil
from tempfile import TemporaryDirectory
import unittest

PIPELINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIPELINE / "oscal"))
from assess_iam import NAMESPACE, RESOURCE_DENIAL, evaluate, verdict
from iam_results import CONTROLS


class IamGateTests(unittest.TestCase):
    def test_only_resource_changes_between_plans(self):
        def read(case):
            return json.loads((PIPELINE / "evidence" / f"plan-iam-{case}.json").read_bytes())

        plan = read("scoped")
        after = plan["resource_changes"][0]["change"]["after"]
        policy = json.loads(after["policy"])
        grant, = policy["Statement"]
        self.assertEqual(grant["Resource"], "arn:aws:s3:::example-finance-reports/quarterly/q4.csv")
        grant["Resource"] = "*"
        after["policy"] = json.dumps(policy, separators=(",", ":"))
        self.assertEqual(plan, read("wildcard"))

    def test_mapping_matches_each_oscal_objective(self):
        rows = json.loads((PIPELINE.parents[1] / "traceability.json").read_bytes())["mappings"]
        linked = {r["control_id"]: r["evidence_id"] for r in rows
                  if r["implementation"].endswith("/iam_aws.rego:deny") and r["coverage"] == "partial"}
        self.assertEqual(linked, {cid: art + ".iam-plan" for cid, art in CONTROLS.items()})

    @unittest.skipUnless(shutil.which("conftest"), "Conftest is required to exercise the CLI")
    def test_empty_plan_reports_missing_evidence(self):
        with TemporaryDirectory() as tmp:
            plan = Path(tmp) / "empty.json"
            plan.write_text("{}", encoding="utf-8")
            policy = Path(tmp) / "iam_aws.rego"
            shutil.copyfile(PIPELINE / "policies" / policy.name, policy)
            self.assertEqual(evaluate(plan, policy)["denials"],
                             ["IAM: expected a complete Terraform plan with an IAM change"])

    def test_require_the_named_check_and_consistent_exit_status(self):
        base = {"filename": "test.json", "namespace": NAMESPACE, "successes": 1}
        denied = dict(base, failures=[{"msg": RESOURCE_DENIAL}])

        def check(code, rows):
            return verdict(CompletedProcess([], code, json.dumps(rows)), "test.json")

        self.assertEqual(check(0, [base]), [])
        self.assertEqual(check(1, [denied]), [RESOURCE_DENIAL])
        for code, rows in [(1, [base]), (0, [denied]), (2, [denied]), (1, []), (0, [base, base]),
                           (1, [dict(base, failures=[{}])]),
                           (0, [dict(base, successes=0)]), (0, [dict(base, filename="other.json")]),
                           (0, [dict(base, namespace="other")]), (0, [dict(base, errors=["invalid plan"])])]:
            with self.subTest(code=code, rows=rows), self.assertRaises(ValueError):
                check(code, rows)
