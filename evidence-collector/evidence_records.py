"""Keep one register per day and link the records, so that a later change or gap shows (A.5.28, A.5.33).

`records/2026-01-15.json` is the register of the first run on that day. `records/index.jsonl` has one line per
record: the file, its SHA-256, the time, and the SHA-256 of the line before. A changed, removed or inserted line
breaks the link of the next one. Whoever can write to the folder can still rebuild everything, so compare the
newest link with a copy that is kept elsewhere.

    python3 evidence_records.py path/to/records --from 2026-01-01 --to 2026-06-30 --control A.8.13

shows for a period how often each check passed, which days have no record, and which limits changed. The exit code is
0 if every day has an unchanged record, 1 if one is missing, changed or holds invented data, and 2 if the records can't be read.
"""
import argparse
import datetime as dt
import fcntl
import hashlib
import json
import os
import stat
import sys
import tempfile
from pathlib import Path

INDEX = "index.jsonl"
START = "0" * 64  # link of the first line


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def write_whole(path, content):
    """Replace a file in one step. A full disk or a power cut leaves the old file, never half of the new one."""
    path = Path(os.path.realpath(path))  # a link stays a link
    data = content.encode("utf-8") if isinstance(content, str) else content
    handle, name = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.")
    try:
        with os.fdopen(handle, "wb") as new:
            new.write(data)
            new.flush()
            os.fsync(new.fileno())
        os.chmod(name, stat.S_IMODE(path.stat().st_mode) if path.exists() else 0o666 & ~_umask())
        os.replace(name, path)
    except BaseException:
        os.unlink(name)
        raise


def _umask():
    mask = os.umask(0o022)
    os.umask(mask)
    return mask


def read_index(folder):
    """The linked entries, oldest first. Raises ValueError at the first line that doesn't fit."""
    entries, link, last = [], START, None
    if (folder / INDEX).is_symlink():
        raise ValueError("the index is a link to a file elsewhere")
    data = (folder / INDEX).read_bytes()
    if not data.endswith(b"\n"):
        raise ValueError("the index is cut off or damaged at its end")
    for number, line in enumerate(data[:-1].split(b"\n"), 1):
        try:
            entry = json.loads(line)
            when = dt.datetime.fromisoformat(entry["stored_at"])
            fits = (set(entry) == {"file", "sha256", "stored_at", "previous"} and entry["previous"] == link
                    and when.utcoffset() == dt.timedelta(0) and entry["file"] == f"{when:%Y-%m-%d}.json"
                    and (last is None or when.date() > last.date()))  # one record a day
        except (ValueError, KeyError, TypeError):
            fits = False
        if not fits:
            raise ValueError(f"line {number} of the index doesn't fit the line before")
        entries.append({**entry, "when": when})
        link, last = sha256(line), when
    return entries, link


def inspect(folder, now, keep_days):
    """Compare the folder with its index. Returns the entries, the newest link and the names of files by problem."""
    entries, link = read_index(folder)
    found = {"changed": [], "missing": [], "unlisted": [], "writable": []}
    for entry in entries:
        path = folder / entry["file"]
        if not path.is_symlink() and not path.exists():
            # After the retention period somebody may delete the file. Its line stays.
            if (now - entry["when"]).days < keep_days:
                found["missing"].append(path.name)
        elif path.is_symlink() or not path.is_file() or sha256(path.read_bytes()) != entry["sha256"]:
            found["changed"].append(path.name)
        elif path.stat().st_mode & (stat.S_IWUSR | stat.S_IWGRP | stat.S_IWOTH):
            found["writable"].append(path.name)
    listed = {entry["file"] for entry in entries} | {INDEX}
    found["unlisted"] = sorted(path.name for path in folder.iterdir() if path.name not in listed)
    # Whoever may write to a folder can replace what is in it.
    found["writable"] += [path.name for path in (folder / INDEX, folder, folder.parent)
                          if path.stat().st_mode & (stat.S_IWGRP | stat.S_IWOTH)]
    # Further up, the sticky bit stops others from renaming a folder that isn't theirs, as in /tmp.
    above = {*folder.absolute().parents, *folder.resolve().parents} - {folder.parent}
    found["writable"] += sorted(path.name or "/" for path in above if path.stat().st_mode & (stat.S_IWGRP | stat.S_IWOTH)
                                and not path.stat().st_mode & stat.S_ISVTX)
    return entries, link, found


def store(folder, register, now):
    """Store the register of the first run of the day. Never touches a stored record or a damaged index."""
    new = not folder.exists()
    folder.mkdir(mode=0o750, exist_ok=True)
    handle = os.open(folder, os.O_RDONLY)
    try:
        fcntl.flock(handle, fcntl.LOCK_EX)  # a second run waits here, and then finds the record of the first
        return _store(folder, register, now, new and not any(folder.iterdir()))
    finally:
        os.close(handle)


def _store(folder, register, now, first):
    name, lines, link = f"{now.astimezone(dt.timezone.utc):%Y-%m-%d}.json", b"", START
    if not first:
        try:
            entries, link = read_index(folder)
        except (OSError, ValueError):
            return False  # the checks report it, and a new line would hide where the damage started
        if (folder / name).exists() or entries[-1]["when"] >= now or entries[-1]["file"] == name:
            return False
        lines = (folder / INDEX).read_bytes()
    entry = {"file": name, "sha256": sha256(register), "stored_at": now.astimezone(dt.timezone.utc).isoformat(timespec="seconds"),
             "previous": link}
    for path, data, mode in ((folder / name, register, 0o440),
                             (folder / INDEX, lines + json.dumps(entry).encode() + b"\n", 0o640)):
        new = path.with_name(path.name + ".new")
        new.unlink(missing_ok=True)
        new.write_bytes(data)
        new.chmod(mode)
        new.replace(path)
    return True


def conditions(register):
    """What must stay the same for two results to mean the same: the limits, the program files and the computer."""
    settings, version = register.get("settings"), register.get("collector")
    found = dict(settings) if isinstance(settings, dict) else {}
    if isinstance(version, dict):
        found["collector (SHA-256)"] = str(version.get("sha256"))[:12]
    return found | ({"computer": register["ran_on"]} if "ran_on" in register else {})


def last_conditions(folder, entries, first):
    """The day and the conditions of the newest unchanged record of real data with its limits before the period.

    A limit that somebody loosened the day before would otherwise look as if it had always been so."""
    for day in sorted((day for day in entries if day < first), reverse=True):
        path = folder / f"{day}.json"
        try:
            data = b"" if path.is_symlink() else path.read_bytes()
            register = json.loads(data) if sha256(data) == entries[day]["sha256"] else None
        except (OSError, ValueError):
            continue
        # A record without its limits can't show a change, so naming it would promise too much.
        if isinstance(register, dict) and register.get("data", "real") == "real" and isinstance(register.get("settings"), dict):
            return str(day), conditions(register)
    return None, {}


def period(folder, first, last):
    """Count the results of a period. A day without a record or with a changed one never counts, and an invented one never counts as real."""
    entries = {entry["when"].date(): entry for entry in read_index(folder)[0]}
    missing, changed, invented, changes = [], [], [], []
    settings, registers = {}, []
    controls, stored = {}, []
    days = [first + dt.timedelta(days=number) for number in range((last - first).days + 1)]
    for day in days:
        path = folder / f"{day}.json"
        if day not in entries or not (path.is_symlink() or path.exists()):
            missing.append(str(day))
            continue
        data = b"" if path.is_symlink() else path.read_bytes()
        if sha256(data) != entries[day]["sha256"]:
            changed.append(str(day))
            continue
        try:
            register = json.loads(data)
            if dt.datetime.fromisoformat(register["collected_at"]).astimezone(dt.timezone.utc).date() != day:
                raise ValueError("it holds the results of another day")
            rows = {row["control"]: row["status"] for row in register["controls"]}
            if len(rows) != len(register["controls"]) or not set(rows.values()) <= {"pass", "fail", "stale"}:
                raise ValueError("a check is there twice or has an unknown status")
        except (ValueError, KeyError, TypeError, AttributeError) as error:
            raise ValueError(f"{path.name} has an unknown format: {error}") from error
        if register.get("data", "real") != "real":  # records from before this field are real
            invented.append(str(day))
        stored.append((str(day), rows))
        registers.append(register)
    # Invented and real results never go into one total. A folder of only invented records is an example, and the report says so.
    example = len(invented) == len(stored) > 0
    before_day, before = (None, {}) if example else last_conditions(folder, entries, first)
    for (day, _), register in zip(stored, registers, strict=True):
        if not example and day in invented:
            continue  # its limits say nothing about the real system
        now = conditions(register)
        settings = register["settings"] if isinstance(register.get("settings"), dict) else {}
        changes += [f"{day}: {name} was {before[name]} and is now {now[name]}" if name in now else f"{day}: {name} was {before[name]} and is no longer named"
                    for name in sorted(before) if before[name] != now.get(name)]
        before = now
    for day, rows in stored:
        for control, status in rows.items():
            found = controls.setdefault(control, {"pass": 0, "fail": 0, "stale": 0, "days_not_passed": []})
            if example or day not in invented:
                found[status] += 1
                if status != "pass":
                    found["days_not_passed"].append(f"{day} {status}")
    for found in controls.values():
        found["missing"] = len(days) - found["pass"] - found["fail"] - found["stale"]
    return {"data": "invented" if example else "real", "from": str(first), "to": str(last), "days": len(days), "days_without_record": missing, "days_with_changed_record": changed,
            "days_with_invented_data": invented, "compared_with": before_day, "changes": changes, "settings_at_the_end": settings, "controls": dict(sorted(controls.items()))}


def period_text(report):
    example = report["data"] == "invented"
    recorded = report["days"] - len(report["days_without_record"]) - len(report["days_with_changed_record"])
    recorded -= 0 if example else len(report["days_with_invented_data"])
    lines = ["EXAMPLE: every record in this period holds invented data. It shows nothing about a real system."] if example else []
    lines += [f"Stored results from {report['from']} to {report['to']} (UTC): {recorded} of {report['days']} days have an unchanged record{'' if example else ' of real data'}.",
             "Each record holds the first run of its day. It covers a part of the control, so it doesn't show that the control is effective."]
    for name, key in (("Days without a record", "days_without_record"), ("Days with a changed record", "days_with_changed_record"),
                      ("Days with invented data", "days_with_invented_data"), ("Changed limits, program files or computer", "changes")):
        lines.append(f"{name}: {', '.join(report[key]) or 'none'}")
    lines.append(f"Record before the period: {report['compared_with'] or 'none, so an earlier change of a limit would not show'}")
    lines.append(f"Limits on the last day: {', '.join(f'{name} {value}' for name, value in report['settings_at_the_end'].items()) or 'not recorded'}")
    for control, row in report["controls"].items():
        lines += ["", f"{control}: {row['pass']} passed, {row['fail']} failed, {row['stale']} stale, {row['missing']} without a result"]
        lines += [f"  {day}" for day in row["days_not_passed"]]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Show the stored results of a period, with the days that have no record.")
    parser.add_argument("folder", type=Path, help="the folder ISMS_STATE/records")
    parser.add_argument("--from", dest="first", type=dt.date.fromisoformat, required=True, metavar="DATE", help="first day, such as 2026-01-01")
    parser.add_argument("--to", dest="last", type=dt.date.fromisoformat, required=True, metavar="DATE", help="last day")
    parser.add_argument("--control", help="only this control, such as A.8.13")
    parser.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = parser.parse_args(argv)
    try:
        if args.first > args.last:
            raise ValueError("--from is after --to")
        if args.last > dt.datetime.now(dt.timezone.utc).date():
            raise ValueError("--to is in the future")
        report = period(args.folder, args.first, args.last)
        if args.control:
            if args.control not in report["controls"]:
                raise ValueError(f"no result for {args.control} in this period")
            report["controls"] = {args.control: report["controls"][args.control]}
    except (OSError, ValueError, TypeError) as error:
        print(f"Can't read the records: {error}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2) if args.json else period_text(report))
    return int(bool(report["days_without_record"] or report["days_with_changed_record"] or report["days_with_invented_data"]))


if __name__ == "__main__":
    raise SystemExit(main())
