"""Typing mistakes in settings, and runs that stop in the middle."""
import io
import json
import os
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path
from unittest import mock

import collect
import oscal
from evidence_records import write_whole
from synthetic_host import SyntheticHost

HERE = Path(__file__).resolve().parent


class Settings(unittest.TestCase):
    def test_a_wrong_number_stops_the_run_and_names_the_setting(self):
        for value in ("24h", "", "85%", "nan", "inf", "-1", "1,5"):
            with self.subTest(value), mock.patch.dict(os.environ, {"ISMS_BACKUP_MAX_HOURS": value}):
                with self.assertRaisesRegex(SystemExit, "ISMS_BACKUP_MAX_HOURS must be a number"):
                    collect.number("ISMS_BACKUP_MAX_HOURS", "36")
        with mock.patch.dict(os.environ, {"ISMS_BACKUP_MIN_BYTES": "1.5"}), self.assertRaisesRegex(SystemExit, "whole number"):
            collect.number("ISMS_BACKUP_MIN_BYTES", "1", int)

    def test_every_numeric_setting_and_switch_is_checked(self):
        for name in sorted(collect.SETTINGS):
            if name.rsplit("_", 1)[1] in ("DAYS", "HOURS", "MINUTES", "BYTES", "PERCENT", "HISTORY", "OSCAL", "SBOM", "GLOBAL"):
                with self.subTest(name):
                    done = subprocess.run([sys.executable, "-B", "-c", "import collect"], cwd=HERE, env={**os.environ, name: "on"},
                                          capture_output=True, text=True, timeout=60)
                    self.assertEqual((done.returncode, "Traceback" in done.stderr), (1, False), done.stderr)
                    self.assertIn(name, done.stderr)

    def test_the_register_holds_every_limit_but_no_text_setting(self):
        code = "import collect, json; print(json.dumps(collect.LIMITS))"
        done = subprocess.run([sys.executable, "-B", "-c", code], cwd=HERE, capture_output=True, text=True, timeout=60,  # noqa: S603 - runs only this repository's own code
                              env={**os.environ, "ISMS_BACKUP_MAX_HOURS": "999", "ISMS_HISTORY": "0", "ISMS_BACKUP_DIR": "/secret/place"})
        limits = json.loads(done.stdout)
        self.assertEqual((999, False), (limits["ISMS_BACKUP_MAX_HOURS"], limits["ISMS_HISTORY"]))
        self.assertTrue(all(type(value) in (int, float, bool) for value in limits.values()))
        with SyntheticHost():
            register = collect.collect()
        self.assertEqual(({**collect.LIMITS, "ISMS_RESTORE_TARGET_MINUTES": 30.0}, "example-host", "invented"), (register["settings"], register["ran_on"], register["data"]))
        self.assertNotIn("example-host", json.dumps(oscal.build_assessment_results(register, register_sha256="0" * 64)))

    def test_the_register_names_the_limits_that_the_checks_use(self):
        """A test host or a patch that changes a limit in one place only would publish a wrong one."""
        source = (HERE / "collect.py").read_text(encoding="utf-8")
        pairs = re.findall(r'^([A-Z_]+) = number\("(ISMS_[A-Z_]+)"', source, re.MULTILINE)
        self.assertGreater(len(pairs), 10)
        with SyntheticHost():
            for constant, setting in pairs:
                self.assertEqual(getattr(collect, constant), collect.LIMITS[setting], constant)

    def test_a_firewall_file_that_cannot_be_read_is_not_a_firewall_that_is_off(self):
        with SyntheticHost() as host:
            (host.dir / "ufw.conf").unlink()
            row = next(row for row in collect.collect()["controls"] if row["control"] == "A.8.20")
        self.assertEqual(("fail", "collection failed: RuntimeError, could not read the firewall settings"), (row["status"], row["detail"]))

    def test_text_from_the_system_cannot_change_the_page(self):
        self.assertEqual("a [31m &lt;script> \\| b", collect.table_cell("a \x1b[31m\n<script>\u202e | b"))

    def test_a_misspelled_setting_is_named(self):
        with mock.patch.dict(os.environ, {"ISMS_BACKUP_STMP": "/x", "ISMS_BACKUP_STAMP": "/y", "ISMS_SOMETHING_ELSE": "1"}):
            self.assertEqual(collect.misspelled_settings(),
                             ["ISMS_BACKUP_STMP isn't a setting and is ignored. Did you mean ISMS_BACKUP_STAMP?"])

    def test_the_run_prints_it(self):
        with SyntheticHost(), mock.patch.dict(os.environ, {"ISMS_BACKUP_STMP": "/x"}), redirect_stderr(io.StringIO()) as shown:
            collect.main([])
        self.assertIn("ISMS_BACKUP_STMP", shown.getvalue())

    def test_a_missing_program_is_named_but_a_missing_file_is_not(self):
        self.assertIn("the program ss isn't installed", collect.reason(FileNotFoundError(2, "No such file", "ss")))
        self.assertEqual(collect.reason(FileNotFoundError(2, "No such file", "/srv/private/name")), "")
        self.assertEqual(collect.reason(subprocess.TimeoutExpired(["/usr/bin/dpkg", "/srv/private"], 120)), ", dpkg took longer than 120 seconds")

    def test_the_reason_holds_only_text_from_the_code(self):
        def shown(function, *args):
            try:
                function(*args)
            except (RuntimeError, ValueError) as exc:
                return collect.reason(exc)
        with mock.patch.object(collect, "run", return_value=mock.Mock(returncode=1, stdout="", stderr="secret-host: denied")):
            self.assertEqual(shown(collect.serve_status), ", could not read service status")
            self.assertEqual(shown(collect.gh_json, ["x"]), "")
        self.assertEqual(shown(int, "secret"), "")
        self.assertEqual(collect.reason(ValueError("could not read service status")), "")


class InterruptedRuns(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "register.json"
        self.path.write_text("old")

    def test_a_failed_write_leaves_the_old_file_and_nothing_else(self):
        for step in ("fsync", "replace"):
            with self.subTest(step), mock.patch(f"evidence_records.os.{step}", side_effect=OSError("disk full")):
                with self.assertRaises(OSError):
                    write_whole(self.path, "new")
            self.assertEqual((self.path.read_text(), os.listdir(self.path.parent)), ("old", ["register.json"]))

    def test_permissions_and_links_stay(self):
        self.path.chmod(0o640)
        link = self.path.with_name("link")
        link.symlink_to(self.path)
        write_whole(link, "new")
        self.assertTrue(link.is_symlink())
        self.assertEqual((self.path.read_text(), stat.S_IMODE(self.path.stat().st_mode)), ("new", 0o640))
        mask = os.umask(0o022)
        self.addCleanup(os.umask, mask)
        write_whole(self.path.with_name("other"), b"x")
        self.assertEqual(stat.S_IMODE(self.path.with_name("other").stat().st_mode), 0o644)

    def test_every_file_of_a_run_is_replaced_in_one_step(self):
        """A plain write can leave half a file, so no output may use one."""
        with SyntheticHost() as host:
            state = host.dir / "state"
            collect.main([])
            before = {p.name: p.stat().st_ino for p in state.iterdir() if p.is_file() and p.name != "history.log"}
            collect.main([])
            kept = [name for name, inode in before.items() if (state / name).stat().st_ino == inode]
        self.assertGreater(len(before), 4)
        self.assertEqual(kept, ["integrity-cache.json"])  # its result is reused for a day

    def test_half_a_history_line_doesnt_swallow_the_next_run(self):
        with SyntheticHost() as host:
            history = host.dir / "state" / "history.log"
            history.parent.mkdir(exist_ok=True)
            history.write_text("2026-01-14T03:35:00+00:00 A.8.5=pass\n2026-01-15T03:3")
            collect.main([])
            runs = collect.read_history()
            self.assertEqual([when for when, _ in runs][1:], [collect.NOW])
            self.assertEqual(runs[-1][1], {r["control"]: r["status"] for r in json.loads((host.dir / "state/evidence-register.json").read_text())["controls"]})
            collect.main([])
            self.assertEqual(history.read_text().count("\n"), 4)


if __name__ == "__main__":
    unittest.main()
