#!/usr/bin/env python3
"""Fail when a GitHub release tool download lacks a repository-pinned checksum."""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "checks.yml"
CHECKSUM_DECLARATION = re.compile(
    r'^  ([A-Z][A-Z0-9_]*_SHA256): "([0-9a-f]{64})"$', re.MULTILINE
)
CHECKSUM_REFERENCE = re.compile(r'\$([A-Z][A-Z0-9_]*_SHA256)\b')
RELEASE_URL = re.compile(
    r"https?://github\.com/[^\s\"'\\]+/releases/download/[^\s\"'\\]+",
    re.IGNORECASE,
)
CHECKSUM_ASSET = re.compile(
    r"(?:checksums?\.txt|\.sha(?:256|512))(?:[?#\"'\\\s]|$)", re.IGNORECASE
)
OUTPUT_ARGUMENT = re.compile(r'(?:^|\s)(?:-o|--output)\s+(?:"([^"]+)"|\'([^\']+)\'|(\S+))')


def shell_commands(block: str) -> list[str]:
    """Join backslash-wrapped shell lines so curl options can be inspected together."""
    commands: list[str] = []
    pending = ""
    for line in block.splitlines():
        stripped = line.strip()
        if stripped.startswith("- run:"):
            stripped = stripped[len("- run:"):].strip()
        elif stripped.startswith("run:"):
            stripped = stripped[4:].strip()
        if stripped in {"", "|", ">-"}:
            continue
            if stripped in {"", "|", ">-"}:
                continue
        if not stripped or stripped.startswith("#"):
            continue
        if pending:
            pending += " " + stripped.rstrip("\\").strip()
        else:
            pending = stripped.rstrip("\\").strip()
        if stripped.endswith("\\"):
            continue
        commands.append(pending)
        pending = ""
    if pending:
        commands.append(pending)
    return commands


def output_path(command: str) -> str | None:
    match = OUTPUT_ARGUMENT.search(command)
    if not match:
        return None
    return next(value for value in match.groups() if value is not None)


def references_output(line: str, target: str) -> bool:
    """Match the complete shell word, not a filename that only contains it."""
    target = target.strip("'").strip('"')
    pattern = rf"(?<![A-Za-z0-9_./-]){re.escape(target)}(?![A-Za-z0-9_./-])"
    return re.search(pattern, line) is not None


def check_workflow(text: str) -> list[str]:
    """Return errors for release downloads without a matching stored checksum."""
    declared = {name for name, value in CHECKSUM_DECLARATION.findall(text)}
    errors: list[str] = []
    step_name = "(workflow header)"
    step_lines: list[str] = []

    def inspect(lines: list[str], name: str) -> None:
        block = "\n".join(lines)
        checksum_lines = [
            line for line in block.splitlines()
            if "sha256sum" in line and "--check" in line
        ]
        for command in shell_commands(block):
            if not re.match(r"^curl\b", command):
                continue
            urls = [
                url for url in RELEASE_URL.findall(command)
                if not CHECKSUM_ASSET.search(url)
            ]
            if not urls:
                continue
            target = output_path(command)
            if target is None:
                errors.append(f"{name}: release download has no -o or --output path")
                continue
            matching_checks = [
                line for line in checksum_lines
                if references_output(line, target) and CHECKSUM_REFERENCE.search(line)
            ]
            if len(matching_checks) != 1:
                errors.append(
                    f"{name}: release download output {target} needs its own stored checksum check"
                )
                continue
            refs = CHECKSUM_REFERENCE.findall(matching_checks[0])
            missing = sorted(set(refs) - declared)
            if missing:
                errors.append(
                    f"{name}: checksum variable is not stored as a 64-character SHA-256: "
                    + ", ".join(missing)
                )

    for line in text.splitlines():
        if re.match(r"^      - (?:name:|&|run:|uses:|\\*)", line):
            inspect(step_lines, step_name)
            step_lines = [line]
            step_name = line.strip()[2:]
        else:
            step_lines.append(line)
    inspect(step_lines, step_name)
    return errors


def main() -> int:
    errors = check_workflow(WORKFLOW.read_text(encoding="utf-8"))
    if errors:
        print("\n".join(errors))
        return 1
    print("Every GitHub release tool download in checks.yml uses a stored SHA-256 checksum.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
