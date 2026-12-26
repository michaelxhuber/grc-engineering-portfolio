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
import shlex
import subprocess
import sys
from collections.abc import Callable
from functools import partial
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


def python_suites_missing(text: str, folders: set[str]) -> set[str]:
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
            if not re.fullmatch(r"pip3?\"? install (?:--quiet )?-r [^\s\"]+(?: -r [^\s\"]+)*(?:\" >&2)?", line)
            ] + re.findall(OTHER_INSTALLERS + r"[^\n]*", text)


# A digest stored in this repository: a workflow env entry or a shell
# assignment with a full 64-hex value. A checksum file downloaded from the
# same release, or a variable with no stored value, does not count.
STORED_DIGEST = re.compile(
    r"""^\s*["']?([A-Z][A-Z0-9_]*_SHA256)["']?\s*(?::|=)\s*["']?[0-9a-f]{64}["']?\s*(?:#.*)?$""",
    re.MULTILINE,
)
DIGEST_REFERENCE = re.compile(r"\$\{?([A-Z][A-Z0-9_]*_SHA256)\b\}?")
RUN_KEY = re.compile(r"""^(\s*)(?:-\s*)?["']?run["']?\s*:\s*(.*)$""")
# Block scalar header: | or >, chomping (+/-) and an explicit indentation
# indicator (1-9) in either order, then an optional comment: |2, >-2, |+2.
BLOCK_SCALAR = re.compile(r"[|>](?:[+-][1-9]?|[1-9][+-]?)?(?:\s+#.*)?")
ENV_ENTRY = re.compile(r"""^(\s*)["']?([A-Z][A-Z0-9_]*_SHA256)["']?\s*:\s*(.*?)\s*$""")
ENV_FLOW_ENTRY = re.compile(
    r"""["']?([A-Z][A-Z0-9_]*_SHA256)["']?\s*:\s*("[^"]*"|'[^']*'|[^,}\s]+)"""
)


def stored_digests(text: str) -> set[str]:
    return set(STORED_DIGEST.findall(text))


def _without_comment(line: str) -> str:
    """A shell line without its comment, respecting quotes.

    Only a ``#`` at the start of a word outside quotes starts a comment,
    so a commented-out check cannot count and URL fragments survive.
    """
    quote = ""
    escaped = False
    for index, char in enumerate(line):
        if escaped:
            escaped = False
        elif char == "\\" and quote != "'":
            escaped = True
        elif quote:
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
        elif char == "#" and (index == 0 or line[index - 1] in " \t;|&()"):
            return line[:index].rstrip()
    return line


def _split(command: str, operators: bool) -> list[tuple[str, str]]:
    """Quote-aware split into pipelines (operators) or pipe segments.

    Quoted text stays together, so ``echo "x | sha256sum --check"`` is one
    echo, not a verification. With operators, returns the operator before
    each pipeline, which shows a check that ``||`` can ignore.
    """
    parts, operator, current, quote, escaped, index = [], "", [], "", False, 0
    while index < len(command):
        char = command[index]
        if escaped:
            current.append(char)
            escaped = False
        elif char == "\\" and quote != "'":
            current.append(char)
            escaped = True
        elif quote:
            current.append(char)
            if char == quote:
                quote = ""
        elif char in "\"'":
            quote = char
            current.append(char)
        elif operators and command[index:index + 2] in {"&&", "||"}:
            parts.append((operator, "".join(current).strip()))
            operator, current = command[index:index + 2], []
            index += 1
        elif operators and (char == ";" or (char == "&" and command[index + 1:index + 2] != ">"
                                           and not "".join(current).rstrip().endswith(">"))):
            parts.append((operator, "".join(current).strip()))
            operator, current = char, []
        elif not operators and char == "|":
            parts.append(("", "".join(current).strip()))
            current = []
        else:
            current.append(char)
        index += 1
    parts.append((operator, "".join(current).strip()))
    return [(op, text) for op, text in parts if text]


def _word(segment: str) -> str:
    """The program a segment runs, past assignments and wrappers."""
    try:
        words = shlex.split(segment.lstrip(" ("))
    except ValueError:
        words = segment.replace('"', " ").replace("'", " ").split()
    index = 0
    while index < len(words):
        word = words[index].rsplit("/", 1)[-1]
        if re.fullmatch(r"[A-Za-z_]\w*=.*", words[index], flags=re.DOTALL) or word in {"sudo", "command", "env", "nohup", "nice"}:
            index += 1
        elif word == "timeout":
            index += 1
            while index < len(words) and re.fullmatch(r"-\S+|\d+(?:\.\d+)?[smhd]?", words[index]):
                index += 1
        else:
            return word
    return ""


def _is_stored_value(value: str) -> bool:
    """A literal 64-hex digest, quoted or not, with an optional comment."""
    value = value.strip()
    if value[:1] in {"\'", '"'}:
        end = value.find(value[0], 1)
        if end < 0:
            return False
        rest = value[end + 1:].strip()
        return re.fullmatch(r"[0-9a-f]{64}", value[1:end]) is not None and (
            not rest or rest.startswith("#")
        )
    return re.fullmatch(r"[0-9a-f]{64}(?:\s+#.*)?", value) is not None


def _env_overrides(lines: list[str], max_indent: int | None = None) -> set[str]:
    """``*_SHA256`` names an ``env:`` entry sets to a non-stored value.

    A step-level ``env:`` entry such as ``${{ vars.TOOL_SHA256 }}``
    shadows the digest stored at workflow level. Lines inside a ``run:``
    block are shell, not env entries, and are skipped. With
    ``max_indent``, only workflow/job-level entries count.
    """
    overridden: set[str] = set()
    index = 0
    while index < len(lines):
        line = lines[index]
        match = RUN_KEY.match(line)
        index += 1
        if match:
            if BLOCK_SCALAR.fullmatch(match[2].strip()):
                # Skip the block by its content indentation: the first
                # non-blank line sets it, so an env: key after an unnamed
                # "- run: |" step (whose key sits at the step indent) is
                # still seen once the block dedents below the content.
                content_indent = None
                while index < len(lines):
                    following = lines[index]
                    if following.strip():
                        indent = len(following) - len(following.lstrip())
                        if content_indent is None:
                            content_indent = indent
                        elif indent < content_indent:
                            break
                    index += 1
            continue
        entry = ENV_ENTRY.match(line)
        if entry and (max_indent is None or len(entry[1]) <= max_indent):
            if not _is_stored_value(entry[3]):
                overridden.add(entry[2])
        elif re.match(r"\s*[\"']?env[\"']?\s*:\s*\{", line):
            indent = len(line) - len(line.lstrip())
            if max_indent is None or indent <= max_indent:
                overridden |= {
                    name for name, value in ENV_FLOW_ENTRY.findall(line)
                    if not _is_stored_value(value)
                }
    return overridden


def _pipelines(text: str) -> list[tuple[str, str]]:
    """Ordered shell pipelines of one step or script, comments removed.

    In a workflow only ``run:`` content counts, inline quoted or block, so
    a step name cannot pose as a download or a check. ``bash -c`` and
    ``eval`` bodies are expanded where they run.
    """
    shell, lines, index = [], text.splitlines(), 0
    workflow = any(RUN_KEY.match(line) for line in lines)
    while index < len(lines):
        match = RUN_KEY.match(lines[index]) if workflow else None
        if workflow and not match:
            index += 1
            continue
        if not workflow:
            shell.append(lines[index])
            index += 1
            continue
        indent, value = lines[index].index("run", len(match[1])), match[2].strip()
        index += 1
        if BLOCK_SCALAR.fullmatch(value):
            while index < len(lines) and (not lines[index].strip()
                                          or len(lines[index]) - len(lines[index].lstrip()) > indent):
                shell.append(lines[index].strip())
                index += 1
        elif value:
            if len(value) >= 2 and value[0] == value[-1] == '"':
                try:
                    value = str(json.loads(value))
                except ValueError:
                    value = value[1:-1].replace('\\"', '"')
            elif len(value) >= 2 and value[0] == value[-1] == "'":
                value = value[1:-1].replace("''", "'")
            shell.append(value)
    pipelines, pending = [], ""
    for line in shell:
        stripped = _without_comment(line.strip())
        if not stripped:
            continue
        pending = f"{pending} {stripped.rstrip(chr(92)).strip()}".strip() if pending else stripped.rstrip("\\").strip()
        if not stripped.endswith("\\"):
            pipelines.extend(_split(pending, operators=True))
            pending = ""
    if pending:
        pipelines.extend(_split(pending, operators=True))
    expanded = []
    for operator, pipeline in pipelines:
        segments = [text for _op, text in _split(pipeline, operators=False)]
        inner = ""
        if len(segments) == 1 and _word(segments[0]) in {"bash", "sh", "eval"}:
            try:
                words = shlex.split(segments[0])
            except ValueError:
                words = []
            if "-c" in words and words.index("-c") + 1 < len(words):
                inner = words[words.index("-c") + 1]
            elif _word(segments[0]) == "eval" and len(words) > 1:
                inner = " ".join(words[1:])
        if inner:
            inside = _split(_without_comment(inner), operators=True)
            if inside:
                expanded.append((operator, inside[0][1]))
                expanded.extend(inside[1:])
        else:
            expanded.append((operator, pipeline))
    return expanded


def _references(pipeline: str, target: str) -> bool:
    target = re.sub(r"\$\{(\w+)\}", r"$\1", target.strip("\"'"))
    prefix = r"(?:\./)?" if not target.startswith(("/", "$")) else ""
    return re.search(rf"(?<![\w./$-]){prefix}{re.escape(target)}(?![\w./-])",
                     re.sub(r"\$\{(\w+)\}", r"$\1", pipeline)) is not None


def _download_target(segment: str, urls: list[str]) -> str | None:
    try:
        words = shlex.split(segment)
    except ValueError:
        words = segment.replace('"', " ").replace("'", " ").split()
    program = _word(segment)
    for index, word in enumerate(words):
        value = None
        if word in {"-o", "--output"} or (program == "wget" and word in {"-O", "--output-document"}):
            value = words[index + 1] if index + 1 < len(words) else None
        elif word.startswith(("--output=", "--output-document=")):
            value = word.split("=", 1)[1]
        elif program == "curl" and re.fullmatch(r"-[A-Za-z]*o", word):
            value = words[index + 1] if index + 1 < len(words) else None
        elif program == "curl" and re.fullmatch(r"-[A-Za-z]*o.+", word):
            value = word[word.index("o") + 1:]
        elif program == "wget" and re.fullmatch(r"-[A-Za-z]*O.+", word):
            value = word[word.index("O") + 1:]
        if value:
            return value
    if urls and (program == "wget" or any(re.fullmatch(r"-[A-Za-z]*O", word) for word in words)):
        return urls[0].split("?", 1)[0].rstrip("/").rsplit("/", 1)[-1]
    redirect = re.search(r">>?\s*([^\s|;&]+)", segment)
    return redirect.group(1).strip("\"'") if redirect else None


def unverified_downloads(text: str, declared: set[str] | None = None) -> list[str]:
    """Downloads not verified against a stored digest before first use.

    Any host counts, quoted inline ``run:`` values count, and the check
    must be a real non-comment ``sha256sum --check`` pipeline after the
    download and before the file is used, using a digest stored in this
    repository. ``||`` after the check would ignore a mismatch.
    """
    stored = stored_digests(text) | (declared or set())
    if any(RUN_KEY.match(line) for line in text.splitlines()):
        # A workflow- or job-level env entry (indented at most 6) that
        # sets a digest to a non-stored value shadows the stored one.
        stored -= _env_overrides(text.splitlines(), max_indent=6)
    problems = []
    steps = re.split(r"^\s*- (?=[\"']?(?:name|run|uses)[\"']?\s*:|&|\*)", text, flags=re.M)
    for step in steps:
        pipelines = _pipelines(step)
        # Overwriting a stored digest from a downloaded file means the
        # value checked against is no longer the stored one.
        overwritten = {
            name for _operator, pipeline in pipelines
            for name in re.findall(
                r"(?:^|\s)(?:export\s+)?([A-Z][A-Z0-9_]*_SHA256)="
                r"(?![\"']?[0-9a-f]{64}[\"']?(?:\s|$))", pipeline)
        } | {
            name for _operator, pipeline in pipelines
            if _word(_split(pipeline, operators=False)[0][1]) == "read"
            for name in re.findall(r"\b([A-Z][A-Z0-9_]*_SHA256)\b", pipeline)
        }
        stored_step = stored - overwritten - _env_overrides(step.splitlines())
        for position, (_operator, pipeline) in enumerate(pipelines):
            segments = [part for _op, part in _split(pipeline, operators=False)]
            if any(re.search(r"\burllib|\burlretrieve\b|\brequests\.get\b", part)
                   and _word(part) not in {"echo", "printf"} for part in segments):
                problems.append(pipeline.strip())
            for segment in segments:
                if _word(segment) not in {"curl", "wget"}:
                    continue
                if re.search(r"(?:^|\s)(?:--version|--help|-V|-h)(?:\s|$)", segment):
                    continue
                urls = [url.rstrip(").,") for url in
                        re.findall(r"https?://[^\s\"'\\|;&<>]+", segment, flags=re.I)]
                downloads = [url for url in urls
                             if not re.search(r"(?:checksums?\.txt|\.sha(?:256|512))(?:[?#\"'\\\s]|$)",
                                              url, flags=re.I)]
                if urls and not downloads:
                    continue  # A checksum sidecar alone installs nothing.
                target = _download_target(segment, downloads) if downloads else None
                verified = False
                if target is not None:
                    for later in range(position + 1, len(pipelines)):
                        later_operator, later_pipeline = pipelines[later]
                        if not _references(later_pipeline, target):
                            continue
                        later_segments = [part for _op, part in _split(later_pipeline, operators=False)]
                        attempted = any(_word(part) == "sha256sum"
                                        and re.search(r"(?:^|\s)(?:--check|-c)(?:\s|$)", part)
                                        for part in later_segments)
                        if attempted:
                            refs = set(DIGEST_REFERENCE.findall(later_pipeline))
                            verified = bool(refs & stored_step) or bool(
                                re.search(r"(?<![0-9a-fA-F])[0-9a-f]{64}(?![0-9a-fA-F])", later_pipeline))
                            if later_operator == "||" or (later + 1 < len(pipelines)
                                                          and pipelines[later + 1][0] == "||"):
                                verified = False
                            break
                        if (len(later_segments) == 1
                                and _word(later_segments[0]) in {"echo", "printf", "ls", "file", "stat", "test", "[", "true", ":"}
                                and not re.search(r">>?\s*\S*" + re.escape(target.strip("\"'")), later_pipeline)):
                            continue  # Printing or stat-ing the file is not using it.
                        break  # Used, overwritten or executed before any check.
                if not verified:
                    problems.append(pipeline.strip())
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


def pinned_supply_chain(root: Path = ROOT) -> list[str]:
    """A.5.21: what the pipeline downloads has a fixed version, and CI audits the dependencies."""
    problems = []
    workflows = tracked(root, ".github/workflows/*.yml", ".github/workflows/*.yaml")
    if CHECKS not in workflows:
        return [f"{CHECKS} is missing"]
    # Digests stored in the workflow env are available to its steps and
    # to scripts those steps call; each file may also store its own.
    declared = stored_digests((root / CHECKS).read_text(encoding="utf-8"))
    # Scripts and local actions can install tools too.
    for name in workflows + tracked(root, "*.sh", "*Makefile", ".github/actions/*"):
        text = (root / name).read_text(encoding="utf-8")
        problems += [f"{name}: action without a fixed commit: {use}" for use in unpinned_actions(text)]
        problems += [f"{name}: install without a fixed version: {line}" for line in unpinned_installs(text)]
        problems += [f"{name}: download without a checksum test: {line}" for line in unverified_downloads(text, declared)]
        if name in workflows:
            problems += [f"{name}: container image: {line.strip()}" for line in
                         re.findall(r"^\s*(?:image|container|services):.*", commands(text), flags=re.M)]
            problems += [f"{name}: floating version: {line}" for line in floating_versions(text)]
    checks = joined((root / CHECKS).read_text(encoding="utf-8"))
    audited = " ".join(re.findall(r'^\s*"\$RUNNER_TEMP/audit/bin/pip-audit" --strict((?: -r \S+)+)$',
                                  checks, flags=re.M)).split()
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
    lab_script = (root / POLICY_LAB / "scripts/run-foundation-checks.sh").read_text(encoding="utf-8")
    for label, patterns, find in (("Python", ("test_*.py", "**/test_*.py"), python_suites_missing),
                                  ("Rego", ("*_test.rego",), partial(rego_suites_missing, lab_script=lab_script))):
        folders = {str(Path(name).parent) for name in tracked(root, *patterns)}
        if not folders:
            problems.append(f"no {label} test suite found")
        for name in (CHECKS, VERIFY_ALL):
            missing = find((root / name).read_text(encoding="utf-8"), folders)
            problems += [f"{name}: {label} tests in {folder} don't run" for folder in sorted(missing)]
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
