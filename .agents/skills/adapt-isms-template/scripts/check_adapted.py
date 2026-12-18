#!/usr/bin/env python3
"""Check ISMS templates adapted from isms-templates/ for leftovers.

Usage:
  python3 check_adapted.py ADAPTED_DIR [--roles role-map.json] [--exclude NAME ...]

The role map is JSON: {"CISO": "Head of Security", "COO": null, ...}. A canonical
role mapped to a different title, or to null, must no longer appear in the text.

Reports open placeholders and template markers, links to missing documents,
leftover canonical roles and German governance/legal terms, invalid framework
IDs and a missing licence attribution. Exits 1 when there is anything to report,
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


def _load_framework_patterns() -> dict[str, re.Pattern[str]]:
    here = pathlib.Path(__file__).resolve()
    for parent in here.parents:
        tools_dir = parent / "tools"
        if (tools_dir / "validate_templates.py").is_file():
            if str(tools_dir) not in sys.path:
                sys.path.insert(0, str(tools_dir))
            try:
                from validate_templates import FRAMEWORK_PATTERNS  # type: ignore

                return FRAMEWORK_PATTERNS
            except ImportError:
                return {}
    return {}


FRAMEWORK_PATTERNS = _load_framework_patterns()

PLACEHOLDER = re.compile(r"\{[^{}\n]{1,400}\}")
MARKER = re.compile(r"\[(?:contact removed|EXAMPLE)\]")
LINK = re.compile(r"\]\(([^)#\s]+\.md)(?:#[^)]*)?\)")
GERMAN_TERMS = [
    "GmbH",
    "Geschäftsführung",
    "Geschäftsführer",
    "Gesellschafterversammlung",
    "Aufsichtsrat",
    "Beirat",
    "Hinweisgeberschutzgesetz",
    "HinSchG",
    "interne Meldestelle",
    "Vertrauensanwalt",
    "IT-Grundschutz",
    "HGB",
    "AO",
    "TDDDG",
]
ATTRIBUTION = re.compile(r"CC BY 4\.0", re.I)


def _strip_fenced_code(text: str) -> str:
    kept: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
            continue
        if not in_fence:
            kept.append(line)
    return "\n".join(kept)


def _mask_target_titles(text: str, roles: dict[str, str | None]) -> str:
    targets = sorted(
        {t.strip() for t in roles.values() if isinstance(t, str) and t.strip()},
        key=len,
        reverse=True,
    )
    masked = text
    for title in targets:
        masked = re.sub(rf"(?<![\w-]){re.escape(title)}s?(?![\w-])", "\x00", masked)
    return masked


def _load_roles(path: pathlib.Path) -> dict[str, str | None]:
    if not path.is_file():
        raise ValueError(f"role map file not found: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"cannot read role map {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise ValueError(f"role map {path} must be a JSON object mapping role names to titles or null")
    for k, v in data.items():
        if not isinstance(k, str) or (v is not None and not isinstance(v, str)):
            raise ValueError(f"role map {path} entry {k!r} must map a string to a string or null")
    return data


def _is_excluded(path: pathlib.Path, folder: pathlib.Path, excludes: list[str]) -> bool:
    rel = path.relative_to(folder).as_posix()
    return any(
        fnmatch.fnmatch(path.name, pat) or fnmatch.fnmatch(rel, pat)
        for pat in excludes
    )


def check_file(path: pathlib.Path, folder: pathlib.Path, roles: dict[str, str | None]) -> list[str]:
    text = path.read_text(encoding="utf-8")
    prose = _strip_fenced_code(text)
    name = path.relative_to(folder).as_posix()
    out: list[str] = []

    for m in sorted(set(PLACEHOLDER.findall(prose))):
        out.append(f"{name}: open placeholder {m}")

    for m in sorted(set(MARKER.findall(prose))):
        out.append(f"{name}: template marker {m} still appears")

    for target in sorted(set(LINK.findall(prose))):
        if target.startswith(("http://", "https://")):
            continue
        decoded = urllib.parse.unquote(target)
        if not (path.parent / decoded).exists():
            out.append(f"{name}: link to a document that isn't here: {target}")

    masked = _mask_target_titles(prose, roles)
    for canonical, title in roles.items():
        if not canonical or title == canonical:
            continue
        if re.search(rf"(?<![\w-]){re.escape(canonical)}s?(?![\w-])", masked):
            now = "not used" if title is None else f"now '{title}'"
            out.append(f"{name}: canonical role '{canonical}' still appears ({now})")

    for term in GERMAN_TERMS:
        if re.search(rf"(?<![\w-]){re.escape(term)}(?![\w-])", prose):
            out.append(f"{name}: German governance/legal term '{term}' still appears")

    mapping = re.search(r"^## Framework mapping[ \t]*\r?\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if mapping and FRAMEWORK_PATTERNS:
        for raw_line in mapping.group(1).splitlines():
            line = raw_line.strip()
            if not line or not line.startswith("- "):
                continue
            if ": " not in line:
                out.append(f"{name}: malformed framework mapping line {line!r}")
                continue
            fw, ids = line[2:].split(": ", 1)
            fw = fw.strip()
            pattern = FRAMEWORK_PATTERNS.get(fw)
            if pattern is None:
                out.append(f"{name}: unknown framework '{fw}' in the mapping")
                continue
            id_list = [i.strip() for i in ids.split(",") if i.strip()]
            if not id_list:
                out.append(f"{name}: empty framework mapping for '{fw}'")
                continue
            for ident in id_list:
                if not pattern.match(ident):
                    out.append(f"{name}: '{ident}' is not a valid {fw} ID")

    if not ATTRIBUTION.search(text):
        out.append(f"{name}: no CC BY 4.0 attribution (the licence requires credit)")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("folder", type=pathlib.Path)
    ap.add_argument("--roles", type=pathlib.Path, help="JSON role map: canonical role -> new title or null")
    ap.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="NAME",
        help="Filename or relative path glob to skip, e.g. change-log.md (repeatable)",
    )
    args = ap.parse_args(argv)

    if not args.folder.is_dir():
        print(f"not a folder: {args.folder}", file=sys.stderr)
        return 2
    try:
        roles = _load_roles(args.roles) if args.roles else {}
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 2

    files = [
        f for f in sorted(args.folder.rglob("*.md"))
        if not _is_excluded(f, args.folder, args.exclude)
    ]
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
