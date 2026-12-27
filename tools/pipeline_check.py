#!/usr/bin/env python3
"""Check the build pipeline of this repository for a part of A.5.21, A.8.8, A.8.25 and A.8.28.

A.5.21: actions, tools and dependencies have a fixed version, and CI audits the dependencies for known advisories.
A.8.8: Dependabot looks for new versions in every folder with dependencies.
A.8.25: every test suite runs in CI for each change to main, and the QA gate passes only after every job succeeded.
A.8.28: CI searches all Python code for security mistakes, and nobody can switch a finding off without a reason.

The script reads workflow files and shell scripts, not GitHub's settings or past runs. It doesn't follow what Python
scripts download. It looks for mistakes and known shortcuts, and can't recognize every deliberate trick. Anything it
can't find or read is a problem.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from collections.abc import Callable
from functools import partial
from pathlib import Path

from tool_advisories import CHECKS, TOOLS, pinned_versions

ROOT = Path(__file__).resolve().parents[1]
VERIFY_ALL = "scripts/verify-all.sh"
SUITES = "scripts/test-python.sh"
# The only lines that the list of suites may contain besides the suites. Anything else could hide a failure.
SUITES_FRAME = ["set -euo pipefail", 'cd "$(dirname "${BASH_SOURCE[0]}")/.."', 'PYTHON="${PYTHON:-python3}"']
# The collector isn't in the list, because CI measures its coverage while its tests run.
COVERAGE = [r"coverage run --branch --source=evidence-collector --omit='\*/test_\*' "
            r"-m unittest discover -s evidence-collector -p 'test_\*\.py'",
            r"coverage report --show-missing --fail-under=(?:8[89]|9\d|100)"]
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
OTHER_INSTALLERS = (r"\b(?:npm (?!ci --ignore-scripts(?:\n|$)|ci before |audit )\S+|npx|yarn|pnpm|bunx?|pipx|uvx|conda install|uv (?:pip|tool|run)|go install|cargo install|gem install"
                    r"|brew install|apt(?:-get)? (?:-\S+ )*install|docker (?:run|pull)|git clone|gh release download)(?!\S)")

DEPENDABOT = ".github/dependabot.yml"
# Which files show that a folder has dependencies of a type. The types from "uv" on aren't in use yet.
MANIFESTS = {
    "pip": ("*requirements*.txt", "*requirements*.in", "*pyproject.toml", "*setup.cfg", "*setup.py", "*Pipfile"),
    "npm": ("*package.json",),
    "terraform": ("*.tf", "*.terraform.lock.hcl"),
    "uv": ("*uv.lock",),
    "docker": ("*Dockerfile*",),
    "gomod": ("*go.mod",),
    "cargo": ("*Cargo.toml",),
    "bundler": ("*Gemfile",),
    "gitsubmodule": ("*.gitmodules",),
    "pre-commit": ("*.pre-commit-config.yaml",),
}
UPDATE_ENTRY = re.compile(
    r"  - package-ecosystem: (?P<type>[a-z-]+)\n"
    r"    directories:\n(?P<folders>(?:      - /\S*\n)+)"
    r"    schedule:\n      interval: monthly\n"
    r"    groups:\n      [a-z-]+:\n        patterns: \[\"\*\"\]\n"
)
RUFF_RULES = ["[lint]", 'select = ["E9", "F", "B", "S"]', 'ignore = ["S603", "S607"]',
              "[lint.per-file-ignores]", '"**/test_*.py" = ["S101"]']
LINT = "scripts/lint.sh"
# With the names of all files, no ignore file and no default of ruff can leave one out.
SEARCH = "git ls-files -z --cached --others --exclude-standard '*.py' | xargs -0 ruff check --"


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


def suite_list_problems(text: str) -> list[str]:
    """Every line of the list is its frame or one plain test command."""
    lines = [line for line in commands(text).splitlines() if line.strip()]
    if lines[:len(SUITES_FRAME)] != SUITES_FRAME:
        return [f"{SUITES}: the first commands must be: {'; '.join(SUITES_FRAME)}"]
    suite = re.compile(r"\"\$PYTHON\" -B -m unittest discover -s [\w./-]+ -p 'test_\*\.py'")
    return [f"{SUITES}: not a plain test command: {line}" for line in lines[len(SUITES_FRAME):] if not suite.fullmatch(line)]


def python_suites_missing(text: str, folders: set[str], suites: str = "") -> set[str]:
    if re.search(rf"^\s*(?:run: )?(?:PYTHON=\"\$PYTHON\" )?{re.escape(SUITES)}$", joined(text), flags=re.M):
        text = f"{text}\n{suites}"
    # Match the whole line. Text around the command, such as "echo", "|| true" or "&", can hide a failure.
    python = r"(?:python3?|\"\$[\w/$-]+\")"
    return folders - set(re.findall(rf"^\s*(?:run: )?{python} -B -m unittest discover -s (\S+) -p 'test_\*\.py'(?: -v)?$",
                                    joined(text), flags=re.M))


def rego_suites_missing(text: str, folders: set[str], lab_script: str = "") -> set[str]:
    tested = " ".join(re.findall(r"^\s*(?:run: )?opa test ([\w./ -]+)$", joined(text), flags=re.M)).split()
    if re.search(rf"^\s*(?:run: )?{POLICY_LAB}/scripts/run-foundation-checks\.sh$", joined(text), flags=re.M):
        folder = re.search(r'^policy_dir="\$\{project_dir\}/([\w/-]+)"$', lab_script, flags=re.M)
        if folder and re.search(r'^opa test "\$\{policy_dir\}" --fail-on-empty$', lab_script, flags=re.M):
            tested.append(f"{POLICY_LAB}/{folder[1]}")
    covered = {arg.rstrip("/") if not arg.endswith(".rego") else str(Path(arg).parent) for arg in tested}
    return folders - covered


def unpinned_actions(text: str) -> list[str]:
    return [use for use in re.findall(r"""\buses["']?\s*:\s*(.+)""", commands(text))
            if not re.fullmatch(r"[\w.-]+/[\w./-]+@[0-9a-f]{40} # v\d+(?:\.\d+)*", use.strip())]


def unpinned_installs(text: str) -> list[str]:
    text = re.sub(r"^\s*(?:- )?name:.*", "", joined(text), flags=re.M)
    installs = re.findall(r"\bpip3?\"? [^\n]*\binstall\b[^\n]*|\bpip3?\"? install\b[^\n]*", text)
    return [line for line in installs
            if not re.fullmatch(r"pip3?\"? install (?:--quiet )?--require-hashes (?:--no-build-isolation )?"
                                r"-r [^\s\"]+(?: -r [^\s\"]+)*(?:\" >&2)?", line)
            ] + re.findall(OTHER_INSTALLERS + r"[^\n]*", text)


def isolated_builds(text: str) -> list[str]:
    """Installs that build a package, for which pip would fetch build tools without a checksum."""
    return [line.strip() for line in joined(text).splitlines() if re.search(r"\bpip3?\"? install\b", line)
            and any(f"-r {name}" in line for name in BUILT_HERE) and "--no-build-isolation" not in line]


def unverified_downloads(text: str) -> list[str]:
    """Downloads that no later line of the same step compares with a checksum, or that are used before that."""
    problems = []
    for step in re.split(r"^\s*- (?=name:|uses:|run:|&|\*)", joined(text), flags=re.M):
        lines = [re.sub(r"\$\{(\w+)\}", r"$\1", line).replace('"', "") for line in step.splitlines()]
        for number, line in enumerate(lines):
            if re.search(r"\burllib|\burlretrieve\b|\brequests\.get\b", line):
                problems.append(line.strip())
            if not re.search(r"\b(?:curl|wget)\s", line):
                continue
            # Whoever replaces the file can replace the checksum next to it, so the checksum belongs into this repository.
            if re.search(r"\S*(?:sha256|checksum|\.sig\b)\S*", " ".join(re.findall(r"https?://\S+", line)), flags=re.I):
                problems.append(line.strip())
                continue
            target = re.search(r"\s(?:-o|--output|-O)\s+([^\s|;&]+)\s*$", line)
            verified = False
            for later in lines[number + 1:] if target else []:
                if not re.search(rf"(?<![\w$/.-]){re.escape(target[1])}(?![\w/-])", later):
                    continue
                # "||" would let the step continue after a wrong checksum.
                verified = bool(re.search(r"\bsha256sum --check\b", later)) and "||" not in later
                if verified or re.search(r"\b(?:chmod|mv|cp|install|tar|unzip|sudo|bash|sh|python3?)\s", later):
                    break
            if not verified:
                problems.append(line.strip())
    return problems


def floating_versions(text: str) -> list[str]:
    """Runners, tool versions and download addresses that can point to something else tomorrow."""
    text = joined(text)
    fixed = set(re.findall(r'^\s*(\w+_VERSION): "\d+(?:\.\d+)+"$', text, flags=re.M))
    found = [line.strip() for line in re.findall(
        r"^\s*(?:runs-on:(?! ubuntu-\d+\.\d+$)|[\w-]+-version:(?! \"\d)).*|^\s*\w+_VERSION:(?! \"\d+(?:\.\d+)+\"$).*"
        r"|.*\b\w+_VERSION=.*", text, flags=re.M)]
    for line in text.splitlines():
        if not re.search(r"\b(?:curl|wget)\s", line):
            continue
        urls = re.findall(r"https?://[^\s\"']+", line)
        # One part of the address must be a full version, either as a number or as a variable with a fixed value.
        if not urls or not all(any(re.fullmatch(r"v?\d+(?:\.\d+)+", part) or
                                   ((name := re.fullmatch(r"v?\$\{(\w+)\}", part)) and name[1] in fixed)
                                   for part in url.split("/")[3:-1]) for url in urls):
            found.append(line.strip())
    return found


def lock_problems(name: str, text: str) -> list[str]:
    packages = json.loads(text).get("packages")
    entries = [(key, value) for key, value in packages.items() if key] if isinstance(packages, dict) else []
    if not entries:
        return [f"{name}: no locked packages found"]
    return [f"{name}: {key} has no checksum or doesn't come from the npm registry" for key, value in entries
            if not str(value.get("integrity", "")).startswith("sha512-")
            or not str(value.get("resolved", "")).startswith("https://registry.npmjs.org/")]


PIN = r"[a-z0-9-]+==[0-9]+(?:\.[0-9]+)*"
ONLY_READY_MADE = "--only-binary=:all:"
# Building a package runs its code with build tools that a lock file for the package doesn't cover. This one has no
# ready-made file. Its build tools have their own lock file, and --no-build-isolation makes pip use them.
BUILT_HERE = {"tools/requirements-dev.txt": "--no-binary=actionlint-py"}


def python_lock_problems(name: str, text: str, source: str) -> list[str]:
    """Every package in the lock file has a version and a checksum, and the .in file asks for the same versions."""
    if not source:
        return [f"{name}: the .in file with the direct packages is missing"]
    settings = [ONLY_READY_MADE] + ([BUILT_HERE[name]] if name in BUILT_HERE else [])
    lines = [line.strip() for line in joined(text).splitlines() if line.strip()]
    wanted = [line.split("#")[0].strip() for line in commands(source).splitlines() if line.strip()]
    pins = {line.split()[0] for line in lines}
    problems = [f"{name}: no version with a checksum: {line[:80]}" for line in lines[len(settings):]
                if not re.fullmatch(rf"{PIN}(?: --hash=sha256:[0-9a-f]{{64}})+", line)]
    if [line.replace(" ", "=") for line in lines[:len(settings)]] != settings or wanted[:len(settings)] != settings:
        problems.append(f"{name}: both files must start with: {' '.join(settings)}")
    if not wanted[len(settings):]:
        problems.append(f"{name}: no requirements found")
    problems += [f"{name}: differs from the .in file: {line}" for line in wanted[len(settings):]
                 if not re.fullmatch(PIN, line) or line not in pins]
    return problems


TOOL_AUDIT_STEP = ("      - name: Check pinned tool releases with OSV\n"
                   "        run: python3 tools/tool_advisories.py")
SCHEMA_URL = re.compile(
    r"https://(?:github\.com/usnistgov/OSCAL/releases/download/v[\d.]+/oscal_assessment-results_schema\.json"
    r"|raw\.githubusercontent\.com/CycloneDX/specification/refs/tags/[\d.]+/schema/\$\{fname\})"
)


def unaudited_downloads(name: str, text: str) -> list[str]:
    covered = {url for url, _ in TOOLS.values()} if name == CHECKS else set()
    problems = []
    for line in joined(text).splitlines():
        if not re.search(r"""\b(?:curl|wget)["']?\s""", line):
            continue
        urls = re.findall(r"""https?://[^\s"']+""", line)
        if not urls or any(url not in covered and not (name == CHECKS and SCHEMA_URL.fullmatch(url)) for url in urls):
            problems.append(f"{name}: download is outside the pinned tool advisory check: {line.strip()}")
    return problems


def tool_audit_problems(text: str) -> list[str]:
    job = re.search(r"^  dependency-audit:\n((?: +[^\n]*\n|\n)*)", commands(text) + "\n", re.M)
    if job:
        header, _, steps = job[1].partition("    steps:\n")
        blocks = re.split(r"^      (?=- )", steps, flags=re.M)
        if (not re.search(r"^    (?:if|continue-on-error)\s*:", header, re.M)
                and sum("      " + block.rstrip() == TOOL_AUDIT_STEP for block in blocks) == 1):
            return []
    return [f"{CHECKS}: dependency-audit must run the pinned tool advisory check without conditions"]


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
        problems += [f"{name}: install without fixed versions and checksums: {line}" for line in unpinned_installs(text)]
        problems += [f"{name}: build tools without checksums: {line}" for line in isolated_builds(text)]
        problems += unaudited_downloads(name, text)
        problems += [f"{name}: download without a checksum test, or a checksum from the same place as the file: {line}"
                     for line in unverified_downloads(text)]
        if name in workflows:
            problems += [f"{name}: container image: {line.strip()}" for line in
                         re.findall(r"^\s*(?:image|container|services):.*", commands(text), flags=re.M)]
            problems += [f"{name}: floating version: {line}" for line in floating_versions(text)]
    workflow = (root / CHECKS).read_text(encoding="utf-8")
    problems += tool_audit_problems(workflow)
    try:
        pinned_versions(workflow)
    except ValueError as error:
        problems.append(str(error))
    if not (root / "tools/tool_advisories.py").is_file():
        problems.append("tools/tool_advisories.py is missing")
    checks = joined(workflow)
    audited = " ".join(re.findall(r'^\s*"\$RUNNER_TEMP/audit/bin/pip-audit" --strict --require-hashes --disable-pip((?: -r \S+)+)$',
                                  checks, flags=re.M)).split()
    requirements = tracked(root, "*requirements*.txt")
    if not requirements:
        problems.append("no Python requirements file found")
    for name in requirements:
        if ("-r", name) not in zip(audited, audited[1:], strict=False):
            problems.append(f"{name}: CI doesn't audit this file")
        source = root / name.replace(".txt", ".in")
        problems += python_lock_problems(name, (root / name).read_text(encoding="utf-8"),
                                         source.read_text(encoding="utf-8") if source.is_file() else "")
    problems += [f"{name}: no lock file with checksums" for name in tracked(root, "*requirements*.in")
                 if name.replace(".in", ".txt") not in requirements]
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


def folders_of(root: Path, *patterns: str) -> set[str]:
    """The folders of the files, written from the top of the repository: "/" or "/.github/actions/x"."""
    return {(Path("/") / name).parent.as_posix() for name in tracked(root, *patterns)}


def updated_folders(text: str) -> dict[str, list[str]]:
    """The folders in Dependabot's settings. A line in another form is an error, so it can't switch updates off unseen."""
    body = "".join(line + "\n" for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#"))
    entries = list(UPDATE_ENTRY.finditer(body))
    if not entries or body != "version: 2\nupdates:\n" + "".join(entry[0] for entry in entries):
        raise ValueError("a setting has an unexpected form")
    if len({entry["type"] for entry in entries}) != len(entries):
        raise ValueError("a type is there twice")
    return {entry["type"]: [line.split("- ", 1)[1] for line in entry["folders"].splitlines()] for entry in entries}


def dependency_updates(root: Path = ROOT) -> list[str]:
    """A.8.8: Dependabot looks for new versions in every folder with dependencies."""
    if not (root / DEPENDABOT).is_file():
        return [f"{DEPENDABOT} is missing"]
    try:
        found = updated_folders((root / DEPENDABOT).read_text(encoding="utf-8"))
    except ValueError as error:
        return [f"{DEPENDABOT}: {error}"]
    # "/" stands for all workflows. An action of this repository can use other actions too.
    wanted = {"github-actions": {"/"} | folders_of(root, "*action.yml", "*action.yaml")}
    for kind, patterns in MANIFESTS.items():
        wanted[kind] = folders_of(root, *patterns)
    problems = []
    for kind in sorted(wanted.keys() | found.keys()):
        listed = set(found.get(kind, []))
        problems += [f"{DEPENDABOT}: {kind} in {folder} is missing" for folder in sorted(wanted.get(kind, set()) - listed)]
        problems += [f"{DEPENDABOT}: no {kind} dependencies in {folder}" for folder in sorted(listed - wanted.get(kind, set()))]
    # Dependabot finds a provider only if its source and its version have their own lines.
    problems += [f"{name}: Dependabot can't update a provider on one line" for name in tracked(root, "*.tf")
                 if re.search(r"^[^#\n]*\{[^#\n}]*\bsource\s*=", (root / name).read_text(encoding="utf-8"), flags=re.M)]
    return problems


def required_tests(root: Path = ROOT) -> list[str]:
    """A.8.25: each change runs every test suite, and the gate needs every job to succeed."""
    problems = []
    if not (root / CHECKS).is_file():
        return [f"{CHECKS} is missing"]
    text = (root / CHECKS).read_text(encoding="utf-8")
    suites = (root / SUITES).read_text(encoding="utf-8")
    problems += suite_list_problems(suites)
    lab_script = (root / POLICY_LAB / "scripts/run-foundation-checks.sh").read_text(encoding="utf-8")
    for label, patterns, find in (("Python", ("test_*.py", "**/test_*.py"), partial(python_suites_missing, suites=suites)),
                                  ("Rego", ("*_test.rego",), partial(rego_suites_missing, lab_script=lab_script))):
        folders = {str(Path(name).parent) for name in tracked(root, *patterns)}
        if not folders:
            problems.append(f"no {label} test suite found")
        for name in (CHECKS, VERIFY_ALL):
            missing = find((root / name).read_text(encoding="utf-8"), folders)
            problems += [f"{name}: {label} tests in {folder} don't run" for folder in sorted(missing)]
    if not all(re.search(rf"^\s*{command}$", joined(text), flags=re.M) for command in COVERAGE):
        problems.append(f"{CHECKS}: the collector tests don't run with a coverage limit of at least 88%")
    if re.search(r"^\s*(?:- )?PYTHON\s*:", commands(text), flags=re.M):
        problems.append(f"{CHECKS}: PYTHON is set, so {SUITES} could run another program instead of the tests")
    return problems + workflow_problems(text)


def workflow_problems(text: str) -> list[str]:
    """Ways in which a job in CI can be left out or fail without anybody noticing."""
    problems = []
    # A path or branch filter would silently leave out pull requests.
    triggers = text.partition("\non:\n")[2].partition("\npermissions:")[0]
    if [line.split("#", 1)[0].rstrip() for line in triggers.splitlines() if line.strip()] != TRIGGERS:
        problems.append(f"{CHECKS}: the triggers differ from the expected ones")
    active = commands(text)
    if "permissions:\n  contents: read\n\n" not in text or len(re.findall(r"\bpermissions\b", active)) != 2:
        problems.append(f"{CHECKS}: only the read-only permissions of the workflow and none for the gate are allowed")
    if re.search(r"\bcontinue-on-error\b|\|\||\bset \+|^\s*defaults:|\bshell:(?! bash$)", active, flags=re.M):
        problems.append(f"{CHECKS}: a step can ignore a failure")
    # YAML accepts quoted keys. They would hide a setting from the other rules.
    if re.search(r"""^\s*(?:- )?(["'])[\w-]+\1\s*:""", active, flags=re.M):
        problems.append(f"{CHECKS}: a key is in quotes")
    skips = [line.strip() for line in active.splitlines()
             if re.match(r"\s*(?:- )?if\s*:|.*\bthen\b|(?:.*[;&]|\s*(?:run: )?)\s*exit\b", line)]
    problems += [f"{CHECKS}: a condition can skip a job or a step: {line}" for line in skips
                 if line not in ("if: ${{ !cancelled() }}", "if: always()")]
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


def suppressed_findings(name: str, text: str) -> list[str]:
    """Comments that switch off a security rule without naming it and giving a reason."""
    problems = []
    for number, line in enumerate(text.splitlines(), 1):
        if re.search(r"#\s*(?:ruff|flake8)\s*:", line, flags=re.I):
            problems.append(f"{name}:{number}: switches rules off for more than one line")
        for comment in re.findall(r"#\s*noqa\b(.*)", line, flags=re.I):
            # ruff also accepts other spellings, such as joined codes. Only this one shows clearly what is off.
            codes = re.fullmatch(r": ([A-Z]+\d+(?:, [A-Z]+\d+)*)( - \w.{9,})?", comment)
            if not codes:
                problems.append(f"{name}:{number}: must read 'noqa: RULE' or 'noqa: RULE - reason'")
            elif re.search(r"\bS\d", codes[1]) and not codes[2]:
                problems.append(f"{name}:{number}: accepts a security finding without a reason")
    return problems


def secure_coding(root: Path = ROOT) -> list[str]:
    """A.8.28: CI searches every Python file for security mistakes and fails if it finds one."""
    if not (root / CHECKS).is_file():
        return [f"{CHECKS} is missing"]
    text = (root / CHECKS).read_text(encoding="utf-8")
    problems = workflow_problems(text)
    if not re.search(r"^        run: scripts/lint\.sh$", text, flags=re.M):
        problems.append(f"{CHECKS}: no step runs {LINT}")
    lint = commands((root / LINT).read_text(encoding="utf-8")).splitlines()
    if SEARCH not in lint or "set -euo pipefail" not in lint:
        problems.append(f"{LINT}: it doesn't stop after a finding in the Python code")
    if any(re.search(r"\bset \+|\bexit 0\b|\btrap\b", line) for line in lint):
        problems.append(f"{LINT}: a command can hide a finding")
    rules = [line for line in commands((root / "ruff.toml").read_text(encoding="utf-8")).splitlines() if line.strip()]
    if rules != RUFF_RULES:
        problems.append("ruff.toml: the rules differ from the expected ones")
    others = tracked(root, "*pyproject.toml", "*ruff.toml")
    if others != ["ruff.toml"]:
        problems.append(f"more than one place for the rules: {', '.join(others)}")
    files = tracked(root, "*.py")
    if not files:
        problems.append("no Python code found")
    for name in files:
        problems += suppressed_findings(name, (root / name).read_text(encoding="utf-8"))
    return problems


def run(check: Callable[[Path], list[str]], root: Path) -> list[str]:
    try:
        return check(root)
    except (OSError, ValueError, AttributeError, subprocess.SubprocessError) as error:
        return [f"the check couldn't finish: {type(error).__name__}: {error}"]


def main(root: Path = ROOT) -> int:
    failed = False
    for control, title, check in (("A.5.21", "pinned and audited components", pinned_supply_chain),
                                  ("A.8.8", "monthly search for updates", dependency_updates),
                                  ("A.8.25", "required tests", required_tests),
                                  ("A.8.28", "search for security mistakes", secure_coding)):
        problems = run(check, root)
        failed = failed or bool(problems)
        print(f"{'FAIL' if problems else 'PASS'} {control} {title}")
        for problem in problems:
            print(f"  - {problem}")
    print("Each check tests a part of its control. See portfolio/controls.md for what it leaves open.")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
