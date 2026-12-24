"""Reproducible sample selection for the manual ITGC tests.

An auditor must be able to re-perform the selection. A fixed seed per control
gives the same sample every time, and the output lists the seed used.
"""

from __future__ import annotations

import argparse
import csv
import random
import sys
from pathlib import Path


def select(rows: list[dict[str, str]], size: int, seed: int) -> list[dict[str, str]]:
    if size >= len(rows):
        return list(rows)
    rng = random.Random(seed)  # noqa: S311 - a repeatable audit sample needs a fixed seed
    picked = sorted(rng.sample(range(len(rows)), size))
    return [rows[i] for i in picked]


TEST_COLUMNS = ("population", "seed", "test_result", "tester_note")


def write_test_sheet(path: Path, sample: list[dict[str, str]], population: str, seed: int) -> None:
    """Write sampled rows with empty result columns for the tester to fill in."""
    if path.exists():
        raise SystemExit(f"{path} exists: a test sheet is never overwritten")
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [*sample[0].keys(), *TEST_COLUMNS] if sample else list(TEST_COLUMNS)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        for row in sample:
            writer.writerow({**row, "population": population, "seed": seed, "test_result": "", "tester_note": ""})


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("population", type=Path)
    parser.add_argument("--size", type=int, default=5)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument(
        "--out",
        type=Path,
        help="write a test sheet: the sampled rows plus empty test_result and tester_note columns",
    )
    args = parser.parse_args(argv)
    with args.population.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    sample = select(rows, args.size, args.seed)
    if args.out:
        write_test_sheet(args.out, sample, args.population.name, args.seed)
        print(f"Wrote {len(sample)} items to {args.out}")
        return 0
    print(f"# population={args.population.name} rows={len(rows)} size={len(sample)} seed={args.seed}")
    if sample:
        writer = csv.DictWriter(sys.stdout, fieldnames=list(sample[0].keys()))
        writer.writeheader()
        writer.writerows(sample)
    return 0


if __name__ == "__main__":
    sys.exit(main())
