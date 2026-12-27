"""The licence check accepts only what the approved list names. Every package here is invented."""
from __future__ import annotations

import contextlib
import hashlib
import importlib.metadata
import importlib.util
import io
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import licence_check as lc

OK = "License-Expression: MIT\n"
LOCK = "lab/package-lock.json"


class ExpressionTests(unittest.TestCase):
    def test_each_side_of_and_but_one_side_of_or(self):
        for expression, expected in {
            "MIT": True, "GPL-3.0-only": False, "MIT AND ISC": True, "MIT AND GPL-3.0-only": False,
            "GPL-3.0-only AND MIT": False, "GPL-3.0-only OR MIT": True, "MIT OR GPL-3.0-only": True,
            "GPL-3.0-only OR AGPL-3.0-only": False, "MIT OR ISC AND GPL-3.0-only": True,
            "(MIT OR ISC) AND GPL-3.0-only": False, "GPL-3.0-only AND (MIT OR ISC)": False, "(MIT)": True, "mit": False,
            "MIT and GPL-3.0-only": False,
        }.items():
            with self.subTest(expression=expression):
                self.assertEqual(expected, lc.allowed(expression, {"MIT", "ISC"}))

    def test_unreadable_expressions_are_errors(self):
        for expression in ("", "()", "MIT OR", "AND MIT", "(MIT", "MIT)", "MIT ISC", "MIT WITH exception", "MIT, ISC", "see LICENSE"):
            with self.subTest(expression=expression), self.assertRaises(ValueError):
                lc.allowed(expression, {"MIT", "ISC", "see", "MIT,"})


class PackageTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write("tools/approved-licences.json", (lc.ROOT / lc.APPROVED).read_text(encoding="utf-8"))
        self.write("requirements.txt", "# comment\nExample_Tool==1.0  # why\n")
        self.lock({"": {"name": "lab"}, "node_modules/a": {"license": "MIT"}, "node_modules/a/node_modules/@b/c": {"license": "ISC"}})
        self.package("example-tool", OK)

    def write(self, name, text):
        (self.root / name).parent.mkdir(parents=True, exist_ok=True)
        (self.root / name).write_text(text, encoding="utf-8")
        subprocess.run(["git", "add", name], cwd=self.root, check=True)

    def lock(self, packages):
        self.write(LOCK, json.dumps({"packages": packages}))

    def package(self, name, fields, version="1.0"):
        folder = self.root / "site" / f"{name.replace('-', '_')}-{version}.dist-info"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "METADATA").write_text(f"Metadata-Version: 2.4\nName: {name}\nVersion: {version}\n{fields}", encoding="utf-8")

    def check(self):
        return lc.check(self.root, list(importlib.metadata.distributions(path=[str(self.root / "site")])))

    def assert_found(self, *parts):
        problems = self.check()[1]
        self.assertEqual(len(parts), len(problems), problems)
        for part, problem in zip(parts, problems, strict=True):
            self.assertIn(part, problem)

    def test_approved_packages_pass(self):
        self.assertEqual(("1 Python and 2 npm packages", []), self.check())

    def test_each_way_to_name_a_licence(self):
        mit, gpl = ("Classifier: License :: OSI Approved :: " + name + "\n" for name in ("MIT License", "GNU General Public License v3 (GPLv3)"))
        family = "Classifier: License :: OSI Approved :: BSD License\n"
        for fields, problem in (
            ("License: MIT\n", None),
            ("License: MIT License\n        Copyright (c) somebody\n" + mit, "can't read the licence: MIT License ..."),
            ("License: MIT\n        AND GPL-3.0-only\n" + mit, "not approved: MIT"),
            (family, "can't read"),  # a family has several licences
            ("License: MIT\n" + family, None),
            (mit, None),
            ("License: GPL-3.0-only\n" + OK, None),  # the expression replaces the old fields
            ("", "no licence found"),
            ("License-Expression: GPL-3.0-only\n" + mit, "not approved: GPL-3.0-only"),
            ("License: GPL-3.0-only\n" + mit, "not approved: GPL-3.0-only"),
            ("License: MIT\n" + gpl, "can't read"),
            (mit + gpl, "can't read"),
            ("License: Dual License\n", "can't read"),
            ("License: Proprietary\n", "not approved: Proprietary"),
        ):
            with self.subTest(fields=fields):
                self.package("example-tool", fields)
                self.assert_found(*([problem] if problem else []))

    def test_a_review_counts_for_one_text(self):
        def install(text, fields=""):
            self.package("example-tool", "Classifier: License :: OSI Approved :: BSD License\n" + fields)
            folder = self.root / "site/example_tool-1.0.dist-info"
            (folder / "LICENSE").write_text(text, encoding="utf-8")
            (folder / "RECORD").write_text("example_tool-1.0.dist-info/LICENSE,,\nLICENSE,,\n", encoding="utf-8")

        rules = json.loads((self.root / lc.APPROVED).read_text(encoding="utf-8"))
        rules["reviewed"] = {"example-tool": {"licence": "BSD-3-Clause", "sha256": hashlib.sha256(b"BSD text").hexdigest()}}
        self.write(lc.APPROVED, json.dumps(rules))
        for text, fields, problem in (
            ("BSD text", "", None), ("BSD text", "License: BSD\n        text\n", None), ("Another text", "", "can't read"), ("", "", "can't read"),
            ("BSD text", "License-Expression: GPL-3.0-only\n", "not approved: GPL-3.0-only"),
            ("BSD text", "License: GPL-3.0-only\n", "not approved: GPL-3.0-only"),
        ):
            with self.subTest(text=text, fields=fields):
                install(text, fields)
                self.assert_found(*([problem] if problem else []))
        rules["reviewed"]["example-tool"]["licence"] = "GPL-3.0-only"
        self.write(lc.APPROVED, json.dumps(rules))
        install("BSD text")
        self.assert_found("not approved: GPL-3.0-only")

    def test_every_installed_package_counts(self):
        self.package("dependency", "License-Expression: AGPL-3.0-only\n")
        self.assert_found("dependency: not approved")

    def test_a_package_that_is_not_installed_is_unknown(self):
        self.write("new/requirements-x.txt", "other==2.0\n")
        self.assert_found("other==2.0: not installed")
        self.package("other", OK)  # 1.0, not 2.0
        self.assert_found("other==2.0: not installed")

    def test_a_lock_file_with_checksums_is_read_in_full(self):
        sums = " \\\n    --hash=sha256:".join(["", "a" * 64, "b" * 64])
        self.write("requirements.txt", f"--only-binary :all:\n--no-binary x\n\nexample-tool==1.0{sums}\n    # via x\nother==2.0{sums}\n")
        self.assert_found("other==2.0: not installed")
        self.package("other", OK, version="2.0")
        self.assertEqual([], self.check()[1])
        for line in ("example-tool==1.0 --hash=md5:aa", 'example-tool==1.0; python_version < "3"', "-r other.txt"):
            with self.subTest(line=line):
                self.write("requirements.txt", line + "\n")
                self.assert_found(f"{line}: not installed")

    def test_a_dependency_that_applies_here_must_be_installed(self):
        if importlib.util.find_spec("pip") is None:
            self.skipTest("this Python has no pip")
        always, never = 'python_version >= "3"', 'python_version < "3"'
        for need, extra, complete in (
            ("example-tool", "", True),
            (f"missing; {never}", "", True),
            ('missing; extra == "more"', "", True),
            ("missing>=2", "", False),
            (f"missing; {always}", "", False),
            (f"example-tool; {always}", "", True),
            ("example-tool>=2", "", False),
            ('missing; extra == "more"', "[more]", False),
        ):
            with self.subTest(need=need, extra=extra), patch.dict(os.environ, {"PYTHONPATH": str(self.root / "site")}):
                self.package("other", OK + f"Provides-Extra: more\nRequires-Dist: {need}\n")
                self.package("top", OK + f"Requires-Dist: other{extra}\n")
                self.write("requirements.txt", "top==1.0\n")
                found = lc.incomplete(self.root)
                self.assertEqual(complete, not found, found)
        with patch.object(lc, "incomplete", return_value=["not every dependency"]):
            self.assertIn("not every dependency", lc.check(self.root)[1])

    def test_a_failed_pip_is_a_problem(self):
        for code, out in ((1, ""), (0, "Would install x-1.0")):
            answer = subprocess.CompletedProcess([], code, out, "")
            with self.subTest(code=code), patch.object(lc, "tracked", return_value=[]), \
                    patch.object(lc.subprocess, "run", return_value=answer):
                self.assertTrue(lc.incomplete(self.root))

    def test_npm_packages_need_an_approved_licence(self):
        for entry, problem in (({"license": "GPL-3.0-only"}, "not approved"), ({}, "no licence found"), ({"license": ""}, "no licence found"),
                               ({"license": {"type": "MIT"}}, "no licence found"), ({"license": "SEE LICENSE IN x"}, "can't read")):
            with self.subTest(entry=entry):
                self.lock({"": {}, "node_modules/@a/b": entry})
                self.assert_found("@a/b: " + problem)

    def test_nothing_to_check_is_a_problem(self):
        self.lock({"": {"license": "MIT"}})
        self.write("requirements.txt", "# none\n")
        self.assert_found("no Python requirements found", "no npm packages found")

    def test_the_exit_code_shows_the_result(self):
        for problems, expected in (([], 0), (["x: no licence found"], 1)):
            with patch.object(lc, "check", return_value=("1 Python", problems)), contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(expected, lc.main())
                self.assertEqual(not problems, output.getvalue().startswith("PASS"))


class RepositoryTests(unittest.TestCase):
    def test_ci_checks_every_requirements_file(self):
        # The dependency audit has the same rule for its own command.
        text = (lc.ROOT / ".github/workflows/checks.yml").read_text(encoding="utf-8")
        pip = '          "$RUNNER_TEMP/licences/bin/pip" install --quiet --require-hashes'
        step = text.split(pip, 1)[1].split("\n")
        # The last file has the package that pip builds, so its setting must not be replaced by another file.
        *others, last = lc.tracked(lc.ROOT, "*requirements*.txt")
        self.assertEqual(["".join(f" -r {name}" for name in others), f"{pip} --no-build-isolation -r {last}",
                          '          "$RUNNER_TEMP/licences/bin/python" -B tools/licence_check.py'], step[:3])

    def test_npm_licences_are_approved(self):
        rules = json.loads((lc.ROOT / lc.APPROVED).read_text(encoding="utf-8"))
        self.assertEqual([], lc.npm_problems(lc.ROOT, rules)[1])

    def test_every_other_name_stands_for_approved_licences(self):
        rules = json.loads((lc.ROOT / lc.APPROVED).read_text(encoding="utf-8"))
        for name, expression in rules["names"].items():
            with self.subTest(name=name):
                self.assertTrue(lc.allowed(expression, set(rules["approved"])))


if __name__ == "__main__":
    unittest.main()
