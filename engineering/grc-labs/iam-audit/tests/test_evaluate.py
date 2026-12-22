from __future__ import annotations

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


if __name__ == "__main__":
    unittest.main()
