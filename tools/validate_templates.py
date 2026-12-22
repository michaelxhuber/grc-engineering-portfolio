#!/usr/bin/env python3
"""Validate ISMS template structure, library/SoA/process completeness, framework clauses, and traceability.json.

Runs directly against the public Markdown outputs in isms-templates/, portfolio/, and root traceability.json
with Python standard library only. Exits non-zero on any structural, clause, or traceability error.
"""

from __future__ import annotations

import ast
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
TPL_DIR = ROOT / "isms-templates"
PORTFOLIO_DIR = ROOT / "portfolio"

VALID_TYPES = {"policy", "procedure", "control", "record"}
VALID_REQUIREMENTS = {"required", "supporting"}
VALID_PDCA = {"plan", "do", "check", "act"}
# No check here covers a whole control, so there is no value for full coverage.
VALID_COVERAGE = {"partial", "historical-demo", "policy-only"}
ARTEFACT_ID_RE = re.compile(r"^ART-[0-9A-F]{8}$")
REQUIRED_TRACE_KEYS = (
    "artefact_id",
    "control_id",
    "operation",
    "implementation",
    "test",
    "evidence_id",
    "coverage",
)

# Strict identifier patterns for all 11 mapped frameworks (no copyrighted text bundled).
FRAMEWORK_PATTERNS: dict[str, re.Pattern[str]] = {
    "ISO 27001": re.compile(
        r"^(?:(?:[4-9]|10)(?:\.\d+)*|A\.(?:5\.(?:[1-9]|[12]\d|3[0-7])|6\.[1-8]|7\.(?:[1-9]|1[0-4])|8\.(?:[1-9]|[12]\d|3[0-4])))$"
    ),
    "ISO 27002": re.compile(
        r"^(?:5\.(?:[1-9]|[12]\d|3[0-7])|6\.[1-8]|7\.(?:[1-9]|1[0-4])|8\.(?:[1-9]|[12]\d|3[0-4]))$"
    ),
    "ISO 22301": re.compile(r"^(?:[4-9]|10)(?:\.\d+)*$"),
    "ISO 42001": re.compile(
        r"^(?:(?:[4-9]|10)(?:\.\d+)*|A\.(?:[2-9]|10)(?:\.\d+)+|A\.(?:[2-9]|10)(?: (?!.*\b(?:shall|must|should)\b)[A-Za-z][A-Za-z0-9 /-]{1,42})?)$"
    ),
    "NIS2": re.compile(r"^Article \d+(?:\(\d+\))?(?:\([a-z]\))?$"),
    "PCI DSS": re.compile(r"^(?:[1-9]|1[0-2])(?:\.\d+)*$"),
    "NIST CSF": re.compile(r"^(?:GV|ID|PR|DE|RS|RC)(?:\.[A-Z]{2}(?:-\d{2})?)?$"),
    "NIST RMF": re.compile(r"^(?:Prepare|Categorize|Select|Implement|Assess|Authorize|Monitor|[A-Z]-\d+)$"),
    "GDPR": re.compile(r"^Article (?:[1-9]|[1-9]\d)(?:\(\d+\))?(?:\([a-z]\))?$"),
    "CIS Controls v8": re.compile(r"^(?:[1-9]|1[0-8])(?:\.\d{1,2})?$"),
    "SOC 2": re.compile(
        r"^(?:Security \(CC\)|Availability \(A1\)|Confidentiality \(C1\)|Processing Integrity \(PI1\)|Privacy \(P[1-8]\)|CC[1-9]\.[1-9]|A1\.[1-3]|C1\.[1-2]|PI1\.[1-5]|P[1-8]\.[1-9])$"
    ),
}


def _symbol_exists(path: pathlib.Path, symbol: str) -> bool:
    if not path.is_file():
        return False
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".py":
        tree = ast.parse(text, filename=str(path))
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and node.name == symbol:
                return True
        return False
    if path.suffix == ".rego":
        return bool(re.search(rf"(?m)^{re.escape(symbol)}\b", text))
    return False


def _extract_collect_controls(collect_path: pathlib.Path) -> list[tuple[str, str, str]]:
    """Parse CONTROLS = [(cid, name, fn, window_h, template), ...] from evidence-collector/collect.py via AST."""
    if not collect_path.is_file():
        return []
    tree = ast.parse(collect_path.read_text(encoding="utf-8"), filename=str(collect_path))
    rows: list[tuple[str, str, str]] = []
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name) and target.id == "CONTROLS" and isinstance(node.value, ast.List):
                    for elt in node.value.elts:
                        if isinstance(elt, ast.Tuple) and len(elt.elts) == 5:
                            cid = ast.literal_eval(elt.elts[0])
                            fn_name = elt.elts[2].id if isinstance(elt.elts[2], ast.Name) else ""
                            tpl = ast.literal_eval(elt.elts[4])
                            rows.append((cid, fn_name, tpl))
    return rows


def validate_traceability(
    root: pathlib.Path,
    artefacts_by_id: dict[str, dict[str, object]],
) -> list[str]:
    problems: list[str] = []
    trace_path = root / "traceability.json"
    if not trace_path.is_file():
        return ["traceability.json is missing"]

    try:
        data = json.loads(trace_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [f"traceability.json invalid JSON: {exc}"]

    mappings = data.get("mappings")
    if not isinstance(mappings, list) or not mappings:
        return ["traceability.json must contain a non-empty 'mappings' list"]

    mapped_impls: set[str] = set()
    mapped_collect_controls: dict[str, str] = {}

    for idx, row in enumerate(mappings):
        label = f"traceability.json[{idx}]"
        if not isinstance(row, dict):
            problems.append(f"{label}: entry must be an object")
            continue
        missing_keys = [k for k in REQUIRED_TRACE_KEYS if not isinstance(row.get(k), str) or not row[k].strip()]
        if missing_keys:
            problems.append(f"{label}: missing required non-empty keys {missing_keys}")
            continue

        art_id = row["artefact_id"]
        art = artefacts_by_id.get(art_id)
        if art is None:
            problems.append(f"{label}: unknown artefact_id {art_id!r} (not in isms-templates/)")
            continue

        cid = row["control_id"]
        if cid.startswith("A."):
            iso2_clause = cid.removeprefix("A.")
            iso2_set = art["iso27002"]
            iso1_set = art["iso27001"]
            if iso2_clause not in iso2_set and cid not in iso1_set:
                problems.append(
                    f"{label}: control_id {cid!r} is not mapped by {art_id} ({art['rel']})"
                )

        if row["coverage"] not in VALID_COVERAGE:
            problems.append(f"{label}: invalid coverage {row['coverage']!r}")

        for field in ("implementation", "test"):
            spec = row[field]
            if ":" not in spec:
                problems.append(f"{label}: {field} {spec!r} must use 'path:symbol' format")
                continue
            rel_file, symbol = spec.rsplit(":", 1)
            target_path = root / rel_file
            if not target_path.is_file():
                problems.append(f"{label}: {field} file not found: {rel_file}")
            elif not _symbol_exists(target_path, symbol):
                problems.append(f"{label}: {field} symbol {symbol!r} not found in {rel_file}")

        impl = row["implementation"]
        mapped_impls.add(impl)
        if impl.startswith("evidence-collector/collect.py:"):
            mapped_collect_controls[cid] = art["title"]

    # Reconcile every evidence-collector/collect.py CONTROLS entry
    collect_rows = _extract_collect_controls(root / "evidence-collector" / "collect.py")
    for cid, fn_name, tpl_title in collect_rows:
        expected_impl = f"evidence-collector/collect.py:{fn_name}"
        if expected_impl not in mapped_impls:
            problems.append(f"traceability.json: unmapped evidence-collector check {cid} ({expected_impl})")
        elif mapped_collect_controls.get(cid) != tpl_title:
            problems.append(
                f"traceability.json: {cid} template mismatch between collect.py ({tpl_title!r}) "
                f"and traceability artefact ({mapped_collect_controls.get(cid)!r})"
            )

    # Reconcile every non-test Rego policy in engineering/compliance-pipeline/policies/
    policy_dir = root / "engineering" / "compliance-pipeline" / "policies"
    if policy_dir.is_dir():
        for rego in sorted(policy_dir.glob("*.rego")):
            if rego.name.endswith("_test.rego"):
                continue
            rel = rego.relative_to(root).as_posix()
            if not any(m.startswith(f"{rel}:") for m in mapped_impls):
                problems.append(f"traceability.json: unmapped compliance-pipeline policy {rel}")

    return problems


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
    artefacts_by_id: dict[str, dict[str, object]] = {}
    clause_count = 0
    for path in tpl_files:
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        title = ""
        if not lines or not lines[0].startswith("# "):
            problems.append(f"{rel}: missing H1 title on line 1")
        else:
            title = lines[0][2:].strip()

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
        elif art_id in artefacts_by_id:
            problems.append(f"{rel}: duplicate Artefact ID {art_id}")

        fm_match = re.search(r"\n## Framework mapping\n\n(.*?)\n\n## Template\n\n(.*)", text, re.S)
        if not fm_match:
            problems.append(f"{rel}: missing '## Framework mapping' or '## Template' section")
            continue

        fm_block, body_block = fm_match.group(1).strip(), fm_match.group(2).strip()
        if "_Template body not published._" in body_block or len(body_block) < 40:
            problems.append(f"{rel}: template body is empty or unpublished")

        iso1_clauses: set[str] = set()
        iso2_clauses: set[str] = set()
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
                    if fw == "ISO 27001":
                        iso1_clauses.add(cid)
                    elif fw == "ISO 27002":
                        iso2_clauses.add(cid)

        if ARTEFACT_ID_RE.match(art_id) and art_id not in artefacts_by_id:
            artefacts_by_id[art_id] = {
                "rel": rel,
                "title": title,
                "iso27001": iso1_clauses,
                "iso27002": iso2_clauses,
            }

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

    # 5. Validate root traceability.json against parsed ART-* IDs, clauses, symbols, and checks.
    problems.extend(validate_traceability(root, artefacts_by_id))

    if not problems:
        trace_count = len(json.loads((root / "traceability.json").read_text(encoding="utf-8"))["mappings"])
        print(
            f"Template validation passed: {len(tpl_files)} templates, "
            f"{clause_count} framework clause citations across {len(FRAMEWORK_PATTERNS)} frameworks, "
            f"93 SoA controls, 18 processes, {trace_count} verified traceability mappings."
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
