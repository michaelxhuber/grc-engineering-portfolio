#!/usr/bin/env python3
"""Check the build pipeline of this repository for a part of A.5.21 and A.8.25.

A.5.21: actions, tools and dependencies have a fixed version, and CI audits the dependencies for known advisories.
A.8.25: every test suite runs in CI for each change to main, and the QA gate passes only after every job succeeded.

The script reads workflow files, not GitHub's settings or past runs. Anything it can't find or read is a problem.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKS = ".github/workflows/checks.yml"
VERIFY_ALL = "scripts/verify-all.sh"
POLICY_LAB = "engineering/grc-labs/grc-policy-as-code"
TRIGGERS = [
    "  pull_request:",
    "    types: [opened, reopened, synchronize, ready_for_review]",
    "  merge_group:",
    "  push:",
    "    branches: [main]",
    "  schedule:",
    '    - cron: "17 5 * * 1"',
    "  workflow_dispatch:",
]
GATE_RULE = ("($req | length > 0) and (($req - keys) | length == 0) and (keys | length == ($req | length)) "
             'and all(.[]; .result == "success")')
GATE_COMMAND = f"""jq -e --argjson req "$REQUIRED_JOBS" '{GATE_RULE}' <<< "$RESULTS\""""
# Installers that take the newest version unless told otherwise. The pipeline uses none of them.
OTHER_INSTALLERS = (r"\b(?:npx|pipx|uvx|npm exec|uv (?:pip|tool|run)|go install|cargo install|gem install"
                    r"|brew install|apt(?:-get)? (?:-\S+ )*install|docker (?:run|pull)|git clone|gh release download)\b")


def tracked(root: Path, *patterns: str) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *patterns],
                         cwd=root, check=True, capture_output=True, text=True).stdout
    return sorted(name for name in out.split("\0") if name and (root / name).is_file())


def commands(text: str) -> str:
    """The text without comment lines, so a commented-out command doesn't count."""
    return "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))


def joined(text: str) -> str:
    """The commands with each continued line on one line."""
    return re.sub(r"\\\n\s*", "", commands(text))


def python_suites_missing(text: str, folders: set[str]) -> set[str]:
    return folders - set(re.findall(r"discover -s (\S+) -p 'test_\*\.py'", commands(text)))


def rego_suites_missing(text: str, folders: set[str]) -> set[str]:
    text = commands(text)
    tested = " ".join(re.findall(r"opa test\b((?:[^\n]*\\\n)*[^\n]*)", text)).split()
    if f"{POLICY_LAB}/scripts/run-foundation-checks.sh" in text:
        tested.append(f"{POLICY_LAB}/policies/terraform")
    covered = {arg.rstrip("/") if not arg.endswith(".rego") else str(Path(arg).parent) for arg in tested}
    return folders - covered


def unpinned_actions(text: str) -> list[str]:
    return [use for use in re.findall(r"""\buses["']?\s*:\s*(.+)""", commands(text))
            if not re.fullmatch(r"[\w.-]+/[\w./-]+@[0-9a-f]{40} # v\d+(?:\.\d+)*", use.strip())]


def unpinned_installs(text: str) -> list[str]:
    text = joined(text)
    installs = re.findall(r"(?:\bpip3?\"? install|\bnpm (?:install|i)\b)[^\n]*", text)
    return [line for line in installs if not re.search(r"pip3?\"? install (?:--quiet )?-r \S+(?: -r \S+)*[\"']?(?: >&2)?$", line)
            ] + re.findall(OTHER_INSTALLERS + r"[^\n]*", text)


def unverified_downloads(text: str) -> list[str]:
    """Downloads without a later checksum test of the same file in the same step."""
    problems = []
    for step in re.split(r"^\s*- (?=name:|uses:|run:|&|\*)", joined(text), flags=re.M):
        lines = [re.sub(r"\$\{(\w+)\}", r"$\1", line).replace('"', "") for line in step.splitlines()]
        for number, line in enumerate(lines):
            if not re.search(r"\b(?:curl|wget)\s", line):
                continue
            target = re.search(r"\s(?:-o|--output|-O)\s+([^\s|;&]+)\s*$", line)
            if target and re.search(r"(?:\.sha256|checksums\.txt)$", target[1]):
                continue  # the list of expected checksums
            # "||" would let the step continue after a wrong checksum.
            if not target or not any(re.search(r"\bsha256sum --check\b", later) and "||" not in later
                                     and re.search(rf"(?<![\w$/.-]){re.escape(target[1])}(?![\w/-])", later)
                                     for later in lines[number + 1:]):
                problems.append(line.strip())
    return problems


def lock_problems(name: str, text: str) -> list[str]:
    packages = json.loads(text).get("packages")
    entries = [(key, value) for key, value in packages.items() if key] if isinstance(packages, dict) else []
    if not entries:
        return [f"{name}: no locked packages found"]
    return [f"{name}: {key} has no checksum or doesn't come from the npm registry" for key, value in entries
            if not str(value.get("integrity", "")).startswith("sha512-")
            or not str(value.get("resolved", "")).startswith("https://registry.npmjs.org/")]


def pinned_supply_chain(root: Path = ROOT) -> list[str]:
    """A.5.21: what the pipeline downloads has a fixed version, and CI audits the dependencies."""
    problems = []
    workflows = tracked(root, ".github/workflows/*.yml", ".github/workflows/*.yaml")
    if CHECKS not in workflows:
        return [f"{CHECKS} is missing"]
    # Scripts and local actions can install tools too.
    for name in workflows + tracked(root, "*.sh", "*Makefile", ".github/actions/*"):
        text = (root / name).read_text(encoding="utf-8")
        problems += [f"{name}: action without a fixed commit: {use}" for use in unpinned_actions(text)]
        problems += [f"{name}: install without a fixed version: {line}" for line in unpinned_installs(text)]
        problems += [f"{name}: download without a checksum test: {line}" for line in unverified_downloads(text)]
        if name in workflows:
            problems += [f"{name}: container image: {line}" for line in
                         re.findall(r"^\s*(?:image|container|services):.*", commands(text), flags=re.M)]
    checks = joined((root / CHECKS).read_text(encoding="utf-8"))
    audited = " ".join(re.findall(r'bin/pip-audit" --strict (.*)', checks)).split()
    requirements = tracked(root, "*requirements*.txt")
    if not requirements:
        problems.append("no Python requirements file found")
    for name in requirements:
        if ("-r", name) not in zip(audited, audited[1:], strict=False):
            problems.append(f"{name}: CI doesn't audit this file")
        lines = [line for line in commands((root / name).read_text(encoding="utf-8")).splitlines() if line.strip()]
        if not lines:
            problems.append(f"{name}: no requirements found")
        problems += [f"{name}: no fixed version: {line}" for line in lines
                     if not re.fullmatch(r"[a-z0-9-]+==[0-9]+(?:\.[0-9]+)*", line)]
    locks = tracked(root, "*package-lock.json")
    if locks != [f"{POLICY_LAB}/package-lock.json"]:
        problems.append(f"expected one npm lock file, in {POLICY_LAB}, but found: {', '.join(locks) or 'none'}")
    for name in locks:
        problems += lock_problems(name, (root / name).read_text(encoding="utf-8"))
    audit = (rf"^        working-directory: {re.escape(POLICY_LAB)}\n"
             r"        run: npm audit --ignore-scripts --audit-level=low$")
    if not re.search(audit, checks, flags=re.M):
        problems.append(f"{CHECKS}: CI doesn't audit the npm lock file")
    return problems


def required_tests(root: Path = ROOT) -> list[str]:
    """A.8.25: each change runs every test suite, and the gate needs every job to succeed."""
    problems = []
    if not (root / CHECKS).is_file():
        return [f"{CHECKS} is missing"]
    text = (root / CHECKS).read_text(encoding="utf-8")
    for label, patterns, find in (("Python", ("test_*.py", "**/test_*.py"), python_suites_missing),
                                  ("Rego", ("*_test.rego",), rego_suites_missing)):
        folders = {str(Path(name).parent) for name in tracked(root, *patterns)}
        if not folders:
            problems.append(f"no {label} test suite found")
        for name in (CHECKS, VERIFY_ALL):
            missing = find((root / name).read_text(encoding="utf-8"), folders)
            problems += [f"{name}: {label} tests in {folder} don't run" for folder in sorted(missing)]
    # A path or branch filter would silently leave out pull requests.
    triggers = text.partition("\non:\n")[2].partition("\npermissions:")[0]
    if [line.split("#", 1)[0].rstrip() for line in triggers.splitlines() if line.strip()] != TRIGGERS:
        problems.append(f"{CHECKS}: the triggers differ from the expected ones")
    if "permissions:\n  contents: read\n\n" not in text:
        problems.append(f"{CHECKS}: the workflow needs read-only permissions")
    active = commands(text)
    if "continue-on-error" in active or re.search(r"\|\|\s*(?:true|:|exit 0)(?!\S)|\bset \+e", active):
        problems.append(f"{CHECKS}: a step ignores failures")
    skips = [line.strip() for line in re.findall(r"^ {6,}(?:- )?if:.*", active, flags=re.M)]
    problems += [f"{CHECKS}: a condition can skip a step: {line}" for line in skips if line != "if: ${{ !cancelled() }}"]
    return problems + gate_problems(active + "\n")


def gate_problems(text: str) -> list[str]:
    jobs_section = text.partition("\njobs:\n")[2]
    parts = re.split(r"^  ([A-Za-z_][A-Za-z0-9_-]*):$\n", jobs_section, flags=re.M)
    jobs = dict(zip(parts[1::2], parts[2::2], strict=True))
    gate = jobs.pop("qa", None)
    if gate is None or not jobs:
        return [f"{CHECKS}: the QA gate or its jobs are missing"]
    expected = list(jobs)
    lines = gate.splitlines()
    wanted = {
        "it must run after a failed job too": "    if: always()",
        "it needs no permissions": "    permissions: {}",
        "it must wait for every job": "    needs: [" + ", ".join(expected) + "]",
        "it must read the results of the jobs": "          RESULTS: ${{ toJSON(needs) }}",
        "it must require every job": "          REQUIRED_JOBS: '" + json.dumps(expected, separators=(",", ":")) + "'",
        # The last command decides the result of the step.
        "it must accept only successful jobs": "          " + GATE_COMMAND,
    }
    problems = [f"{CHECKS}: QA gate: {reason}" for reason, line in wanted.items() if line not in lines]
    if not problems and next(line for line in reversed(lines) if line.strip()) != "          " + GATE_COMMAND:
        problems.append(f"{CHECKS}: QA gate: a command follows the decision")
    return problems


def run(check: Callable[[Path], list[str]], root: Path) -> list[str]:
    try:
        return check(root)
    except (OSError, ValueError, AttributeError, subprocess.SubprocessError) as error:
        return [f"the check couldn't finish: {type(error).__name__}: {error}"]


def main(root: Path = ROOT) -> int:
    failed = False
    for control, title, check in (("A.5.21", "pinned and audited components", pinned_supply_chain),
                                  ("A.8.25", "required tests", required_tests)):
        problems = run(check, root)
        failed = failed or bool(problems)
        print(f"{'FAIL' if problems else 'PASS'} {control} {title}")
        for problem in problems:
            print(f"  - {problem}")
    print("Each check tests a part of its control. See portfolio/controls.md for what it leaves open.")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
