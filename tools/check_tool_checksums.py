#!/usr/bin/env python3
"""Fail when a GitHub release tool download lacks a repository-pinned checksum."""

from __future__ import annotations

import pathlib
import re
import sys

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
CHECKSUM_ASSET = re.compile(r"(?:checksums?\.txt|\.sha(?:256|512))(?:[?#\"'\\\s]|$)", re.IGNORECASE)


def check_workflow(text: str) -> list[str]:
    """Return one error for each release download step without pinned verification."""
    declared = {name for name, value in CHECKSUM_DECLARATION.findall(text)}
    errors: list[str] = []
    step_name = "(workflow header)"
    step_lines: list[str] = []

    def inspect(lines: list[str], name: str) -> None:
        block = "\n".join(lines)
        urls = [url for url in RELEASE_URL.findall(block) if not CHECKSUM_ASSET.search(url)]
        if not urls or not re.search(r"(?m)^\s*(?:curl|wget)\b", block):
            return
        refs = CHECKSUM_REFERENCE.findall(block)
        if len(urls) != len(refs) or len(urls) != block.count("sha256sum --check"):
            errors.append(f"{name}: each release download needs its own stored checksum check")
        missing = sorted(set(refs) - declared)
        if not refs:
            errors.append(f"{name}: release tool download has no stored *_SHA256 checksum")
        elif missing:
            errors.append(f"{name}: checksum variable is not stored as a 64-character SHA-256: {', '.join(missing)}")
        if "sha256sum" not in block or "--check" not in block:
            errors.append(f"{name}: release tool download is not checked with sha256sum --check")
        if not re.search(r"(?m)^\s*curl\b", block):
            errors.append(f"{name}: release URL is not downloaded with curl")

    for line in text.splitlines():
        if re.match(r"^      - (?:name:|&)", line):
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
