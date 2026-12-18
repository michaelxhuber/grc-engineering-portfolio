from __future__ import annotations

import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from iam_audit.collect import _enrich_users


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


if __name__ == "__main__":
    unittest.main()
