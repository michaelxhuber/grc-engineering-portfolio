"""The run on a real system covers every root review, and can fail."""
import contextlib
import io
import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import try_reviews

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = """jobs: 2 found, 1 differences
  not approved: /etc/cron.d/new (1 job)
rights: 3 found, 1 differences
  not approved: new: ALL (allowed)
"""
STAMP = {"ok": False, "differences": {"jobs": 1, "rights": 1}}
EXPECTED = {"jobs": ["/etc/cron.d/new"], "rights": ["new: ALL"]}


class TryReviewsTests(unittest.TestCase):
    def test_every_review_that_needs_root_is_tried(self):
        need_root = {path.name for path in (ROOT / "evidence-collector").glob("*.py")
                     if not path.name.startswith("test_") and "os.geteuid() != 0" in path.read_text(encoding="utf-8")}
        self.assertEqual(need_root, set(try_reviews.REVIEWS))

    def test_ci_runs_it(self):
        workflow = (ROOT / ".github/workflows/checks.yml").read_text(encoding="utf-8")
        job = re.search(r"^  real-tools:\n(.*?)(?=^  \S)", workflow, flags=re.M | re.S)[1]
        self.assertIn("\n        run: sudo env RUNNER_ENVIRONMENT=\"$RUNNER_ENVIRONMENT\" python3 -B tools/try_reviews.py\n", job)
        self.assertNotRegex(job, r"(?m)^\s*(?:- )?if:")

    def test_only_the_exact_changes_are_accepted(self):
        self.assertEqual([], try_reviews.problems_in(OUTPUT, STAMP, EXPECTED))
        cases = {
            "passed": (OUTPUT, {**STAMP, "ok": True}, EXPECTED),
            "failed without a result": ("", {"ok": False}, EXPECTED),
            "wrong numbers": (OUTPUT, {**STAMP, "differences": {"jobs": 1, "rights": 0}}, EXPECTED),
            "change not named": (OUTPUT.replace("cron.d/new", "cron.d/other"), STAMP, EXPECTED),
            "only part of the name": (OUTPUT.replace("cron.d/new", "cron.d/newer"), STAMP, EXPECTED),
            "named in another part": (OUTPUT.replace("rights:", "keys:"), STAMP, EXPECTED),
            "another difference": (OUTPUT + "  not approved: other (allowed)\n", STAMP, EXPECTED),
            "part without a change": (OUTPUT, STAMP, {"jobs": EXPECTED["jobs"]}),
        }
        for label, case in cases.items():
            with self.subTest(case=label):
                self.assertTrue(try_reviews.problems_in(*case))

    def test_a_review_that_fails_before_the_change_stops_the_trial(self):
        for code, ok, changed in ((0, True, True), (1, True, False), (0, False, False), (1, False, False)):
            def fake(command, code=code, ok=ok, **_):
                if "--stamp" in command:
                    Path(command[-1]).write_text(json.dumps({"ok": ok, "differences": {}}), encoding="utf-8")
                return subprocess.CompletedProcess(command, 0 if "--draft" in command else code, "{}" if "--draft" in command else "", "")
            with self.subTest(code=code, ok=ok), tempfile.TemporaryDirectory() as folder, \
                    mock.patch.object(try_reviews.subprocess, "run", fake), contextlib.redirect_stdout(io.StringIO()):
                change = mock.Mock(return_value={})
                problems = try_reviews.try_review("x.py", change, Path(folder))
                self.assertEqual(changed, change.called)
                self.assertEqual(not changed, problems == ["the review fails without a change"])

    def test_it_changes_only_a_machine_that_github_deletes(self):
        for value, tried in (("github-hosted", True), ("self-hosted", False), ("", False), (None, False)):
            with self.subTest(runner=value), \
                    mock.patch.dict(os.environ, {} if value is None else {"RUNNER_ENVIRONMENT": value}, clear=True), \
                    mock.patch.object(os, "geteuid", return_value=0), \
                    mock.patch.object(os, "umask"), \
                    mock.patch.object(tempfile, "mkdtemp", return_value="unused"), \
                    mock.patch.object(try_reviews, "try_review", return_value=[]) as review, \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                if tried:
                    self.assertEqual(0, try_reviews.main([]))
                else:
                    with self.assertRaises(SystemExit):
                        try_reviews.main([])
                self.assertEqual(tried, review.called)


if __name__ == "__main__":
    unittest.main()
