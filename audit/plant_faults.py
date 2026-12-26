#!/usr/bin/env python3
"""Plant faults in copies of a checkout, one at a time, and see whether the tests notice them.

    git worktree add /tmp/checkout COMMIT
    python3 audit/plant_faults.py /tmp/checkout --seed "A.8.29 COMMIT" --first 60 --out planted-faults.csv

Each fault turns one comparison or one "and"/"or" around, for example < into <=. The list of places leaves
out an operator that stands alone on a line, comparisons such as a < b < c, and every "and"/"or" after the first in one chain. The seed decides the order, so the same seed gives the same faults. Exit code: 0, or 2.
"""
from __future__ import annotations

import argparse
import ast
import concurrent.futures
import csv
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LABS = "engineering/grc-labs/"
SUITES = ("evidence-collector", "tools", f"{LABS}export-checks", f"{LABS}iam-audit", f"{LABS}itgc-workbook", "engineering/oscal-control-lookup")
OTHER_WAY = {ast.Lt: ("<", "<="), ast.LtE: ("<=", "<"), ast.Gt: (">", ">="), ast.GtE: (">=", ">"), ast.Eq: ("==", "!="),
             ast.NotEq: ("!=", "=="), ast.In: ("in", "not in"), ast.NotIn: ("not in", "in"), ast.And: ("and", "or"), ast.Or: ("or", "and")}
FIELDS = ["place", "change", "line_with_fault", "noticed"]


def faults(source: str) -> list[tuple[int, int, str, str]]:
    """Line number, column, change and new line of every fault that can be planted in one file."""
    found, lines = [], source.split("\n")
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Compare) and len(node.ops) == 1:
            left, right, kind = node.left, node.comparators[0], type(node.ops[0])
        elif isinstance(node, ast.BoolOp):
            left, right, kind = node.values[0], node.values[1], type(node.op)
        else:
            continue
        if kind not in OTHER_WAY or left.end_lineno != right.lineno:
            continue
        line = lines[right.lineno - 1].encode()  # ast counts bytes
        old, new = OTHER_WAY[kind]
        between = line[left.end_col_offset:right.col_offset].decode()
        if between.count(old) == 1:
            changed = line[:left.end_col_offset].decode() + between.replace(old, new) + line[right.col_offset:].decode()
            found.append((right.lineno, left.end_col_offset, f"{old} -> {new}", changed))
    return found


def population(checkout: Path, seed: str) -> list[dict]:
    """Every possible fault in the order of the draw."""
    listed = subprocess.run(["git", "-C", str(checkout), "ls-files", "*.py"], capture_output=True, text=True, check=True).stdout.split("\n")
    rows = []
    for name in filter(None, listed):
        suite = next((suite for suite in SUITES if name.startswith(f"{suite}/")), None)
        parts = Path(name).parts
        if (checkout / name).is_symlink():  # a fault in a link would change the file behind it, perhaps outside the copy
            continue
        if suite is None or {"tests", "fixtures", "samples"} & set(parts) or parts[-1].startswith("test_"):
            continue
        rows += [{"place": f"{name}:{number}:{column}", "file": name, "number": number, "suite": suite, "change": change, "line": line}
                 for number, column, change, line in faults((checkout / name).read_text(encoding="utf-8"))]
    return sorted(rows, key=lambda row: hashlib.sha256(f"{seed}\0{row['place']}".encode()).hexdigest())


def tests_fail(checkout: Path, suite: str, fault: dict | None = None) -> bool:
    with tempfile.TemporaryDirectory() as directory:
        copy = Path(directory) / "copy"
        shutil.copytree(checkout, copy, symlinks=True)
        if fault:
            path = copy / fault["file"]
            lines = path.read_text(encoding="utf-8").split("\n")
            lines[fault["number"] - 1] = fault["line"]
            path.write_text("\n".join(lines), encoding="utf-8")
        tests = f"{suite}/tests" if (copy / suite / "tests").is_dir() else suite
        command = [sys.executable, "-B", "-m", "unittest", "discover", "-f", "-s", tests, "-p", "test_*.py"]
        try:
            return subprocess.run(command, cwd=copy, capture_output=True, timeout=300).returncode != 0
        except subprocess.TimeoutExpired:  # a fault can cause an endless loop. CI would stop with an error too
            return True


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--seed", required=True)
    parser.add_argument("--first", type=int, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.first < 1:
        parser.error("--first must be at least 1")
    rows = population(args.checkout, args.seed)
    drawn = rows[:args.first]
    with concurrent.futures.ThreadPoolExecutor(os.cpu_count()) as pool:
        if broken := [suite for suite, fails in zip(SUITES, pool.map(lambda suite: tests_fail(args.checkout, suite), SUITES), strict=True) if fails]:
            print(f"error: the tests fail without a planted fault: {', '.join(broken)}", file=sys.stderr)
            return 2
        noticed = list(pool.map(lambda row: tests_fail(args.checkout, row["suite"], row), drawn))
    with args.out.open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows([row["place"], row["change"], row["line"].strip(), "yes" if seen else "no"] for row, seen in zip(drawn, noticed, strict=True))
    print(f"{len(rows)} possible faults, {len(drawn)} planted, {sum(noticed)} noticed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
