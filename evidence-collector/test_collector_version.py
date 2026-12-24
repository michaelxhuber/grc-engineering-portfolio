"""Which version wrote a register, and how many items each check looked at."""
import ast
import contextlib
import io
import json
import os
import py_compile
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import check_scope
import collect
import collector_version
import oscal
from synthetic_host import SyntheticHost


def git(folder, *args):
    subprocess.run(["git", "-C", str(folder), "-c", "user.name=Example", "-c", "user.email=example@example.org",
                    "-c", "commit.gpgsign=false", *args], check=True, capture_output=True)


class VersionTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.top = Path(tmp.name)
        self.folder = self.top / "evidence-collector"
        self.folder.mkdir()
        for name in ("collect.py", "oscal.py", "collector_version.py", "test_oscal.py"):
            shutil.copy(collector_version.HERE / name, self.folder)

    def commit(self):
        git(self.top, "init", "-q")
        git(self.top, "add", ".")
        git(self.top, "commit", "-q", "-m", "Example")

    def changed(self):
        return collector_version.version(self.folder)["changed_files"]

    def test_clean_copy_names_its_commit(self):
        self.commit()
        found = collector_version.version(self.folder)
        head = subprocess.run(["git", "-C", str(self.top), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
        self.assertEqual((found["commit"], found["changed_files"]), (head.stdout.strip(), []))

    def test_every_kind_of_change_is_named(self):
        self.commit()
        before = collector_version.version(self.folder)["sha256"]
        (self.folder / "test_oscal.py").write_text("")  # a test never runs on a real system
        self.assertEqual((self.changed(), collector_version.version(self.folder)["sha256"]), ([], before))
        (self.folder / "json.py").write_text("")  # would be imported instead of the module of Python
        self.assertEqual(self.changed(), ["json.py"])
        (self.folder / "json.py").unlink()
        (self.folder / "oscal.py").unlink()
        self.assertEqual(self.changed(), ["oscal.py"])
        self.assertNotEqual(collector_version.version(self.folder)["sha256"], before)

    def test_a_module_that_python_would_load_instead_is_named(self):
        self.commit()
        before = collector_version.version(self.folder)["sha256"]
        (self.folder / "sample").mkdir()
        (self.folder / "sample" / "notes.py").write_text("")  # no package, so Python takes the file of the same name
        (self.folder / "__pycache__").mkdir()
        (self.folder / "__pycache__" / "oscal.cpython-313.pyc").write_text("")
        self.assertEqual(self.changed(), [])
        for name in ("oscal/__init__.py", "json/__init__.pyc", "oscal.abi3.so", "oscal.cpython-313-x86_64-linux-gnu.so", "csv.pyc"):
            with self.subTest(name):
                path = self.folder / name
                path.parent.mkdir(exist_ok=True)
                path.write_text("")
                self.assertEqual(self.changed(), [name])
                self.assertNotEqual(collector_version.version(self.folder)["sha256"], before)
                path.unlink()

    def test_every_import_is_from_python_or_from_this_folder(self):
        """A module from anywhere else would run without being a part of the version."""
        known = {path.stem for path in collector_version.HERE.glob("*.py")} | set(sys.stdlib_module_names)
        for name in collector_version.program_files(collector_version.HERE):
            path = collector_version.HERE / name
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                names = [alias.name for alias in node.names] if isinstance(node, ast.Import) else [node.module] if isinstance(node, ast.ImportFrom) and not node.level else []
                self.assertLessEqual({name.split(".")[0] for name in names}, known, path.name)

    def test_a_changed_compiled_copy_never_runs(self):
        for path in collector_version.HERE.glob("*.py"):
            shutil.copy(path, self.folder)
        source = self.folder / "known_exploited.py"
        good = source.read_bytes()
        when = source.stat()
        source.write_bytes(good + b"\nprint('CHANGED COPY')\n")
        copy = self.folder / "__pycache__" / f"known_exploited.{sys.implementation.cache_tag}.pyc"
        copy.parent.mkdir()
        py_compile.compile(str(source), str(copy), invalidation_mode=py_compile.PycInvalidationMode.UNCHECKED_HASH)  # Python never compares it
        source.write_bytes(good)
        os.utime(source, ns=(when.st_atime_ns, when.st_mtime_ns))
        for program in ("collect", "evidence_copy"):
            with self.subTest(program):
                done = subprocess.run([sys.executable, "-c", f"import runpy; runpy.run_path('{program}.py')"], cwd=self.folder, capture_output=True, text=True, timeout=60, check=True)  # noqa: S603 - runs only this repository's own code
                self.assertNotIn("CHANGED COPY", done.stdout)
        done = subprocess.run([sys.executable, "-B", "-c", "import known_exploited"], cwd=self.folder, capture_output=True, text=True, timeout=60, check=True)
        self.assertIn("CHANGED COPY", done.stdout)  # without that setting, it would have run
        self.assertEqual([copy.name], [path.name for path in (self.folder / "__pycache__").iterdir()])  # and writes none

    def test_a_committed_package_belongs_to_the_program(self):
        (self.folder / "parts").mkdir()
        (self.folder / "parts" / "__init__.py").write_text("")
        (self.folder / "parts" / "one.py").write_text("")
        self.commit()
        self.assertEqual(self.changed(), [])
        (self.folder / "parts" / "one.py").write_text("# changed")
        self.assertEqual(self.changed(), ["parts/one.py"])

    def test_a_change_that_git_was_told_to_ignore_is_named(self):
        self.commit()
        git(self.top, "update-index", "--assume-unchanged", "evidence-collector/collect.py")
        with (self.folder / "collect.py").open("a") as file:
            file.write("# changed\n")
        self.assertEqual(self.changed(), ["collect.py"])

    def test_a_staged_change_is_named(self):
        self.commit()
        (self.folder / "collect.py").write_text("")
        git(self.top, "add", ".")
        self.assertEqual(self.changed(), ["collect.py"])

    def test_copy_without_its_own_history_has_no_commit(self):
        no_commit = {"commit": None, "changed_files": None}
        self.assertLessEqual(no_commit.items(), collector_version.version(self.folder).items())
        (self.top / "other.txt").write_text("")
        git(self.top, "init", "-q")
        git(self.top, "add", "other.txt")
        git(self.top, "commit", "-q", "-m", "Example")  # the folder lies in a repository that doesn't know it
        self.assertLessEqual(no_commit.items(), collector_version.version(self.folder).items())
        with patch.object(subprocess, "run", side_effect=FileNotFoundError):
            self.assertLessEqual(no_commit.items(), collector_version.version(self.folder).items())

    def test_git_settings_cannot_point_to_another_repository(self):
        self.commit()
        with patch.dict("os.environ", {"GIT_DIR": str(self.top / "elsewhere")}):
            self.assertEqual(self.changed(), [])

    def test_hash_equals_the_one_of_sha256sum(self):
        names = [name for name in sorted(path.name for path in self.folder.glob("*.py")) if not name.startswith("test_")]
        listing = subprocess.run(["sha256sum", *names], cwd=self.folder, capture_output=True, check=True).stdout
        self.assertEqual(collector_version.version(self.folder)["sha256"], collector_version.hashlib.sha256(listing).hexdigest())

    def compare(self, register):
        path = self.top / "register.json"
        path.write_text(register if isinstance(register, str) else json.dumps(register))
        out = io.StringIO()
        with contextlib.redirect_stdout(out), \
                patch.object(collector_version, "version", lambda version=collector_version.version: version(self.folder)):
            code = collector_version.main(["--register", str(path)])
        return code, out.getvalue()

    def test_compare_with_a_register(self):
        self.commit()
        version = collector_version.version(self.folder)
        self.assertEqual(self.compare({"collector": version})[0], 0)
        code, text = self.compare({"collector": {**version, "sha256": "0" * 64}})
        self.assertEqual((code, "DIFFERENT" in text), (1, True))
        for damaged in ("", "[]", "{}", {"collector": None}, {"collector": {"commit": None}}, {"collector": {**version, "sha256": None}}):
            self.assertEqual(self.compare(damaged)[0], 2, damaged)

    def test_the_same_change_on_both_sides_is_no_proof(self):
        self.commit()
        (self.folder / "collect.py").write_text("")
        code, text = self.compare({"collector": collector_version.version(self.folder)})
        self.assertEqual((code, "SAME" in text), (1, False))


class RegisterTests(unittest.TestCase):
    def test_every_check_names_its_items_and_their_source(self):
        self.assertEqual(set(check_scope.SCOPE), {control[0] for control in collect.CONTROLS})
        with SyntheticHost():
            register = collect.collect()
            page = collect.markdown(register)
        for row in register["controls"]:
            with self.subTest(row["control"]):
                self.assertGreater(row["looked_at"]["items"], 0)
                self.assertTrue(row["list_from"] and row["not_in_list"])
                self.assertIn(f"| {row['control']} | {row['looked_at']['items']} ", page)
        self.assertIn("no file differs from it", page)

    def test_a_check_without_evidence_names_no_number(self):
        with SyntheticHost() as host:
            host.remove_file("backup.json")
            host.break_command(("ss", "-ltnH"), RuntimeError("example"))
            rows = {row["control"]: row for row in collect.collect()["controls"]}
        for control in ("A.8.13", "A.8.20"):
            self.assertEqual((rows[control]["status"], rows[control]["looked_at"]), ("fail", None))
        self.assertIsNotNone(rows["A.8.24"]["looked_at"])

    def test_oscal_names_version_and_items(self):
        with SyntheticHost():
            register = collect.collect()
        register["collector"]["changed_files"] = ["collect.py"]
        result = oscal.build_assessment_results(register)["assessment-results"]["results"][0]
        platform = result["local-definitions"]["assessment-assets"]["assessment-platforms"][0]
        props = {prop["name"]: prop["value"] for prop in platform["props"]}
        self.assertEqual((props["collector-commit"], props["collector-changed-files"]), ("1" * 40, "1"))
        self.assertEqual(props["collector-sha256"], "2" * 64)
        for observation in result["observations"]:
            self.assertIn("items-checked", {prop["name"] for prop in observation["props"]})
            self.assertIn("Not in the list:", observation["remarks"])

    def test_readable_version(self):
        text = collector_version.text
        self.assertIn("not recorded", text(None))
        self.assertIn("unknown", text({"commit": None, "changed_files": None, "sha256": "a" * 64}))
        self.assertIn("**1 changed file**: collect.py", text({"commit": "b" * 40, "changed_files": ["collect.py"], "sha256": "a" * 64}))


if __name__ == "__main__":
    unittest.main()
