#!/usr/bin/env python3
"""Compare the licence of every Python and npm package with the approved list, for a part of A.5.32.

Install all requirements files of this repository in one environment and run the script with its Python:

  python3 -m venv /tmp/licences
  /tmp/licences/bin/pip install $(git ls-files '*requirements*.txt' | sed 's/^/-r /')
  /tmp/licences/bin/python tools/licence_check.py

It reads what the packages say about themselves. A package without a licence, a licence that isn't approved and
a text that the script can't read are problems. It doesn't read licence files or copied source code.
"""
from __future__ import annotations

import importlib.metadata
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APPROVED = "tools/approved-licences.json"


def allowed(expression: str, approved: set[str]) -> bool:
    """Whether an SPDX expression can be met with approved licences: each side of AND, one side of OR."""
    tokens = re.findall(r"[()]|[^\s()]+", expression)

    def either() -> bool:
        result = both()
        while tokens and tokens[0].upper() == "OR":
            tokens.pop(0)
            result = both() or result
        return result

    def both() -> bool:
        result = one()
        while tokens and tokens[0].upper() == "AND":
            tokens.pop(0)
            result = one() and result
        return result

    def one() -> bool:
        word = tokens.pop(0) if tokens else ")"
        if word == "(":
            result = either()
            if not tokens or tokens.pop(0) != ")":
                raise ValueError("a bracket isn't closed")
            return result
        if word == ")" or word.upper() in ("AND", "OR", "WITH"):
            raise ValueError("a licence is missing")
        return word in approved

    result = either()
    if tokens:  # for example "WITH" an exception, or the words of a sentence
        raise ValueError("not a licence expression")
    return result


def statements(package: importlib.metadata.Distribution) -> list[str]:
    """What a Python package says about its licence. The expression is the current standard and replaces the rest."""
    data = package.metadata
    if expression := (data.get("License-Expression") or "").strip():
        return [expression]
    # Some packages put the whole licence text into this field. Its first line names the licence.
    text = (data.get("License") or "").strip().split("\n")[0].strip()
    classifiers = [line for line in data.get_all("Classifier") or [] if line.startswith("License ::")]
    return ([text] if text else []) + classifiers


def judge(name: str, found: list[str], rules: dict) -> list[str]:
    problems = [] if found else [f"{name}: no licence found"]
    for statement in found:
        try:
            if not allowed(rules["names"].get(statement, statement), set(rules["approved"])):
                problems.append(f"{name}: not approved: {statement}")
        except ValueError:
            problems.append(f"{name}: can't read the licence: {statement}")
    return problems


def normal(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def tracked(root: Path, pattern: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z", "--", pattern], cwd=root, check=True, capture_output=True, text=True).stdout
    return sorted(name for name in out.split("\0") if name)


def python_problems(root: Path, rules: dict, packages: list[importlib.metadata.Distribution]) -> tuple[int, list[str]]:
    problems, versions = [], {normal(package.metadata["Name"]): package.version for package in packages}
    wanted = [line.split("#")[0].strip() for name in tracked(root, "*requirements*.txt")
              for line in (root / name).read_text(encoding="utf-8").splitlines()]
    wanted = [line for line in wanted if line]
    if not wanted:
        problems.append("no Python requirements found")
    for line in wanted:
        name, _, version = line.partition("==")
        if versions.get(normal(name)) != version:
            problems.append(f"{line}: not installed in this environment, so its licences are unknown")
    for package in packages:
        problems += judge(package.metadata["Name"], statements(package), rules)
    return len(packages), problems


def incomplete(root: Path) -> list[str]:
    """A dependency that isn't installed would have an unknown licence.

    pip knows which dependencies apply to this Python version, system and set of extras. Without a package index
    it can only use what is installed.
    """
    command = [sys.executable, "-m", "pip", "--isolated", "--disable-pip-version-check", "install", "--dry-run", "--no-index"]
    for name in tracked(root, "*requirements*.txt"):
        command += ["-r", name]
    run = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=120)
    if run.returncode == 0 and "Would install" not in run.stdout:
        return []
    lines = (run.stderr.strip() or run.stdout.strip() or "pip gave no reason").splitlines()
    return [f"not every dependency is installed: {lines[-1]}"]


def npm_problems(root: Path, rules: dict) -> tuple[int, list[str]]:
    count, problems = 0, []
    for name in tracked(root, "*package-lock.json"):
        entries = json.loads((root / name).read_text(encoding="utf-8"))["packages"]
        for key, entry in entries.items():
            if key:  # the entry without a name is the project itself
                count += 1
                licence = entry.get("license")
                problems += judge(key.rpartition("node_modules/")[2], [licence] if isinstance(licence, str) and licence else [], rules)
    return count, problems if count else ["no npm packages found"]


def check(root: Path = ROOT, packages: list[importlib.metadata.Distribution] | None = None) -> tuple[str, list[str]]:
    rules = json.loads((root / APPROVED).read_text(encoding="utf-8"))
    if packages is None:
        packages = list(importlib.metadata.distributions())
        missing = incomplete(root)
    else:
        missing = []
    python_count, problems = python_problems(root, rules, packages)
    problems += missing
    npm_count, more = npm_problems(root, rules)
    return f"{python_count} Python and {npm_count} npm packages", problems + more


def main() -> int:
    count, problems = check()
    print(f"{'FAIL' if problems else 'PASS'} A.5.32 approved licences: {count}")
    for problem in problems:
        print(f"  - {problem}")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())
