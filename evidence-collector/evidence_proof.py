#!/usr/bin/env python3
"""Check stored evidence with proofs that the system itself can't make: timestamps and a copy kept elsewhere (part of A.5.28).

  python3 evidence_proof.py --copy DOWNLOAD --roots timestamp-roots.pem --state STATE_FOLDER

Run it on your own machine. DOWNLOAD is the copy that evidence_copy.py keeps in locked storage, with its folders
index, records and timestamps. The optional STATE_FOLDER is ISMS_STATE of the system, or a copy of it. Get the root
certificates from the timestamp services yourself, not from the system that you check. It needs OpenSSL 3.

A timestamp is signed by an outside service (RFC 3161) and covers the newest line of the index. That line holds the
hash of the line before, so one timestamp covers every record up to its day. It proves that these records existed at
that time. It doesn't prove that a result was right, or that a record wasn't wrong from the start.
"""
import argparse
import datetime as dt
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import evidence_records as er

LINE_FOLDER, RECORD_FOLDER, STAMP_FOLDER = "index", "records", "timestamps"
TOKEN = re.compile(r"(\d{4}-\d\d-\d\d)\.([a-z0-9.-]+)\.tsr")
CLOCK_TOLERANCE = dt.timedelta(minutes=15)


def openssl(*args):
    return subprocess.run(["openssl", "ts", *map(str, args)], capture_output=True, text=True, timeout=60,
                          env={**os.environ, "LC_ALL": "C"})


def token_time(path, roots, link=None, query=None):
    """The signed time of a timestamp for this link or for this question. Raises ValueError if anything doesn't fit."""
    with tempfile.TemporaryDirectory() as tmp:
        # The reply also holds a status text that nobody signs, and openssl shows it like the rest. So use only the signed token.
        token = Path(tmp) / "token"
        if openssl("-reply", "-in", path, "-token_out", "-out", token).returncode:
            raise ValueError("unreadable timestamp")
        shown = openssl("-reply", "-token_in", "-in", token, "-text")
        found = re.findall(r"^Time stamp: (\w{3} +\d+ \d\d:\d\d:\d\d)(?:\.\d+)? (\d{4}) GMT$", shown.stdout, re.M)
        if shown.returncode or len(found) != 1:
            raise ValueError("unreadable timestamp")
        when = dt.datetime.strptime(" ".join(found[0]), "%b %d %H:%M:%S %Y").replace(tzinfo=dt.timezone.utc)
        # The certificate of the service must have been valid at the signed time. It may have expired since then.
        what = ("-queryfile", query) if query else ("-digest", link)
        if openssl("-verify", *what, "-token_in", "-in", token, "-CAfile", roots, "-attime", int(when.timestamp())).returncode:
            raise ValueError("the signature, the hash or the certificate of the timestamp doesn't fit")
        return when


def links(entries, newest):
    """The SHA-256 of the index line of each entry."""
    return [entry["previous"] for entry in entries[1:]] + [newest] if entries else []


def read_copy(folder):
    """The index of a copy, put together from its single lines."""
    names = sorted((folder / LINE_FOLDER).glob("*.jsonl"))
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / er.INDEX).write_bytes(b"".join(path.read_bytes() for path in names))
        entries, newest = er.read_index(Path(tmp))
    if [path.stem for path in names] != [Path(entry["file"]).stem for entry in entries]:
        raise ValueError("the names of the index lines don't fit their content")
    return entries, links(entries, newest)


def read_timestamps(folder, entries, chain, roots):
    """The signed times by record number, and the problems found."""
    numbers = {Path(entry["file"]).stem: number for number, entry in enumerate(entries)}
    times, problems = {}, []
    for path in sorted((folder / STAMP_FOLDER).glob("*")):
        name = TOKEN.fullmatch(path.name)
        if not name or name[1] not in numbers:
            problems.append(f"TIMESTAMP WITHOUT A RECORD: {path.name}")
            continue
        number = numbers[name[1]]
        try:
            when = token_time(path, roots, chain[number])
        except ValueError as exc:
            problems.append(f"BAD TIMESTAMP: {path.name}: {exc}")
            continue
        if entries[number]["when"] - when > CLOCK_TOLERANCE:
            problems.append(f"WRONG TIME: {path.name} is older than the time in its record")
        times.setdefault(number, []).append(when)
    return times, problems


def proven(entries, times):
    """For each record the earliest signed time that covers it. None if no timestamp does."""
    result, earliest = [], None
    for number in range(len(entries) - 1, -1, -1):
        earliest = min([*times.get(number, []), *([earliest] if earliest else [])], default=None)
        result.append(earliest)
    return result[::-1]


def compare(chain, entries, state, limit, as_of, keep_days):
    """Differences between the copy and the system that wrote it."""
    folder, problems, notes = state / "records", [], []
    try:
        own, newest = er.read_index(folder)
    except (OSError, ValueError) as exc:
        return [f"INDEX OF THE SYSTEM UNUSABLE: {exc}"], notes
    own_chain = links(own, newest)
    same = sum(1 for _ in _equal_start(own_chain, chain))
    if same < len(chain):
        what = "CHANGED ON THE SYSTEM" if same < len(own_chain) else "REMOVED FROM THE SYSTEM"
        problems.append(f"{what}: the index differs from {entries[same]['file']} on")
    else:
        for entry in own[same:]:
            late = as_of - entry["when"] > limit  # not the age of the newest record: after a stop there is no newer one
            (problems if late else notes).append(f"NOT IN THE COPY: {entry['file']}")
    for entry in own:  # also the ones that aren't in the copy yet
        path = folder / entry["file"]
        if not path.is_symlink() and not path.exists():
            if past_retention(entry, as_of, keep_days):
                notes.append(f"deleted on the system after the retention period: {entry['file']}")
            else:
                problems.append(f"MISSING ON THE SYSTEM: {entry['file']}")
        elif path.is_symlink() or not path.is_file() or er.sha256(path.read_bytes()) != entry["sha256"]:
            problems.append(f"CHANGED ON THE SYSTEM: {entry['file']}")
    return problems, notes


def past_retention(entry, as_of, keep_days):
    """Whether a record may be gone. Without a retention period, none may."""
    return keep_days is not None and (as_of - entry["when"]).days >= keep_days


def _equal_start(one, two):
    for a, b in zip(one, two, strict=False):
        if a != b:
            return
        yield a


def check(copy, roots, state=None, since=None, max_delay_hours=48.0, as_of=None, keep_days=None):
    """Returns the lines of the report and whether everything fits."""
    limit, as_of = dt.timedelta(hours=max_delay_hours), as_of or dt.datetime.now(dt.timezone.utc)
    entries, chain = read_copy(copy)
    problems, notes = [], []
    listed = {entry["file"] for entry in entries}
    for entry in entries:
        path = copy / RECORD_FOLDER / entry["file"]
        if not path.is_file() and past_retention(entry, as_of, keep_days):
            notes.append(f"deleted after the retention period: {entry['file']}")
        elif not path.is_file():
            problems.append(f"MISSING IN THE COPY: {entry['file']}")
        elif er.sha256(path.read_bytes()) != entry["sha256"]:
            problems.append(f"CHANGED IN THE COPY: {entry['file']}")
    problems += [f"NOT IN THE INDEX: {path.name}" for path in sorted((copy / RECORD_FOLDER).glob("*")) if path.name not in listed]
    times, bad = read_timestamps(copy, entries, chain, roots)
    problems += bad
    in_time = 0
    for entry, when in zip(entries, proven(entries, times), strict=True):
        day = entry["file"].removesuffix(".json")
        if when is not None and when - entry["when"] <= limit:
            in_time += 1
        elif since and day < since:
            notes.append(f"before {since}, not judged: {day}, " + (f"proven only since {when:%Y-%m-%d %H:%M} UTC" if when else "no timestamp"))
        else:
            problems.append(f"NO TIMESTAMP: {day}" if when is None else
                            f"LATE: {day} is proven only since {when:%Y-%m-%d %H:%M} UTC, so it could have been written later than it says")
    if as_of - entries[-1]["when"] > limit:
        problems.append(f"OLD COPY: the newest record is from {entries[-1]['when']:%Y-%m-%d %H:%M} UTC. Newer ones were never copied, or "
                        "somebody removed them. If you downloaded it earlier, name that day with --as-of")
    if state:
        found, more = compare(chain, entries, state, limit, as_of, keep_days)
        problems, notes = problems + found, notes + more
    lines = [f"{len(entries)} records from {entries[0]['file'][:10]} to {entries[-1]['file'][:10]}, "
             f"{in_time} with an outside timestamp within {max_delay_hours:g} hours", *notes, *problems]
    if not state:
        lines.append("Not compared with the system. Add --state to find a record that was changed or removed there.")
    lines.append("DIFFERENCES FOUND" if problems else
                 "UNCHANGED since the signed times. This doesn't prove that the results were right.")
    return lines, not problems


def day(text):
    return dt.date.fromisoformat(text).isoformat()


def end_of_day(text):
    """The end of a past day, or now for today."""
    now, start = dt.datetime.now(dt.timezone.utc), dt.datetime.combine(dt.date.fromisoformat(text), dt.time(), dt.timezone.utc)
    if start > now:
        raise ValueError("in the future")
    return min(start + dt.timedelta(days=1), now)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--copy", type=Path, required=True, help="folder with the downloaded copy")
    parser.add_argument("--roots", type=Path, required=True, help="PEM file with the root certificates of the timestamp services")
    parser.add_argument("--state", type=Path, help="ISMS_STATE of the system, to compare it with the copy")
    parser.add_argument("--since", type=day, help="first day that needs a timestamp in time (YYYY-MM-DD)")
    parser.add_argument("--max-delay-hours", type=float, default=48.0, help="longest time between a record and its timestamp")
    parser.add_argument("--as-of", type=end_of_day, help="day of the download (YYYY-MM-DD, UTC), if it wasn't today")
    parser.add_argument("--keep-days", type=int, help="retention period: an older record may be missing, a newer one may not")
    args = parser.parse_args(argv)
    if args.keep_days is not None and args.keep_days < 1:
        parser.error("--keep-days must be at least 1")
    if not 0 < args.max_delay_hours < 24 * 366:
        parser.error("--max-delay-hours is out of range")
    try:
        lines, ok = check(args.copy, args.roots, args.state, args.since, args.max_delay_hours, args.as_of, args.keep_days)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        lines, ok = [f"CAN'T CHECK: {exc}"], False
    print("\n".join(lines))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
