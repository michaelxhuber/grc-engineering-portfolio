#!/usr/bin/env python3
"""Check threat model scope, review links, and QA test references."""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THREAT_MODEL = "THREAT-MODEL.md"
AGENTS = "AGENTS.md"
PR_TEMPLATE = ".github/pull_request_template.md"
QA_HEADING = "## Threat-to-test coverage"
QA_HEADER = "| Threat | Test | Known gap |"
AREA = r"TM-[0-9]+"
INVARIANT = rf"{AREA}\.[0-9]+"
TEST_LINK = re.compile(r"\[`([A-Za-z_]\w*)`\]\(([\w./-]+)\)")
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


def invariant_ids(model: str, problems: list[str]) -> set[str]:
    ids: set[str] = set()
    areas = re.split(rf"^### ({AREA}):[^\n]*\n", model, flags=re.MULTILINE)
    if len(areas) == 1:
        problems.append(f"{THREAT_MODEL}: no TM areas found")
    for area, body in zip(areas[1::2], areas[2::2], strict=True):
        block = re.search(r"^- \*\*Fail-closed invariants:\*\*\n(.*?)(?=^- \*\*|^## |\Z)", body, re.M | re.S)
        if not block or not block[1].strip():
            problems.append(f"{THREAT_MODEL}: {area} needs numbered invariants")
            continue
        for line in block[1].strip("\n").splitlines():
            match = re.fullmatch(rf"  - `({area}\.[0-9]+)` \S.*", line)
            if not match:
                problems.append(f"{THREAT_MODEL}: number each {area} invariant")
            elif match[1] in ids:
                problems.append(f"{THREAT_MODEL}: duplicate invariant {match[1]}")
            else:
                ids.add(match[1])
    return ids


def test_names(path: Path) -> set[str]:
    source = path.read_text(encoding="utf-8")
    if path.name.startswith("test_") and path.suffix == ".py":
        nodes = ast.parse(source).body
        classes = [node for node in nodes if isinstance(node, ast.ClassDef)]
        functions = nodes + [method for cls in classes for method in cls.body]
        methods = (ast.FunctionDef, ast.AsyncFunctionDef)
        return {node.name for node in functions if isinstance(node, methods) and node.name.startswith("test_")} | {
            cls.name for cls in classes if any(isinstance(node, methods) and node.name.startswith("test_") for node in cls.body)
        }
    if path.name.endswith("_test.rego"):
        # Ignore comments and strings, including multiline raw strings.
        source = re.sub(r'`[^`]*`|"(?:\\.|[^"\\])*"|#[^\n]*', lambda match: "\n" * match[0].count("\n") + " ", source)
        return set(re.findall(r"^\s*(test_\w+)[ \t]+if\s*\{", source, re.M))
    return set()


def check_coverage(root: Path, model: str, problems: list[str]) -> None:
    ids = invariant_ids(model, problems)
    qa = root / "QA.md"
    if not qa.is_file():
        problems.append("QA.md is missing")
        return
    sections = re.split(r"(?=^## )", qa.read_text(encoding="utf-8"), flags=re.M)
    tables = [section.rstrip().splitlines() for section in sections if section.startswith(QA_HEADING + "\n")]
    if len(tables) != 1 or QA_HEADER not in tables[0]:
        problems.append("QA.md: expected one threat-to-test table")
        return
    section = tables[0]
    separator, *rows = section[section.index(QA_HEADER) + 1:] or [""]
    if separator != "| --- | --- | --- |":
        problems.append("QA.md: invalid threat-to-test table separator")
    seen: set[str] = set()
    names: dict[Path, set[str]] = {}
    for line in rows:
        cells = [cell.strip() for cell in line.strip().split("|")]
        if len(cells) != 5 or cells[0] or cells[-1] or not all(cells[1:-1]):
            problems.append("QA.md: threat-to-test row needs three nonempty cells")
            continue
        threat, test, gap = cells[1:-1]
        match = re.fullmatch(rf"`({INVARIANT})` \S.*", threat)
        if not match or match[1] not in ids:
            problems.append(f"QA.md: unknown threat invariant: {threat}")
            continue
        key = match[1]
        if key in seen:
            problems.append(f"QA.md: duplicate row for {key}")
        seen.add(key)
        if gap == "-" or (test == "No test" and gap.lower() in {"none known", "none", "n/a"}):
            problems.append(f"QA.md: {key} needs a stated gap")
        if test == "No test":
            continue
        for item in test.split(", "):
            link = TEST_LINK.fullmatch(item)
            if not link:
                problems.append(f"QA.md: {key} needs a named test link or 'No test'")
                continue
            name, rel = link.groups()
            path = (root / rel).resolve()
            if Path(rel).is_absolute() or not path.is_relative_to(root.resolve()) or not path.is_file():
                problems.append(f"QA.md: {key} test file does not exist in the repository: {rel}")
                continue
            try:
                if path not in names:
                    names[path] = test_names(path)
                if name not in names[path]:
                    problems.append(f"QA.md: {key} test {name} not found in {rel}")
            except (OSError, UnicodeError, SyntaxError):
                problems.append(f"QA.md: {key} cannot read tests in {rel}")
    for key in sorted(ids - seen):
        problems.append(f"QA.md: missing row for {key}")


def check_all(root: Path = ROOT) -> list[str]:
    problems: list[str] = []
    tm_path = root / THREAT_MODEL
    if not tm_path.is_file():
        return [f"{THREAT_MODEL} is missing"]

    model = tm_path.read_text(encoding="utf-8")
    check_coverage(root, model, problems)
    declared: set[str] = set()
    for match in SCOPE_LINE_RE.finditer(model):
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
