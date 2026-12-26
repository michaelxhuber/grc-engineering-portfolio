"""The build pipeline check passes on this repository and fails on each weakened copy of it."""
from __future__ import annotations

import contextlib
import io
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import pipeline_check as pc

LOCK = f"{pc.POLICY_LAB}/package-lock.json"
DEV = "tools/requirements-dev.txt"
SHA = "a" * 40


class RepositoryTests(unittest.TestCase):
    def test_components_are_pinned_and_audited(self):
        self.assertEqual([], pc.pinned_supply_chain())

    def test_every_change_runs_the_required_tests(self):
        self.assertEqual([], pc.required_tests())

    def test_security_rules_apply_to_all_python_code(self):
        self.assertEqual([], pc.secure_coding())



class DownloadChecksumTests(unittest.TestCase):
    """unverified_downloads: stored digest, real check, download < check < use."""

    DECLARED = '  TOOL_SHA256: "' + "a" * 64 + '"\n'
    DOWNLOAD = "          curl -L https://example.com/v1/tool -o tool\n"
    CHECK = "          printf '%s  %s\\n' \"$TOOL_SHA256\" tool | sha256sum --check\n"

    def workflow(self, body: str, declared: bool = True) -> str:
        return (self.DECLARED if declared else "") + "      - name: Install tool\n        run: |\n" + body

    def test_stored_digest_check_before_use_passes_on_any_host(self):
        self.assertEqual([], pc.unverified_downloads(self.workflow(self.DOWNLOAD + self.CHECK + "          chmod +x tool\n")))
        quoted = self.DECLARED + '      - run: "curl -L https://example.com/v1/tool -o tool && printf \"%s  %s\\\\n\" \"$TOOL_SHA256\" tool | sha256sum --check"\n'
        self.assertEqual([], pc.unverified_downloads(quoted))

    def test_unverified_downloads_fail(self):
        cases = {
            "quoted inline, no check": '      - run: "curl -L https://example.com/v1/tool -o tool"\n',
            "commented-out check": self.workflow(self.DOWNLOAD + "          # " + self.CHECK.strip() + "\n"),
            "trailing comment check": self.workflow(self.DOWNLOAD + "          true # " + self.CHECK.strip() + "\n"),
            "echoed check": self.workflow(self.DOWNLOAD + '          echo "' + self.CHECK.strip() + '"\n'),
            "sidecar digest": self.workflow(
                self.DOWNLOAD
                + "          curl -L https://example.com/v1/checksums.txt -o checksums.txt\n"
                + '          grep " tool$" checksums.txt | sha256sum --check -\n',
                declared=False,
            ),
            "undeclared digest": self.workflow(self.DOWNLOAD + self.CHECK, declared=False),
            "digest overwritten": self.workflow(
                self.DOWNLOAD + "          TOOL_SHA256=$(cat checksums.txt)\n" + self.CHECK
            ),
            "check before download": self.workflow(self.CHECK + self.DOWNLOAD),
            "execute before check": self.workflow(self.DOWNLOAD + "          ./tool --version\n" + self.CHECK),
            "check ignored": self.workflow(self.DOWNLOAD + self.CHECK.rstrip() + " || true\n"),
            "variable URL": self.workflow('          curl -L "$TOOL_URL" -o tool\n' + self.CHECK),
        }
        for label, text in cases.items():
            with self.subTest(label=label):
                self.assertNotEqual([], pc.unverified_downloads(text))


    def test_block_scalar_indentation_indicators_are_parsed(self):
        for header in ("|2", ">-2", "|+2", "|2-", ">2+", "|-", ">", "| # comment"):
            with self.subTest(header=header):
                unverified = self.DECLARED + f"      - name: Install tool\n        run: {header}\n" + self.DOWNLOAD
                self.assertNotEqual([], pc.unverified_downloads(unverified))
                self.assertEqual([], pc.unverified_downloads(unverified + self.CHECK))

    def test_step_env_override_of_stored_digest_fails(self):
        failing = {
            "step env from vars": (
                self.DECLARED + "      - name: Install tool\n        env:\n"
                + "          TOOL_SHA256: ${{ vars.TOOL_SHA256 }}\n        run: |\n" + self.DOWNLOAD + self.CHECK
            ),
            "step env flow mapping": (
                self.DECLARED + "      - name: Install tool\n"
                + "        env: {TOOL_SHA256: '${{ secrets.TOOL_SHA256 }}'}\n        run: |\n" + self.DOWNLOAD + self.CHECK
            ),
            "job env from vars": (
                self.DECLARED + "    env:\n      TOOL_SHA256: ${{ vars.TOOL_SHA256 }}\n"
                + "      - name: Install tool\n        run: |\n" + self.DOWNLOAD + self.CHECK
            ),
            "unnamed step env after run": (
                self.DECLARED + "      - run: |\n" + self.DOWNLOAD + self.CHECK
                + "        env:\n          TOOL_SHA256: ${{ vars.TOOL_SHA256 }}\n"
            ),
        }
        for label, text in failing.items():
            with self.subTest(label=label):
                self.assertNotEqual([], pc.unverified_downloads(text))
        restated = (
            self.DECLARED + "      - name: Install tool\n        env:\n"
            + '          TOOL_SHA256: "' + "b" * 64 + '"\n        run: |\n' + self.DOWNLOAD + self.CHECK
        )
        self.assertEqual([], pc.unverified_downloads(restated))


class WeakenedPipelineTests(unittest.TestCase):
    """Work on a copy of the files that the check reads."""

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        for name in pc.tracked(pc.ROOT, ".github/*", "*.sh", "*Makefile", "*requirements*.txt", "*package-lock.json",
                               "*package.json", "*.tf", "*.py", "*_test.rego", "ruff.toml"):
            (self.root / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(pc.ROOT / name, self.root / name)

    def assert_found(self, check, name: str, old: str, new: str, problem: str) -> None:
        path = self.root / name
        original = path.read_text(encoding="utf-8")
        self.assertIn(old, original)
        path.write_text(original.replace(old, new, 1), encoding="utf-8")
        try:
            found = pc.run(check, self.root)
        finally:
            path.write_text(original, encoding="utf-8")
        self.assertTrue(any(problem in line for line in found), found)

    def test_the_copy_passes_before_it_is_weakened(self):
        self.assertEqual([], pc.pinned_supply_chain(self.root))
        self.assertEqual([], pc.required_tests(self.root))
        self.assertEqual([], pc.secure_coding(self.root))

    def test_a_weaker_supply_chain_fails(self):
        cases = [
            (pc.CHECKS, "actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1", "actions/checkout@v7", "fixed commit"),
            (pc.CHECKS, "run: scripts/lint.sh", "run: pip install ruff", "fixed version"),
            ("scripts/lint.sh", "set -euo pipefail", "npx eslint", "scripts/lint.sh: install"),
            (pc.CHECKS, """printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict""", """printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --strict""", "without a checksum test"),
            # A comment, a digest that is not stored in the repository, or
            # use before the check must not count as verification.
            (pc.CHECKS, """printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict""", """# printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict""", "without a checksum test"),
            (pc.CHECKS, """printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict""", """printf '%s  %s\\n' "$digest" opa | sha256sum --check --strict""", "without a checksum test"),
            (pc.CHECKS, """printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict""", """chmod +x opa\n          printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict""", "without a checksum test"),
            (pc.CHECKS, """printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict""", """printf '%s  %s\\n' "$OPA_SHA256" opa | sha256sum --check --strict || true""", "without a checksum test"),
            (pc.CHECKS, "    runs-on: ubuntu-24.04\n", "    runs-on: ubuntu-24.04\n    container: python:3\n", "container"),
            (pc.CHECKS, f"            -r {DEV} \\\n            -r engineering", "            -r engineering", f"{DEV}: CI doesn't"),
            (pc.CHECKS, 'bin/pip-audit" --strict', 'bin/pip-audit"', f"{DEV}: CI doesn't"),
            (pc.CHECKS, "run: npm audit --ignore-scripts --audit-level=low", "run: npm audit || true", "npm lock file"),
            (pc.CHECKS, 'bin/pip-audit" --strict', 'bin/pip-audit" --strict --ignore-vuln X', f"{DEV}: CI doesn't"),
            (pc.CHECKS, '"$RUNNER_TEMP/audit/bin/pip-audit"', 'echo "$RUNNER_TEMP/audit/bin/pip-audit"', f"{DEV}: CI doesn't"),
            (pc.CHECKS, "iam-audit/requirements.txt\n\n", "iam-audit/requirements.txt || echo\n\n", "CI doesn't"),
            (pc.CHECKS, 'node-version: "22"', 'node-version: "latest"', "floating version"),
            (pc.CHECKS, "runs-on: ubuntu-24.04", "runs-on: ubuntu-latest", "floating version"),
            (pc.CHECKS, "opa/releases/download/v${OPA_VERSION}/", "opa/releases/latest/download/", "floating version"),
            (pc.CHECKS, 'OPA_VERSION: "1.18.2"', 'OPA_VERSION: "latest"', "floating version"),
            (pc.CHECKS, 'OPA_VERSION: "1.18.2"', 'OTHER: "1.18.2"', "floating version"),
            (pc.CHECKS, "          opa version", "          OPA_VERSION=edge", "floating version"),
            (pc.CHECKS, "refs/tags/1.6.2/", "refs/heads/master/", "floating version"),
            (DEV, "==", ">=", "no fixed version"),
            (LOCK, '"integrity": "sha512-', '"integrity": "', "no checksum"),
            (LOCK, "https://registry.npmjs.org/", "https://example.com/", "npm registry"),
            (LOCK, '"packages"', '"other"', "no locked packages"),
            (LOCK, "{", "", "couldn't finish"),
        ]
        for name, old, new, problem in cases:
            with self.subTest(file=name, new=new):
                self.assert_found(pc.pinned_supply_chain, name, old, new, problem)

    def test_a_weaker_test_run_fails(self):
        suite = "python3 -B -m unittest discover -s engineering/oscal-control-lookup/tests -p 'test_*.py' -v"
        lost = "Python tests in engineering/oscal-control-lookup/tests"
        job = "    name: Static checks and collector coverage\n"
        lab = f"{pc.POLICY_LAB}/scripts/run-foundation-checks.sh"
        cases = [
            (pc.CHECKS, "branches: [main]", "branches: [main]\n    paths: ['tools/**']", "triggers"),
            (pc.CHECKS, "\non:\n", "\n'on':\n", "triggers"),
            (pc.CHECKS, "  contents: read", "  contents: write", "read-only"),
            (pc.CHECKS, "        run: scripts/lint.sh", "        continue-on-error: true\n        run: scripts/lint.sh", "ignore a failure"),
            (pc.CHECKS, suite, suite + " || true", "ignore a failure"),
            (pc.CHECKS, "        run: scripts/lint.sh", "        if: false\n        run: scripts/lint.sh", "skip a job or a step"),
            (pc.CHECKS, "discover -s tools -p", "discover -s other -p", "Python tests in tools"),
            # The command is still in the file, but it doesn't run or its result is lost.
            (pc.CHECKS, suite, "echo " + suite, lost),
            (pc.CHECKS, suite, "true # " + suite, lost),
            (pc.CHECKS, suite, suite + " | cat", lost),
            (pc.CHECKS, suite, suite + " &", lost),
            (pc.CHECKS, suite, suite + "; true", lost),
            (pc.CHECKS, suite, f"if false; then {suite}; fi", lost),
            (pc.CHECKS, suite, f"if false; then\n          {suite}\n          fi", "skip a job or a step"),
            (pc.CHECKS, suite, "exit 0\n          " + suite, "skip a job or a step"),
            (pc.CHECKS, suite, "set +e\n          " + suite, "ignore a failure"),
            (pc.CHECKS, "    steps:\n", "    defaults:\n      run:\n        shell: sh {0}\n    steps:\n", "ignore a failure"),
            (pc.CHECKS, "        shell: bash\n", "        shell: bash {0}\n", "ignore a failure"),
            (pc.CHECKS, "        run: scripts/lint.sh", "        'if': false\n        run: scripts/lint.sh", "in quotes"),
            (pc.CHECKS, job, job + "    if: github.actor == 'x'\n", "skip a job or a step"),
            (pc.CHECKS, job, job + "    permissions: write-all\n", "read-only"),
            (pc.CHECKS, "    if: always()\n", "    if: always()\n    if: false\n", "skip a job or a step"),
            (lab, 'opa test "${policy_dir}"', 'opa check "${policy_dir}"', "policies/terraform"),
            (lab, 'project_dir}/policies/terraform"', 'project_dir}/agent/policies"', "policies/terraform"),
            (pc.VERIFY_ALL, "discover -s tools", "discover -s other", "verify-all.sh: Python tests in tools"),
            (pc.VERIFY_ALL, "opa test engineering/compliance-pipeline/policies/", "opa test x/", "Rego tests in engineering"),
            (pc.CHECKS, "    if: always()\n", "", "after a failed job"),
            (pc.CHECKS, "    permissions: {}\n", "", "no permissions"),
            (pc.CHECKS, "needs: [repo-and-python, ", "needs: [", "wait for every job"),
            (pc.CHECKS, "toJSON(needs)", "toJSON(env)", "read the results"),
            (pc.CHECKS, "'[\"repo-and-python\",", "'[", "require every job"),
            (pc.CHECKS, 'all(.[]; .result == "success")', 'any(.[]; .result == "success")', "only successful"),
            (pc.CHECKS, "  qa:\n", "  gate:\n", "gate or its jobs are missing"),
            (pc.CHECKS, "\njobs:\n", "\njobs :\n", "gate or its jobs are missing"),
        ]
        for name, old, new, problem in cases:
            with self.subTest(file=name, new=new):
                self.assert_found(pc.required_tests, name, old, new, problem)

    def test_a_weaker_search_for_security_mistakes_fails(self):
        step, search, code = "        run: scripts/lint.sh", pc.SEARCH, "tools/check_frozen.py"
        off = "# " + "noqa"  # not in one piece, or this file would switch rules off itself
        cases = [
            (pc.CHECKS, step, "        run: echo scripts/lint.sh", "no step runs"),
            (pc.CHECKS, step, step + " || true", "ignore a failure"),
            (pc.CHECKS, step, "        if: false\n" + step, "skip a job or a step"),
            (pc.CHECKS, "'[\"repo-and-python\",", "'[", "require every job"),
            (pc.LINT, search, "# " + search, "doesn't stop"),
            (pc.LINT, search, search + " || true", "doesn't stop"),
            (pc.LINT, "ruff check --", "ruff check --exit-zero --", "doesn't stop"),
            (pc.LINT, search, "ruff check .", "doesn't stop"),
            (pc.LINT, "set -euo pipefail", "set -uo pipefail", "doesn't stop"),
            (pc.LINT, search, "set +e\n" + search, "hide a finding"),
            (pc.LINT, search, "exit 0\n" + search, "hide a finding"),
            (pc.LINT, search, "trap 'exit 0' EXIT\n" + search, "hide a finding"),
            ("ruff.toml", ', "S"]', "]", "rules differ"),
            ("ruff.toml", '"S607"', '"S607", "S602"', "rules differ"),
            ("ruff.toml", '= ["S101"]', '= ["S"]', "rules differ"),
            ("ruff.toml", "[lint]", 'exclude = ["tools"]\n[lint]', "rules differ"),
            (code, "import", f"import os  {off}\nimport", "must read"),
            (code, "import", f"import os  {off}: some text\nimport", "must read"),
            (code, "import", f"import os  {off.upper()}\nimport", "must read"),
            (code, "import", f"import os  {off}: S108\nimport", "without a reason"),
            (code, "import", f"import os  {off}: F401, S108 - ok\nimport", "must read"),
            *((code, "import", f"import os  {off}{codes} - never opened\nimport", "must read")
              for codes in (": F401S108", ": F401,,S108", ": F401 S108", ":S108", " : S108", ": s108")),
            (code, "import", "# " + "ruff: noqa: S108\nimport", "more than one line"),
            (code, "import", "# " + "flake8: noqa\nimport", "more than one line"),
        ]
        for name, old, new, problem in cases:
            with self.subTest(file=name, new=new):
                self.assert_found(pc.secure_coding, name, old, new, problem)

    def test_a_reason_or_another_rule_is_accepted(self):
        off = "x = 1  # " + "noqa"
        self.assertEqual([], pc.suppressed_findings("a.py", f"{off}: S108 - never opened\n{off}: E402\n"))

    @unittest.skipUnless(shutil.which("ruff"), "ruff isn't installed")
    def test_the_search_finds_a_mistake_in_a_place_that_ruff_leaves_out(self):
        search = f"set -euo pipefail\n{pc.SEARCH}"
        subprocess.run(["git", "add", "-A"], cwd=self.root, check=True)
        for ignore in (".gitignore", ".ignore", ".git/info/exclude"):
            (self.root / ignore).write_text("*.py\n", encoding="utf-8")
        self.assertEqual(0, subprocess.run(["bash", "-c", search], cwd=self.root, capture_output=True).returncode)
        for name in ("tools/zz.py", ".hidden/a.py", "tools/build/a.py", ".agents/skills/x/venv/a.py"):
            with self.subTest(file=name):
                path = self.root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("import os\nos.system('ls ' + input())\n", encoding="utf-8")
                subprocess.run(["git", "add", "-f", name], cwd=self.root, check=True)
                result = subprocess.run(["bash", "-c", search], cwd=self.root, capture_output=True, text=True)
                self.assertNotEqual(0, result.returncode)
                self.assertIn("S605", result.stdout)
                subprocess.run(["git", "rm", "-qf", name], cwd=self.root, check=True)

    def test_a_second_rule_file_or_no_code_fails(self):
        for name in ("tools/ruff.toml", "pyproject.toml", "tools/.ruff.toml"):
            with self.subTest(file=name):
                (self.root / name).write_text("[lint]\n", encoding="utf-8")
                self.assertTrue(any("more than one place" in line for line in pc.secure_coding(self.root)))
                (self.root / name).unlink()
        for name in pc.tracked(self.root, "*.py"):
            (self.root / name).unlink()
        self.assertIn("no Python code found", pc.secure_coding(self.root))
        for name in ("ruff.toml", pc.LINT):
            (self.root / name).unlink()
            self.assertIn("couldn't finish", pc.run(pc.secure_coding, self.root)[0])
        (self.root / pc.CHECKS).unlink()
        self.assertEqual([f"{pc.CHECKS} is missing"], pc.secure_coding(self.root))

    def test_a_command_after_the_decision_fails(self):
        with (self.root / pc.CHECKS).open("a", encoding="utf-8") as file:
            file.write("          echo done\n")
        self.assertTrue(any("follows the decision" in line for line in pc.required_tests(self.root)))

    def test_a_new_job_or_suite_must_be_added(self):
        self.assert_found(pc.required_tests, pc.CHECKS, "\n  qa:\n", "\n  extra:\n    name: Extra\n\n  qa:\n", "every job")
        (self.root / "new").mkdir()
        (self.root / "new/test_new.py").touch()
        self.assertEqual(2, sum("Python tests in new don't run" in line for line in pc.required_tests(self.root)))

    def test_missing_files_fail(self):
        for name in pc.tracked(self.root, "*requirements*.txt", "*package-lock.json"):
            (self.root / name).unlink()
        found = pc.pinned_supply_chain(self.root)
        self.assertIn("no Python requirements file found", found)
        self.assertTrue(any("found: none" in line for line in found), found)
        for name in pc.tracked(self.root, "test_*.py", "**/test_*.py", "*_test.rego"):
            (self.root / name).unlink()
        found = pc.required_tests(self.root)
        self.assertIn("no Python test suite found", found)
        self.assertIn("no Rego test suite found", found)
        (self.root / pc.VERIFY_ALL).unlink()
        self.assertIn("couldn't finish", pc.run(pc.required_tests, self.root)[0])
        (self.root / pc.CHECKS).unlink()
        self.assertEqual([f"{pc.CHECKS} is missing"], pc.required_tests(self.root))
        self.assertEqual([f"{pc.CHECKS} is missing"], pc.pinned_supply_chain(self.root))

    def test_an_empty_requirements_file_fails(self):
        (self.root / DEV).write_text("# nothing\n", encoding="utf-8")
        self.assertIn(f"{DEV}: no requirements found", pc.pinned_supply_chain(self.root))

    def test_the_exit_code_shows_the_result(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(0, pc.main(self.root))
            (self.root / DEV).write_bytes(b"\xff")
            self.assertEqual(1, pc.main(self.root))
            shutil.rmtree(self.root / ".github")
            self.assertEqual(1, pc.main(self.root))
        self.assertEqual(5, output.getvalue().count("FAIL"))


class SearchTests(unittest.TestCase):
    def test_suite_search_finds_a_missing_suite(self):
        line = "python3 -B -m unittest discover -s {} -p 'test_*.py'\n"
        self.assertEqual({"b"}, pc.python_suites_missing(line.format("a") + "# " + line.format("b"), {"a", "b"}))
        self.assertEqual({"c"}, pc.rego_suites_missing("opa test a/ \\\n  b/x_test.rego \\\n  -v\n# opa test c\n", {"a", "b", "c"}))

    def test_pin_search_finds_a_floating_version(self):
        self.assertEqual([], pc.unpinned_actions(f"uses: actions/checkout@{SHA} # v7.0.1"))
        for use in ("uses: actions/checkout@v7", f"uses: actions/checkout@{SHA}", "uses: docker://alpine", "'uses' : a/b@main"):
            with self.subTest(use=use):
                self.assertEqual(1, len(pc.unpinned_actions(use)))
        self.assertEqual([], pc.unpinned_installs('"$V/bin/pip" install --quiet -r requirements.txt\nnpm ci --ignore-scripts\n# npx x'))
        self.assertEqual([], pc.unpinned_installs("name: Install pip and npm packages\nnpm audit --ignore-scripts"))
        for line in ("pip install ruff", '"$V/bin/pip" install --quiet regex', "pip3 install \\\n  ruff", "npm install x", "npm add x", "npm --global install x", "npm ci", "yarn add x", "pip --quiet install ruff",
                     "pip install -r a.txt ruff", "npx x", "sudo apt-get install -y jq", "docker run alpine", "go install x@latest"):
            with self.subTest(line=line):
                self.assertEqual(1, len(pc.unpinned_installs(line)))

    def test_a_download_address_needs_a_full_version(self):
        env = 'X_VERSION: "1.2"\n'
        for part, count in (("v1.2.3", 0), ("${X_VERSION}", 0), ("v${X_VERSION}", 0), ("v1", 1), ("latest", 1), ("main", 1),
                            ("${OTHER_VERSION}", 1), ("$(date)", 1)):
            with self.subTest(part=part):
                self.assertEqual(count, len(pc.floating_versions(f"{env}curl https://example.com/{part}/x -o x")))
        self.assertEqual(1, len(pc.floating_versions(env + 'curl "$url" -o x')))
        self.assertEqual(1, len(pc.floating_versions(env + "curl https://example.com/tool-v1.2.3 -o x")))

    def test_download_search_needs_a_checksum_test_of_the_same_file(self):
        # The digest must be stored in the repository, not just named.
        good = ('SUM_SHA256="' + "a" * 64 + '"\n'
                'curl -L \\\n  "https://example.com/${a}" -o "$a"\n'
                'printf \'%s  %s\\n\' "$SUM_SHA256" "$a" | sha256sum --check\n')
        self.assertEqual([], pc.unverified_downloads(good))
        bad = {
            "no output file": "curl https://example.com/x | sh\n",
            "another file": good.replace('"$SUM_SHA256" "$a"', '"$SUM_SHA256" "$ab"'),
            "digest not stored": good.replace("SUM_SHA256=", "OTHER_SHA256="),
            "commented-out test": good.replace("printf", "# printf"),
            "ignored result": good.replace("--check", "--check || echo"),
            "test in another step": good.replace("printf", "- name: Next\n  run: printf"),
            "test before the download": "sha256sum --check x.sha256\ncurl https://example.com/x -o x\n",
            "a tool named like a checksum list": "curl https://example.com/x -o tool.sha256\nchmod +x tool.sha256\n",
            "use before the test": good.replace("printf", "chmod +x $a\nprintf"),
            "Python": "python3 -c 'import urllib.request as u; u.urlretrieve(\"https://example.com/x\", \"x\")'\n",
            "wget": "wget https://example.com/x\n",
        }
        for label, text in bad.items():
            with self.subTest(case=label):
                self.assertEqual(1, len(pc.unverified_downloads(text)))


if __name__ == "__main__":
    unittest.main()
