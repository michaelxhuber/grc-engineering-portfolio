"""Every test in the repository must run in CI and in verify-all.sh, with pinned tools and true numbers."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github" / "workflows"
CHECKS = WORKFLOWS / "checks.yml"
VERIFY_ALL = ROOT / "scripts" / "verify-all.sh"
LABS = "engineering/grc-labs"
POLICY_LAB = f"{LABS}/grc-policy-as-code"
# Documents that state how many tests a suite has.
COUNTS = (
    (f"{LABS}/itgc-workbook/tests", f"{LABS}/README.md", "{} unit tests |"),
    (f"{LABS}/iam-audit/tests", f"{LABS}/README.md", "({} unit tests)"),
    ("evidence-collector", "README.md", "{} collector tests"),
    ("evidence-collector", "evidence-collector/README.md", "{} collector tests"),
    ("evidence-collector", "llms.txt", "{} collector tests"),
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
        for path in sorted([*WORKFLOWS.glob("*.yml"), *WORKFLOWS.glob("*.yaml")]):
            text = path.read_text(encoding="utf-8")
            with self.subTest(path=path.name):
                self.assertEqual([], unpinned_actions(text))
                self.assertEqual([], unpinned_installs(text))
        audit = commands(CHECKS.read_text(encoding="utf-8")).split('bin/pip-audit" --strict', 1)[1]
        requirements = tracked("*requirements*.txt")
        self.assertIn("tools/requirements-dev.txt", requirements)
        for name in requirements:
            with self.subTest(file=name):
                self.assertIn("-r " + name, audit)
                lines = commands((ROOT / name).read_text(encoding="utf-8")).splitlines()
                self.assertTrue(any(lines))
                for line in lines:
                    if line.strip():
                        self.assertRegex(line, r"^[a-z0-9-]+==[0-9.]+$")
        self.assertIn("npm audit --ignore-scripts --audit-level=low", audit)
        self.assertEqual([f"{POLICY_LAB}/package-lock.json"], tracked("*package-lock.json"))

    def test_pull_requests_and_monday_run_the_full_workflow(self):
        # Keep the trigger block explicit. A path or base filter would silently omit PRs.
        text = CHECKS.read_text(encoding="utf-8")
        triggers = text.split("\non:\n", 1)[1].split("\npermissions:", 1)[0]
        self.assertEqual([line.split("#", 1)[0].rstrip() for line in triggers.splitlines() if line.strip()], [
            "  pull_request:",
            "    types: [opened, reopened, synchronize, ready_for_review]",
            "  merge_group:",
            "  push:",
            "    branches: [main]",
            "  schedule:",
            '    - cron: "17 5 * * 1"',
            "  workflow_dispatch:",
        ])
        self.assertIn("permissions:\n  contents: read\n\n", text)
        self.assertNotIn("continue-on-error:", commands(text))

    def test_qa_gate_depends_on_every_job(self):
        jobs_section = CHECKS.read_text(encoding="utf-8").split("\njobs:\n", 1)[1]
        all_jobs = re.findall(r"^  ([A-Za-z_][A-Za-z0-9_-]*):$", jobs_section, flags=re.M)
        self.assertIn("qa", all_jobs)
        expected = [job for job in all_jobs if job != "qa"]
        qa_match = re.search(r"^  qa:\n(.*?)(?=^  [A-Za-z_][A-Za-z0-9_-]*:|\Z)", jobs_section, flags=re.M | re.S)
        self.assertIsNotNone(qa_match)
        gate = qa_match[1]
        self.assertIn("dependency-audit", expected)
        self.assertIn("    if: always()\n", gate)
        self.assertIn("    permissions: {}\n", gate)
        self.assertIn("    needs: [" + ", ".join(expected) + "]\n", gate)
        self.assertIn("RESULTS: ${{ toJSON(needs) }}", gate)
        req_match = re.search(r"REQUIRED_JOBS: '(\[[^\n']+\])'", gate)
        self.assertIsNotNone(req_match)
        self.assertEqual(expected, json.loads(req_match[1]))

    @unittest.skipUnless(shutil.which("jq"), "jq is installed on the CI runner")
    def test_gate_requires_positive_results(self):
        jobs_section = CHECKS.read_text(encoding="utf-8").split("\njobs:\n", 1)[1]
        gate = re.search(r"^  qa:\n(.*?)(?=^  [A-Za-z_][A-Za-z0-9_-]*:|\Z)", jobs_section, flags=re.M | re.S)[1]
        required = json.loads(re.search(r"REQUIRED_JOBS: '(\[[^\n']+\])'", gate)[1])
        expression = gate.split("jq -e --argjson req \"$REQUIRED_JOBS\" '", 1)[1].split("'", 1)[0]
        passing = {job: {"result": "success"} for job in required}
        cases = [
            ("all mandatory jobs succeeded", passing, 0),
            ("empty results", {}, 1),
            ("single job only", {required[0]: {"result": "success"}}, 1),
            ("missing one mandatory job", {job: {"result": "success"} for job in required[:-1]}, 1),
            ("extra unlisted job", {**passing, "extra-job": {"result": "success"}}, 1),
            ("all skipped", {job: {"result": "skipped"} for job in required}, 1),
        ]
        for bad in ("failure", "skipped", "cancelled", "SUCCESS", None, "success\n", '"success"'):
            cases.append((f"one job {bad!r}", {**passing, required[0]: {"result": bad}}, 1))
        for label, data, want in cases:
            with self.subTest(case=label):
                result = subprocess.run(
                    ["jq", "-e", "--argjson", "req", json.dumps(required), expression],
                    input=json.dumps(data), text=True, capture_output=True,
                )
                self.assertEqual(result.returncode, want)

    def test_workflow_check_names_are_unique(self):
        names = [
            name
            for path in sorted([*WORKFLOWS.glob("*.yml"), *WORKFLOWS.glob("*.yaml")])
            for name in re.findall(r"^    name: (.+)$", path.read_text(encoding="utf-8"), flags=re.M)
        ]
        self.assertIn("QA gate", names)
        self.assertEqual(len(names), len(set(names)), f"Duplicate workflow check names: {names}")

    def test_pin_search_finds_a_floating_version(self):
        sha = "a" * 40
        self.assertEqual([], unpinned_actions(f"uses: actions/checkout@{sha} # v7.0.1"))
        self.assertEqual(2, len(unpinned_actions(f"uses: actions/checkout@v7\nuses: actions/checkout@{sha}")))
        self.assertEqual([], unpinned_installs('"$V/bin/pip" install --quiet -r requirements.txt\nnpm ci'))
        self.assertEqual(3, len(unpinned_installs('pip install ruff\n"$V/bin/pip" install --quiet regex\nnpm install x')))

    def test_documented_test_counts_are_true(self):
        for suite, document, phrase in COUNTS:
            with self.subTest(suite=suite):
                # Import each suite in isolation. Counting should not execute its test methods.
                count = subprocess.check_output([
                    sys.executable, "-B", "-c",
                    "import sys, unittest\n"
                    "sys.path.insert(0, sys.argv[1])\n"
                    "loader = unittest.TestLoader()\n"
                    "suite = loader.discover(sys.argv[1], pattern='test_*.py')\n"
                    "if loader.errors: sys.exit(loader.errors)\n"
                    "print(suite.countTestCases())", suite
                ], cwd=ROOT, text=True)
                self.assertGreater(int(count), 0)
                self.assertIn(phrase.format(int(count)), (ROOT / document).read_text(encoding="utf-8"))

    def test_qa_plan_lists_every_ci_job(self):
        jobs = re.findall(r"^    name: (.+)$", CHECKS.read_text(encoding="utf-8"), flags=re.M)
        self.assertGreater(len(jobs), 5)
        plan = (ROOT / "QA.md").read_text(encoding="utf-8")
        self.assertEqual([], [job for job in jobs if f"| {job} |" not in plan])


if __name__ == "__main__":
    unittest.main()
