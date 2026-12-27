#!/usr/bin/env python3
"""Compare the licence of every Python and npm package with the approved list, for a part of A.5.32.

Install all requirements files of this repository in one environment and run the script with its Python:

  python3 -m venv /tmp/licences
  /tmp/licences/bin/pip install --require-hashes $(git ls-files '*requirements*.txt' ':!*requirements-dev.txt' | sed 's/^/-r /')
  /tmp/licences/bin/pip install --require-hashes --no-build-isolation -r tools/requirements-dev.txt
  /tmp/licences/bin/python tools/licence_check.py

It reads what the packages say about themselves. A package without a licence, a licence that isn't approved and
a text that the script can't read are problems. Where a package gives only a whole licence text or the name of a
licence family, somebody has to read the licence. "reviewed" in the approved list holds the result and the SHA-256
of the text, so a new text needs a new review. The script doesn't look at copied source code.
"""
from __future__ import annotations

import hashlib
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


def licence_text_hash(package: importlib.metadata.Distribution) -> str:
    """SHA-256 of the licence files that the package brings in its metadata folder."""
    names = sorted(str(name) for name in package.files or []
                   if ".dist-info/" in str(name) and name.name.upper().startswith(("LICEN", "COPYING")))
    return hashlib.sha256("\n".join(package.locate_file(name).read_text(encoding="utf-8") for name in names).encode()).hexdigest() if names else ""


def statements(package: importlib.metadata.Distribution, rules: dict) -> list[str]:
    """What a Python package says about its licence. The expression is the current standard and replaces the rest."""
    data = package.metadata
    if expression := (data.get("License-Expression") or "").strip():
        return [expression]
    text = (data.get("License") or "").strip()
    found = ([text] if text else []) + [line for line in data.get_all("Classifier") or [] if line.startswith("License ::")]
    # Some packages give a whole text, or a classifier that fits several licences. A person read those texts.
    # The result counts for exactly that text.
    review = rules["reviewed"].get(normal(data["Name"]))
    if review and licence_text_hash(package) == review["sha256"]:
        found = [review["licence"]] + [line for line in found if "\n" not in line]
    # A classifier for a family of licences adds nothing to an exact name, and isn't enough without one.
    return [line for line in found if line not in rules["families"]] or found


def judge(name: str, found: list[str], rules: dict) -> list[str]:
    problems = [] if found else [f"{name}: no licence found"]
    for statement in found:
        try:
            if not allowed(rules["names"].get(statement, statement), set(rules["approved"])):
                problems.append(f"{name}: not approved: {statement}")
        except ValueError:
            problems.append(f"{name}: can't read the licence: {statement.splitlines()[0][:80]}" + (" ..." if "\n" in statement else ""))
    return problems


def normal(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def tracked(root: Path, pattern: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z", "--", pattern], cwd=root, check=True, capture_output=True, text=True).stdout
    return sorted(name for name in out.split("\0") if name)


def locked(text: str) -> list[str]:
    """The lines of a requirements file without comments, checksums and the settings for ready-made packages."""
    text = re.sub(r"\\\n\s*", "", "\n".join(line.split("#")[0].rstrip() for line in text.splitlines()))
    lines = [re.sub(r"\s*--hash=sha256:[0-9a-f]{64}(?!\S)", "", line).strip() for line in text.splitlines()]
    return [line for line in lines if line and not re.fullmatch(r"--(?:only|no)-binary \S+", line)]


def python_problems(root: Path, rules: dict, packages: list[importlib.metadata.Distribution]) -> tuple[int, list[str]]:
    problems, versions = [], {normal(package.metadata["Name"]): package.version for package in packages}
    wanted = [line for name in tracked(root, "*requirements*.txt")
              for line in locked((root / name).read_text(encoding="utf-8"))]
    if not wanted:
        problems.append("no Python requirements found")
    for line in wanted:
        name, _, version = line.partition("==")
        if versions.get(normal(name)) != version:
            problems.append(f"{line}: not installed in this environment, so its licences are unknown")
    for package in packages:
        problems += judge(package.metadata["Name"], statements(package, rules), rules)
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
