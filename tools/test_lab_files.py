"""Tests for tracked JSON/CSV data files and repository shell scripts."""
import csv
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGINEERING = ROOT / "engineering"


def tracked(*patterns):
    names = subprocess.check_output(["git", "ls-files", "-z", *patterns], cwd=ROOT, text=True).split("\0")
    return [ROOT / name for name in names if name and (ROOT / name).is_file()]


def stub(path, text):
    path.write_text("#!/bin/sh\n" + text)
    path.chmod(0o755)
    return path


class DataFileTests(unittest.TestCase):
    def test_json_files_are_valid(self):
        files = tracked("*.json")
        self.assertGreater(len(files), 20)
        for path in files:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                json.loads(path.read_text(encoding="utf-8"))

    def test_csv_rows_have_as_many_values_as_the_header(self):
        files = tracked("*.csv")
        self.assertGreater(len(files), 10)
        for path in files:
            with self.subTest(file=path.relative_to(ROOT).as_posix()), path.open(newline="", encoding="utf-8") as handle:
                rows = list(csv.reader(handle))
                self.assertEqual({len(rows[0])}, {len(row) for row in rows if row})


class ScriptTests(unittest.TestCase):
    def test_teardown_uses_its_default_region_without_an_aws_configuration(self):
        with tempfile.TemporaryDirectory() as tmp:
            script = Path(tmp) / "monitoring/teardown.sh"
            script.parent.mkdir()
            shutil.copyfile(ENGINEERING / "compliance-pipeline/monitoring/teardown.sh", script)
            log = Path(tmp) / "log"
            stub(Path(tmp) / "aws", f'echo "$*" >> "{log}"\n[ "$1" != configure ] || exit 1\n')
            env = {k: v for k, v in os.environ.items() if k != "AWS_REGION"}
            subprocess.run(["bash", str(script)], env={**env, "PATH": f"{tmp}:{env['PATH']}"}, capture_output=True)
            self.assertIn("get-enabled-standards --region eu-central-1", log.read_text())


if __name__ == "__main__":
    unittest.main()
