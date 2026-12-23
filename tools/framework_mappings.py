#!/usr/bin/env python3
"""Write, check and search portfolio/framework-mappings.json, the machine-readable copy of all template mappings.

  python3 tools/framework_mappings.py --check                    fail if the file differs from isms-templates/
  python3 tools/framework_mappings.py --update                   write the file again from isms-templates/
  python3 tools/framework_mappings.py --id "NIST CSF" PR.AA-05   list the templates for one framework ID as JSON
  python3 tools/framework_mappings.py --template backup-policy   show the mappings of one template as JSON

The templates are the source. Don't edit the JSON file by hand. Python standard library only.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from tools.validate_templates import FRAMEWORK_PATTERNS  # noqa: E402

DATA = Path("portfolio/framework-mappings.json")
EDITIONS = {
    "ISO 27001": "ISO/IEC 27001:2022",
    "ISO 27002": "ISO/IEC 27002:2022",
    "ISO 22301": "ISO 22301:2019",
    "ISO 42001": "ISO/IEC 42001:2023",
    "NIS2": "Directive (EU) 2022/2555",
    "PCI DSS": "PCI DSS v4.0.1",
    "NIST CSF": "NIST CSF 2.0",
    "NIST RMF": "NIST SP 800-37 Rev. 2",
    "GDPR": "Regulation (EU) 2016/679",
    "CIS Controls v8": "CIS Controls v8 and v8.1",
    "SOC 2": "AICPA TSP section 100, 2017 criteria (2022 points of focus)",
}
NOTE = (
    "Generated from isms-templates/ by tools/framework_mappings.py. A reference means that the topics are related. "
    "It does not show that a requirement is met."
)


def read_template(path: Path) -> dict[str, object]:
    text = path.read_text(encoding="utf-8")
    head, _, rest = text.partition("\n## Framework mapping\n\n")
    if not rest:
        raise ValueError(f"{path.name}: no framework mapping")
    meta = dict(re.findall(r"^- (Type|Requirement|PDCA phase|Artefact ID): (.+)$", head, re.M))
    mappings: dict[str, list[str]] = {}
    for line in rest.split("\n\n## Template", 1)[0].splitlines():
        framework, _, ids = line.removeprefix("- ").partition(": ")
        if framework in mappings:
            raise ValueError(f"{path.name}: {framework} has two lines")
        mappings[framework] = ids.split(", ")
        for item in mappings[framework]:
            if framework not in EDITIONS or not FRAMEWORK_PATTERNS[framework].match(item):
                raise ValueError(f"{path.name}: {framework} {item!r} does not exist")
        if len(set(mappings[framework])) != len(mappings[framework]):
            raise ValueError(f"{path.name}: {framework} lists an ID twice")
    return {
        "artefact_id": meta["Artefact ID"],
        "title": text.splitlines()[0].removeprefix("# "),
        "type": meta["Type"],
        "path": f"isms-templates/{path.name}",
        "mappings": mappings,
    }


def build(root: Path = ROOT) -> dict[str, object]:
    return {
        "schema_version": 1,
        "note": NOTE,
        "frameworks": EDITIONS,
        "templates": [read_template(path) for path in sorted((root / "isms-templates").glob("*.md"))],
    }


def render(data: dict[str, object]) -> str:
    """One line per template, so that a change shows up as one changed line."""
    head = json.dumps({key: value for key, value in data.items() if key != "templates"}, indent=2, ensure_ascii=False)
    rows = ",\n".join("    " + json.dumps(row, ensure_ascii=False) for row in data["templates"])
    return f'{head[:-2]},\n  "templates": [\n{rows}\n  ]\n}}\n'


def parts(item: str) -> list[str]:
    """`PR.AA-05` becomes PR, AA, 05. `Security (CC)` becomes CC, so it covers CC6.1."""
    category = re.fullmatch(r"[A-Z][A-Za-z ]+ \(([A-Z]+\d?)\)", item)
    return re.findall(r"[A-Za-z]+|\d+", category[1] if category else item)


def find(data: dict[str, object], framework: str, item: str) -> list[dict[str, object]]:
    if framework not in FRAMEWORK_PATTERNS:
        raise ValueError(f"unknown framework {framework!r}, use one of: {', '.join(FRAMEWORK_PATTERNS)}")
    if not FRAMEWORK_PATTERNS[framework].match(item):
        raise ValueError(f"{framework} has no ID {item!r}")
    if framework == "ISO 27001" and item.startswith("A."):  # the templates list Annex A controls under ISO 27002
        framework, item = "ISO 27002", item.removeprefix("A.")
    wanted, rows = parts(item), []
    for row in data["templates"]:
        for cited in row["mappings"].get(framework, []):
            have = parts(cited)
            if have == wanted:
                match = "exact"
            elif have == wanted[:len(have)]:
                match = "broader"  # the template cites the parent of the ID
            elif wanted == have[:len(wanted)]:
                match = "narrower"  # the template cites a part of the ID
            else:
                continue
            rows.append({"match": match, "framework": framework, "cited": cited,
                         **{key: row[key] for key in ("artefact_id", "title", "type", "path")}})
    return sorted(rows, key=lambda row: ("exact", "broader", "narrower").index(row["match"]))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--update", action="store_true")
    mode.add_argument("--id", nargs=2, metavar=("FRAMEWORK", "ID"))
    mode.add_argument("--template", metavar="NAME")
    args = parser.parse_args(argv)
    try:
        if args.update:
            (ROOT / DATA).write_text(render(build()), encoding="utf-8")
        if args.update or args.check:
            data = build()
            if (ROOT / DATA).read_text(encoding="utf-8") != render(data):
                raise ValueError(f"{DATA} is out of date. Run: python3 tools/framework_mappings.py --update")
            count = sum(len(ids) for row in data["templates"] for ids in row["mappings"].values())
            print(f"{DATA} matches the templates: {len(data['templates'])} templates, {count} framework references.")
            return 0
        data = json.loads((ROOT / DATA).read_text(encoding="utf-8"))
        if args.id:
            result: object = find(data, *args.id)
        else:
            name = args.template.removesuffix(".md")
            result = next((row for row in data["templates"] if Path(row["path"]).stem == name), None)
            if result is None:
                raise ValueError(f"no template {name!r} in {DATA}")
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2 if args.id or args.template else 1
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
