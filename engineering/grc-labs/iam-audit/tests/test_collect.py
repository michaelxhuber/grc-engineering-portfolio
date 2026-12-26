from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from iam_audit import collect
from iam_audit.collect import _enrich_users, _list_groups, _list_roles, _list_users, _merge_credential_report


class FakeIam:
    def list_mfa_devices(self, UserName: str) -> dict:
        return {"MFADevices": []}

    def list_access_keys(self, UserName: str) -> dict:
        return {
            "AccessKeyMetadata": [
                {
                    "AccessKeyId": "AKIAIOSFODNN7EXAMPLE",
                    "Status": "Active",
                    "CreateDate": datetime(2024, 1, 1, tzinfo=timezone.utc),
                }
            ]
        }

    def get_access_key_last_used(self, AccessKeyId: str) -> dict:
        return {
            "AccessKeyLastUsed": {
                "LastUsedDate": datetime(2026, 8, 18, tzinfo=timezone.utc)
            }
        }


class EnrichUsersTests(unittest.TestCase):
    def test_authorization_details_users_gain_access_keys(self) -> None:
        users = [{"user_name": "grcclub", "access_keys": [], "mfa_active": False}]
        errors: list[str] = []
        _enrich_users(FakeIam(), users, errors)
        self.assertEqual(errors, [])
        self.assertEqual(len(users[0]["access_keys"]), 1)
        self.assertEqual(users[0]["access_keys"][0]["access_key_id"], "AKIAIOSFODNN7EXAMPLE")
        self.assertTrue(users[0]["access_keys"][0]["last_used"])


try:
    from botocore.exceptions import ClientError
except ImportError:  # CI runs these tests without the AWS packages
    class ClientError(Exception):
        def __init__(self, response: dict, operation: str) -> None:
            super().__init__(operation)
            self.response = response


class ReportIam:
    """AWS builds the credential report in the background and answers with an error until it is ready."""

    def __init__(self, *answers: str) -> None:
        self.answers = list(answers)

    def generate_credential_report(self) -> dict:
        return {"State": "STARTED"}

    def get_credential_report(self) -> dict:
        answer = self.answers.pop(0) if len(self.answers) > 1 else self.answers[0]
        if "," not in answer:
            raise ClientError({"Error": {"Code": answer}}, "GetCredentialReport")
        return {"Content": answer.encode()}


class CredentialReportTests(unittest.TestCase):
    REPORT = "user,password_enabled,mfa_active\n<root_account>,true,true\nada,true,false\n"

    def merge(self, *answers: str, names: tuple[str, ...] = ("ada",)) -> tuple[list, list]:
        users, errors = [{"user_name": name, "password_enabled": False} for name in names], []
        with patch.object(collect, "REPORT_WAIT_SECONDS", 0):
            _merge_credential_report(ReportIam(*answers), users, errors)
        return users, errors

    def test_waits_until_the_report_is_ready(self) -> None:
        users, errors = self.merge("ReportNotPresent", "ReportInProgress", self.REPORT)
        self.assertEqual([], errors)
        self.assertTrue(users[0]["password_enabled"])

    def test_a_report_that_never_comes_or_is_denied_is_an_error(self) -> None:
        self.assertIn("not ready", self.merge("ReportInProgress")[1][0])
        self.assertIn("denied", self.merge("AccessDenied")[1][0])

    def test_a_user_without_a_row_is_an_error(self) -> None:
        self.assertIn("no row for: grace", self.merge(self.REPORT, names=("ada", "grace"))[1][0])

    def test_validate_credential_rows_before_using_them(self) -> None:
        header = "user,password_enabled,mfa_active\n"
        for row, password, mfa in (("ada,true,false", True, False), ('"ada","FALSE","TRUE"', False, True),
                                   ("ada, True , FaLsE ", True, False)):
            with self.subTest(row=row):
                users, errors = self.merge("\ufeff" + header + row)
                self.assertEqual([], errors)
                self.assertEqual((password, mfa), (users[0]["password_enabled"], users[0]["mfa_active"]))
        for report in ("user,mfa_active\nada,true", header + "ada,,true", header + "ada,true",
                       header + "ada,invalid,true", header + "ada,true,unknown",
                       header + "ada,true,false\nada,false,true", header + 'ada,"true,false',
                       "user,password_enabled,mfa_active,password_enabled\nada,true,true,false",
                       "user,password_enabled,mfa_active,password_last_used\nada,true,true,invalid"):
            with self.subTest(report=report):
                self.assertTrue(self.merge(report)[1])


class GroupTests(unittest.TestCase):
    def test_inline_policies_of_a_group_are_collected(self) -> None:
        class Iam:
            def get_paginator(self, _name: str) -> "Iam":
                return self

            def paginate(self) -> list:
                return [{"Groups": [{"GroupName": "ops"}]}]

            def list_attached_group_policies(self, GroupName: str) -> dict:
                return {"AttachedPolicies": []}

            def list_group_policies(self, GroupName: str) -> dict:
                return {"PolicyNames": ["wide"]}

            def get_group_policy(self, GroupName: str, PolicyName: str) -> dict:
                return {"PolicyDocument": {"Statement": []}}

        errors: list[str] = []
        groups = _list_groups(Iam(), errors)
        self.assertEqual([], errors)
        self.assertEqual({"wide": {"Statement": []}}, groups[0]["inline_policies"])


class RoleAndUserTests(unittest.TestCase):
    """A policy written directly into a role or user can give admin rights, so it may not be left out."""

    class Iam:
        def __init__(self, kind: str) -> None:
            self.kind = kind

        def get_paginator(self, _name: str) -> "RoleAndUserTests.Iam":
            return self

        def paginate(self) -> list:
            return [{f"{self.kind}s": [{f"{self.kind}Name": "ops"}]}]

        def __getattr__(self, name: str):
            kind = self.kind.lower()
            answers = {f"list_attached_{kind}_policies": {"AttachedPolicies": [{"PolicyArn": "arn:aws:iam::aws:policy/ReadOnlyAccess"}]},
                       f"list_{kind}_policies": {"PolicyNames": ["wide"]}, f"get_{kind}_policy": {"PolicyDocument": {"Statement": ["all"]}},
                       "list_groups_for_user": {"Groups": [{"GroupName": "team"}]}, "list_mfa_devices": {"MFADevices": []},
                       "list_access_keys": {"AccessKeyMetadata": []}}
            return lambda **_: answers[name]

    def test_policies_of_roles_and_users_are_collected(self) -> None:
        for kind, collected in (("Role", _list_roles), ("User", _list_users)):
            with self.subTest(kind=kind):
                errors: list[str] = []
                (record,) = collected(self.Iam(kind), errors)
                self.assertEqual([], errors)
                self.assertEqual({"wide": {"Statement": ["all"]}}, record["inline_policies"])
                self.assertEqual(["arn:aws:iam::aws:policy/ReadOnlyAccess"], record["attached_policies"])


if __name__ == "__main__":
    unittest.main()
