"""Every test in the repository must run in CI and in verify-all.sh, with pinned tools and true numbers."""
from __future__ import annotations

import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
CHECKS = WORKFLOWS / "checks.yml"
VERIFY_ALL = ROOT / "scripts" / "verify-all.sh"
REQUIREMENTS = ROOT / "tools" / "requirements-dev.txt"
LABS = "engineering/grc-labs"
POLICY_LAB = f"{LABS}/grc-policy-as-code"
# Documents that state how many tests a suite has.
COUNTS = (
    (f"{LABS}/itgc-workbook/tests", f"{LABS}/README.md", "{} unit tests |"),
    (f"{LABS}/iam-audit/tests", f"{LABS}/README.md", "({} unit tests)"),
)


def tracked(*patterns: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *patterns],
                         cwd=ROOT, check=True, capture_output=True, text=True).stdout
    return [name for name in out.split("\0") if name and (ROOT / name).is_file()]


def commands(text: str) -> str:
    """The text without comment lines, so a commented-out command doesn't count."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))


def python_suites_missing(text: str, folders: set[str]) -> set[str]:
    return folders - set(re.findall(r"discover -s (\S+) -p 'test_\*\.py'", commands(text)))


def rego_suites_missing(text: str, folders: set[str]) -> set[str]:
    text = commands(text)
    tested = " ".join(re.findall(r"opa test\b((?:[^\n]*\\\n)*[^\n]*)", text)).split()
    if f"{POLICY_LAB}/scripts/run-foundation-checks.sh" in text:
        tested.append(f"{POLICY_LAB}/policies/terraform")
    covered = {arg.rstrip("/") if not arg.endswith(".rego") else str(Path(arg).parent) for arg in tested}
    return folders - covered


def unpinned_actions(text: str) -> list[str]:
    return [use for use in re.findall(r"uses:\s*(.+)", commands(text))
            if not re.fullmatch(r"[\w.-]+/[\w./-]+@[0-9a-f]{40} # v\d+(?:\.\d+)*", use.strip())]


def unpinned_installs(text: str) -> list[str]:
    installs = re.findall(r"(?:\bpip\"? install|\bnpm (?:install|i)\b)[^\n]*", commands(text))
    return [line for line in installs if not re.search(r"pip\"? install (?:--quiet )?-r \S+", line)]


class QaGateTests(unittest.TestCase):
    def test_every_python_suite_runs_in_ci_and_locally(self):
        folders = {str(Path(name).parent) for name in tracked("test_*.py", "**/test_*.py")}
        self.assertGreater(len(folders), 9)
        for path in (CHECKS, VERIFY_ALL):
            with self.subTest(path=path.name):
                self.assertEqual(set(), python_suites_missing(path.read_text(encoding="utf-8"), folders))

    def test_every_rego_suite_runs_in_ci_and_locally(self):
        folders = {str(Path(name).parent) for name in tracked("*_test.rego")}
        self.assertGreater(len(folders), 3)
        for path in (CHECKS, VERIFY_ALL):
            with self.subTest(path=path.name):
                self.assertEqual(set(), rego_suites_missing(path.read_text(encoding="utf-8"), folders))

    def test_suite_search_finds_a_missing_suite(self):
        line = "python3 -m unittest discover -s {} -p 'test_*.py'\n"
        self.assertEqual({"b"}, python_suites_missing(line.format("a") + "# " + line.format("b"), {"a", "b"}))
        self.assertEqual({"c"}, rego_suites_missing("opa test a/ \\\n  b/x_test.rego \\\n  -v\n# opa test c\n", {"a", "b", "c"}))

    def test_actions_and_tools_are_pinned(self):
        for path in sorted(WORKFLOWS.glob("*.yml")):
            text = path.read_text(encoding="utf-8")
            with self.subTest(path=path.name):
                self.assertEqual([], unpinned_actions(text))
                self.assertEqual([], unpinned_installs(text))
        lines = [line for line in REQUIREMENTS.read_text(encoding="utf-8").splitlines()
                 if line and not line.startswith("#")]
        self.assertTrue(lines)
        for line in lines:
            self.assertRegex(line, r"^[a-z0-9-]+==[0-9.]+$")

    def test_pin_search_finds_a_floating_version(self):
        sha = "a" * 40
        self.assertEqual([], unpinned_actions(f"uses: actions/checkout@{sha} # v7.0.1"))
        self.assertEqual(2, len(unpinned_actions(f"uses: actions/checkout@v7\nuses: actions/checkout@{sha}")))
        self.assertEqual([], unpinned_installs('"$V/bin/pip" install --quiet -r requirements.txt\nnpm ci'))
        self.assertEqual(3, len(unpinned_installs('pip install ruff\n"$V/bin/pip" install --quiet regex\nnpm install x')))

    def test_documented_test_counts_are_true(self):
        for suite, document, phrase in COUNTS:
            with self.subTest(suite=suite):
                result = subprocess.run(["python3", "-B", "-m", "unittest", "discover", "-s", suite, "-p", "test_*.py"],
                                        cwd=ROOT, capture_output=True, text=True)
                ran = re.search(r"^Ran (\d+) tests? in", result.stderr, flags=re.M)
                self.assertIsNotNone(ran, result.stderr[-500:])
                self.assertIn(phrase.format(ran[1]), (ROOT / document).read_text(encoding="utf-8"))

    def test_qa_plan_lists_every_ci_job(self):
        jobs = re.findall(r"^    name: (.+)$", CHECKS.read_text(encoding="utf-8"), flags=re.M)
        self.assertGreater(len(jobs), 5)
        plan = (ROOT / "QA.md").read_text(encoding="utf-8")
        self.assertEqual([], [job for job in jobs if f"| {job} |" not in plan])


if __name__ == "__main__":
    unittest.main()
