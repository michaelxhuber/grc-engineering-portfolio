#!/usr/bin/env python3
"""Verify THREAT-MODEL.md covers every code and governance directory and stays linked to review docs."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THREAT_MODEL = "THREAT-MODEL.md"
AGENTS = "AGENTS.md"
PR_TEMPLATE = ".github/pull_request_template.md"
SCOPE_LINE_RE = re.compile(r"^- \*\*Scope paths:\*\*\s*(.+)$", re.MULTILINE)
CODE_EXTS = {".py", ".rego", ".sh", ".tf", ".js", ".mjs", ".ts", ".yml", ".yaml"}
TOP_LEVEL_SKIP = {".git", ".claude", ".githooks", ".github", ".agents", "engineering", "__pycache__"}
FIXED_SURFACES = (
    ".agents/skills",
    ".github/workflows",
    "evidence-collector",
    "isms-templates",
    "portfolio",
    "scripts",
    "tools",
)


def required_surfaces(root: Path) -> list[str]:
    """Return every code, lab, workflow, skill, and governance directory that must be modeled."""
    surfaces = [rel for rel in FIXED_SURFACES if (root / rel).is_dir()]
    eng = root / "engineering"
    if eng.is_dir():
        for child in sorted(eng.iterdir()):
            if not child.is_dir() or child.name.startswith(".") or child.name == "__pycache__":
                continue
            if child.name == "grc-labs":
                for lab in sorted(child.iterdir()):
                    if lab.is_dir() and not lab.name.startswith(".") and lab.name != "__pycache__":
                        surfaces.append(f"engineering/grc-labs/{lab.name}")
            else:
                surfaces.append(f"engineering/{child.name}")
    for child in sorted(root.iterdir()):
        if not child.is_dir() or child.name in TOP_LEVEL_SKIP or child.name in surfaces or child.name.startswith("."):
            continue
        if any(p.is_file() and p.suffix in CODE_EXTS for p in child.rglob("*")):
            surfaces.append(child.name)
    return sorted(set(surfaces))


def _is_covered(surface: str, declared: set[str]) -> bool:
    parts = Path(surface).parts
    return any(Path(*parts[:depth]).as_posix() in declared for depth in range(1, len(parts) + 1))


def check_all(root: Path = ROOT) -> list[str]:
    problems: list[str] = []
    tm_path = root / THREAT_MODEL
    if not tm_path.is_file():
        return [f"{THREAT_MODEL} is missing"]

    declared: set[str] = set()
    for match in SCOPE_LINE_RE.finditer(tm_path.read_text(encoding="utf-8")):
        for raw in re.findall(r"`([^`]+)`", match.group(1)):
            cleaned = raw.rstrip("/")
            if not cleaned or cleaned.startswith("/") or ".." in Path(cleaned).parts or any(c in cleaned for c in "*?["):
                problems.append(f"{THREAT_MODEL}: invalid scope path {raw!r}")
                continue
            if not (root / cleaned).exists():
                problems.append(f"{THREAT_MODEL}: scope path does not exist: {cleaned}")
                continue
            declared.add(cleaned)

    for surface in required_surfaces(root):
        if not _is_covered(surface, declared):
            problems.append(f"{THREAT_MODEL}: uncovered repository surface `{surface}`")

    agents_path = root / AGENTS
    if not agents_path.is_file():
        problems.append(f"{AGENTS} is missing")
    else:
        section = re.search(
            r"^## Code Review Rules\n(.*?)(?=^## |\Z)",
            agents_path.read_text(encoding="utf-8"),
            flags=re.MULTILINE | re.DOTALL,
        )
        if not section or THREAT_MODEL not in section.group(1):
            problems.append(f"{AGENTS}: `## Code Review Rules` must link to `{THREAT_MODEL}`")

    template_path = root / PR_TEMPLATE
    if not template_path.is_file() or THREAT_MODEL not in template_path.read_text(encoding="utf-8"):
        problems.append(f"{PR_TEMPLATE}: must remind contributors to update `{THREAT_MODEL}`")

    return problems


def main(root: Path = ROOT) -> int:
    problems = check_all(root)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}", file=sys.stderr)
        return 1
    print(f"Threat model check passed: all {len(required_surfaces(root))} repository surfaces covered.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
