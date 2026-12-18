#!/usr/bin/env python3
"""Validate ISMS template structure, library/SoA/process completeness, and framework clause syntax.

Runs directly against the public Markdown outputs in isms-templates/ and portfolio/
with Python standard library only. Exits non-zero on any structural or clause error.
"""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
TPL_DIR = ROOT / "isms-templates"
PORTFOLIO_DIR = ROOT / "portfolio"

VALID_TYPES = {"policy", "procedure", "control", "record"}
VALID_REQUIREMENTS = {"required", "supporting"}
VALID_PDCA = {"plan", "do", "check", "act"}
ARTEFACT_ID_RE = re.compile(r"^ART-[0-9A-F]{8}$")

# Strict identifier patterns for all 11 mapped frameworks (no copyrighted text bundled).
FRAMEWORK_PATTERNS: dict[str, re.Pattern[str]] = {
    "ISO 27001": re.compile(
        r"^(?:(?:[4-9]|10)(?:\.\d+)*|A\.(?:5\.(?:[1-9]|[12]\d|3[0-7])|6\.[1-8]|7\.(?:[1-9]|1[0-4])|8\.(?:[1-9]|[12]\d|3[0-4])))$"
    ),
    "ISO 27002": re.compile(
        r"^(?:5\.(?:[1-9]|[12]\d|3[0-7])|6\.[1-8]|7\.(?:[1-9]|1[0-4])|8\.(?:[1-9]|[12]\d|3[0-4]))$"
    ),
    "ISO 22301": re.compile(r"^(?:[4-9]|10)(?:\.\d+)*$"),
    "ISO 42001": re.compile(r"^(?:(?:[4-9]|10)(?:\.\d+)*|A\.(?:[2-9]|10)\b.+)$"),
    "NIS2": re.compile(r"^Article \d+(?:\(\d+\))?(?:\([a-z]\))?$"),
    "PCI DSS": re.compile(r"^(?:[1-9]|1[0-2])(?:\.\d+)*$"),
    "NIST CSF": re.compile(r"^(?:GV|ID|PR|DE|RS|RC)(?:\.[A-Z]{2}(?:-\d{2})?)?$"),
    "NIST RMF": re.compile(r"^(?:Prepare|Categorize|Select|Implement|Assess|Authorize|Monitor|[A-Z]-\d+)$"),
    "GDPR": re.compile(r"^Article (?:[1-9]|[1-9]\d)(?:\(\d+\))?(?:\([a-z]\))?$"),
    "CIS Controls v8": re.compile(r"^(?:[1-9]|1[0-8])(?:\.\d{1,2})?$"),
    "SOC 2": re.compile(
        r"^(?:Security \(CC\)|Availability \(A1\)|Confidentiality \(C1\)|Processing Integrity \(PI1\)|Privacy \(P[1-8]\)|CC\d+\.\d+|A1\.\d+|C1\.\d+)$"
    ),
}


def validate_templates(root: pathlib.Path = ROOT) -> list[str]:
    problems: list[str] = []
    tpl_dir = root / "isms-templates"
    portfolio_dir = root / "portfolio"

    tpl_files = sorted(tpl_dir.glob("*.md"))
    if not tpl_files:
        return ["isms-templates/ contains no Markdown templates"]

    # 1. Verify 1:1 parity between portfolio/library.md and isms-templates/*.md.
    library_path = portfolio_dir / "library.md"
    if not library_path.is_file():
        problems.append("portfolio/library.md is missing")
    else:
        lib_text = library_path.read_text(encoding="utf-8")
        linked = set(re.findall(r"\(\.\./isms-templates/([^)#]+\.md)\)", lib_text))
        actual = {p.name for p in tpl_files}
        missing_in_lib = sorted(actual - linked)
        missing_on_disk = sorted(linked - actual)
        if missing_in_lib:
            problems.append(f"templates missing from portfolio/library.md: {', '.join(missing_in_lib[:10])}")
        if missing_on_disk:
            problems.append(f"portfolio/library.md links missing files: {', '.join(missing_on_disk[:10])}")

    # 2. Validate every template's metadata, sections, and mapped framework clauses.
    seen_ids: set[str] = set()
    clause_count = 0
    for path in tpl_files:
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        if not lines or not lines[0].startswith("# "):
            problems.append(f"{rel}: missing H1 title on line 1")

        meta: dict[str, str] = {}
        for line in lines[1:12]:
            m = re.match(r"^- (Type|Requirement|PDCA phase|Artefact ID): (.+)$", line)
            if m:
                meta[m.group(1)] = m.group(2).strip()

        if meta.get("Type") not in VALID_TYPES:
            problems.append(f"{rel}: invalid Type {meta.get('Type')!r}")
        if meta.get("Requirement") not in VALID_REQUIREMENTS:
            problems.append(f"{rel}: invalid Requirement {meta.get('Requirement')!r}")
        if meta.get("PDCA phase") not in VALID_PDCA:
            problems.append(f"{rel}: invalid PDCA phase {meta.get('PDCA phase')!r}")
        art_id = meta.get("Artefact ID", "")
        if not ARTEFACT_ID_RE.match(art_id):
            problems.append(f"{rel}: invalid Artefact ID {art_id!r}")
        elif art_id in seen_ids:
            problems.append(f"{rel}: duplicate Artefact ID {art_id}")
        else:
            seen_ids.add(art_id)

        fm_match = re.search(r"\n## Framework mapping\n\n(.*?)\n\n## Template\n\n(.*)", text, re.S)
        if not fm_match:
            problems.append(f"{rel}: missing '## Framework mapping' or '## Template' section")
            continue

        fm_block, body_block = fm_match.group(1).strip(), fm_match.group(2).strip()
        if "_Template body not published._" in body_block or len(body_block) < 40:
            problems.append(f"{rel}: template body is empty or unpublished")

        if fm_block == "- none":
            problems.append(f"{rel}: template has no framework mappings")
        else:
            for fm_line in fm_block.splitlines():
                if not fm_line.startswith("- ") or ": " not in fm_line:
                    problems.append(f"{rel}: malformed framework mapping line {fm_line!r}")
                    continue
                fw, rest = fm_line[2:].split(": ", 1)
                fw = fw.strip()
                pat = FRAMEWORK_PATTERNS.get(fw)
                if pat is None:
                    problems.append(f"{rel}: unknown framework {fw!r}")
                    continue
                for cid in [c.strip() for c in rest.split(",") if c.strip()]:
                    clause_count += 1
                    if not pat.match(cid):
                        problems.append(f"{rel}: invalid {fw} clause {cid!r}")

    # 3. Verify Statement of Applicability covers all 93 Annex A controls.
    soa_path = portfolio_dir / "soa.md"
    if not soa_path.is_file():
        problems.append("portfolio/soa.md is missing")
    else:
        soa_controls = set(re.findall(r"^\|\s*(A\.[5-8]\.\d+)\s*\|", soa_path.read_text(encoding="utf-8"), re.M))
        if len(soa_controls) != 93:
            problems.append(f"portfolio/soa.md has {len(soa_controls)} Annex A controls (expected 93)")

    # 4. Verify ISMS processes page covers all 18 processes.
    proc_path = portfolio_dir / "processes.md"
    if not proc_path.is_file():
        problems.append("portfolio/processes.md is missing")
    else:
        proc_headings = re.findall(r"^## .+$", proc_path.read_text(encoding="utf-8"), re.M)
        if len(proc_headings) != 18:
            problems.append(f"portfolio/processes.md has {len(proc_headings)} processes (expected 18)")

    if not problems:
        print(
            f"Template validation passed: {len(tpl_files)} templates, "
            f"{clause_count} framework clause citations across {len(FRAMEWORK_PATTERNS)} frameworks, "
            "93 SoA controls, 18 processes."
        )
    return problems


def main() -> int:
    problems = validate_templates(ROOT)
    if problems:
        print("\n".join(problems[:60]), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
