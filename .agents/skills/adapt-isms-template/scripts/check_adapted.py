#!/usr/bin/env python3
"""Check ISMS templates adapted from isms-templates/ for leftovers.

Usage:
  python3 check_adapted.py ADAPTED_DIR [--roles role-map.json]

The role map is JSON: {"CISO": "Head of Security", "COO": null, ...}. A canonical
role mapped to a different title, or to null, must no longer appear in the text.

Reports open placeholders, links to missing documents, leftover canonical roles
and German governance terms, invalid framework IDs and a missing licence
attribution. Exits 1 when there is anything to report, 0 otherwise.
Python standard library only.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

REPO = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO / "tools"))
try:
    from validate_templates import FRAMEWORK_PATTERNS  # type: ignore
except ImportError:  # running outside the repository
    FRAMEWORK_PATTERNS = {}

PLACEHOLDER = re.compile(r"\{[^{}\n]{1,80}\}")
LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
GERMAN_TERMS = [
    "GmbH", "Geschäftsführung", "Geschäftsführer", "Gesellschafterversammlung",
    "Aufsichtsrat", "Beirat", "Hinweisgeberschutzgesetz", "HinSchG",
    "interne Meldestelle", "Vertrauensanwalt", "IT-Grundschutz",
]
ATTRIBUTION = re.compile(r"CC BY 4\.0", re.I)


def check_file(path: pathlib.Path, folder: pathlib.Path, roles: dict[str, str | None]) -> list[str]:
    text = path.read_text(encoding="utf-8")
    name = path.relative_to(folder).as_posix()
    out: list[str] = []

    for m in sorted(set(PLACEHOLDER.findall(text))):
        out.append(f"{name}: open placeholder {m}")

    for target in sorted(set(LINK.findall(text))):
        if target.startswith(("http://", "https://")):
            continue
        if not (path.parent / target).exists():
            out.append(f"{name}: link to a document that isn't here: {target}")

    for canonical, title in roles.items():
        if title == canonical:
            continue
        if re.search(rf"(?<![\w-]){re.escape(canonical)}(?![\w-])", text):
            now = "not used" if title is None else f"now '{title}'"
            out.append(f"{name}: canonical role '{canonical}' still appears ({now})")

    for term in GERMAN_TERMS:
        if term in text:
            out.append(f"{name}: German governance term '{term}' still appears")

    mapping = re.search(r"^## Framework mapping\n(.*?)(?=^## )", text, re.S | re.M)
    if mapping and FRAMEWORK_PATTERNS:
        for line in mapping.group(1).splitlines():
            m = re.match(r"^- ([^:]+): (.+)$", line.strip())
            if not m:
                continue
            fw, ids = m.group(1).strip(), m.group(2)
            pattern = FRAMEWORK_PATTERNS.get(fw)
            if pattern is None:
                out.append(f"{name}: unknown framework '{fw}' in the mapping")
                continue
            for ident in (i.strip() for i in ids.split(",")):
                if ident and not pattern.match(ident):
                    out.append(f"{name}: '{ident}' is not a valid {fw} ID")

    if not ATTRIBUTION.search(text):
        out.append(f"{name}: no CC BY 4.0 attribution (the licence requires credit)")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder", type=pathlib.Path)
    ap.add_argument("--roles", type=pathlib.Path, help="JSON role map: canonical role -> new title or null")
    args = ap.parse_args(argv)

    if not args.folder.is_dir():
        print(f"not a folder: {args.folder}", file=sys.stderr)
        return 2
    roles = json.loads(args.roles.read_text(encoding="utf-8")) if args.roles else {}
    files = sorted(args.folder.rglob("*.md"))
    if not files:
        print(f"no Markdown files in {args.folder}", file=sys.stderr)
        return 2

    problems = [p for f in files for p in check_file(f, args.folder, roles)]
    for p in problems:
        print(p)
    print(f"{len(files)} file(s) checked, {len(problems)} item(s) to review")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
