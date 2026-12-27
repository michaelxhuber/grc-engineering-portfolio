from __future__ import annotations

import ast
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from iam_audit.collect import load_fixture
from iam_audit.evaluate import evaluate, fail_count
from iam_audit.models import Inventory


FIXTURE = ROOT / "fixtures" / "demo-account.json"


def fails(findings, check_id: str) -> list[str]:
    return [
        item.resource
        for item in findings
        if item.check_id == check_id and item.status == "FAIL"
    ]


class EvaluateFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.inventory = load_fixture(FIXTURE)
        cls.findings = evaluate(cls.inventory)

    def test_demo_fixture_has_expected_critical_and_high_fails(self) -> None:
        self.assertIn("arn:aws:iam::123456789012:user/alice", fails(self.findings, "IAM-001"))
        self.assertIn(
            "arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE",
            fails(self.findings, "IAM-002"),
        )
        self.assertIn(
            "arn:aws:iam::123456789012:user/alice/access-key/AKIAIOSFODNN7EXAMPLE",
            fails(self.findings, "IAM-003"),
        )
        self.assertIn("arn:aws:iam::123456789012:user/alice", fails(self.findings, "IAM-004"))
        self.assertIn(
            "arn:aws:iam::123456789012:user/svc-deploy/inline/deploy",
            fails(self.findings, "IAM-005"),
        )
        self.assertTrue(any(item.check_id == "IAM-006" and item.status == "FAIL" for item in self.findings))
        self.assertTrue(any(item.check_id == "IAM-007" and item.status == "FAIL" for item in self.findings))
        self.assertTrue(any(item.check_id == "IAM-008" and item.status == "FAIL" for item in self.findings))
        self.assertIn("arn:aws:iam::123456789012:role/open-admin", fails(self.findings, "IAM-009"))
        self.assertIn("arn:aws:iam::123456789012:user/bob", fails(self.findings, "IAM-010"))
        self.assertIn("arn:aws:iam::123456789012:policy/WideS3", fails(self.findings, "IAM-012"))

    def test_traceability_records_match_the_checks(self) -> None:
        rows = json.loads((ROOT.parents[2] / "traceability.json").read_text(encoding="utf-8"))["mappings"]
        rows = [row for row in rows if "/iam-audit/" in row["implementation"]]
        self.assertEqual({"A.5.16", "A.5.17", "A.5.18"}, {row["control_id"] for row in rows})

        eval_tree = ast.parse((ROOT / "iam_audit" / "evaluate.py").read_text(encoding="utf-8"))
        defined_ids = {
            node.args[0].value
            for node in ast.walk(eval_tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "_finding"
            and node.args
            and isinstance(node.args[0], ast.Constant)
            and isinstance(node.args[0].value, str)
        }
        self.assertTrue(defined_ids)
        failed_in_demo = {f.check_id for f in self.findings if f.status == "FAIL"}
        self.assertEqual(defined_ids - {"AUDIT-001"}, failed_in_demo)

        test_tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
        test_methods = {
            node.name: {
                c.value
                for c in ast.walk(node)
                if isinstance(c, ast.Constant) and isinstance(c.value, str)
            }
            for node in ast.walk(test_tree)
            if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
        }
        tested_ids = {
            val
            for name, strings in test_methods.items()
            if name != "test_traceability_records_match_the_checks"
            for val in strings
        }
        self.assertEqual(set(), defined_ids - tested_ids)

        for row in rows:
            with self.subTest(control=row["control_id"]):
                self.assertEqual("synthetic", row["data_source"])
                mapped = [f.iso_27001 for f in self.findings if f.check_id == row["evidence_id"]]
                self.assertTrue(mapped)
                self.assertTrue(all(row["control_id"] in controls for controls in mapped))
                test_rel, test_sym = row["test"].rsplit(":", 1)
                target_tree = ast.parse((ROOT.parents[2] / test_rel).read_text(encoding="utf-8"))
                target_methods = {
                    node.name: {
                        c.value
                        for c in ast.walk(node)
                        if isinstance(c, ast.Constant) and isinstance(c.value, str)
                    }
                    for node in ast.walk(target_tree)
                    if isinstance(node, ast.FunctionDef)
                }
                self.assertIn(test_sym, target_methods)
                self.assertIn(row["evidence_id"], target_methods[test_sym])

    def test_access_key_unused_for_90_days_fails_and_within_90_days_passes(self) -> None:
        # collected_at is 2026-08-18; 90 days earlier is 2026-05-20.
        cases = (
            ("used at 90-day boundary", "2025-01-01", "2026-05-20", "Active", 0),
            ("used 91 days ago", "2025-01-01", "2026-05-19", "Active", 1),
            ("never used, created 90 days ago", "2026-05-20", None, "Active", 0),
            ("never used, created 91 days ago", "2026-05-19", None, "Active", 1),
            ("inactive key unused 500 days ago", "2025-01-01", "2025-01-02", "Inactive", 0),
        )
        for label, created, used, status, expected_fails in cases:
            with self.subTest(case=label):
                key = {"access_key_id": "AKIAEXAMPLE000000001", "status": status, "create_date": created, "last_used": used}
                user = {"user_name": "u", "create_date": "2025-01-01", "access_keys": [key]}
                findings = self.check(users=[user])
                self.assertEqual(expected_fails, len(fails(findings, "IAM-003")))
                if status == "Active" and expected_fails == 0:
                    passes = [f for f in findings if f.check_id == "IAM-003" and f.status == "PASS"]
                    self.assertEqual(1, len(passes))

    def test_healthy_identities_pass(self) -> None:
        carol_mfa = [
            item
            for item in self.findings
            if item.check_id == "IAM-001" and item.resource.endswith(":user/carol")
        ]
        self.assertEqual(len(carol_mfa), 1)
        self.assertEqual(carol_mfa[0].status, "PASS")
        lambda_trust = [
            item
            for item in self.findings
            if item.check_id == "IAM-009" and item.resource.endswith(":role/lambda-reader")
        ]
        self.assertEqual(lambda_trust[0].status, "PASS")
        active_key = [
            item
            for item in self.findings
            if item.check_id == "IAM-003" and item.resource.endswith(":user/svc-deploy/access-key/AKIAI44QH8DHBEXAMPLE")
        ]
        self.assertEqual(len(active_key), 1)
        self.assertEqual(active_key[0].status, "PASS")

    def test_fail_on_high_counts_critical_and_high_only(self) -> None:
        high = fail_count(self.findings, "high")
        all_fail = fail_count(self.findings, "low")
        self.assertGreater(high, 0)
        self.assertGreater(all_fail, high)

    def test_group_inherited_administrator_is_a_finding(self) -> None:
        inventory = Inventory.from_dict(
            {
                "account_id": "1",
                "collected_at": "2026-08-18T00:00:00+00:00",
                "source": "fixture",
                "account_summary": {"AccountMFAEnabled": 1, "AccountAccessKeysPresent": 0},
                "password_policy": {
                    "MinimumPasswordLength": 14,
                    "RequireSymbols": True,
                    "RequireNumbers": True,
                    "RequireUppercaseCharacters": True,
                    "RequireLowercaseCharacters": True,
                    "ExpirePasswords": True,
                    "MaxPasswordAge": 90,
                    "PasswordReusePrevention": 24,
                },
                "users": [
                    {
                        "user_name": "dave",
                        "arn": "arn:aws:iam::1:user/dave",
                        "create_date": "2026-08-01T00:00:00+00:00",
                        "password_enabled": False,
                        "attached_policies": [],
                        "groups": ["admins"],
                    }
                ],
                "groups": [
                    {
                        "group_name": "admins",
                        "attached_policies": ["arn:aws:iam::aws:policy/AdministratorAccess"],
                    }
                ],
            }
        )
        findings = evaluate(inventory)
        self.assertIn("arn:aws:iam::1:user/dave", fails(findings, "IAM-004"))

    def test_length_only_policy_passes_without_expiry(self) -> None:
        inventory = Inventory.from_dict(
            {
                "account_id": "1",
                "collected_at": "2026-08-18T00:00:00+00:00",
                "source": "fixture",
                "account_summary": {"AccountMFAEnabled": 1, "AccountAccessKeysPresent": 0},
                "password_policy": {
                    "MinimumPasswordLength": 14,
                    "RequireSymbols": False,
                    "RequireNumbers": False,
                    "RequireUppercaseCharacters": False,
                    "RequireLowercaseCharacters": False,
                    "ExpirePasswords": False,
                    "PasswordReusePrevention": None,
                },
            }
        )
        findings = evaluate(inventory)
        iam008 = [item for item in findings if item.check_id == "IAM-008"]
        self.assertEqual(len(iam008), 1)
        self.assertEqual(iam008[0].status, "PASS")
        self.assertNotIn("ExpirePasswords", iam008[0].evidence)

    def test_collector_denial_is_a_high_finding(self) -> None:
        inventory = Inventory.from_dict(
            {
                "account_id": "1",
                "collected_at": "2026-08-18T00:00:00+00:00",
                "source": "live",
                "caller_arn": "arn:aws:iam::1:user/grcclub",
                "collector_errors": ["iam:ListUsers denied: AccessDenied"],
                "account_summary": {},
                "summary_available": False,
                "password_policy_available": False,
            }
        )
        findings = evaluate(inventory)
        self.assertTrue(any(item.check_id == "AUDIT-001" and item.status == "FAIL" for item in findings))
        self.assertFalse(any(item.check_id in {"IAM-006", "IAM-007", "IAM-008"} for item in findings))
        self.assertEqual(fail_count(findings, "high"), 1)

    def check(self, **parts) -> list:
        return evaluate(Inventory.from_dict({"account_id": "1", "collected_at": "2026-08-18T00:00:00+00:00", **parts}))

    def test_every_place_for_an_admin_policy_is_checked(self) -> None:
        user = {"user_name": "u", "create_date": "2026-08-01"}
        for action in ("*", "*:*", ["s3:GetObject", "*"]):
            policy = {"Statement": {"Effect": "Allow", "Action": action, "Resource": "*"}}
            inline = {"inline_policies": {"wide": policy}}
            for place, parts in {
                "user": {"users": [{**user, **inline}]},
                "group": {"groups": [{"group_name": "g", **inline}]},
                "role": {"roles": [{"role_name": "r", **inline}]},
                "customer policy": {"customer_policies": [{"policy_name": "p", "document": policy}]},
            }.items():
                with self.subTest(action=action, place=place):
                    self.assertEqual(1, len(fails(self.check(**parts), "IAM-005")))

    def test_root_values_that_aws_did_not_report_fail(self) -> None:
        for summary, expected in (({}, 1), ({"AccountAccessKeysPresent": 0}, 0), ({"AccountAccessKeysPresent": 1}, 1)):
            with self.subTest(summary=summary):
                self.assertEqual(expected, len(fails(self.check(account_summary=summary), "IAM-006")))

    def test_user_unused_for_90_days_fails_even_if_used_before(self) -> None:
        for last_used, expected in (("2026-08-01", 0), ("2026-01-01", 1), (None, 1)):
            user = {"user_name": "u", "create_date": "2025-01-01", "password_last_used": last_used}
            with self.subTest(last_used=last_used):
                self.assertEqual(expected, len(fails(self.check(users=[user]), "IAM-010")))

    def test_new_access_key_does_not_count_as_use_of_the_user(self) -> None:
        cases = (
            ("old user, new key never used", "2025-01-01", "2026-08-01", None, None, 1),
            ("old user, new inactive key", "2025-01-01", "2026-08-01", None, None, 1),
            ("old user, new key used", "2025-01-01", "2026-08-01", "2026-08-02", None, 0),
            ("old user, new key unused, recent sign-in", "2025-01-01", "2026-08-01", None, "2026-08-10", 0),
            ("new user, new key never used", "2026-08-01", "2026-08-01", None, None, 0),
        )
        for label, user_created, key_created, key_used, signed_in, expected in cases:
            key = {"access_key_id": "test", "create_date": key_created, "last_used": key_used,
                   "status": "Inactive" if "inactive" in label else "Active"}
            user = {"user_name": "u", "create_date": user_created, "password_last_used": signed_in, "access_keys": [key]}
            with self.subTest(case=label):
                self.assertEqual(expected, len(fails(self.check(users=[user]), "IAM-010")))

    def test_password_policy_requires_a_reported_integer_length(self) -> None:
        for value in (14, 16, 20):
            self.assertFalse(fails(self.check(password_policy={"MinimumPasswordLength": value}), "IAM-008"))
        for value in (13, "14", "14\n", '"14"', "unknown", True, 14.5, None, [18]):
            with self.subTest(value=value):
                self.assertTrue(fails(self.check(password_policy={"MinimumPasswordLength": value}), "IAM-008"))
        for policy in ([], ["policy"], "policy", {}):
            self.assertTrue(fails(self.check(password_policy=policy), "IAM-008"))

    def test_require_exact_root_flags_and_available_data(self) -> None:
        for value in (None, False, 0.1, -1, 2, "unknown", "0", "1"):
            with self.subTest(value=value):
                summary = {"AccountAccessKeysPresent": value, "AccountMFAEnabled": value}
                findings = self.check(account_summary=summary)
                self.assertTrue(fails(findings, "IAM-006"))
                self.assertTrue(fails(findings, "IAM-007"))
        findings = self.check(account_summary={"AccountAccessKeysPresent": 0, "AccountMFAEnabled": 1})
        self.assertFalse(fails(findings, "IAM-006") or fails(findings, "IAM-007"))
        self.assertTrue(fails(self.check(summary_available=False, password_policy_available=False), "AUDIT-001"))

    def test_future_creation_and_use_dates_do_not_pass_age_checks(self) -> None:
        for created, used, expected in (("2026-08-01", "2026-08-02", set()),
                                         ("2026-08-19", None, {"IAM-002", "IAM-003", "IAM-010"}),
                                         ("2026-08-01", "2026-08-19", {"IAM-003", "IAM-010"}),
                                         ("2026-08-01", "2026-07-31", {"IAM-003"})):
            with self.subTest(created=created, used=used):
                key = {"access_key_id": "test", "create_date": created, "last_used": used}
                user = {"user_name": "u", "create_date": "2026-07-01", "access_keys": [key]}
                findings = self.check(users=[user])
                self.assertEqual(expected, {c for c in ("IAM-002", "IAM-003", "IAM-010") if fails(findings, c)})

    def test_everything_except_a_list_counts_as_everything(self) -> None:
        trust = {"Statement": {"Effect": "Allow", "Action": "sts:AssumeRole", "NotPrincipal": {"AWS": "account"}}}
        role = {"role_name": "r", "assume_role_policy": trust}
        result = self.check(roles=[role])
        self.assertEqual(1, len(fails(result, "IAM-009")))
        self.assertFalse([f for f in result if f.check_id == "IAM-009" and f.status == "PASS"])
        for action, check_id in (("*", "IAM-005"), (["s3:GetObject", "s3:*"], "IAM-012")):
            document = {"Statement": [{"Effect": "Allow", "Action": action, "NotResource": "arn:aws:s3:::x"}]}
            with self.subTest(action=action):
                result = self.check(customer_policies=[{"policy_name": "p", "document": document}])
                self.assertEqual(1, len(fails(result, check_id)))
                self.assertFalse([f for f in result if f.check_id == "IAM-012" and f.status == "PASS"])
        inline = {"p": {"Statement": {"Effect": "Allow", "Action": "*:*", "NotResource": "arn:aws:s3:::x"}}}
        for parts in ({"users": [{"user_name": "u", "create_date": "2026-07-01", "inline_policies": inline}]},
                      {"groups": [{"group_name": "g", "inline_policies": inline}]},
                      {"roles": [{**role, "inline_policies": inline}]}):
            with self.subTest(parts=list(parts)):
                self.assertEqual(1, len(fails(self.check(**parts), "IAM-005")))

    def test_not_resource_and_not_principal_in_a_deny_or_narrow_statement_pass(self) -> None:
        deny = {"Effect": "Deny", "Action": "*", "NotResource": "arn:aws:s3:::x", "NotPrincipal": {"AWS": "account"}}
        narrow = {"Effect": "Allow", "Action": "s3:GetObject", "NotResource": "arn:aws:s3:::x",
                  "Principal": {"AWS": "account"}}
        result = self.check(roles=[{"role_name": "r", "assume_role_policy": {"Statement": [deny, narrow]}}],
                            customer_policies=[{"policy_name": "p", "document": {"Statement": [deny, narrow]}}])
        self.assertEqual({"IAM-009", "IAM-012"}, {f.check_id for f in result if f.status == "PASS"})

    def test_unreadable_policies_produce_audit_failure_without_a_pass(self) -> None:
        def check(trust, permissions):
            return self.check(
                roles=[{"role_name": "r", "assume_role_policy": trust}],
                customer_policies=[{"policy_name": "p", "document": permissions}],
                groups=[{"group_name": "g", "inline_policies": {"p": permissions}}],
            )

        statement = {"Effect": "Allow", "Action": "s3:GetObject", "Resource": "*"}
        trust = {"Effect": "Allow", "Action": "sts:AssumeRole", "Principal": {"AWS": "account"}}
        for document in ({}, {"Statement": []}, {"Statement": None}, {"Statement": [{}]},
                         {"Statement": "bad"}, {"Statement": [statement, None]},
                         {"Statement": {**statement, "Action": 7, "Principal": {"AWS": None}}},
                         {"Statement": {**statement, "Resource": [""], "Principal": {}}},
                         {"Statement": {**statement, "Resource": [""], "Principal": {"": "account"}}},
                         {"Statement": {**statement, "Resource": {}, "Principal": ["*"]}}):
            with self.subTest(document=document):
                result = check(document, document)
                self.assertTrue(fails(result, "AUDIT-001"))
                self.assertFalse(any(f.check_id in ("IAM-009", "IAM-012") and f.status == "PASS" for f in result))
        for wrap in (lambda s: s, lambda s: [s], lambda s: [s, {**s, "Effect": "Deny"}]):
            result = check({"Statement": wrap(trust)}, {"Statement": wrap(statement)})
            self.assertFalse(fails(result, "AUDIT-001"))
            self.assertEqual({"IAM-009", "IAM-012"}, {f.check_id for f in result if f.status == "PASS"})
        result = check({"Statement": [trust, {"Effect": "Allow", "Principal": "*"}]},
                       {"Statement": [None, {**statement, "Action": ["s3:ListBucket", "*"]}]})
        for check_id in ("AUDIT-001", "IAM-009", "IAM-005"):
            self.assertTrue(fails(result, check_id))


if __name__ == "__main__":
    unittest.main()
