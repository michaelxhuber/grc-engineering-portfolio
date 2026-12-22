#!/usr/bin/env python3
"""Fail if a frozen folder differs from the content pinned in traceability.json.

The pins are Git tree IDs. They depend on the content alone, so a squash merge doesn't change them.
After an agreed change: commit it, then run `python3 tools/check_frozen.py --update` and commit the pins.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
FOLDERS = {"site", "isms-templates"}


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True).stdout.strip()


def problems(root: Path = ROOT) -> list[str]:
    pins = json.loads((root / "traceability.json").read_text(encoding="utf-8")).get("frozen_trees")
    if not isinstance(pins, dict) or set(pins) != FOLDERS:
        return ["traceability.json must pin exactly these folders: " + ", ".join(sorted(FOLDERS))]
    found = []
    for folder, pin in sorted(pins.items()):
        if git(root, "rev-parse", f"HEAD:{folder}") != pin:
            found.append(f"{folder}/ differs from its pinned content")
        if git(root, "status", "--porcelain", "--ignored", "--", folder):
            found.append(f"{folder}/ has uncommitted changes")
    return found


def update(root: Path = ROOT) -> None:
    path = root / "traceability.json"
    text = path.read_text(encoding="utf-8")
    for folder in FOLDERS:
        text, count = re.subn(rf'("{folder}": ")[0-9a-f]*"', rf'\g<1>{git(root, "rev-parse", "HEAD:" + folder)}"', text)
        if count != 1:
            raise ValueError(f"no single pin for {folder}")
    path.write_text(text, encoding="utf-8")


def main() -> int:
    if sys.argv[1:] == ["--update"]:
        update()
    found = problems()
    for problem in found:
        print(problem, file=sys.stderr)
    if not found:
        print("Frozen folders match their pinned content.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
