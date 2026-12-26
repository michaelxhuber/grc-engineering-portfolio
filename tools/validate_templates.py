#!/usr/bin/env python3
"""Validate ISMS template structure, library/SoA/process completeness, framework clauses, and traceability.json.

Runs directly against the public Markdown outputs in isms-templates/, portfolio/, and root traceability.json
with Python standard library only. Exits non-zero on any structural, clause, or traceability error.
"""

from __future__ import annotations

import ast
import functools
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
VALID_DATA_SOURCES = {"live", "repository", "synthetic", "historical"}
REPOSITORY_CHECKS = ("tools/pipeline_check.py:", "tools/licence_check.py:", "tools/personal_data_check.py:")
ARTEFACT_ID_RE = re.compile(r"^ART-[0-9A-F]{8}$")
REQUIRED_TRACE_KEYS = (
    "artefact_id",
    "control_id",
    "operation",
    "implementation",
    "test",
    "evidence_id",
    "coverage",
    "data_source",
)

def _numbered(spec: str) -> re.Pattern[str]:
    """Match exactly the IDs in the spec. `6.1:3` stands for 6.1, 6.1.1, 6.1.2 and 6.1.3."""
    ids: list[str] = []
    for item in spec.split():
        parent, _, count = item.partition(":")
        ids += [parent, *(f"{parent}.{n}" for n in range(1, int(count or 0) + 1))]
    return re.compile(r"\A(?:" + "|".join(re.escape(i) for i in dict.fromkeys(ids)) + r")\Z")


def _articles(count: int, spec: str) -> re.Pattern[str]:
    """Match exactly the articles 1 to count and the parts in the spec.

    `5:2` stands for 5(1) and 5(2), `5(1):f` for 5(1)(a) to 5(1)(f), and `23(4)(d):4i` for 23(4)(d)(i) to (iv).
    """
    ids = [str(n) for n in range(1, count + 1)]
    for item in spec.split():
        parent, _, last = item.partition(":")
        if last.isdigit():
            parts = [str(n) for n in range(1, int(last) + 1)]
        elif last[0].isdigit():
            parts = ["i", "ii", "iii", "iv", "v"][:int(last[:-1])]
        else:
            parts = [chr(n) for n in range(ord("a"), ord(last) + 1)]
        ids += [f"{parent}({part})" for part in parts]
    return re.compile(r"\AArticle (?:" + "|".join(re.escape(i) for i in ids) + r")\Z")


# The IDs that exist in each framework, without titles or text. NIS2 and GDPR include paragraphs, points and the
# numbered definitions in NIS2 Article 6 and GDPR Article 4.
_ANNEX_A = r"5\.(?:[1-9]|[12]\d|3[0-7])|6\.[1-8]|7\.(?:[1-9]|1[0-4])|8\.(?:[1-9]|[12]\d|3[0-4])"
FRAMEWORK_PATTERNS: dict[str, re.Pattern[str]] = {
    # ISO/IEC 27001:2022, clauses and Annex A
    "ISO 27001": re.compile(
        _numbered("4:4 5:3 6:3 6.1:3 7:5 7.5:3 8:3 9:3 9.2:2 9.3:3 10:2").pattern + rf"|\AA\.(?:{_ANNEX_A})\Z"
    ),
    # ISO/IEC 27002:2022
    "ISO 27002": re.compile(rf"\A(?:{_ANNEX_A})\Z"),
    # ISO 22301:2019
    "ISO 22301": _numbered(
        "4:4 4.2:2 4.3:2 5:3 5.2:2 6:3 6.1:2 6.2:2 7:5 7.5:3 8:6 8.2:3 8.3:5 8.4:5 8.4.2:4 8.4.3:2 8.4.4:3 "
        "9:3 9.2:2 9.3:3 9.3.3:2 10:2"
    ),
    # ISO/IEC 42001:2023, clauses and Annex A. Annex A numbering starts at A.2 and at .2 inside each objective.
    "ISO 42001": re.compile(
        _numbered("4:4 5:3 6:3 6.1:4 7:5 7.5:3 8:4 9:3 9.2:2 9.3:3 10:2").pattern
        + r"|\AA\.(?:[2-9]|10|2\.[2-4]|3\.[23]|4\.[2-6]|5\.[2-5]|6\.[12]|6\.1\.[23]|6\.2\.[2-8]|7\.[2-6]|8\.[2-5]|9\.[2-4]|10\.[2-4])\Z"
    ),
    # Directive (EU) 2022/2555
    "NIS2": _articles(
        46,
        "1:2 1(2):d 2:14 2(2):f 2(2)(a):3i 2(2)(f):2i 2(5):b 3:6 3(1):g 3(4):d 3(5):b 4:3 4(2):b 6:41 6(1):c "
        "6(20):b 6(35):d 7:4 7(1):h 7(2):j 8:6 9:5 9(4):f 10:10 11:5 11(1):f 11(3):h 11(5):c 12:2 12(1):c "
        "12(2):c 13:6 14:9 14(4):s 15:6 15(3):p 15(3)(j):5i 16:7 16(3):e 18:3 18(1):e 19:9 19(1):f 20:2 21:5 "
        "21(2):j 22:2 23:11 23(3):b 23(4):e 23(4)(d):4i 24:3 25:2 26:5 26(1):c 27:5 27(2):f 28:6 28(2):d 29:5 "
        "29(1):b 30:2 30(1):b 31:4 32:10 32(2):g 32(4):i 32(5):b 32(7):h 32(7)(a):5i 33:6 33(2):f 33(4):h "
        "34:8 35:3 37:2 37(1):c 38:6 39:3 41:2",
    ),
    # PCI DSS v4.0.1, without the appendices
    "PCI DSS": _numbered(
        "1:5 1.1:2 1.2:8 1.3:3 1.4:5 1.5:1 2:3 2.1:2 2.2:7 2.3:2 "
        "3:7 3.1:2 3.2:1 3.3:3 3.3.1:3 3.4:2 3.5:1 3.5.1:3 3.6:1 3.6.1:4 3.7:9 4:2 4.1:2 4.2:2 4.2.1:2 "
        "5:4 5.1:2 5.2:3 5.2.3:1 5.3:5 5.3.2:1 5.4:1 6:5 6.1:2 6.2:4 6.2.3:1 6.3:3 6.4:3 6.5:6 "
        "7:3 7.1:2 7.2:6 7.2.5:1 7.3:3 8:6 8.1:2 8.2:8 8.3:11 8.3.10:1 8.4:3 8.5:1 8.6:3 "
        "9:5 9.1:2 9.2:4 9.2.1:1 9.3:4 9.3.1:1 9.4:7 9.4.1:2 9.4.5:1 9.5:1 9.5.1:3 9.5.1.2:1 "
        "10:7 10.1:2 10.2:2 10.2.1:7 10.3:4 10.4:3 10.4.1:1 10.4.2:1 10.5:1 10.6:3 10.7:3 "
        "11:6 11.1:2 11.2:2 11.3:2 11.3.1:3 11.3.2:1 11.4:7 11.5:2 11.5.1:1 11.6:1 "
        "12:10 12.1:4 12.2:1 12.3:4 12.4:2 12.4.2:1 12.5:3 12.5.2:1 12.6:3 12.6.3:2 12.7:1 12.8:5 12.9:2 12.10:7 "
        "12.10.4:1"
    ),
    # NIST CSF 2.0. Gaps in the numbers are IDs that NIST withdrew after version 1.1.
    "NIST CSF": re.compile(
        r"\A(?:GV|ID|PR|DE|RS|RC|(?:GV\.(?:OC|RM|RR|PO|OV|SC)|ID\.(?:AM|RA|IM)|PR\.(?:AA|AT|DS|PS|IR)|DE\.(?:CM|AE)"
        r"|RS\.(?:MA|AN|CO|MI)|RC\.(?:RP|CO))|GV\.OC-0[1-5]|GV\.RM-0[1-7]|GV\.RR-0[1-4]|GV\.PO-0[12]|GV\.OV-0[1-3]"
        r"|GV\.SC-(?:0[1-9]|10)|ID\.AM-0[1-578]|ID\.RA-(?:0[1-9]|10)|ID\.IM-0[1-4]|PR\.AA-0[1-6]|PR\.AT-0[12]"
        r"|PR\.DS-(?:0[12]|1[01])|PR\.PS-0[1-6]|PR\.IR-0[1-4]|DE\.CM-0[12369]|DE\.AE-0[2-4678]|RS\.MA-0[1-5]"
        r"|RS\.AN-0[3678]|RS\.CO-0[23]|RS\.MI-0[12]|RC\.RP-0[1-6]|RC\.CO-0[34])\Z"
    ),
    # NIST SP 800-37 Rev. 2, steps and tasks
    "NIST RMF": re.compile(
        r"\A(?:Prepare|Categorize|Select|Implement|Assess|Authorize|Monitor"
        r"|P-(?:[1-9]|1[0-8])|C-[1-3]|S-[1-6]|I-[12]|A-[1-6]|R-[1-5]|M-[1-7])\Z"
    ),
    # Regulation (EU) 2016/679
    "GDPR": _articles(
        99,
        "1:3 2:4 2(2):d 3:3 3(2):b 4:26 4(16):b 4(22):c 4(23):b 5:2 5(1):f 6:4 6(1):f 6(3):b 6(4):e 7:4 8:3 "
        "9:4 9(2):j 11:2 12:8 12(5):b 13:4 13(1):f 13(2):f 14:5 14(1):f 14(2):g 14(3):c 14(5):d 15:4 15(1):h "
        "17:3 17(1):f 17(3):e 18:3 18(1):d 20:4 20(1):b 21:6 22:4 22(2):c 23:2 23(1):j 23(2):h 24:3 25:3 26:3 "
        "27:5 27(2):b 28:10 28(3):h 30:5 30(1):g 30(2):d 32:4 32(1):d 33:5 33(3):d 34:4 34(3):c 35:11 35(3):c "
        "35(7):d 36:5 36(3):f 37:7 37(1):c 38:6 39:2 39(1):e 40:11 40(2):k 41:6 41(2):d 42:8 43:9 43(1):b "
        "43(2):e 45:9 45(2):c 46:5 46(2):f 46(3):b 47:3 47(1):c 47(2):n 49:6 49(1):g 50:d 51:4 52:6 53:4 54:2 "
        "54(1):f 55:3 56:6 57:4 57(1):v 58:6 58(1):f 58(2):j 58(3):j 60:12 61:9 61(4):b 62:7 64:8 64(1):f "
        "64(5):b 65:6 65(1):c 66:4 68:6 69:2 70:4 70(1):y 71:2 72:2 73:2 74:2 74(1):c 75:6 75(6):g 76:2 77:2 "
        "78:4 79:2 80:2 81:3 82:6 83:9 83(2):k 83(4):c 83(5):e 84:2 85:3 88:3 89:4 90:2 91:2 92:5 93:3 94:2 "
        "97:5 97(2):b 99:2",
    ),
    # CIS Controls v8 and v8.1, controls and safeguards
    "CIS Controls v8": _numbered(
        "1:5 2:7 3:14 4:12 5:6 6:8 7:7 8:12 9:7 10:7 11:5 12:8 13:11 14:9 15:7 16:14 17:9 18:5"
    ),
    # AICPA TSP section 100, 2017 criteria with the 2022 points of focus, and whole categories
    "SOC 2": re.compile(
        r"\A(?:Security \(CC\)|Availability \(A1\)|Confidentiality \(C1\)|Processing Integrity \(PI1\)|Privacy \(P[1-8]\)"
        r"|CC1\.[1-5]|CC2\.[1-3]|CC3\.[1-4]|CC4\.[12]|CC5\.[1-3]|CC6\.[1-8]|CC7\.[1-5]|CC8\.1|CC9\.[12]"
        r"|A1\.[1-3]|C1\.[12]|PI1\.[1-5]|P[1278]\.1|P3\.[12]|P4\.[1-3]|P5\.[12]|P6\.[1-7])\Z"
    ),
}


@functools.cache
def _defined_names(text: str, filename: str) -> frozenset[str]:
    """Names of all functions and classes. Many rows point to one file, and changed text is parsed again."""
    return frozenset(node.name for node in ast.walk(ast.parse(text, filename=filename))
                     if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)))


def _symbol_exists(path: pathlib.Path, symbol: str) -> bool:
    if not path.is_file():
        return False
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".py":
        return symbol in _defined_names(text, str(path))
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


def _extract_oscal_objectives(oscal_path: pathlib.Path) -> dict[str, str]:
    """Extract {control_id: '<control_id>.<objective-slug>'} from oscal.py CONTROL_OBJECTIVES via AST."""
    if not oscal_path.is_file():
        return {}
    tree = ast.parse(oscal_path.read_text(encoding="utf-8"), filename=str(oscal_path))
    for node in tree.body:
        target_name = ""
        value = None
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            target_name, value = node.target.id, node.value
        elif isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            target_name, value = node.targets[0].id, node.value
        if target_name == "CONTROL_OBJECTIVES" and isinstance(value, ast.Dict):
            raw = ast.literal_eval(value)
            return {cid: f"{cid}.{spec[0]}" for cid, spec in raw.items()}
    return {}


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

    data_sources = data.get("data_sources")
    if not isinstance(data_sources, dict):
        problems.append("traceability.json: missing top-level 'data_sources' object")
    else:
        if set(data_sources) != VALID_DATA_SOURCES:
            problems.append(
                f"traceability.json: data_sources keys {sorted(data_sources)} must equal {sorted(VALID_DATA_SOURCES)}"
            )
        for key, desc in data_sources.items():
            if not isinstance(desc, str) or not desc.strip():
                problems.append(f"traceability.json: data_sources[{key!r}] must be a non-empty string")

    mappings = data.get("mappings")
    if not isinstance(mappings, list) or not mappings:
        return problems + ["traceability.json must contain a non-empty 'mappings' list"]

    mapped_impls: set[str] = set()
    mapped_collect_controls: dict[str, str] = {}
    mapped_collect_evidence: dict[str, str] = {}
    seen_evidence_ids: set[str] = set()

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

        # Evidence from an invented or former system must not look like evidence from a running one.
        source = row["data_source"]
        if source not in VALID_DATA_SOURCES:
            problems.append(f"{label}: invalid data_source {source!r}")
        elif (source == "live") != row["implementation"].startswith("evidence-collector/collect.py:"):
            problems.append(f"{label}: data_source 'live' is for checks in evidence-collector/collect.py, and only for them")
        elif (source == "repository") != row["implementation"].startswith(REPOSITORY_CHECKS):
            problems.append(f"{label}: data_source 'repository' is for checks in {', '.join(REPOSITORY_CHECKS)} and only for them")
        elif (source == "historical") != (row["coverage"] == "historical-demo"):
            problems.append(f"{label}: data_source 'historical' and coverage 'historical-demo' belong together")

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

        ev_id = row["evidence_id"]
        if ev_id in seen_evidence_ids:
            problems.append(f"{label}: duplicate evidence_id {ev_id!r}")
        seen_evidence_ids.add(ev_id)

        impl = row["implementation"]
        mapped_impls.add(impl)
        if impl.startswith("evidence-collector/collect.py:"):
            mapped_collect_controls[cid] = art["title"]
            mapped_collect_evidence[cid] = ev_id

    # Reconcile every evidence-collector/collect.py CONTROLS entry
    collect_rows = _extract_collect_controls(root / "evidence-collector" / "collect.py")
    oscal_path = root / "evidence-collector" / "oscal.py"
    oscal_objectives = _extract_oscal_objectives(oscal_path)
    if oscal_path.is_file() and not oscal_objectives:
        problems.append("traceability.json: could not read CONTROL_OBJECTIVES from evidence-collector/oscal.py")
    for cid, fn_name, tpl_title in collect_rows:
        expected_impl = f"evidence-collector/collect.py:{fn_name}"
        if expected_impl not in mapped_impls:
            problems.append(f"traceability.json: unmapped evidence-collector check {cid} ({expected_impl})")
        elif mapped_collect_controls.get(cid) != tpl_title:
            problems.append(
                f"traceability.json: {cid} template mismatch between collect.py ({tpl_title!r}) "
                f"and traceability artefact ({mapped_collect_controls.get(cid)!r})"
            )
        if oscal_objectives and cid in mapped_collect_evidence:
            expected_ev = oscal_objectives.get(cid)
            if mapped_collect_evidence[cid] != expected_ev:
                problems.append(
                    f"traceability.json: {cid} evidence_id {mapped_collect_evidence[cid]!r} "
                    f"does not match oscal.py target-id {expected_ev!r}"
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
        mapped: set[str] = set()
        if fm_block in {"", "- none"}:
            problems.append(f"{rel}: template has no framework mappings")
        else:
            for fm_line in fm_block.splitlines():
                if not fm_line.startswith("- ") or ": " not in fm_line:
                    problems.append(f"{rel}: malformed framework mapping line {fm_line!r}")
                    continue
                fw, rest = fm_line[2:].split(": ", 1)
                if fw in mapped:
                    problems.append(f"{rel}: {fw} has two framework mapping lines")
                mapped.add(fw)
                pat = FRAMEWORK_PATTERNS.get(fw)
                if pat is None:
                    problems.append(f"{rel}: unknown framework {fw!r}")
                    continue
                cids = rest.split(", ")
                if len(set(cids)) != len(cids):
                    problems.append(f"{rel}: {fw} lists an ID twice")
                for cid in cids:  # an empty ID or a stray comma doesn't match any pattern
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
