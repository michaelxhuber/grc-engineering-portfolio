"""A.8.4: the rules on main and the owner's access review must both hold, and nothing unreadable passes."""
import contextlib
import io
import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import access_review
import collect
from synthetic_host import NOW, REPO, SyntheticHost, ago

KEY = "ssh-ed25519 ZXhhbXBsZSBwdWJsaWMga2V5"
FINGERPRINT = access_review.key_fingerprint(KEY)
APPROVED = {"schema": 1, "repository": REPO, "approved_on": "2026-01-02",
            "collaborators": {"example-owner": "admin", "example-dev": "write"}, "invitations": {},
            "deploy_keys": {FINGERPRINT: "read"}, "bypass_actors": {}}


def answer(value):
    return subprocess.CompletedProcess([], 0, json.dumps(value), "")


class DailyCheckTests(unittest.TestCase):
    def result(self, rules=None, stamp=None, **settings):
        with SyntheticHost() as host:
            if rules is not None:
                host.break_command(("gh", "api main"), answer([rules]))
            if stamp is not None:
                data = json.loads((host.dir / "access.json").read_text(encoding="utf-8"))
                host.write("access.json", json.dumps({**data, **stamp}))
            with patch.multiple(collect, **{"TEST_JOB": "tests", **settings}):
                return collect.source_code_access()

    def rules(self):
        with SyntheticHost() as host:
            return host.github(["api", f"repos/{REPO}/rules/branches/main"])[0]

    def test_active_rules_and_a_current_review_pass(self):
        ok, detail, when = self.result()
        self.assertTrue(ok, detail)
        self.assertEqual(NOW, when)
        self.assertIn("20 days ago", detail)
        self.assertNotIn(REPO, detail)

    def test_each_missing_rule_fails(self):
        for missing in ("deletion", "non_fast_forward", "pull_request", "required_status_checks"):
            with self.subTest(rule=missing):
                ok, detail, _ = self.result([rule for rule in self.rules() if rule["type"] != missing])
                self.assertFalse(ok)
                self.assertIn("MISSING", detail)
        self.assertFalse(self.result([])[0])

    def test_every_named_check_must_be_required(self):
        ok, detail, _ = self.result(ACCESS_CHECKS={"tests", "lint"})
        self.assertFalse(ok)
        self.assertIn("MISSING check 'lint'", detail)

    def test_missing_settings_fail(self):
        for settings in ({"CHANGE_REPO": ""}, {"ACCESS_CHECKS": set()}, {"ACCESS_STAMP": ""}):
            with self.subTest(settings=settings):
                ok, detail, _ = self.result(**settings)
                self.assertFalse(ok)
                self.assertIn("not configured", detail)

    def test_only_a_clean_review_that_is_too_old_is_stale(self):
        """True without an evidence time is what collect() reports as stale."""
        old = {"generated_at": ago(24 * 92 + 1)}
        self.assertEqual((True, NOW), self.result(stamp={"generated_at": ago(24 * 92)})[::2])
        ok, detail, when = self.result(stamp=old)
        self.assertEqual((True, None), (ok, when))
        self.assertIn("TOO OLD", detail)
        self.assertEqual((True, None), self.result(stamp={"generated_at": ago(13)}, ACCESS_STAMP_MAX_DAYS=0.5)[::2])
        parts = dict.fromkeys(access_review.PARTS, 0)
        self.assertFalse(self.result([], stamp=old)[0])
        self.assertFalse(self.result(stamp={**old, "ok": False})[0])
        self.assertFalse(self.result(stamp={**old, "differences": {**parts, "deploy_keys": 1}})[0])
        self.assertFalse(self.result(stamp={"generated_at": ago(-1)})[0])

    def test_the_register_shows_an_old_review_as_stale(self):
        with SyntheticHost() as host:
            data = json.loads((host.dir / "access.json").read_text(encoding="utf-8"))
            host.write("access.json", json.dumps({**data, "generated_at": ago(24 * 93)}))
            status = {row["control"]: row["status"] for row in collect.collect()["controls"]}
        self.assertEqual("stale", status["A.8.4"])

    def test_failed_foreign_or_damaged_reviews_fail(self):
        parts = dict.fromkeys(access_review.PARTS, 0)
        for stamp in ({"ok": False}, {"ok": "true"}, {"repository": "example-org/other"}, {"schema": 2},
                      {"generated_at": None}, {"counts": None}, {"counts": {"collaborators": 1}},
                      {"differences": {**parts, "invitations": 1}}, {"differences": {**parts, "invitations": -1}},
                      {"differences": {**parts, "invitations": False}}):
            with self.subTest(stamp=stamp):
                self.assertFalse(self.result(stamp=stamp)[0])


class AccessReviewTests(unittest.TestCase):
    def github(self, **changes):
        answers = {
            f"repos/{REPO}": {"full_name": REPO, "permissions": {"admin": True}},
            f"repos/{REPO}/collaborators": [[{"login": "Example-Owner", "role_name": "admin"}],
                                            [{"login": "example-dev", "role_name": "write"}]],
            f"repos/{REPO}/invitations": [[]],
            f"repos/{REPO}/keys": [[{"key": KEY, "read_only": True}]],
            f"repos/{REPO}/rules/branches/main": [[{"type": "deletion", "ruleset_id": 7},
                                                   {"type": "pull_request", "ruleset_id": 7}]],
            f"repos/{REPO}/rulesets/7": {"bypass_actors": []},
        }
        for name, value in changes.items():
            answers[f"repos/{REPO}{'/' if name else ''}{ {'rules': 'rulesets/7', 'main': 'rules/branches/main'}.get(name, name)}"] = value
        return lambda args: answers[args[1].split("?")[0]]

    def review(self, approved=APPROVED, **changes):
        """Run the script and return (exit code, stamp, everything it printed)."""
        with tempfile.TemporaryDirectory() as tmp, patch.object(collect, "NOW", NOW), \
                patch.object(collect, "gh_json", self.github(**changes)), \
                contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(out):
            listed, stamp = Path(tmp) / "approved.json", Path(tmp) / "stamp.json"
            listed.write_text(json.dumps(approved), encoding="utf-8")
            code = access_review.main(["--repo", REPO, "--approved", str(listed), "--stamp", str(stamp)])
            return code, json.loads(stamp.read_text(encoding="utf-8")), out.getvalue()

    def test_matching_access_passes_and_the_collector_accepts_the_stamp(self):
        code, stamp, _ = self.review()
        self.assertEqual((0, True), (code, stamp["ok"]))
        self.assertEqual({"collaborators": 2, "invitations": 0, "deploy_keys": 1, "bypass_actors": 0}, stamp["counts"])
        with SyntheticHost() as host:
            host.write("access.json", json.dumps(stamp))
            ok, detail, _ = collect.source_code_access()
        self.assertTrue(ok, detail)

    def test_every_difference_fails_and_no_name_reaches_the_stamp(self):
        changes = {
            "new collaborator": {"collaborators": [[{"login": "example-owner", "role_name": "admin"},
                                                    {"login": "example-dev", "role_name": "write"},
                                                    {"login": "example-stranger", "role_name": "read"}]]},
            "more rights": {"collaborators": [[{"login": "example-owner", "role_name": "admin"},
                                               {"login": "example-dev", "role_name": "admin"}]]},
            "removed collaborator": {"collaborators": [[{"login": "example-owner", "role_name": "admin"}]]},
            "open invitation": {"invitations": [[{"id": 5, "invitee": {"login": "example-guest"}, "permissions": "read"}]]},
            "invitation by mail": {"invitations": [[{"id": 5, "invitee": None, "permissions": "read"}]]},
            "key with write access": {"keys": [[{"key": KEY, "read_only": False}]]},
            "new bypass": {"rules": {"bypass_actors": [{"actor_id": 5, "actor_type": "RepositoryRole",
                                                        "bypass_mode": "always"}]}},
        }
        for label, change in changes.items():
            with self.subTest(label):
                code, stamp, printed = self.review(**change)
                self.assertEqual((1, False), (code, stamp["ok"]))
                self.assertEqual(1, sum(stamp["differences"].values()), printed)
                self.assertNotIn("example-owner", json.dumps(stamp))
                self.assertNotIn("example-guest", json.dumps(stamp))
                self.assertNotIn("SHA256:", json.dumps(stamp))

    def test_unusable_approved_lists_fail(self):
        for change in ({"approved_on": None}, {"approved_on": "2026-01-16"}, {"approved_on": "2025-01-13"},
                       {"approved_on": "20260102"}, {"repository": "example-org/other"}, {"schema": 2},
                       {"collaborators": ["example-owner"]}, {"extra": 1}):
            with self.subTest(change=change):
                code, stamp, printed = self.review({**APPROVED, **change})
                self.assertEqual((1, False), (code, stamp["ok"]))
                self.assertIn("Review failed", printed)
        self.assertEqual(0, self.review({**APPROVED, "approved_on": "2025-01-14"})[0])

    def test_an_approved_list_with_a_repeated_entry_fails(self):
        for part, twice in (("collaborators", '{"Example-Dev": "admin", "example-dev": "write", "example-owner": "admin"}'),
                            ("invitations", '{"Example-Guest": "read", "example-guest": "read"}'),
                            ("collaborators", '{"example-dev": "admin", "example-dev": "write", "example-owner": "admin"}')):
            with self.subTest(part=part, twice=twice), tempfile.TemporaryDirectory() as tmp:
                listed = Path(tmp) / "approved.json"
                listed.write_text(json.dumps({**APPROVED, part: "PLACE"}).replace('"PLACE"', twice), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "twice"):
                    access_review.read_approved(listed, REPO, NOW.date())

    def test_unreadable_access_fails_and_the_collector_rejects_the_stamp(self):
        for label, change in {
            "no administration rights": {"": {"full_name": REPO, "permissions": {"admin": False}}},
            "renamed repository": {"": {"full_name": "example-org/new", "permissions": {"admin": True}}},
            "error document": {"collaborators": {"message": "Not Found"}},
            "hidden bypass actors": {"rules": {"name": "Protect main"}},
            "no pages": {"keys": []},
            "entry without a role": {"collaborators": [[{"login": "example-owner"}]]},
        }.items():
            with self.subTest(label):
                code, stamp, _ = self.review(**change)
                self.assertEqual((1, False), (code, stamp["ok"]))
                with SyntheticHost() as host:
                    host.write("access.json", json.dumps(stamp))
                    self.assertFalse(collect.source_code_access()[0])

    def test_draft_needs_an_approval_date_before_it_counts(self):
        with patch.object(collect, "gh_json", self.github()), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(0, access_review.main(["--repo", REPO, "--draft"]))
        draft = json.loads(out.getvalue())
        self.assertEqual(1, self.review(draft)[0])
        self.assertEqual(0, self.review({**draft, "approved_on": "2026-01-15"})[0])

    def test_draft_prints_an_error_and_no_list_if_github_refuses_a_call(self):
        def refuse(args):
            raise RuntimeError("Upgrade to enable this feature. (HTTP 403)")
        with patch.object(collect, "gh_json", refuse), contextlib.redirect_stdout(io.StringIO()) as out, \
                contextlib.redirect_stderr(io.StringIO()) as err:
            self.assertEqual(1, access_review.main(["--repo", REPO, "--draft"]))
        self.assertEqual("", out.getvalue())
        self.assertIn("HTTP 403", err.getvalue())


if __name__ == "__main__":
    unittest.main()
