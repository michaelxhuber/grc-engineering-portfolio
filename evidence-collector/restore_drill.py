#!/usr/bin/env python3
"""Restore the newest restic backup on another machine and check that the data can be used (part of A.8.13).

  python3 restore_drill.py --plan restore-plan.json --stamp restore-drill.json

Run it on a machine that didn't make the backup, with credentials that can only read the repository. restic takes
them from its own variables, such as RESTIC_REPOSITORY and RESTIC_PASSWORD_COMMAND. The script restores into a
temporary folder, compares every file with the list in the backup, looks for the files that the plan names and opens
its databases. It always deletes the restored data. The stamp for the collector holds counts and times, no names.

The exit code is 0 only if every step passed. The measured time is the time to restore the data. It's no proof of a
recovery time objective, because a full recovery also needs a new system.
"""
import argparse
import contextlib
import fnmatch
import json
import os
import re
import shutil
import signal
import socket
import sqlite3
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import access_review
import collect

TIMEOUT = 4 * 3600  # seconds for one restic command
FREE_SPACE = 1.1    # needed space compared with the size of the data
STOP_SIGNALS = (signal.SIGINT, signal.SIGTERM, signal.SIGHUP)
NUMBERS = ("max_backup_age_hours", "max_restore_bytes", "min_files")


def positive(value):
    return type(value) is int and value > 0


def checked_table_name(table):
    if not isinstance(table, str) or not re.fullmatch(r"[A-Za-z0-9_]+", table):
        raise ValueError("invalid SQLite table name: use only ASCII letters, digits and underscores")
    return table


def read_plan(path):
    """What the drill expects. A plan that checks nothing would always pass, so it must name files or databases."""
    plan = json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=access_review.unique)
    if not isinstance(plan, dict) or set(plan) != {"schema", "files", "databases", *NUMBERS} \
            or type(plan["schema"]) is not int or plan["schema"] != 1:
        raise ValueError("the plan has an unknown format")
    if not all(positive(plan[key]) for key in NUMBERS):
        raise ValueError(f"{', '.join(NUMBERS)} must be whole numbers above 0")
    if not isinstance(plan["files"], list) or not all(isinstance(name, str) and name for name in plan["files"]):
        raise ValueError("files must be a list of paths")
    if not isinstance(plan["databases"], list) or not all(
            isinstance(row, dict) and set(row) == {"path", "table", "min_rows"} and positive(row["min_rows"])
            and isinstance(row["path"], str) and row["path"] for row in plan["databases"]):
        raise ValueError("each database needs a path, a table and min_rows")
    for database in plan["databases"]:
        checked_table_name(database["table"])
    if not plan["files"] and not plan["databases"]:
        raise ValueError("the plan names no file and no database")
    return plan


def restic(folder, *args):
    """Run a restic command that only reads. Without its usual cache, all data must come from the repository."""
    env = {**os.environ, "TMPDIR": str(folder)}
    env.pop("RESTIC_HOST", None)  # it would hide the snapshots of all other machines
    # Without input, a missing password is an error and not a hidden question.
    result = collect.run(["restic", "--no-lock", "--cache-dir", str(folder / "cache"), *args], timeout=TIMEOUT,
                         env=env, stdin=subprocess.DEVNULL)
    if result.returncode:
        raise ValueError(f"restic {args[0]} failed with exit code {result.returncode}: {result.stderr.strip()}")
    return result.stdout


def machine(name):
    return name.split(".")[0].casefold()


def newest_snapshot(folder, max_age_hours):
    """(ID, time) of the newest snapshot. It must be recent and come from another machine."""
    rows = json.loads(restic(folder, "snapshots", "--json"))
    if not rows:
        raise ValueError("the repository has no snapshot")
    # restic writes up to nine decimals, more than Python reads.
    found = max(((collect.ts(re.sub(r"\.\d+", "", row["time"])), row) for row in rows), key=lambda pair: pair[0])
    when, row = found
    if not collect.fresh(when, max_age_hours):
        raise ValueError("the newest snapshot is too old, or its time is in the future")
    if machine(row["hostname"]) == machine(socket.gethostname()):
        raise ValueError("this machine made the backup, so the drill wouldn't show that you can do without it")
    return row["id"], when


def files_in(folder, snapshot):
    """{path: size} of every regular file in the snapshot."""
    rows = [json.loads(line) for line in restic(folder, "ls", "--json", snapshot).splitlines() if line]
    return {row["path"]: row.get("size", 0) for row in rows if row.get("type") == "file"}


def check_space(expected, plan, folder):
    size = sum(expected.values())
    if len(expected) < plan["min_files"]:
        raise ValueError(f"the backup has only {len(expected)} files")
    if size > plan["max_restore_bytes"]:
        raise ValueError(f"the backup needs {size} bytes, more than the plan allows")
    if size * FREE_SPACE > shutil.disk_usage(folder).free:
        raise ValueError("not enough free disk space")


def open_folders(folder):
    """Restored folders keep their old rights. Without this, a read-only one could be neither checked nor deleted."""
    folder.chmod(0o700)
    for parent, names, _ in os.walk(folder):  # doesn't follow links
        for path in (Path(parent, name) for name in names):
            if not path.is_symlink():
                path.chmod(0o700)


def compare(expected, target):
    """Every file of the snapshot must exist with its size. restic itself has compared the contents."""
    wrong = 0
    for path, size in expected.items():
        try:
            info = (target / path.lstrip("/")).lstat()
            wrong += not stat.S_ISREG(info.st_mode) or info.st_size != size
        except OSError:
            wrong += 1
    if wrong:
        raise ValueError(f"{wrong} files are missing or have another size")


def matching(expected, pattern):
    return [path for path in expected if fnmatch.fnmatchcase(path, pattern)]


def check_content(expected, plan, target):
    """The named files hold data, and each database opens, is intact and has rows."""
    for pattern in plan["files"]:
        found = matching(expected, pattern)
        if not found or not all(expected[path] for path in found):
            raise ValueError(f"missing or empty: {pattern}")
    for database in plan["databases"]:
        table = checked_table_name(database["table"])
        found = matching(expected, database["path"])
        if len(found) != 1:
            raise ValueError(f"{len(found)} files match {database['path']}, expected one")
        path = target / found[0].lstrip("/")
        with contextlib.closing(sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True)) as connection:
            connection.execute("PRAGMA temp_store = MEMORY")  # no copies of the data outside the folder
            if connection.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
                raise ValueError(f"{database['path']} is damaged")
            query = f'SELECT count(*) FROM "{table}"'  # noqa: S608 - checked_table_name allows only ASCII letters, digits and underscores
            rows = connection.execute(query).fetchone()[0]
            if rows < database["min_rows"]:
                raise ValueError(f"{database['path']} has only {rows} rows in {database['table']}")


def drill(plan, work):
    """Restore into a new folder below `work`, check the data and delete it. Returns the numbers for the stamp."""
    folder = Path(tempfile.mkdtemp(prefix="restore-drill-", dir=work))  # only this user can open it
    try:
        target = folder / "data"
        snapshot, when = newest_snapshot(folder, plan["max_backup_age_hours"])
        expected = files_in(folder, snapshot)
        check_space(expected, plan, folder)
        start = time.monotonic()
        restic(folder, "restore", snapshot, "--target", str(target), "--verify")
        seconds = round(time.monotonic() - start)
        open_folders(target)
        compare(expected, target)
        check_content(expected, plan, target)
    finally:
        handlers = {number: signal.signal(number, signal.SIG_IGN) for number in STOP_SIGNALS}
        try:  # a second signal must not stop the deletion
            open_folders(folder)  # again, because the restore may have stopped halfway
            shutil.rmtree(folder)  # an error here fails the drill, because restored data would stay behind
        finally:
            for number, handler in handlers.items():
                signal.signal(number, handler)
    return {"backup_time": when.isoformat(timespec="seconds"), "files": len(expected),
            "bytes": sum(expected.values()), "databases": len(plan["databases"]), "restore_seconds": seconds}


def stop(number, _):
    raise SystemExit(f"stopped by signal {number}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--plan", required=True, metavar="FILE")
    parser.add_argument("--stamp", required=True, metavar="FILE")
    parser.add_argument("--work-dir", metavar="FOLDER", help="where to restore, by default the folder for temporary files")
    args = parser.parse_args(argv)
    for number in STOP_SIGNALS:  # so that the restored data is deleted then, too
        if signal.getsignal(number) != signal.SIG_IGN:  # nohup ignores a closed terminal on purpose
            signal.signal(number, stop)
    stamp = {"schema": 1, "ok": False, "generated_at": collect.NOW.isoformat(timespec="seconds")}
    access_review.write_stamp(args.stamp, stamp)  # a drill that is stopped halfway must not leave an old pass
    try:
        stamp |= {**drill(read_plan(args.plan), args.work_dir), "ok": True}
    except Exception as exc:  # a drill that can't finish is a failed drill
        print(f"Restore drill failed: {exc}", file=sys.stderr)
        return 1
    access_review.write_stamp(args.stamp, stamp)
    print(f"Restored {stamp['files']} files ({stamp['bytes']} bytes) in {stamp['restore_seconds']} seconds and deleted them.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
