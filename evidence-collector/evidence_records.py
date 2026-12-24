"""Keep one register per day and link the records, so that a later change or gap shows (A.5.28, A.5.33).

`records/2026-01-15.json` is the register of the first run on that day. `records/index.jsonl` has one line per
record: the file, its SHA-256, the time, and the SHA-256 of the line before. A changed, removed or inserted line
breaks the link of the next one. Whoever can write to the folder can still rebuild everything, so compare the
newest link with a copy that is kept elsewhere.
"""
import datetime as dt
import fcntl
import hashlib
import json
import os
import stat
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
                    and (last is None or when > last))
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
