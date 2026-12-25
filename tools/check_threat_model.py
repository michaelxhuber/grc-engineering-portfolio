#!/usr/bin/env python3
"""Verify that THREAT-MODEL.md covers every code and governance surface and stays wired to review guards.

Enforces five mechanical shift-left invariants:
1. THREAT-MODEL.md defines sequential, unique TM-01..TM-NN boundaries with all required subsections and no placeholders.
2. Every declared scope path exists in the repository (no traversal, wildcards, or stale paths).
3. Every code, lab, workflow, skill, and governance directory in the repository is covered by at least one TM-XX boundary.
4. THREAT-MODEL.md remains architecture-only (no PR-number leakage) and stays linked from AGENTS.md and the PR template.
5. Advisory review workflows stay read-only/zero-permission, injection-safe, pinned, and excluded from the blocking QA gate.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
THREAT_MODEL = "THREAT-MODEL.md"
AGENTS = "AGENTS.md"
PR_TEMPLATE = ".github/pull_request_template.md"
CHECKS_WORKFLOW = ".github/workflows/checks.yml"
ADVISORY_WORKFLOW = ".github/workflows/advisory-review-watch.yml"

REQUIRED_FIELDS = (
    "Assets",
    "Actors",
    "Entry points",
    "Trust boundary",
    "Fail-closed invariants",
    "Scope paths",
)
PLACEHOLDER_RE = re.compile(r"\b(?:TBD|TODO|FIXME|XXX)\b", re.IGNORECASE)
PR_LEAKAGE_RE = re.compile(r"(?:\bPR\s*#\d+\b|\bpull/\d+\b|\bpull request\s*#?\d+\b)", re.IGNORECASE)
BOUNDARY_HEADING_RE = re.compile(r"^###\s+(TM-(\d{2})):\s+(.+?)\s*$", re.MULTILINE)
FIELD_RE = re.compile(r"^- \*\*([^:*]+):\*\*\s*(.+)$", re.MULTILINE)
UNSAFE_INTERP_RE = re.compile(
    r"\$\{\{\s*github\.event\.(?:comment\.body|review\.body|issue\.(?:title|body)|pull_request\.(?:title|body|head\.ref))\b",
    re.IGNORECASE,
)
CODE_EXTS = {".py", ".rego", ".sh", ".tf", ".js", ".mjs", ".ts", ".yml", ".yaml"}
TOP_LEVEL_SKIP = {".git", ".claude", ".githooks", ".github", ".agents", "engineering", "__pycache__"}

# Directories that must always be covered by at least one TM-XX boundary.
FIXED_SURFACES = (
    ".agents/skills",
    ".github/workflows",
    "evidence-collector",
    "isms-templates",
    "portfolio",
    "scripts",
    "tools",
)


def strip_code_fences(text: str) -> tuple[str, bool]:
    """Remove fenced code blocks so prose validators inspect only Markdown prose.

    Returns (prose, unclosed_fence).
    """
    out: list[str] = []
    fence_char: str | None = None
    fence_len = 0
    for line in text.splitlines():
        stripped = line.lstrip()
        m = re.match(r"^(`{3,}|~{3,})", stripped)
        if m:
            marker = m.group(1)
            if fence_char is None:
                fence_char, fence_len = marker[0], len(marker)
                continue
            if marker[0] == fence_char and len(marker) >= fence_len and stripped[len(marker):].strip() == "":
                fence_char, fence_len = None, 0
                continue
        if fence_char is None:
            out.append(line)
    return "\n".join(out), fence_char is not None


def parse_boundaries(text: str) -> tuple[list[dict[str, object]], list[str]]:
    """Parse `### TM-XX: Title` sections and validate sequential IDs and required fields."""
    prose, unclosed = strip_code_fences(text)
    problems: list[str] = []
    if unclosed:
        problems.append(f"{THREAT_MODEL}: unclosed fenced code block")
    matches = list(BOUNDARY_HEADING_RE.finditer(prose))
    if not matches:
        return [], problems + [f"{THREAT_MODEL}: no `### TM-XX: ...` trust boundaries found"]

    boundaries: list[dict[str, object]] = []
    seen_ids: set[str] = set()

    for idx, match in enumerate(matches):
        tm_id, num_str, title = match.group(1), match.group(2), match.group(3).strip()
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(prose)
        # Stop before any later `## ` top-level section.
        section_body = re.split(r"^##\s+", prose[start:end], maxsplit=1, flags=re.MULTILINE)[0]

        if tm_id in seen_ids:
            problems.append(f"{THREAT_MODEL}: duplicate boundary ID {tm_id}")
        seen_ids.add(tm_id)

        expected_num = idx + 1
        if int(num_str) != expected_num:
            problems.append(f"{THREAT_MODEL}: expected TM-{expected_num:02d}, found {tm_id}")

        fields: dict[str, str] = {}
        for fmatch in FIELD_RE.finditer(section_body):
            key = fmatch.group(1).strip()
            val = fmatch.group(2).strip()
            if key in fields:
                problems.append(f"{THREAT_MODEL}: {tm_id} defines `{key}` more than once")
            fields[key] = val

        for req in REQUIRED_FIELDS:
            val = fields.get(req, "")
            if not val:
                problems.append(f"{THREAT_MODEL}: {tm_id} is missing required field `{req}`")
            elif PLACEHOLDER_RE.search(val):
                problems.append(f"{THREAT_MODEL}: {tm_id} `{req}` contains a placeholder")

        scope_raw = fields.get("Scope paths", "")
        paths = re.findall(r"`([^`]+)`", scope_raw)
        if scope_raw and not paths:
            problems.append(f"{THREAT_MODEL}: {tm_id} `Scope paths` must list backticked repository paths")
        outside_backticks = re.sub(r"`[^`]+`", "", scope_raw).strip(" ,.;")
        if outside_backticks:
            problems.append(f"{THREAT_MODEL}: {tm_id} `Scope paths` has unbackticked text: {outside_backticks}")

        boundaries.append({"id": tm_id, "title": title, "fields": fields, "paths": paths})

    return boundaries, problems


def required_surfaces(root: Path) -> list[str]:
    """Enumerate every code, lab, workflow, skill, and governance directory that must be modeled."""
    surfaces: list[str] = []
    for rel in FIXED_SURFACES:
        if (root / rel).is_dir():
            surfaces.append(rel)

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
    for depth in range(1, len(parts) + 1):
        if Path(*parts[:depth]).as_posix() in declared:
            return True
    return False


def check_threat_model_doc(root: Path = ROOT) -> list[str]:
    tm_path = root / THREAT_MODEL
    if not tm_path.is_file():
        return [f"{THREAT_MODEL} is missing"]

    text = tm_path.read_text(encoding="utf-8")
    prose, _ = strip_code_fences(text)
    boundaries, problems = parse_boundaries(text)

    if leak := PR_LEAKAGE_RE.search(prose):
        problems.append(
            f"{THREAT_MODEL}: keep threat model architecture-only without PR citations (found {leak.group(0)!r})"
        )

    declared: set[str] = set()
    for boundary in boundaries:
        tm_id = boundary["id"]
        for raw in boundary["paths"]:
            if not isinstance(raw, str):
                continue
            cleaned = raw.rstrip("/")
            if not cleaned or cleaned.startswith("/") or ".." in Path(cleaned).parts or any(ch in cleaned for ch in "*?["):
                problems.append(f"{THREAT_MODEL}: {tm_id} has invalid scope path {raw!r}")
                continue
            target = root / cleaned
            if not target.exists():
                problems.append(f"{THREAT_MODEL}: {tm_id} scope path does not exist: {cleaned}")
                continue
            declared.add(cleaned)

    for surface in required_surfaces(root):
        if not _is_covered(surface, declared):
            problems.append(f"{THREAT_MODEL}: uncovered repository surface `{surface}` (add it to a TM-XX boundary)")

    return problems


def check_review_wiring(root: Path = ROOT) -> list[str]:
    problems: list[str] = []
    agents_path = root / AGENTS
    if not agents_path.is_file():
        problems.append(f"{AGENTS} is missing")
    else:
        agents_text = agents_path.read_text(encoding="utf-8")
        section = re.search(r"^## Code Review Rules\n(.*?)(?=^## |\Z)", agents_text, flags=re.MULTILINE | re.DOTALL)
        if not section:
            problems.append(f"{AGENTS}: missing `## Code Review Rules` section")
        else:
            body = section.group(1)
            if THREAT_MODEL not in body:
                problems.append(f"{AGENTS}: `## Code Review Rules` must reference `{THREAT_MODEL}`")
            if "weakens" not in body.lower():
                problems.append(f"{AGENTS}: `## Code Review Rules` must instruct reviewers to flag rule weakening")

    template_path = root / PR_TEMPLATE
    if not template_path.is_file():
        problems.append(f"{PR_TEMPLATE} is missing")
    elif THREAT_MODEL not in template_path.read_text(encoding="utf-8"):
        problems.append(f"{PR_TEMPLATE}: must remind contributors to update `{THREAT_MODEL}` when boundaries change")

    return problems


def _extract_run_blocks(workflow_text: str) -> list[str]:
    """Return all `run:` step bodies (inline and block scalars) from a workflow YAML file."""
    blocks: list[str] = []
    lines = workflow_text.splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r"^(\s*)(?:-\s+)?run:\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        indent = len(m.group(1))
        rest = m.group(2).strip()
        if rest and not rest.startswith(("|", ">")):
            blocks.append(rest)
            i += 1
            continue
        block_lines: list[str] = []
        i += 1
        while i < len(lines):
            ln = lines[i]
            if ln.strip() == "":
                block_lines.append("")
                i += 1
                continue
            cur_indent = len(ln) - len(ln.lstrip(" "))
            if cur_indent <= indent:
                break
            block_lines.append(ln)
            i += 1
        blocks.append("\n".join(block_lines))
    return blocks


def check_advisory_workflow(root: Path = ROOT) -> list[str]:
    wf_path = root / ADVISORY_WORKFLOW
    if not wf_path.is_file():
        return [f"{ADVISORY_WORKFLOW} is missing"]

    text = wf_path.read_text(encoding="utf-8")
    active = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("#"))
    problems: list[str] = []

    if re.search(r"\bpull_request_target\b", active):
        problems.append(f"{ADVISORY_WORKFLOW}: must never use pull_request_target")
    if not re.search(r"^permissions:\s*\{\s*\}\s*$", active, flags=re.MULTILINE):
        problems.append(f"{ADVISORY_WORKFLOW}: must declare top-level `permissions: {{}}`")
    if re.search(r":\s*[\"']?(?:write|write-all)\b", active):
        problems.append(f"{ADVISORY_WORKFLOW}: advisory watch must never request write permissions")
    if not re.search(r"^\s*runs-on:\s*ubuntu-\d+\.\d+\s*$", active, flags=re.MULTILINE):
        problems.append(f"{ADVISORY_WORKFLOW}: must pin runner to `ubuntu-XX.YY`")
    if re.search(r"\bactions/checkout\b", active):
        problems.append(f"{ADVISORY_WORKFLOW}: advisory watch must not check out untrusted code")
    if re.search(r"\bissue_comment\b", active) and not re.search(
        r"github\.event\.comment\.user\.type\s*==\s*['\"]Bot['\"]", active
    ):
        problems.append(
            f"{ADVISORY_WORKFLOW}: `issue_comment` trigger must restrict `github.event.comment.user.type == 'Bot'`"
        )

    for block in _extract_run_blocks(active):
        if bad := UNSAFE_INTERP_RE.search(block):
            problems.append(f"{ADVISORY_WORKFLOW}: untrusted GitHub expression interpolated directly in `run:`: {bad.group(0)}")

    # Ensure advisory watch job IDs never enter checks.yml's blocking QA gate.
    checks_path = root / CHECKS_WORKFLOW
    if checks_path.is_file():
        checks_text = checks_path.read_text(encoding="utf-8")
        req_match = re.search(r"REQUIRED_JOBS: '(\[[^\n']+\])'", checks_text)
        jobs_section = active.partition("\njobs:\n")[2]
        advisory_jobs = re.findall(r"^  ([A-Za-z_][A-Za-z0-9_-]*):\s*$", jobs_section, flags=re.MULTILINE)
        if not advisory_jobs:
            problems.append(f"{ADVISORY_WORKFLOW}: no jobs found")
        if req_match:
            required_jobs = set(json.loads(req_match.group(1)))
            for job_id in advisory_jobs:
                if job_id in required_jobs:
                    problems.append(f"{ADVISORY_WORKFLOW}: advisory job `{job_id}` must never be in QA gate REQUIRED_JOBS")

    return problems


def inspect_advisory_comment(
    event_name: str, is_pr: bool, author: str, body: str, author_type: str = "Bot"
) -> tuple[bool, str]:
    """Evaluate a PR comment event for automated-reviewer usage-limit exhaustion.

    Returns (quota_exhausted, single_line_summary). All untrusted text is stripped of control
    characters and newlines so annotations cannot be forged.
    """
    clean_author = " ".join("".join(ch if ch.isprintable() else " " for ch in (author or "")).split()) or "unknown"
    clean_body = " ".join("".join(ch if ch.isprintable() else " " for ch in (body or "")).split())
    if event_name == "workflow_dispatch":
        return False, "Manual dry run: advisory review watch is active and zero-permission."
    if not is_pr:
        return False, "Comment is not on a pull request; ignored."
    if author_type != "Bot":
        return False, "Comment author is not a bot; ignored."
    if re.search(r"\b(?:reached|exceeded)\b.*\busage limits?\b|\busage limits?\b.*\bcode reviews?\b", clean_body, re.IGNORECASE):
        return (
            True,
            f"Automated reviewer ({clean_author}) hit usage limits on this PR; run a local threat-model security review against THREAT-MODEL.md before merging.",
        )
    return False, "Comment does not indicate automated review quota exhaustion."


def check_all(root: Path = ROOT) -> list[str]:
    return check_threat_model_doc(root) + check_review_wiring(root) + check_advisory_workflow(root)


def main(root: Path = ROOT) -> int:
    problems = check_all(root)
    if problems:
        for problem in problems:
            print(f"FAIL {problem}", file=sys.stderr)
        return 1
    surfaces = required_surfaces(root)
    boundaries, _ = parse_boundaries((root / THREAT_MODEL).read_text(encoding="utf-8"))
    print(f"Threat model check passed: {len(boundaries)} boundaries cover all {len(surfaces)} repository surfaces.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
