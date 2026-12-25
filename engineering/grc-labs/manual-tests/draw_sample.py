#!/usr/bin/env python3
"""Draw the sample for a manual control test from a complete list, so that another tester gets the same one.

    python3 draw_sample.py changes-2026.csv --key change_id --seed "A.8.32 2026"

The list is a CSV file with column names. The seed can be any text, for example the control and the year. Write it
into the workpaper. The same list and seed always give the same sample, also if the rows are in another order. A
larger sample contains the smaller one, so a second sample only adds entries.

The output is JSON and names the entries, so treat it like the list itself. Exit code: 0, or 2 if there is no sample.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import manual_tests  # noqa: E402

SAMPLE = manual_tests.SAMPLE
METHOD = "the entries with the lowest SHA-256 of the seed, a zero byte and the entry, in UTF-8"


class CannotDraw(ValueError):
    """The list isn't complete or clear enough for a sample."""


def read_ids(path: Path, key: str) -> tuple[list[str], str]:
    """The IDs of the list and the SHA-256 of the file."""
    try:
        data = path.read_bytes()
        content = data.decode("utf-8-sig")
        first = content.split("\n", 1)[0]
        rows = list(csv.reader(io.StringIO(content, newline=""), strict=True, delimiter=";" if ";" in first and "," not in first else ","))
    except UnicodeDecodeError as error:
        raise CannotDraw(f"{path.name} isn't UTF-8. In Excel, save it as 'CSV UTF-8'") from error
    except (OSError, csv.Error) as error:
        raise CannotDraw(f"can't read {path.name}: {error}") from error
    if not rows or rows[0].count(key) != 1:
        raise CannotDraw(f"{path.name} needs the column {key!r} exactly once in its first line")
    place, ids, seen = rows[0].index(key), [], set()
    for number, row in enumerate(rows[1:], 2):
        if not row:
            continue
        if len(row) != len(rows[0]):
            raise CannotDraw(f"row {number} has more or fewer cells than the first line")
        value = row[place].strip()
        if not value:
            raise CannotDraw(f"row {number} has no {key}")
        if value.casefold() in seen:
            raise CannotDraw(f"{value!r} is in the list twice")
        seen.add(value.casefold())
        ids.append(value)
    if not ids:
        raise CannotDraw(f"{path.name} has no entries, so there is nothing to test")
    return ids, hashlib.sha256(data).hexdigest()


def draw(ids: list[str], seed: str, size: int = SAMPLE) -> list[str]:
    """The entries with the lowest hashes. This needs no random number generator, so every computer gets the same ones."""
    return sorted(ids, key=lambda item: hashlib.sha256(f"{seed}\0{item}".encode()).digest())[:size]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("list", type=Path, help="CSV file with every item that the control covers")
    parser.add_argument("--key", required=True, help="column with the ID of each item")
    parser.add_argument("--seed", required=True, help='text that decides the sample, such as "A.8.32 2026"')
    parser.add_argument("--size", type=int, default=SAMPLE, help=f"at least {SAMPLE}, for example 50 after one deviation")
    args = parser.parse_args(argv)
    try:
        if not args.seed.strip():
            raise CannotDraw("the seed is empty")
        if args.size < SAMPLE:
            raise CannotDraw(f"the size must be at least {SAMPLE}")
        ids, digest = read_ids(args.list, args.key)
    except CannotDraw as error:
        print(f"No sample: {error}", file=sys.stderr)
        return 2
    report = {"file": args.list.name, "sha256": digest, "key": args.key, "seed": args.seed, "population": len(ids), "method": METHOD,
              "sample": draw(ids, args.seed, args.size)}
    return 0 if manual_tests.write_out(json.dumps(report, indent=2, ensure_ascii=False) + "\n") else 2


if __name__ == "__main__":
    sys.exit(main())
