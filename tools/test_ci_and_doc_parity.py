"""Keep compliance-pipeline counts, CI/local OPA flags and changelog headings in sync."""
from __future__ import annotations

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
POLICIES = ROOT / "engineering" / "compliance-pipeline" / "policies"
ASSESS_IAM = ROOT / "engineering" / "compliance-pipeline" / "oscal" / "assess_iam.py"
CHECKS_YML = ROOT / ".github" / "workflows" / "checks.yml"
VERIFY_ALL = ROOT / "scripts" / "verify-all.sh"
PIPELINE_README = ROOT / "engineering" / "compliance-pipeline" / "README.md"
ENGINEERING_README = ROOT / "engineering" / "README.md"
CHANGELOG = ROOT / "CHANGELOG.md"

NUMBER_WORDS = {
    1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
    6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
}


def opa_test_invocations(text: str) -> list[str]:
    """Return each non-comment `opa test` command segment (joining line continuations)."""
    commands: list[str] = []
    pending = ""
    for raw in text.splitlines():
        stripped = raw.strip()
        if not pending and (not stripped or stripped.startswith("#")):
            continue
        if stripped.endswith("\\"):
            pending += stripped[:-1] + " "
            continue
        logical = (pending + stripped).strip()
        pending = ""
        for match in re.finditer(r"(?:^|[;&(]\s*|run:\s+)(opa\s+test\b[^;&)#]*)", logical):
            commands.append(match[1].strip())
    if pending.strip():
        for match in re.finditer(r"(?:^|[;&(]\s*|run:\s+)(opa\s+test\b[^;&)#]*)", pending.strip()):
            commands.append(match[1].strip())
    return commands


def unreleased_headings(markdown: str) -> list[str]:
    """Return H2 Unreleased headings outside fenced code blocks."""
    headings: list[str] = []
    fence = ""
    for line in markdown.splitlines():
        stripped = line.strip()
        if fence:
            if stripped.startswith(fence) and not stripped.strip(fence[0]):
                fence = ""
            continue
        opening = re.match(r" {0,3}(`{3,}|~{3,})", line)
        if opening:
            fence = opening[1]
            continue
        if re.match(r"^## (?:\[[^\]]+\]\s*-\s*Unreleased|\[Unreleased\])\s*$", stripped, re.I):
            headings.append(stripped)
    return headings


def count_pattern(count: int, noun: str) -> str:
    tokens = [str(count)]
    if count in NUMBER_WORDS:
        tokens.append(NUMBER_WORDS[count])
    return rf"\b(?:{'|'.join(tokens)}) {re.escape(noun)}\b"


class CiAndDocParityTests(unittest.TestCase):
    def test_compliance_pipeline_opa_and_namespace_counts_match_readmes(self):
        test_files = sorted(POLICIES.glob("*_test.rego"))
        self.assertGreater(len(test_files), 0)
        opa_tests = sum(
            len(re.findall(r"^test_\w+\b", p.read_text(encoding="utf-8"), flags=re.M))
            for p in test_files
        )
        policy_files = sorted(p for p in POLICIES.glob("*.rego") if not p.name.endswith("_test.rego"))
        namespaces = sorted({
            m[1]
            for p in policy_files
            for m in re.finditer(r"^package\s+([A-Za-z0-9_.]+)", p.read_text(encoding="utf-8"), flags=re.M)
        })
        self.assertGreater(opa_tests, 0)
        self.assertGreater(len(namespaces), 0)

        for path in (PIPELINE_README, ENGINEERING_README):
            text = path.read_text(encoding="utf-8")
            with self.subTest(path=path.relative_to(ROOT).as_posix()):
                self.assertRegex(text, count_pattern(opa_tests, "OPA tests"))
                self.assertRegex(text, count_pattern(len(namespaces), "Conftest namespaces"))

    def test_every_opa_test_command_uses_fail_on_empty(self):
        for path in (CHECKS_YML, VERIFY_ALL, PIPELINE_README):
            invocations = opa_test_invocations(path.read_text(encoding="utf-8"))
            self.assertGreater(len(invocations), 0, f"No opa test commands found in {path.name}")
            for cmd in invocations:
                with self.subTest(path=path.relative_to(ROOT).as_posix(), cmd=cmd):
                    self.assertRegex(cmd, r"(?:^|\s)--fail-on-empty(?:\s|\)|$)")

    def test_all_compliance_namespaces_run_in_ci_and_verify_all(self):
        policy_files = sorted(p for p in POLICIES.glob("*.rego") if not p.name.endswith("_test.rego"))
        namespaces = {
            m[1]
            for p in policy_files
            for m in re.finditer(r"^package\s+([A-Za-z0-9_.]+)", p.read_text(encoding="utf-8"), flags=re.M)
        }
        iam_match = re.search(r'^NAMESPACE\s*=\s*"([^"]+)"', ASSESS_IAM.read_text(encoding="utf-8"), flags=re.M)
        self.assertIsNotNone(iam_match)
        iam_ns = iam_match[1]

        for path in (CHECKS_YML, VERIFY_ALL):
            text = path.read_text(encoding="utf-8")
            invokes_iam = "assess_iam.py" in text
            runner = "engineering/compliance-pipeline/check_s3.py"
            self.assertIn(runner, text)
            s3_code = (ROOT / runner).read_text(encoding="utf-8")
            for ns in sorted(namespaces):
                with self.subTest(path=path.relative_to(ROOT).as_posix(), namespace=ns):
                    covered = invokes_iam if ns == iam_ns else f'"{ns}":' in s3_code
                    self.assertTrue(covered, f"{path.name} does not exercise Conftest namespace {ns}")

    def test_changelog_has_at_most_one_unreleased_heading(self):
        found = unreleased_headings(CHANGELOG.read_text(encoding="utf-8"))
        self.assertLessEqual(len(found), 1, f"Stacked Unreleased changelog headings: {found}")

    def test_opa_command_parser_handles_continuations_subshells_and_comments(self):
        sample = "\n".join([
            "# opa test ignored-comment/",
            "Run opa test locally to verify prose is ignored.",
            "opa test policies/ -v --fail-on-empty",
            "(cd sub && opa test a/ b/ --fail-on-empty -v)",
            "run: opa test single-line/ --fail-on-empty",
            "opa test \\",
            "  a/ \\",
            "  b/ \\",
            "  --fail-on-empty",
            "echo --fail-on-empty && opa test missing-flag/ # --fail-on-empty",
        ])
        cmds = opa_test_invocations(sample)
        self.assertEqual(5, len(cmds))
        self.assertTrue(all("--fail-on-empty" in c for c in cmds[:4]))
        self.assertNotIn("--fail-on-empty", cmds[4])

    def test_unreleased_heading_parser_ignores_fences_and_catches_duplicates(self):
        clean = "# Changelog\n\n## [1.4.0] - 2026-12-21\n```md\n## [9.9.9] - Unreleased\n```\n"
        self.assertEqual([], unreleased_headings(clean))
        stacked = "## [1.4.0] - Unreleased\n\n## [1.3.2] - Unreleased\n"
        self.assertEqual(2, len(unreleased_headings(stacked)))
        bare = "## [Unreleased]\n\n## [1.4.0] - Unreleased\n"
        self.assertEqual(2, len(unreleased_headings(bare)))


if __name__ == "__main__":
    unittest.main()
