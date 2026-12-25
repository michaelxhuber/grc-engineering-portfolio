"""Unit and adversarial edge-case tests for tools/check_threat_model.py."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

import check_threat_model as ctm

ROOT = Path(__file__).resolve().parents[1]


def _make_minimal_repo(base: Path) -> Path:
    """Create a minimal valid repository tree with THREAT-MODEL.md, AGENTS.md, PR template, and workflows."""
    for rel in (
        ".agents/skills",
        ".github/workflows",
        "evidence-collector",
        "isms-templates",
        "portfolio",
        "scripts",
        "tools",
        "engineering/compliance-pipeline",
        "engineering/grc-labs/export-checks",
    ):
        (base / rel).mkdir(parents=True, exist_ok=True)

    (base / "THREAT-MODEL.md").write_text(
        "# Threat Model\n\n"
        "### TM-01: Collector\n\n"
        "- **Assets:** Evidence integrity and operator credentials.\n"
        "- **Actors:** Unprivileged collector and external APIs.\n"
        "- **Entry points:** Host commands and external responses.\n"
        "- **Trust boundary:** Host outputs are untrusted.\n"
        "- **Fail-closed invariants:** Missing inputs fail closed.\n"
        "- **Scope paths:** `evidence-collector`, `engineering/compliance-pipeline`, `engineering/grc-labs/export-checks`\n\n"
        "### TM-02: Governance and CI\n\n"
        "- **Assets:** Main branch and frozen templates.\n"
        "- **Actors:** PR authors and CI runners.\n"
        "- **Entry points:** PRs, workflows, and scripts.\n"
        "- **Trust boundary:** Pull requests are untrusted text.\n"
        "- **Fail-closed invariants:** All actions pinned to commit SHAs.\n"
        "- **Scope paths:** `.github/workflows`, `.agents/skills`, `isms-templates`, `portfolio`, `scripts`, `tools`\n",
        encoding="utf-8",
    )
    (base / "AGENTS.md").write_text(
        "# Agents\n\n## Code Review Rules\n\n"
        "Review every pull request against THREAT-MODEL.md and flag any change that weakens these rules.\n",
        encoding="utf-8",
    )
    (base / ".github/pull_request_template.md").write_text(
        "<!-- Updated THREAT-MODEL.md if this change alters a trust boundary. -->\n## Verification\n",
        encoding="utf-8",
    )
    (base / ".github/workflows/checks.yml").write_text(
        "jobs:\n  qa:\n    env:\n      REQUIRED_JOBS: '[\"repo-and-python\"]'\n",
        encoding="utf-8",
    )
    (base / ".github/workflows/advisory-review-watch.yml").write_text(
        "name: Advisory review watch\n\n"
        "on:\n  issue_comment:\n    types: [created]\n\n"
        "permissions: {}\n\n"
        "jobs:\n"
        "  review-quota-watch:\n"
        "    name: Advisory review coverage watch\n"
        "    if: github.event.issue.pull_request != null && github.event.comment.user.type == 'Bot'\n"
        "    runs-on: ubuntu-24.04\n"
        "    permissions: {}\n"
        "    steps:\n"
        "      - name: Inspect comment\n"
        "        env:\n"
        "          COMMENT_BODY: ${{ github.event.comment.body }}\n"
        "        run: |\n"
        "          python3 -I -B -c 'print(\"ok\")'\n",
        encoding="utf-8",
    )
    return base


class ThreatModelRepoTests(unittest.TestCase):
    def test_real_repository_passes_all_checks(self):
        self.assertEqual([], ctm.check_all(ROOT))

    def test_minimal_fixture_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            self.assertEqual([], ctm.check_all(repo))


class ThreatModelValidatorEdgeCaseTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.repo = _make_minimal_repo(Path(self._tmp.name))

    def tearDown(self):
        self._tmp.cleanup()

    def test_realistic_valid_inputs_do_not_false_positive(self):
        """Three realistic valid prose variants must not trigger PR leakage or parser errors."""
        tm = self.repo / "THREAT-MODEL.md"
        base_text = tm.read_text(encoding="utf-8")
        additions = [
            "\n## Notes\n\nPull requests and PR templates follow ISO 27001 and TLS 1.2 boundaries.\n",
            "\n```text\nExample format only: PR #999 inside a fenced code block is ignored.\n```\n",
            "\nPublic review criteria require citing TM-01 or TM-02 without naming specific commits.\n",
        ]
        for extra in additions:
            with self.subTest(extra=extra.strip()[:40]):
                tm.write_text(base_text + extra, encoding="utf-8")
                self.assertEqual([], ctm.check_threat_model_doc(self.repo))

    def test_pr_leakage_edge_cases_fail(self):
        """Various casings, separators, and multiline PR citations must fail."""
        tm = self.repo / "THREAT-MODEL.md"
        base_text = tm.read_text(encoding="utf-8")
        leaks = [
            "\nFixed in PR #42.\n",
            "\nSee https://example.com/org/repo/pull/70 for context.\n",
            "\nRegression from\npull request 12 in an earlier release.\n",
            "\nLowercase pr #7 citation.\n",
        ]
        for leak in leaks:
            with self.subTest(leak=leak.strip()):
                tm.write_text(base_text + leak, encoding="utf-8")
                problems = ctm.check_threat_model_doc(self.repo)
                self.assertTrue(any("architecture-only" in p for p in problems), problems)

    def test_uncovered_new_tool_or_lab_directory_fails(self):
        for new_dir in ("engineering/new-proxy", "engineering/grc-labs/new-lab"):
            with self.subTest(new_dir=new_dir):
                target = self.repo / new_dir
                target.mkdir(parents=True, exist_ok=True)
                try:
                    problems = ctm.check_threat_model_doc(self.repo)
                    self.assertTrue(any(new_dir in p and "uncovered" in p for p in problems), problems)
                finally:
                    shutil.rmtree(target)

        top_dir = self.repo / "new-scanner"
        top_dir.mkdir(parents=True, exist_ok=True)
        (top_dir / "scan.py").write_text("print('hi')\n", encoding="utf-8")
        try:
            problems = ctm.check_threat_model_doc(self.repo)
            self.assertTrue(any("new-scanner" in p and "uncovered" in p for p in problems), problems)
        finally:
            shutil.rmtree(top_dir)

    def test_nonexistent_or_traversal_or_wildcard_scope_path_fails(self):
        tm = self.repo / "THREAT-MODEL.md"
        base_text = tm.read_text(encoding="utf-8")
        for bad_path in ("engineering/does-not-exist", "../outside", "/etc/passwd", "engineering/*"):
            with self.subTest(bad_path=bad_path):
                tm.write_text(base_text.replace("`tools`", f"`tools`, `{bad_path}`"), encoding="utf-8")
                problems = ctm.check_threat_model_doc(self.repo)
                self.assertTrue(problems, f"Expected failure for {bad_path}")

    def test_duplicate_or_skipped_boundary_id_and_missing_field_fail(self):
        tm = self.repo / "THREAT-MODEL.md"
        base_text = tm.read_text(encoding="utf-8")

        tm.write_text(base_text.replace("### TM-02:", "### TM-03:"), encoding="utf-8")
        self.assertTrue(any("expected TM-02" in p for p in ctm.check_threat_model_doc(self.repo)))

        tm.write_text(base_text.replace("### TM-02:", "### TM-01:"), encoding="utf-8")
        self.assertTrue(any("duplicate boundary ID" in p for p in ctm.check_threat_model_doc(self.repo)))

        tm.write_text(base_text.replace("- **Fail-closed invariants:** Missing inputs fail closed.\n", ""), encoding="utf-8")
        self.assertTrue(any("missing required field `Fail-closed invariants`" in p for p in ctm.check_threat_model_doc(self.repo)))

        tm.write_text(base_text.replace("Missing inputs fail closed.", "TBD later."), encoding="utf-8")
        self.assertTrue(any("placeholder" in p for p in ctm.check_threat_model_doc(self.repo)))

        tm.write_text(base_text + "\n```text\nunclosed fence hiding PR #99\n", encoding="utf-8")
        self.assertTrue(any("unclosed fenced code block" in p for p in ctm.check_threat_model_doc(self.repo)))

    def test_agents_reference_must_live_inside_code_review_rules(self):
        (self.repo / "AGENTS.md").write_text(
            "# Agents\n\nSee THREAT-MODEL.md here.\n\n## Code Review Rules\n\nFlag anything that weakens gates.\n",
            encoding="utf-8",
        )
        problems = ctm.check_review_wiring(self.repo)
        self.assertTrue(any("Code Review Rules" in p and "THREAT-MODEL.md" in p for p in problems), problems)

    def test_pr_template_missing_threat_model_fails(self):
        (self.repo / ".github/pull_request_template.md").write_text("## Verification\n", encoding="utf-8")
        problems = ctm.check_review_wiring(self.repo)
        self.assertTrue(any("pull_request_template.md" in p for p in problems), problems)

    def test_advisory_workflow_security_invariants(self):
        wf = self.repo / ".github/workflows/advisory-review-watch.yml"
        good = wf.read_text(encoding="utf-8")

        # 1. Direct interpolation inside `run:` block (with spacing/casing variation) must fail.
        wf.write_text(good.replace('print("ok")', 'echo "${{  GITHUB.EVENT.COMMENT.BODY }}"'), encoding="utf-8")
        self.assertTrue(any("untrusted GitHub expression" in p for p in ctm.check_advisory_workflow(self.repo)))

        # 2. Write permissions (including quoted and write-all) must fail.
        for perm in ("    permissions:\n      pull-requests: write", '    permissions:\n      issues: "write"', "    permissions: write-all"):
            wf.write_text(good.replace("    permissions: {}", perm), encoding="utf-8")
            self.assertTrue(any("write permissions" in p for p in ctm.check_advisory_workflow(self.repo)), perm)

        # 3. pull_request_target must fail.
        wf.write_text(good.replace("issue_comment:", "pull_request_target:"), encoding="utf-8")
        self.assertTrue(any("pull_request_target" in p for p in ctm.check_advisory_workflow(self.repo)))

        # 4. Dropping the bot-author gate on issue_comment or adding actions/checkout must fail.
        wf.write_text(good.replace(" && github.event.comment.user.type == 'Bot'", ""), encoding="utf-8")
        self.assertTrue(any("user.type == 'Bot'" in p for p in ctm.check_advisory_workflow(self.repo)))

        wf.write_text(good.replace("steps:\n", "steps:\n      - uses: actions/checkout@abcdef123456\n"), encoding="utf-8")
        self.assertTrue(any("check out untrusted code" in p for p in ctm.check_advisory_workflow(self.repo)))

        # 5. Advisory job added to blocking QA gate must fail.
        wf.write_text(good, encoding="utf-8")
        checks = self.repo / ".github/workflows/checks.yml"
        checks.write_text('jobs:\n  qa:\n    env:\n      REQUIRED_JOBS: \'["repo-and-python","review-quota-watch"]\'\n', encoding="utf-8")
        self.assertTrue(any("REQUIRED_JOBS" in p for p in ctm.check_advisory_workflow(self.repo)))

    def test_inspect_advisory_comment_behavior_and_sanitization(self):
        hit, msg = ctm.inspect_advisory_comment(
            "issue_comment",
            True,
            "chatgpt-codex-connector[bot]",
            "You have reached your Codex usage limits for code reviews.\n::error::injected",
        )
        self.assertTrue(hit)
        self.assertNotIn("\n", msg)
        self.assertIn("THREAT-MODEL.md", msg)

        hit_human, _ = ctm.inspect_advisory_comment(
            "issue_comment",
            True,
            "random-user",
            "You have reached your Codex usage limits for code reviews.",
            author_type="User",
        )
        self.assertFalse(hit_human)

        hit_issue, _ = ctm.inspect_advisory_comment(
            "issue_comment", False, "bot", "You have reached your usage limits for code reviews."
        )
        self.assertFalse(hit_issue)

        hit_normal, _ = ctm.inspect_advisory_comment(
            "issue_comment", True, "reviewer", "Looks good; one edge case on line 42."
        )
        self.assertFalse(hit_normal)

        hit_dispatch, msg_dispatch = ctm.inspect_advisory_comment("workflow_dispatch", False, "", "")
        self.assertFalse(hit_dispatch)
        self.assertIn("zero-permission", msg_dispatch)


if __name__ == "__main__":
    unittest.main()
