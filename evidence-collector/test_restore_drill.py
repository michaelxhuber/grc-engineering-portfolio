"""A.8.13: a backup counts as restorable only after a drill that found usable data on another machine."""
import contextlib
import io
import json
import os
import shutil
import signal
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import collect
import restore_drill
from synthetic_host import NOW, SyntheticHost, ago

HERE = Path(__file__).resolve().parent
PLAN = {"schema": 1, "max_backup_age_hours": 36, "max_restore_bytes": 1_000_000, "min_files": 3,
        "files": ["/srv/notes/index.md"], "databases": [{"path": "/tmp/stage-*/app.sqlite3", "table": "orders", "min_rows": 2}]}  # noqa: S108 - invented path inside a snapshot


def example_data(folder):
    """Invented files and a small database."""
    for name, text in (("srv/notes/index.md", "# Example\n"), ("srv/notes/empty.md", ""), ("srv/notes/a b.md", "x" * 5000)):
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    path = folder / "tmp/stage-x1/app.sqlite3"
    path.parent.mkdir(parents=True)
    with contextlib.closing(sqlite3.connect(path)) as connection:
        connection.execute("CREATE TABLE orders (id INTEGER UNIQUE)")
        connection.executemany("INSERT INTO orders VALUES (?)", [(1,), (2,)])
        connection.execute("CREATE VIEW \"2Orders\" AS SELECT id FROM orders")
        connection.execute("CREATE VIEW \"_orders_2026\" AS SELECT id FROM orders")
        connection.execute("CREATE VIEW \"select\" AS SELECT id FROM orders")
        connection.commit()


class ExampleRestic:
    """Answers like restic. `damage` changes the restored files before the script looks at them."""

    def __init__(self, source):
        self.source = source
        self.commands = []
        self.options = []
        self.failing = None
        self.damage = None
        self.snapshots = [
            {"time": "2026-01-15T05:00:00.123456789+01:00", "id": "new", "hostname": "example-server"},
            {"time": "2026-01-13T04:00:00.5Z", "id": "old", "hostname": "example-server"}]

    def run(self, cmd, **options):
        assert cmd[:3] == ["restic", "--no-lock", "--cache-dir"], cmd
        name, *rest = cmd[4:]
        self.commands.append(name)
        self.options.append(options)
        if name == self.failing:
            return subprocess.CompletedProcess(cmd, 1, "", "failed")
        answer = ""
        if name == "snapshots":
            answer = json.dumps(self.snapshots)
        elif name == "ls":
            assert rest == ["--json", "new"], rest
            rows = [{"struct_type": "snapshot", "id": "new"}]
            for path in sorted(self.source.rglob("*")):
                row = {"path": f"/{path.relative_to(self.source)}", "type": "dir" if path.is_dir() else "file"}
                if path.is_file() and path.stat().st_size:  # restic leaves out a size of 0
                    row["size"] = path.stat().st_size
                rows.append(row)
            answer = "\n".join(map(json.dumps, rows))
        else:
            assert (name, rest[0], rest[1], rest[3]) == ("restore", "new", "--target", "--verify"), cmd
            shutil.copytree(self.source, rest[2])
            if self.damage:
                self.damage(Path(rest[2]))
        return subprocess.CompletedProcess(cmd, 0, answer, "")


class DrillTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.work = self.dir / "work"
        self.work.mkdir()
        example_data(self.dir / "source")
        self.restic = ExampleRestic(self.dir / "source")
        for number in restore_drill.STOP_SIGNALS:
            self.addCleanup(signal.signal, number, signal.signal(number, signal.SIG_DFL))  # nohup ignores some
        for change in (patch.multiple(collect, NOW=NOW, run=self.restic.run),
                       patch.object(restore_drill.socket, "gethostname", return_value="example-laptop.local")):
            change.start()
            self.addCleanup(change.stop)

    def drill(self, plan=PLAN):
        """Run the script and return (exit code, stamp, everything it printed)."""
        (self.dir / "plan.json").write_text(plan if isinstance(plan, str) else json.dumps(plan), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(out):
            code = restore_drill.main(["--plan", str(self.dir / "plan.json"), "--stamp", str(self.dir / "stamp.json"),
                                       "--work-dir", str(self.work)])
        self.assertEqual([], list(self.work.iterdir()), "restored data stayed behind")
        return code, json.loads((self.dir / "stamp.json").read_text(encoding="utf-8")), out.getvalue()

    def check_failed(self, reason, plan=PLAN):
        code, stamp, printed = self.drill(plan)
        self.assertEqual((1, {"schema", "ok", "generated_at"}), (code, set(stamp)))
        self.assertIs(False, stamp["ok"])
        self.assertIn(reason, printed)

    def test_a_good_drill_passes_and_the_collector_accepts_the_stamp(self):
        code, stamp, printed = self.drill()
        self.assertEqual((0, True, 4, 1, "2026-01-15T05:00:00+01:00"),
                         (code, stamp["ok"], stamp["files"], stamp["databases"], stamp["backup_time"]), printed)
        self.assertEqual(["snapshots", "ls", "restore"], self.restic.commands)
        for private in ("example", "notes", "orders", "sqlite", str(self.dir)):
            self.assertNotIn(private, json.dumps(stamp))
        with SyntheticHost() as host:
            host.write("restore.json", json.dumps(stamp))
            self.assertEqual("pass", host.statuses()["A.8.13"])

    def test_each_failed_command_fails_the_drill(self):
        for name in ("snapshots", "ls", "restore"):
            with self.subTest(name):
                self.restic.failing = name
                self.check_failed(f"restic {name} failed")

    def test_data_that_cannot_be_used_fails(self):
        def change(name, action):
            return lambda target: action(target / name)

        def corrupt(path):  # the rows stay readable, so only the integrity check can see it
            data = bytearray(path.read_bytes())
            data[-1] ^= 3  # the last page is the index
            path.write_bytes(data)
            with contextlib.closing(sqlite3.connect(path)) as connection:
                self.assertEqual((2,), connection.execute("SELECT count(*) FROM orders NOT INDEXED").fetchone())

        def link(path):
            path.unlink()
            path.symlink_to(self.dir / "source/srv/notes/index.md")

        cases = {"missing file": ("1 files are missing", change("srv/notes/a b.md", Path.unlink)),
                 "shorter file": ("1 files are missing", change("srv/notes/a b.md", lambda path: path.write_text("x"))),
                 "link instead of a file": ("1 files are missing", change("srv/notes/index.md", link)),
                 "damaged database": ("app.sqlite3 is damaged", change("tmp/stage-x1/app.sqlite3", corrupt))}
        for label, (reason, damage) in cases.items():
            with self.subTest(label):
                self.restic.damage = damage
                self.check_failed(reason)

    def test_the_backup_must_hold_what_the_plan_names(self):
        database = PLAN["databases"][0]
        for reason, plan in (
                ("missing or empty", {"files": ["/srv/notes/other.md"]}), ("missing or empty", {"files": ["/srv/notes/empty.md"]}),
                ("missing or empty", {"files": ["/srv/notes/*.md"]}), ("only 4 files", {"min_files": 5}),
                ("more than the plan allows", {"max_restore_bytes": 5000}),
                ("only 2 rows", {"databases": [{**database, "min_rows": 3}]}),
                ("no such table", {"databases": [{**database, "table": "other"}]}),
                ("0 files match", {"databases": [{**database, "path": "/other.sqlite3"}]}),
                ("4 files match", {"databases": [{**database, "path": "*"}]})):
            with self.subTest(reason=reason, **plan):
                self.check_failed(reason, {**PLAN, **plan})

    def test_invalid_table_names_are_rejected_before_restic_runs(self):
        database = PLAN["databases"][0]
        for table in ('orders"', "orders;", "order items", "main.orders", "orders\n", "", "ordérs"):
            with self.subTest(table=table):
                plan = {**PLAN, "databases": [database, {**database, "table": table}]}
                self.check_failed("invalid SQLite table name", plan)
                self.assertEqual([], self.restic.commands)

    def test_simple_table_names_are_accepted(self):
        database = PLAN["databases"][0]
        plan = {**PLAN, "databases": [{**database, "table": table} for table in ("2Orders", "_orders_2026", "select")]}
        code, stamp, printed = self.drill(plan)
        self.assertEqual((0, True, 3), (code, stamp["ok"], stamp.get("databases")), printed)

    def test_too_little_disk_space_stops_before_the_restore(self):
        with patch.object(restore_drill.shutil, "disk_usage", return_value=shutil._ntuple_diskusage(9, 9, 100)):
            self.check_failed("not enough free disk space")
        self.assertNotIn("restore", self.restic.commands)

    def test_the_snapshot_must_be_recent_and_from_another_machine(self):
        new, old = self.restic.snapshots
        for reason, rows in (("no snapshot", []), ("too old", [old]),
                             ("too old", [{**new, "time": "2026-01-16T05:00:00Z"}]),
                             ("this machine made the backup", [{**new, "hostname": "Example-Laptop"}])):
            with self.subTest(reason):
                self.restic.snapshots = rows
                self.check_failed(reason)

    def test_an_unusable_plan_fails_before_restic_runs(self):
        database = PLAN["databases"][0]
        for plan in ("{", "[]", json.dumps(PLAN)[:-1] + ', "schema": 1}', *({**PLAN, **change} for change in (
                {"schema": 2}, {"schema": True}, {"extra": 1}, {"min_files": 0}, {"min_files": True}, {"max_backup_age_hours": "36"},
                {"files": "x"}, {"files": [""]}, {"files": [], "databases": []}, {"databases": [{"path": "x"}]},
                {"databases": [{**database, "min_rows": 0}]}, {"databases": [{**database, "table": 1}]}))):
            with self.subTest(plan=plan):
                self.check_failed("Restore drill failed", plan)
        self.assertEqual([], self.restic.commands)

    def test_a_stopped_drill_deletes_the_data_and_leaves_no_old_pass(self):
        remove = shutil.rmtree
        for number in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
            def stopped_again(folder, number=number):
                os.kill(os.getpid(), number)
                remove(folder)

            with self.subTest(number):
                self.restic.damage = None
                self.assertEqual(0, self.drill()[0])
                self.restic.damage = lambda _, number=number: os.kill(os.getpid(), number)
                with self.assertRaises(SystemExit), patch.object(restore_drill.shutil, "rmtree", stopped_again):
                    self.drill()
                self.assertEqual([], list(self.work.iterdir()))
                self.assertIs(False, json.loads((self.dir / "stamp.json").read_text(encoding="utf-8"))["ok"])

    def test_a_closed_terminal_does_not_stop_a_drill_under_nohup(self):
        signal.signal(signal.SIGHUP, signal.SIG_IGN)
        self.restic.damage = lambda _: os.kill(os.getpid(), signal.SIGHUP)
        self.assertEqual(0, self.drill()[0])

    def test_restic_sees_every_machine_asks_nothing_and_keeps_its_files_in_the_folder(self):
        with patch.dict(os.environ, RESTIC_HOST="other-server"):
            self.assertEqual(0, self.drill()[0])
        for options in self.restic.options:
            self.assertNotIn("RESTIC_HOST", options["env"])
            self.assertEqual(self.work, Path(options["env"]["TMPDIR"]).parent)
            self.assertEqual(subprocess.DEVNULL, options["stdin"])

    def test_closed_folders_can_be_checked_and_deleted(self):
        """Root ignores these rights, so only a run as a normal user can find this error."""
        def close(target):
            for name in ("srv/notes", "srv"):
                (target / name).chmod(0)

        self.restic.damage = close
        self.assertEqual(0, self.drill()[0])
        opened = []
        real = restore_drill.open_folders

        def record(folder):
            opened.append(folder.name)
            real(folder)

        def stop_halfway(target):
            close(target)
            raise ValueError("stopped halfway")

        self.restic.damage = stop_halfway
        with patch.object(restore_drill, "open_folders", record):
            self.check_failed("stopped halfway")
        self.assertEqual(1, len(opened))  # as root, the data could be deleted without it

    def test_a_link_in_the_backup_does_not_change_the_folder_behind_it(self):
        outside = self.dir / "outside"
        outside.mkdir()
        outside.chmod(0o755)
        self.restic.damage = lambda target: (target / "srv/link").symlink_to(outside)
        self.assertEqual(0, self.drill()[0])
        self.assertEqual(0o755, outside.stat().st_mode & 0o777)

    def test_data_that_cannot_be_deleted_fails_the_drill(self):
        remove = shutil.rmtree

        def fail(folder):
            remove(folder)
            raise OSError("not deleted")

        with patch.object(restore_drill.shutil, "rmtree", fail):
            self.check_failed("not deleted")


@unittest.skipUnless(shutil.which("restic"), "restic is not installed")
class RealResticTests(unittest.TestCase):
    """The same drill with a real repository of invented files."""

    def test_a_real_backup_and_a_damaged_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp).resolve()
            example_data(folder / "source")
            env = {**os.environ, "RESTIC_REPOSITORY": str(folder / "repo"), "RESTIC_PASSWORD": "example",
                   "RESTIC_CACHE_DIR": str(folder / "cache")}
            for args in (["init"], ["backup", "--host", "example-server", str(folder / "source")]):
                subprocess.run(["restic", *args], env=env, check=True, capture_output=True)
            database = {**PLAN["databases"][0], "path": "*/app.sqlite3"}
            (folder / "plan.json").write_text(json.dumps(
                {**PLAN, "files": ["*/srv/notes/index.md"], "databases": [database]}), encoding="utf-8")
            (folder / "work").mkdir()
            for path in (folder / "repo").rglob("*"):  # like credentials that can only read
                path.chmod(0o500 if path.is_dir() else 0o400)
            before = sorted((str(path), path.stat().st_mtime_ns) for path in (folder / "repo").rglob("*"))

            def drill():
                result = subprocess.run([sys.executable, str(HERE / "restore_drill.py"), "--plan", str(folder / "plan.json"),
                                         "--stamp", str(folder / "stamp.json"), "--work-dir", str(folder / "work")],
                                        env=env, capture_output=True, text=True)
                self.assertEqual([], list((folder / "work").iterdir()))
                return result.returncode, json.loads((folder / "stamp.json").read_text(encoding="utf-8")), result.stderr

            code, stamp, error = drill()
            self.assertEqual((0, True, 4), (code, stamp["ok"], stamp.get("files")), error)
            self.assertEqual(before, sorted((str(path), path.stat().st_mtime_ns) for path in (folder / "repo").rglob("*")))
            for path in (path for path in (folder / "repo" / "data").rglob("*") if path.is_file()):
                path.chmod(0o600)
                data = bytearray(path.read_bytes())
                data[len(data) // 2] ^= 1
                path.write_bytes(data)
            code, stamp, error = drill()
            self.assertEqual((1, False), (code, stamp["ok"]), error)
            for path in (folder / "repo").rglob("*"):
                path.chmod(0o700)


class CollectorTests(unittest.TestCase):
    def status(self, **changes):
        with SyntheticHost() as host:
            data = json.loads((host.dir / "restore.json").read_text(encoding="utf-8"))
            host.write("restore.json", json.dumps({**data, **changes}))
            return host.statuses()["A.8.13"]

    def test_the_drill_has_its_own_time_limit(self):
        self.assertEqual("pass", self.status(generated_at=ago(24 * 92), backup_time=ago(24 * 92 + 8)))
        self.assertEqual("stale", self.status(generated_at=ago(24 * 92 + 1), backup_time=ago(24 * 92 + 8)))
        self.assertEqual("fail", self.status(generated_at=ago(24 * 92 + 1), ok=False))

    def test_the_drill_must_have_used_a_recent_backup(self):
        done = 24 * 30
        self.assertEqual("pass", self.status(generated_at=ago(done), backup_time=ago(done + 36)))
        self.assertEqual("fail", self.status(generated_at=ago(done), backup_time=ago(done + 37)))
        # The clock of the server may be a little ahead. The drill accepts that, so the collector must, too.
        self.assertEqual("pass", self.status(generated_at=ago(done), backup_time=ago(done - 0.2)))
        self.assertEqual("fail", self.status(generated_at=ago(done), backup_time=ago(done - 0.3)))

    def test_a_good_drill_does_not_replace_the_daily_backup(self):
        with SyntheticHost() as host:
            host.write("backup.json", json.dumps({"ok": True, "completed_at": ago(40)}))
            self.assertEqual("fail", host.statuses()["A.8.13"])

    def test_a_failed_or_damaged_stamp_fails(self):
        for change in ({"ok": False}, {"ok": "true"}, {"schema": 2}, {"schema": True}, {"generated_at": None},
                       {"generated_at": ago(-1)}, {"backup_time": None}, {"backup_time": ago(1)}, {"files": 0}, {"files": True},
                       {"bytes": 0}, {"bytes": -1}, {"databases": None}, {"restore_seconds": "5"}):
            with self.subTest(change=change):
                self.assertEqual("fail", self.status(**change))
        for text in (None, "", "{", "[]"):
            with self.subTest(text=text), SyntheticHost() as host:
                (host.dir / "restore.json").unlink()
                if text is not None:
                    host.write("restore.json", text)
                self.assertEqual("fail", host.statuses()["A.8.13"])

    def test_a_link_to_a_good_stamp_fails(self):
        with SyntheticHost() as host:
            stamp = host.dir / "restore.json"
            stamp.rename(host.dir / "other.json")
            stamp.symlink_to(host.dir / "other.json")
            self.assertEqual("fail", host.statuses()["A.8.13"])

    def test_without_a_drill_the_result_says_so(self):
        with SyntheticHost() as host, patch.object(collect, "RESTORE_STAMP", ""):
            self.assertEqual("pass", host.statuses()["A.8.13"])
            self.assertIn("no restore drill configured", collect.backup()[1])


if __name__ == "__main__":
    unittest.main()
