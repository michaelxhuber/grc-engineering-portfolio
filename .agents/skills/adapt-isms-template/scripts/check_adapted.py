#!/usr/bin/env python3
"""Check ISMS templates adapted from isms-templates/ for leftovers and defects.

Usage:
  python3 check_adapted.py TARGET [--roles role-map.json] [--exclude NAME ...]
                                  [--keep-german] [--allow-framework NAME ...]
                                  [--allow-open]

TARGET may be a folder of adapted Markdown files or a single .md file.
The role map is JSON: {"CISO": "Head of Security", "COO": null, ...}. A canonical
role mapped to a different title, or to null, must no longer appear in the text
(including spelled-out executive titles and case/hyphen variants).

Findings are tagged [ERROR] (defects to fix before handover) or [OPEN] (open
placeholders, unadapted sibling links or governance review items to hand over).
Exits 1 when there is anything to report (or only on [ERROR] with --allow-open),
2 on invalid CLI input, 0 otherwise. Python standard library only.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import pathlib
import re
import sys
import urllib.parse

# Bundled copy of tools/validate_templates.py FRAMEWORK_PATTERNS so standalone
# execution outside the repository still validates all 11 frameworks fail-closed.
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
DEFAULT_FRAMEWORK_PATTERNS: dict[str, re.Pattern[str]] = {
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


def _load_framework_patterns() -> dict[str, re.Pattern[str]]:
    here = pathlib.Path(__file__).resolve()
    for parent in here.parents:
        tools_dir = parent / "tools"
        if (tools_dir / "validate_templates.py").is_file():
            if str(tools_dir) not in sys.path:
                sys.path.insert(0, str(tools_dir))
            try:
                from validate_templates import FRAMEWORK_PATTERNS as repo_patterns  # type: ignore

                return dict(repo_patterns)
            except ImportError:
                return dict(DEFAULT_FRAMEWORK_PATTERNS)
    return dict(DEFAULT_FRAMEWORK_PATTERNS)


FRAMEWORK_PATTERNS = _load_framework_patterns()

# Canonical abbreviations and their spelled-out titles in isms-templates/.
CANONICAL_ROLE_ALIASES: dict[str, tuple[str, ...]] = {
    "CISO": ("Chief Information Security Officer",),
    "DPO": ("Data Protection Officer",),
    "CEO": ("Chief Executive Officer",),
    "CFO": ("Chief Financial Officer",),
    "COO": ("Chief Operating Officer",),
}
ALIAS_TO_CANONICAL: dict[str, str] = {
    alias.lower(): canon
    for canon, aliases in CANONICAL_ROLE_ALIASES.items()
    for alias in aliases
}

# Roles that must never share a title with Internal ISMS Auditor (ISO/IEC 27001 9.2.2).
AUDITOR_INCOMPATIBLE_ROLES: frozenset[str] = frozenset(
    {
        "ciso",
        "isms manager",
        "it director",
        "it manager",
        "it operations manager",
        "it asset manager",
        "change manager",
        "incident manager",
        "soc lead",
        "process owner",
        "control owner",
        "system owner",
        "action owner",
        "business continuity manager",
        "compliance officer",
    }
)

# Reject Step-2 prose notes accidentally placed into role-map.json values.
PROSE_ROLE_VALUE_RE = re.compile(r"^(?:merged\s+into\b.*|not\s+used)$", re.I)

# Curly placeholders (single-line or wrapped across up to 4 lines, not crossing blank lines or table pipes).
CURLY_PLACEHOLDER = re.compile(r"(?<!\$)\{[^{}|]{1,400}\}")

# Explicit template markers that must be removed or replaced before adoption ([ERROR]).
TEMPLATE_MARKER = re.compile(
    r"\[(?:EXAMPLE(?:\b[^\]\n]*)?|TEMPLATE(?:\b[^\]\n]*)?|Fictional\b[^\]\n]*|[^\]\n]*\bremoved)\]",
    re.I,
)
PHONE_PLACEHOLDER = re.compile(r"\+X[X \t-]{4,}X")
UNFILLED_BANNER = re.compile(r"\bthis is an unfilled template\b", re.I)

# Square-bracket tokens in prose that are legitimate Markdown/labels rather than open placeholders.
ALLOWED_BRACKET_LABELS = re.compile(
    r"^(?:[xXyYnN?!*\-+]|\d+|\^[\w.-]+|PUBLIC|INTERNAL|CONFIDENTIAL|RESTRICTED|SECRET|TOP SECRET|TLP:[A-Z+]+|DRAFT|FINAL|ARCHIVED?)$",
    re.I,
)
CODE_BRACKET_RE = re.compile(
    r"^(?:[\"']|--?[A-Za-z0-9]|[0-9a-zA-Z]-[0-9a-zA-Z]|\\|\^|::|[0-9a-fA-F:]*::[0-9a-fA-F:]*|[A-Za-z_][A-Za-z0-9_]*$)"
)

# German governance and statutory terms: (display_name, compiled_pattern).
GERMAN_TERM_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("GmbH", re.compile(r"(?<![\w-])GmbHs?(?![\w-])", re.I)),
    ("Geschäftsführung", re.compile(r"(?<![\w-])Geschäftsführung(?![\w-])", re.I)),
    ("Geschäftsführer", re.compile(r"(?<![\w-])Geschäftsführer(?:s|n|in|innen)?(?![\w-])", re.I)),
    ("Gesellschafterversammlung", re.compile(r"(?<![\w-])Gesellschafterversammlung(?:en)?(?![\w-])", re.I)),
    ("Aufsichtsrat", re.compile(r"(?<![\w-])(?:Aufsichtsrats?|Aufsichtsräte(?:n)?)(?![\w-])", re.I)),
    ("Beirat", re.compile(r"(?<![\w-])(?:Beirats?|Beirates|Beiräte(?:n)?)(?![\w-])", re.I)),
    ("Hinweisgeberschutzgesetz", re.compile(r"(?<![\w-])Hinweisgeberschutzgesetz(?:es)?(?![\w-])", re.I)),
    ("HinSchG", re.compile(r"(?<![\w-])HinSchG(?![\w-])")),
    ("interne Meldestelle", re.compile(r"(?<![\w-])(?:interne[rn]?\s+)?Meldestelle(?:n)?(?![\w-])", re.I)),
    (
        "Vertrauensanwalt",
        re.compile(r"(?<![\w-])(?:Vertrauensanwalt(?:s|es)?|Vertrauensanwälte(?:n)?|Vertrauensanwältin(?:nen)?)(?![\w-])", re.I),
    ),
    ("IT-Grundschutz", re.compile(r"(?<![\w-])IT-Grundschutz(?![\w-])", re.I)),
    ("BSI TR", re.compile(r"(?<![\w-])BSI\s+TR-\d+(?![\w-])", re.I)),
    (
        "AGG",
        re.compile(r"German General Equal Treatment Act|(?<![\w-])AGG(?![\w-])"),
    ),
    ("HGB", re.compile(r"(?<![\w-])(?:Handelsgesetzbuch|HGB)(?![\w-])")),
    # Scope AO to statutory / Abgabenordnung context so NIST RMF Authorizing Official (AO) is not flagged.
    ("AO", re.compile(r"§+\s*\d+[^.\n]{0,25}(?<![\w-])AO(?![\w-])|(?<![\w-])Abgabenordnung(?![\w-])")),
    ("TDDDG", re.compile(r"(?<![\w-])(?:TDDDG|TTDSG)(?![\w-])")),
]

# Keep legacy list name for callers inspecting it.
GERMAN_TERMS = [name for name, _ in GERMAN_TERM_PATTERNS]

LICENCE_ID_RE = re.compile(
    r"(?:CC[- ]BY[- ]4\.0|Creative Commons Attribution 4\.0)",
    re.I,
)
NEGATED_LICENCE_RE = re.compile(
    r"\b(?:not|no)\s+(?:licensed\s+|released\s+)?(?:under\s+)?(?:CC[- ]BY[- ]4\.0|Creative Commons Attribution 4\.0)",
    re.I,
)
AUTHOR_CREDIT_RE = re.compile(r"Michael Huber|michaelxhuber/grc-engineering-portfolio", re.I)

INLINE_CODE_SPAN_RE = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)")
PAREN_ROLE_PREFIX_RE = re.compile(r"^([A-Z]{2,6})\s*\(([^()]+)\)$")
PAREN_ROLE_SUFFIX_RE = re.compile(r"^([^()]+?)\s*\(([A-Z]{2,6})\)$")


def _split_fenced_blocks(text: str) -> tuple[str, str, bool]:
    """Split text into (prose, unlabelled_fenced_text, has_unclosed_fence) using CommonMark rules."""
    prose: list[str] = []
    plain_fenced: list[str] = []
    fence_char = ""
    fence_len = 0
    fence_is_plain = False

    for line in text.splitlines():
        if fence_char:
            if re.match(rf"^\s*{re.escape(fence_char)}{{{fence_len},}}[ \t]*$", line):
                fence_char = ""
                fence_len = 0
                fence_is_plain = False
            elif fence_is_plain:
                plain_fenced.append(line)
            continue

        opening = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if opening:
            marker, info = opening.group(1), opening.group(2)
            # CommonMark: info string on a backtick fence cannot contain backticks
            # (so single-line ```code``` is an inline code span, not a fence).
            if marker[0] == "`" and "`" in info:
                prose.append(line)
                continue
            fence_char = marker[0]
            fence_len = len(marker)
            fence_is_plain = not info.strip()
            continue

        prose.append(line)

    return "\n".join(prose), "\n".join(plain_fenced), bool(fence_char)


def _strip_fenced_code(text: str) -> str:
    prose, _, _ = _split_fenced_blocks(text)
    return prose


def _inline_code_spans(text: str) -> list[tuple[int, int, str]]:
    return [(m.start(), m.end(), m.group(2)) for m in INLINE_CODE_SPAN_RE.finditer(text)]


def _strip_inline_code(text: str) -> str:
    return INLINE_CODE_SPAN_RE.sub("", text)


def _is_code_like_curly(match_text: str, span_content: str | None) -> bool:
    if re.match(r"^\{\s*[\"']", match_text):
        return True
    if span_content is not None:
        if re.search(r"https?://|/\s*\{|\$\{|[\"']\s*:", span_content):
            return True
    return False


def _find_curly_placeholders(prose: str) -> list[str]:
    spans = _inline_code_spans(prose)
    found: set[str] = set()
    for m in CURLY_PLACEHOLDER.finditer(prose):
        val = m.group(0)
        # Do not treat multi-paragraph spans as a single placeholder.
        if re.search(r"\n[ \t]*\n", val) or val.count("\n") > 4:
            continue
        span_content = None
        for s_start, s_end, content in spans:
            if s_start <= m.start() and m.end() <= s_end:
                span_content = content
                break
        if _is_code_like_curly(val, span_content):
            continue
        found.add(re.sub(r"\s+", " ", val))
    return sorted(found)


def _find_bracket_placeholders(prose: str) -> list[str]:
    """Find unfilled [square bracket] placeholders while skipping links, labels, and code syntax."""
    # Remove link reference definitions first.
    cleaned = re.sub(r"(?m)^[ ]{0,3}\[[^\]\n]+\]:[ \t]*.*$", "", prose)
    # Remove inline links ![alt](...) / [label](...) and reference links [label][ref].
    cleaned = re.sub(r"!?\[[^\]\n]*\]\([^)\n]*\)", "", cleaned)
    cleaned = re.sub(r"!?\[[^\]\n]*\]\[[^\]\n]*\]", "", cleaned)
    # Remove explicit template markers already handled as [ERROR].
    cleaned = TEMPLATE_MARKER.sub("", cleaned)

    spans = _inline_code_spans(cleaned)
    found: set[str] = set()
    for m in re.finditer(r"\[([^\[\]\n]{1,160})\]", cleaned):
        inner = m.group(1).strip()
        if not inner or ALLOWED_BRACKET_LABELS.fullmatch(inner):
            continue
        in_code = any(s_start <= m.start() and m.end() <= s_end for s_start, s_end, _ in spans)
        if in_code and CODE_BRACKET_RE.match(inner):
            continue
        found.add(m.group(0))
    return sorted(found)


def _extract_local_md_links(prose: str) -> list[str]:
    """Extract all local .md link targets from inline, angle-bracket, and reference links."""
    no_code = _strip_inline_code(prose)
    targets: set[str] = set()

    # 1. Angle-bracket inline links: [text](<path with spaces.md#sec> "title")
    for m in re.finditer(r"\]\(\s*<([^>\n]+)>", no_code):
        raw = m.group(1).strip()
        target = raw.split("#", 1)[0].strip()
        if target.lower().endswith(".md") and not target.lower().startswith(("http://", "https://", "mailto:")):
            targets.add(target)

    # 2a. Standard inline links without spaces (handles titles with parentheses, e.g. [A](doc.md "Draft (v1)")).
    for m in re.finditer(r"\]\(\s*([^\s<>)\n]+?\.md(?:#[^\s<>)\n]*)?)(?=\s+[\"'(\n]|\s*\))", no_code, re.I):
        target = m.group(1).split("#", 1)[0].strip()
        if not target.lower().startswith(("http://", "https://", "mailto:")):
            targets.add(target)

    # 2b. Inline links with unencoded spaces (e.g. [B](missing doc.md) or [B](missing doc.md "Title")).
    for m in re.finditer(r"\]\(\s*([^)<>\n]+?)\s*\)", no_code):
        raw = m.group(1).strip()
        title_strip = re.match(r"^(.+?)\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\))$", raw)
        dest = title_strip.group(1).strip() if title_strip else raw
        target = dest.split("#", 1)[0].strip()
        if target.lower().endswith(".md") and not target.lower().startswith(("http://", "https://", "mailto:")):
            targets.add(target)

    # 3. Reference-style definitions: [ref]: path.md "title" or [ref]: <path doc.md>
    for m in re.finditer(r"(?m)^[ ]{0,3}\[[^\]\n]+\]:[ \t]*(?:<([^>\n]+)>|([^\s\n]+))", no_code):
        dest = (m.group(1) or m.group(2) or "").strip()
        target = dest.split("#", 1)[0].strip()
        if target.lower().endswith(".md") and not target.lower().startswith(("http://", "https://", "mailto:")):
            targets.add(target)

    return sorted(targets)


def _compile_role_pattern(term: str) -> re.Pattern[str]:
    clean = term.strip()
    if re.fullmatch(r"[A-Z]{2,6}", clean):
        return re.compile(rf"(?<![\w-]){re.escape(clean)}s?(?![\w-])")
    parts = [re.escape(p) for p in re.split(r"[\s-]+", clean) if p]
    body = r"[\s-]+".join(parts)
    return re.compile(rf"(?<![\w-]){body}s?(?![\w-])", re.I)


def _expand_canonical_terms(canonical: str) -> list[str]:
    """Return canonical role plus known acronym/spelled-out aliases."""
    clean = canonical.strip()
    terms: list[str] = [clean]

    # Handle table keys copied verbatim like "COO (Chief Operating Officer)" or "Chief Information Security Officer (CISO)".
    for rx in (PAREN_ROLE_PREFIX_RE, PAREN_ROLE_SUFFIX_RE):
        m = rx.match(clean)
        if m:
            for part in (m.group(1).strip(), m.group(2).strip()):
                if part and part not in terms:
                    terms.append(part)

    for t in list(terms):
        for alias in CANONICAL_ROLE_ALIASES.get(t, ()):
            if alias not in terms:
                terms.append(alias)
        canon = ALIAS_TO_CANONICAL.get(t.lower())
        if canon and canon not in terms:
            terms.append(canon)
    return terms


def _canonical_id(role_key: str) -> str:
    """Normalize a canonical role key (e.g. 'COO (Chief Operating Officer)' -> 'coo')."""
    clean = role_key.strip()
    for rx in (PAREN_ROLE_PREFIX_RE, PAREN_ROLE_SUFFIX_RE):
        m = rx.match(clean)
        if m:
            first, second = m.group(1).strip(), m.group(2).strip()
            short = first if re.fullmatch(r"[A-Z]{2,6}", first) else second
            return short.lower()
    canon = ALIAS_TO_CANONICAL.get(clean.lower())
    return canon.lower() if canon else clean.lower()


def _normalize_roles(roles: dict[str, str | None]) -> dict[str, str | None]:
    normalized: dict[str, str | None] = {}
    for k, v in roles.items():
        ck = k.strip()
        if not ck:
            continue
        normalized[ck] = v.strip() if isinstance(v, str) else None
    return normalized


def _mask_target_titles(text: str, roles: dict[str, str | None]) -> str:
    # Do not mask a target title if it is itself a canonical role remapped away to another title or null.
    remapped_away: set[str] = set()
    for k, v in roles.items():
        if v is None or v.lower() != k.lower():
            for term in _expand_canonical_terms(k):
                if v is None or term.lower() != v.lower():
                    remapped_away.add(term.lower())

    targets = sorted(
        {t for t in roles.values() if isinstance(t, str) and t and t.lower() not in remapped_away},
        key=len,
        reverse=True,
    )
    masked = text
    for title in targets:
        masked = _compile_role_pattern(title).sub("\x00", masked)
    return masked


def _load_roles(path: pathlib.Path) -> dict[str, str | None]:
    if str(path) == "-":
        try:
            raw_text = sys.stdin.read()
        except OSError as exc:
            raise ValueError(f"cannot read role map from stdin: {exc}") from exc
        source_label = "<stdin>"
    else:
        if not path.is_file():
            raise ValueError(f"role map file not found: {path}")
        try:
            raw_text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise ValueError(f"cannot read role map {path}: {exc}") from exc
        source_label = str(path)
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"cannot read role map {source_label}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(f"role map {source_label} must be a JSON object mapping role names to titles or null")

    cleaned: dict[str, str | None] = {}
    for k, v in data.items():
        if not isinstance(k, str) or not k.strip():
            raise ValueError(f"role map {source_label} contains an empty or non-string role key {k!r}")
        if v is not None and not isinstance(v, str):
            raise ValueError(f"role map {source_label} entry {k!r} must map a string to a string or null")
        if isinstance(v, str):
            sv = v.strip()
            if not sv:
                raise ValueError(
                    f"role map {source_label} entry {k!r} maps to an empty string; use null when a role is not used"
                )
            if PROSE_ROLE_VALUE_RE.match(sv):
                raise ValueError(
                    f"role map {source_label} entry {k!r} uses prose {sv!r}; map directly to the target title or null"
                )
            cleaned[k.strip()] = sv
        else:
            cleaned[k.strip()] = None

    # Detect chained remappings (e.g., COO -> CEO while CEO -> Managing Director).
    remapped_targets: dict[str, tuple[str, str | None]] = {}
    for k, v in cleaned.items():
        if v is None or v.lower() != k.lower():
            for term in _expand_canonical_terms(k):
                if v is None or term.lower() != v.lower():
                    remapped_targets[term.lower()] = (k, v)
    for k, v in cleaned.items():
        if v is not None and v.lower() in remapped_targets:
            chained_key, chained_val = remapped_targets[v.lower()]
            if chained_key.lower() != k.lower():
                dest = "null" if chained_val is None else repr(chained_val)
                raise ValueError(
                    f"role map {source_label} chains {k!r} -> {v!r}, but {chained_key!r} is itself mapped to {dest}; "
                    f"map {k!r} directly to {dest}"
                )
    return cleaned


def check_roles_sod(roles: dict[str, str | None]) -> list[tuple[str, str]]:
    """Check role-map.json for Segregation of Duties collisions. Returns list of (severity, message)."""
    norm = _normalize_roles(roles)
    by_canon: dict[str, tuple[str, str]] = {}
    for k, v in norm.items():
        if v is not None:
            by_canon[_canonical_id(k)] = (k, v)

    findings: list[tuple[str, str]] = []
    auditor = by_canon.get("internal isms auditor")
    if auditor:
        auditor_key, auditor_title = auditor
        collisions = sorted(
            orig_k
            for cid, (orig_k, title) in by_canon.items()
            if cid in AUDITOR_INCOMPATIBLE_ROLES and title.lower() == auditor_title.lower()
        )
        if collisions:
            joined = ", ".join(repr(c) for c in collisions)
            findings.append(
                (
                    "ERROR",
                    f"role-map: SoD conflict (ISO/IEC 27001 9.2.2): {auditor_key!r} shares title "
                    f"{auditor_title!r} with {joined}",
                )
            )

    ciso = by_canon.get("ciso")
    isms_mgr = by_canon.get("isms manager")
    if ciso and isms_mgr and ciso[1].lower() == isms_mgr[1].lower():
        findings.append(
            (
                "OPEN",
                f"role-map: SoD review: {isms_mgr[0]!r} and {ciso[0]!r} both map to {ciso[1]!r} "
                "(document owner and approver merged; record compensating control)",
            )
        )
    return findings


def _is_excluded(path: pathlib.Path, folder: pathlib.Path, excludes: list[str]) -> bool:
    rel = path.relative_to(folder).as_posix()
    return any(
        fnmatch.fnmatch(path.name, pat) or fnmatch.fnmatch(rel, pat)
        for pat in excludes
    )


def _check_file_detailed(
    path: pathlib.Path,
    folder: pathlib.Path,
    roles: dict[str, str | None],
    *,
    keep_german: bool = False,
    allow_frameworks: set[str] | None = None,
) -> list[tuple[str, str]]:
    name = path.relative_to(folder).as_posix()
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [("ERROR", f"{name}: cannot read file as UTF-8 ({exc})")]

    prose, plain_fenced, has_unclosed_fence = _split_fenced_blocks(text)
    out: list[tuple[str, str]] = []

    if has_unclosed_fence:
        out.append(("ERROR", f"{name}: unclosed fenced code block"))

    # 1. Open curly placeholders ([OPEN]).
    for m in _find_curly_placeholders(prose):
        out.append(("OPEN", f"{name}: open placeholder {m}"))

    # 2. Explicit template markers ([ERROR]) in prose and unlabelled form blocks.
    marker_hits: set[str] = set(TEMPLATE_MARKER.findall(prose))
    marker_hits.update(TEMPLATE_MARKER.findall(plain_fenced))
    for m in sorted(marker_hits):
        out.append(("ERROR", f"{name}: template marker {m} still appears"))

    phone_hits = set(PHONE_PLACEHOLDER.findall(prose)) | set(PHONE_PLACEHOLDER.findall(plain_fenced))
    for m in sorted(phone_hits):
        out.append(("ERROR", f"{name}: placeholder phone number {m} still appears"))

    if UNFILLED_BANNER.search(prose):
        out.append(("ERROR", f"{name}: unfilled-template notice still appears"))

    # 3. Open square-bracket placeholders ([OPEN]).
    for m in _find_bracket_placeholders(prose):
        out.append(("OPEN", f"{name}: open bracket placeholder {m}"))

    # 4. Local Markdown links: escaping adapted folder is [ERROR], missing sibling is [OPEN].
    root_resolved = folder.resolve()
    for target in _extract_local_md_links(prose):
        decoded = urllib.parse.unquote(target)
        candidate = (path.parent / decoded).resolve()
        if not candidate.is_relative_to(root_resolved):
            out.append(("ERROR", f"{name}: link escapes adapted folder: {target}"))
        elif not candidate.is_file():
            out.append(("OPEN", f"{name}: link to a document that isn't here: {target}"))

    # 5. Canonical role leftovers ([ERROR]) in prose and unlabelled form blocks.
    norm_roles = _normalize_roles(roles)
    masked_prose = _mask_target_titles(prose, norm_roles)
    masked_fenced = _mask_target_titles(plain_fenced, norm_roles) if plain_fenced else ""
    for canonical, title in norm_roles.items():
        if not canonical or (title is not None and title.lower() == canonical.lower()):
            continue
        now = "not used" if title is None else f"now '{title}'"
        matched_term: str | None = None
        for term in _expand_canonical_terms(canonical):
            if title is not None and term.lower() == title.lower():
                continue
            pat = _compile_role_pattern(term)
            if pat.search(masked_prose) or (masked_fenced and pat.search(masked_fenced)):
                matched_term = term
                break
        if matched_term is not None:
            alias_note = "" if matched_term.lower() == canonical.lower() else f" (as '{matched_term}')"
            out.append(("ERROR", f"{name}: canonical role '{canonical}'{alias_note} still appears ({now})"))

    # 6. German governance and statutory terms ([ERROR], skippable with --keep-german).
    if not keep_german:
        for term_label, term_pat in GERMAN_TERM_PATTERNS:
            if term_pat.search(prose):
                out.append(("ERROR", f"{name}: German governance/legal term '{term_label}' still appears"))

    # 7. Framework mapping validation ([ERROR]) on prose (case-insensitive heading, - or * bullets).
    allowed_extra = {fw.strip().lower() for fw in (allow_frameworks or set()) if fw.strip()}
    mappings = re.finditer(r"^#{2,3}[ \t]+Framework[ \t]+mapping[ \t]*#*[ \t]*\r?\n(.*?)(?=^#{1,3}[ \t]+|\Z)", prose, re.S | re.M | re.I)
    for mapping in mappings:
        valid_entries = 0
        known = {fw.lower(): fw for fw in FRAMEWORK_PATTERNS}
        mapped: set[str] = set()
        for raw_line in mapping.group(1).splitlines():
            stripped = raw_line.strip()
            if not stripped:
                continue
            bullet = re.match(r"^[-*][ \t]+(.*)$", stripped)
            if not bullet:
                out.append(("ERROR", f"{name}: malformed framework mapping line {stripped!r}"))
                continue
            body = bullet.group(1)
            if ":" not in body:
                out.append(("ERROR", f"{name}: malformed framework mapping line {stripped!r}"))
                continue
            fw, ids = body.split(":", 1)
            fw = fw.strip()
            id_list = [i.strip() for i in ids.split(",")] if ids.strip(" \t,") else []
            if "" in id_list:
                out.append(("ERROR", f"{name}: stray comma in the framework mapping for '{fw}'"))
                id_list = [i for i in id_list if i]
            if len(set(id_list)) != len(id_list):
                out.append(("ERROR", f"{name}: '{fw}' lists an ID twice"))
            if fw.lower() in mapped:
                out.append(("ERROR", f"{name}: '{fw}' has two framework mapping lines"))
            mapped.add(fw.lower())
            pattern = FRAMEWORK_PATTERNS.get(fw)
            if pattern is None:
                if fw.lower() in known:  # --allow-framework must not switch off the ID check
                    out.append(("ERROR", f"{name}: write the framework '{fw}' as '{known[fw.lower()]}'"))
                    continue
                if fw.lower() in allowed_extra:
                    if not id_list:
                        out.append(("ERROR", f"{name}: empty framework mapping for '{fw}'"))
                        continue
                    valid_entries += 1
                    for ident in id_list:
                        if len(ident) > 80 or re.search(r"\b(?:shall|must)\b", ident, re.I):
                            out.append(("ERROR", f"{name}: '{ident}' looks like normative prose, not a {fw} ID"))
                    continue
                out.append(("ERROR", f"{name}: unknown framework '{fw}' in the mapping"))
                continue
            if not id_list:
                out.append(("ERROR", f"{name}: empty framework mapping for '{fw}'"))
                continue
            valid_entries += 1
            for ident in id_list:
                if not pattern.match(ident):
                    out.append(("ERROR", f"{name}: '{ident}' is not a valid {fw} ID"))
        if valid_entries == 0:
            out.append(("ERROR", f"{name}: empty Framework mapping section"))

    # 8. CC BY 4.0 licence and creator attribution ([ERROR]) on prose.
    has_licence = bool(LICENCE_ID_RE.search(NEGATED_LICENCE_RE.sub("", prose)))
    if not has_licence:
        out.append(("ERROR", f"{name}: no CC BY 4.0 attribution (the licence requires credit)"))
    elif not AUTHOR_CREDIT_RE.search(prose):
        out.append(("ERROR", f"{name}: CC BY 4.0 attribution is missing author credit ('Michael Huber')"))

    return out


def check_file(
    path: pathlib.Path,
    folder: pathlib.Path,
    roles: dict[str, str | None],
    *,
    keep_german: bool = False,
    allow_frameworks: set[str] | None = None,
) -> list[str]:
    """Check one adapted Markdown file and return human-readable finding strings."""
    return [
        f"[{sev}] {msg}"
        for sev, msg in _check_file_detailed(
            path,
            folder,
            roles,
            keep_german=keep_german,
            allow_frameworks=allow_frameworks,
        )
    ]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("target", type=pathlib.Path, help="Adapted folder or single Markdown (.md) file")
    ap.add_argument("--roles", type=pathlib.Path, help="JSON role map file (or '-' for stdin): canonical role -> new title or null")
    ap.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="NAME",
        help="Filename or relative path glob to skip, e.g. change-log.md (repeatable)",
    )
    ap.add_argument(
        "--keep-german",
        action="store_true",
        help="Allow German governance and statutory terms (for organizations under German law)",
    )
    ap.add_argument(
        "--allow-framework",
        action="append",
        default=[],
        metavar="NAME",
        help="Allow an extra framework name in Framework mapping, e.g. HIPAA or DORA (repeatable)",
    )
    ap.add_argument(
        "--allow-open",
        action="store_true",
        help="Exit 0 when only [OPEN] handover items remain (still exits 1 on any [ERROR])",
    )
    args = ap.parse_args(argv)

    if not args.target.exists():
        print(f"not a folder or Markdown file: {args.target}", file=sys.stderr)
        return 2

    if args.target.is_file():
        if args.target.suffix.lower() != ".md":
            print(f"not a Markdown file: {args.target}", file=sys.stderr)
            return 2
        folder = args.target.parent
        files = [args.target]
    elif args.target.is_dir():
        folder = args.target
        files = [
            f
            for f in sorted(folder.rglob("*.md"))
            if not f.is_dir() and not _is_excluded(f, folder, args.exclude)
        ]
        if not files:
            print(f"no Markdown files in {folder}", file=sys.stderr)
            return 2
    else:
        print(f"not a folder or Markdown file: {args.target}", file=sys.stderr)
        return 2

    try:
        roles = _load_roles(args.roles) if args.roles else {}
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    if not args.roles:
        print("note: --roles not provided; canonical role and SoD checks skipped", file=sys.stderr)

    allow_fw = set(args.allow_framework)
    detailed: list[tuple[str, str]] = []
    if roles:
        detailed.extend(check_roles_sod(roles))
    for f in files:
        detailed.extend(
            _check_file_detailed(
                f,
                folder,
                roles,
                keep_german=args.keep_german,
                allow_frameworks=allow_fw,
            )
        )

    for sev, msg in detailed:
        print(f"[{sev}] {msg}")

    err_count = sum(1 for sev, _ in detailed if sev == "ERROR")
    open_count = sum(1 for sev, _ in detailed if sev == "OPEN")
    if detailed:
        print(
            f"{len(files)} file(s) checked, {len(detailed)} item(s) to review "
            f"({err_count} error(s), {open_count} open)"
        )
    else:
        print(f"{len(files)} file(s) checked, 0 item(s) to review")

    if err_count > 0:
        return 1
    if open_count > 0 and not args.allow_open:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
