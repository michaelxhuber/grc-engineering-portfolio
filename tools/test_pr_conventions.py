"""Exercise the pull request check with synthetic GitHub events."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from tools import check_pr_conventions as check


ROOT = Path(__file__).resolve().parents[1]
CHANGELOG = "## [1.2.3] - Unreleased\n"
PR = {
    "head": {"ref": "fix/report-links"},
    "title": "Fix links in the report",
    "body": "Correct the index.\n\n## Verification\n\nAll links resolved.",
    "labels": [{"name": "bug"}],
}


class ConventionTests(unittest.TestCase):
    def test_supported_prefixes_and_labels(self):
        for prefix in ("feat", "fix", "docs", "test", "chore"):
            for label in ("documentation", "bug", "enhancement", "evidence-collector", "accessibility"):
                pr = dict(PR, head={"ref": f"{prefix}/report-links"}, labels=[{"name": label}])
                self.assertEqual([], check.problems(pr, ""))

    def test_only_a_real_dependabot_pull_request_keeps_its_own_texts(self):
        repo = {"repo": {"full_name": "octocat/portfolio"}}
        bot = {"user": {"login": "dependabot[bot]", "id": 49699333, "type": "Bot"}, "base": repo,
               "head": {"ref": "dependabot/pip/python-0a1b2c3d4e", **repo}, "body": "Bumps the python group.",
               "title": "Bump the python group across 3 directories with 2 updates", "labels": [{"name": "dependencies"}]}
        self.assertEqual([], check.problems(bot, ""))
        for change in ({"user": {"login": "octocat", "id": 1, "type": "User"}}, {"user": None}, {"base": {}},
                       {"user": dict(bot["user"], login="dependabot")}, {"user": dict(bot["user"], id=1)},
                       {"user": dict(bot["user"], type="User")}, {"head": dict(bot["head"], ref="topic/x")},
                       {"head": dict(bot["head"], repo={"full_name": "someone/portfolio"})},
                       {"head": dict(bot["head"], repo=None)}, {"head": {"ref": bot["head"]["ref"]}, "base": {}}):
            with self.subTest(change=change):
                self.assertTrue(check.problems(dict(bot, **change), ""))

    def test_branch_requires_a_type_and_slug(self):
        for branch in ("report-links", "topic/report-links", "prefix/feat/change", "fix/", "docs/---"):
            with self.subTest(branch=branch):
                self.assertTrue(check.problems(dict(PR, head={"ref": branch}), ""))

    def test_sentence_case_with_product_names_and_initialisms(self):
        for title in ("Check AWS IAM policies", "Update GitHub Actions for Python", "Fix OSCAL output",
                      "Pin Python and Terraform", "Check Rego with Conftest", "Verify Linux with Python",
                      "Run Open Policy Agent in Docker"):
            with self.subTest(title=title):
                self.assertEqual([], check.problems(dict(PR, title=title), ""))
        for title in ("", "fix a link", "FIX THE LINK", "Fix Report Links", "Add Tests for Report Links",
                      "Check Pull Request Titles with Labels", "Add Python Report Tests"):
            with self.subTest(title=title):
                self.assertTrue(check.problems(dict(PR, title=title), ""))

    def test_tool_versions_are_independent_of_the_release(self):
        for title in ("Upgrade Conftest to v0.69.0", "Pin Terraform v1.9.0",
                      "Use OPA v1.0.0 for policy tests", "Update Conftest from v0.68.0 to v0.69.0"):
            with self.subTest(title=title):
                self.assertEqual([], check.problems(dict(PR, title=title), ""))
        pr = dict(PR, title="Upgrade Conftest to v0.69.0 (v1.2.3)")
        self.assertEqual([], check.problems(pr, CHANGELOG))
        self.assertTrue(check.problems(pr, "## [0.69.0] - Unreleased"))

    def test_version_needs_an_exact_heading(self):
        pr = dict(PR, title="Fix report links (v1.2.3)")
        standards = dict(PR, title="Validate OSCAL 1.2.2 artifacts (v1.2.3)")
        self.assertEqual([], check.problems(standards, CHANGELOG))
        for heading in (CHANGELOG, "## [1.2.3] - 2026-01-01", "## [1.2.3]"):
            self.assertEqual([], check.problems(pr, heading))
        for text in ("", "## [1.2.30] - Unreleased", "### [1.2.3]", "See [1.2.3]",
                     "<!-- ## [1.2.3] -->", "```md\n## [1.2.3]\n```"):
            with self.subTest(text=text):
                self.assertTrue(check.problems(pr, text))

    def test_reject_malformed_or_ambiguous_release_suffix(self):
        for suffix in ("v1.2.3", "(v1)", "(v1.2)", "(1.2.3)", "(v1.02.3)", "(v1.2.3) extra",
                       "(v1.0.0) (v1.2.3)", "( v1.2.3 )", "v1.0.0 (v1.2.3)"):
            with self.subTest(suffix=suffix):
                self.assertTrue(check.problems(dict(PR, title=f"Fix report links {suffix}"), CHANGELOG))

    def test_unfilled_template_and_examples_are_not_verification(self):
        template = (ROOT / ".github" / "pull_request_template.md").read_text(encoding="utf-8")
        for body in (None, "", template, "See ## Verification", "### Verification\nOK",
                     "## Verification\n- TODO", "## Verification\n<!-- pending -->\n## Maintainer note\nReady",
                     "<!--\n## Verification\nOK\n-->", "```md\n## Verification\nOK\n```",
                     "~~~\n## Verification\nOK\n~~~", "    ## Verification\n    OK"):
            with self.subTest(body=body):
                self.assertTrue(check.problems(dict(PR, body=body), ""))
        filled = "Repair broken links.\n" + template.replace("## Verification", "## Verification\n\nChecked all links.")
        self.assertEqual([], check.problems(dict(PR, body=filled), ""))
        self.assertTrue(check.has_verification("## Verification\r\n```\r\n10 passed\r\n```"))

    def test_label_addition_and_removal(self):
        other = {"name": "question"}
        for labels in ([], [other]):
            self.assertTrue(check.problems(dict(PR, labels=labels), ""))
        self.assertEqual([], check.problems(dict(PR, labels=[other, {"name": "bug"}]), ""))

    def test_command_reports_all_errors_without_printing_event_data(self):
        marker = "unexpected-example-value"
        invalid = dict(PR, head={"ref": marker}, title=marker, body=marker, labels=[{"name": marker}])
        with tempfile.TemporaryDirectory() as tmp:
            event = Path(tmp) / "event.json"
            for payload, errors in (({"pull_request": PR}, 1), ({"pull_request": invalid}, 5), ({}, 1)):
                event.write_text(json.dumps(payload), encoding="utf-8")
                result = subprocess.run(
                    [sys.executable, "-I", "-B", str(ROOT / "tools" / "check_pr_conventions.py")],
                    env=dict(os.environ, GITHUB_EVENT_PATH=str(event)), capture_output=True, text=True, timeout=10,
                )
                # These events name no commits, which is an error of its own. test_check_commits.py covers real ones.
                self.assertEqual(1, result.returncode, result.stderr)
                self.assertEqual(errors, len(result.stderr.splitlines()), result.stderr)
                self.assertNotIn(marker, result.stdout + result.stderr)

    def test_workflow_does_not_cancel_in_progress_required_checks(self):
        workflow = (ROOT / ".github" / "workflows" / "pr-conventions.yml").read_text(encoding="utf-8")
        self.assertIn("cancel-in-progress: false", workflow)
        self.assertNotIn("cancel-in-progress: true", workflow)


if __name__ == "__main__":
    unittest.main()
