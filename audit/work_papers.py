#!/usr/bin/env python3
"""Check the signed work papers of an audit and write their readable pages and the list of results.

    python3 audit/work_papers.py audit/2026-12            # write the pages and results.json
    python3 audit/work_papers.py audit/2026-12 --check    # change nothing, fail if something is wrong or outdated

A work paper is a JSON file. AI fills in the evidence and proposes a result. A person decides on every item and signs. This
script never sets a result: without a signature the result stays empty. Exit code: 0, 1 with --check for outdated files, or 2.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

RESULTS = ("effective", "partly effective", "not effective", "not concluded")
DECISIONS = ("agree", "disagree")
PAPER = {"control", "title", "question", "criteria", "population", "sample", "steps", "against", "supporting", "proposed", "items",
         "findings", "evidence", "prepared_by_ai", "conclusion"}
AUDIT = {"title", "period_from", "period_to", "commit", "scope", "owner", "opinion", "signed_by", "signed_on"}
SHAPES = {"population": {"what", "count"}, "sample": {"seed", "drawn", "method"}, "proposed": {"result", "reason"},
          "prepared_by_ai": {"model", "date", "instructions"}, "conclusion": {"result", "reason", "signed_by", "signed_on"}}
ROWS = {"criteria": {"text", "source"}, "items": {"item", "url", "look_at", "proposed", "evidence", "decision", "reason"},
        "findings": {"id", "text", "action", "owner", "due", "retest_due"}, "evidence": {"file", "sha256", "source"}}
LINK = re.compile(r"https://[^\s()\[\]<>|\\`\"]+")  # nothing that could end a Markdown link
AI_NAMES = re.compile(r"\b(ai|claude|codex|gemini|chatgpt|gpt|copilot|bot)\b", re.I)


class NotValid(ValueError):
    """A file can't be used as it is."""


def text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def strings(value: object) -> list[str]:
    if isinstance(value, dict):
        value = list(value.values())
    return [value] if isinstance(value, str) else [found for entry in value for found in strings(entry)] if isinstance(value, list) else []


def breaks_the_page(value: object) -> bool:
    """Line breaks, control characters and HTML could add or hide a part of the page, such as a result that nobody signed."""
    return any("<" in entry or not entry.isprintable() for entry in strings(value))


def day(value: object) -> dt.date | None:
    try:
        return dt.date.fromisoformat(value) if isinstance(value, str) and re.fullmatch(r"\d{4}-\d\d-\d\d", value) else None
    except ValueError:
        return None


def latest_day(now: dt.datetime) -> dt.date:
    """The day in the time zone that is furthest ahead: a person may sign just after midnight, while it is still yesterday in UTC."""
    return now.astimezone(dt.timezone(dt.timedelta(hours=14))).date()


def load(path: Path) -> dict:
    def once(pairs: list) -> dict:
        if len({key for key, _ in pairs}) != len(pairs):
            raise ValueError("a key appears twice")
        return dict(pairs)
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=once)
    except (OSError, ValueError) as error:
        raise NotValid(f"{path.name}: {error}") from error
    if not isinstance(data, dict):
        raise NotValid(f"{path.name}: must be an object")
    return data


def signature_problems(where: str, signer: object, signed: object, today: dt.date) -> list[str]:
    found = []
    if not text(signer) or AI_NAMES.search(signer):
        found.append(f"{where}: signed_by must name a person")
    if (date := day(signed)) is None or date > today:
        found.append(f"{where}: signed_on must be a past day such as 2026-12-31")
    return found


def shape_problems(name: str, paper: dict) -> list[str]:
    if set(paper) != PAPER:
        return [f"{name}: missing or unknown fields: {', '.join(sorted(set(paper) ^ PAPER))}"]
    found = [f"{name}: {key} needs exactly {', '.join(sorted(keys))}" for key, keys in SHAPES.items()
             if not isinstance(paper[key], dict) or set(paper[key]) != keys]
    found += [f"{name}: every entry of {key} needs exactly {', '.join(sorted(keys))}" for key, keys in ROWS.items()
              if not isinstance(paper[key], list) or any(not isinstance(row, dict) or set(row) != keys for row in paper[key])]
    found += [f"{name}: {key} must be a list of sentences" for key in ("steps", "against", "supporting")
              if not isinstance(paper[key], list) or not all(map(text, paper[key]))]
    found += [f"{name}: {key} is empty" for key in ("title", "question") if not text(paper[key])]
    return found + [f"{name}: {key} is empty" for key in ("criteria", "steps", "items", "evidence") if paper[key] == []]


def paper_problems(name: str, paper: dict, folder: Path, today: dt.date) -> list[str]:
    """Why this work paper can't be used. An empty list means that it is in order, signed or not."""
    if found := shape_problems(name, paper):
        return found
    if breaks_the_page(paper):
        found.append(f"{name}: a text has a line break, a control character or a <")
    if paper["control"] != name:
        found.append(f"{name}: the file name and the control {paper['control']!r} differ")
    if paper["proposed"]["result"] not in RESULTS or not text(paper["proposed"]["reason"]):
        found.append(f"{name}: the proposal needs a known result and a reason")
    for row in paper["evidence"]:
        path = folder / str(row["file"])
        if not path.resolve().is_relative_to(folder.resolve()) or not re.fullmatch(r"[\w./-]+", str(row["file"])):
            found.append(f"{name}: the evidence {row['file']} is outside the folder of the audit or has an unusual name")
        elif not path.is_file():
            found.append(f"{name}: the evidence {row['file']} is missing")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            found.append(f"{name}: the evidence {row['file']} was changed after the test")
    if not (folder / str(paper["prepared_by_ai"]["instructions"])).is_file():
        found.append(f"{name}: the instructions of the AI are missing")
    for row in paper["items"]:
        where = f"{name}, {row['item']}"
        if not all(map(text, (row["item"], row["look_at"], row["proposed"], row["evidence"]))) or not LINK.fullmatch(str(row["url"])):
            found.append(f"{where}: an item needs evidence, a link, and what to look at")
        if set("[]") & set(str(row["item"])):
            found.append(f"{where}: the name of an item can't have square brackets")
        if row["decision"] is not None and row["decision"] not in DECISIONS:
            found.append(f"{where}: the decision must be agree or disagree")
        if row["decision"] == "disagree" and not text(row["reason"]):
            found.append(f"{where}: a different decision needs a reason")
    for row in paper["findings"]:
        if not all(map(text, (row["id"], row["text"], row["action"], row["owner"]))) or not (day(row["due"]) and day(row["retest_due"])):
            found.append(f"{name}, {row['id']}: a finding needs an action, an owner, and dates for the fix and the retest")
    end = paper["conclusion"]
    if end["result"] is None:
        if any(end.values()):
            found.append(f"{name}: a conclusion without a result can't have a reason or a signature")
        return found
    if end["result"] not in RESULTS:
        found.append(f"{name}: unknown result {end['result']!r}")
    found += signature_problems(name, end["signed_by"], end["signed_on"], today)
    if any(row["decision"] is None for row in paper["items"]):
        found.append(f"{name}: signed, but not every item has a decision")
    if end["result"] != paper["proposed"]["result"] and not text(end["reason"]):
        found.append(f"{name}: a result that differs from the proposal needs a reason")
    if end["result"] in ("partly effective", "not effective") and not paper["findings"]:
        found.append(f"{name}: {end['result']} needs a finding")
    return found


def audit_problems(audit: dict, papers: dict[str, dict], today: dt.date) -> list[str]:
    if set(audit) != AUDIT:
        return [f"audit.json: missing or unknown fields: {', '.join(sorted(set(audit) ^ AUDIT))}"]
    found = [f"audit.json: {key} is empty" for key in ("title", "commit", "scope", "owner") if not text(audit[key])]
    lines = audit["opinion"].split("\n") if isinstance(audit["opinion"], str) else []  # the only text with paragraphs
    if breaks_the_page([{**audit, "opinion": None}, lines]) or any(line.lstrip().startswith(("#", "|")) for line in lines):
        found.append("audit.json: a text has a heading, a table, a control character or a <")
    if audit["opinion"] is None:
        return found + (["audit.json: a signature without an overall conclusion"] if audit["signed_by"] or audit["signed_on"] else [])
    if not text(audit["opinion"]):
        found.append("audit.json: the overall conclusion is empty")
    if unsigned := [name for name, paper in papers.items() if paper["conclusion"]["result"] is None]:
        found.append(f"audit.json: an overall conclusion, but not signed: {', '.join(unsigned)}")
    return found + signature_problems("audit.json", audit["signed_by"], audit["signed_on"], today)


def cell(value: object) -> str:
    return str(value).replace("\\", "\\\\").replace("|", "\\|").replace("<", "&lt;").replace("\n", " ")


def changed(paper: dict) -> tuple[int, int]:
    """How many of the AI's proposals the person changed, and how many the person decided on. The result counts as one."""
    decided = [row["decision"] == "disagree" for row in paper["items"] if row["decision"]]
    if paper["conclusion"]["result"]:
        decided.append(paper["conclusion"]["result"] != paper["proposed"]["result"])
    return sum(decided), len(decided)


def page(paper: dict, audit: dict) -> str:
    end, proposal, ai = paper["conclusion"], paper["proposed"], paper["prepared_by_ai"]
    if end["result"]:
        own = same_person(end["signed_by"], audit["owner"])
        status = [f"**Result: {end['result']}.** Signed by {cell(end['signed_by'])} on {end['signed_on']}."
                  + (" The signer owns this control, so this is a self-assessment." if own else ""), *([cell(end["reason"])] if end["reason"] else [])]
    else:
        status = ["**Not signed yet.** Everything below is a proposal prepared by AI."]
    lines = ["<!-- Written by audit/work_papers.py. Change the JSON file instead. -->", f"# {paper['control']} {paper['title']}", "",
             "\n\n".join(status), "", f"**Question:** {paper['question']}", "", f"**Proposed: {proposal['result']}.** {proposal['reason']}", "",
             "## Evidence against the control", "", *(f"- {row}" for row in paper["against"] or ["None found."]), "",
             "## Evidence for the control", "", *(f"- {row}" for row in paper["supporting"] or ["None found."]), "",
             "## Items to open", "", "| Item | Look at | Proposed | Decision |", "|---|---|---|---|"]
    lines += [f"| [{cell(row['item'])}]({row['url']}) | {cell(row['look_at'])} | {cell(row['proposed'])} | "
              f"{cell((row['decision'] or 'open') + (': ' + row['reason'] if row['reason'] else ''))} |" for row in paper["items"]]
    if paper["findings"]:
        lines += ["", "## Findings", "", "| ID | Finding | Action | Owner | Due | Retest |", "|---|---|---|---|---|---|"]
        lines += [f"| {' | '.join(cell(row[key]) for key in ('id', 'text', 'action', 'owner', 'due', 'retest_due'))} |" for row in paper["findings"]]
    sample = paper["sample"]
    lines += ["", "## How it was tested", "", *(f"- {cell(row['text'])} ({row['source']})" for row in paper["criteria"]), "",
              *(f"{number}. {row}" for number, row in enumerate(paper["steps"], 1)), "",
              f"**Complete list:** {paper['population']['count']} {paper['population']['what']}.", "",
              f"**Drawn for a person:** {', '.join(sample['drawn'])}. Seed: `{sample['seed']}`. {sample['method']}", "",
              "| Evidence | SHA-256 | Source |", "|---|---|---|"]
    lines += [f"| [{Path(row['file']).name}](../{row['file']}) | `{row['sha256']}` | {row['source']} |" for row in paper["evidence"]]
    return "\n".join([*lines, "", f"Prepared by {ai['model']} on {ai['date']} with [these instructions](../{ai['instructions']}).", ""])


def report(audit: dict, papers: dict[str, dict]) -> str:
    """One page with the overall conclusion, every result and every finding."""
    signed = audit["opinion"] is not None
    lines = ["<!-- Written by audit/work_papers.py. Change the JSON files instead. -->", f"# {audit['title']}", "",
             f"Signed by {cell(audit['signed_by'])} on {audit['signed_on']}." if signed else "**Not signed yet.**", "",
             *([audit["opinion"], ""] if signed else []), "## Results", "", "| Control | Result | Reason |", "|---|---|---|"]
    for name, paper in papers.items():
        end = paper["conclusion"]
        reason = (end["reason"] or paper["proposed"]["reason"]) if end["result"] else ""
        lines.append(f"| [{name}](work-papers/{name}.md) {cell(paper['title'])} | {end['result'] or 'not signed yet'} | {cell(reason)} |")
    lines += ["", "## Findings", "", "| ID | Control | Finding | Action | Due | Retest |", "|---|---|---|---|---|---|"]
    rows = [(row["id"], name, row["text"], row["action"], row["due"], row["retest_due"]) for name, paper in papers.items() for row in paper["findings"]]
    lines += [f"| {' | '.join(map(cell, row))} |" for row in sorted(rows)]
    return "\n".join([*lines, "", "## Scope", "", audit["scope"], "", f"Period: {audit['period_from']} to {audit['period_to']}. Commit: `{audit['commit']}`. "
                      "The [audit plan](plan.md) describes the method and the limits.", ""])


def same_person(one: str, other: str) -> bool:
    return " ".join(one.split()).casefold() == " ".join(other.split()).casefold()


def results(audit: dict, papers: dict[str, dict], folder: str) -> dict:
    counts = [changed(paper) for paper in papers.values()]
    return {"schema": 1, "audit": {key: audit[key] for key in sorted(AUDIT - {"owner"})},
            "ai_proposals": {"decided": sum(total for _, total in counts), "changed_by_a_person": sum(count for count, _ in counts)},
            "controls": [{"id": name, "title": paper["title"], **{key: paper["conclusion"][key] for key in ("result", "signed_by", "signed_on")},
                          "work_paper": f"{folder}/work-papers/{name}.md", "findings": len(paper["findings"])} for name, paper in papers.items()]}


def build(folder: Path, today: dt.date) -> dict[Path, str]:
    """The content of every file that this script writes."""
    audit = load(folder / "audit.json")
    order = lambda path: [int(part) for part in re.findall(r"\d+", path.stem)]  # noqa: E731 - short sort key
    papers = {path.stem: load(path) for path in sorted((folder / "work-papers").glob("*.json"), key=order)}
    if not papers:
        raise NotValid("there are no work papers")
    if found := [problem for name, paper in papers.items() for problem in paper_problems(name, paper, folder, today)]:
        raise NotValid("\n".join(found))
    if found := audit_problems(audit, papers, today):
        raise NotValid("\n".join(found))
    files = {folder / "work-papers" / f"{name}.md": page(paper, audit) for name, paper in papers.items()}
    files[folder / "report.md"] = report(audit, papers)
    files[folder / "results.json"] = json.dumps(results(audit, papers, f"audit/{folder.resolve().name}"), indent=2, ensure_ascii=False) + "\n"
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    try:
        files = build(args.folder, latest_day(dt.datetime.now(dt.timezone.utc)))
    except NotValid as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    if args.check:
        known = {path.name for path in files}
        extra = [path for path in (args.folder / "work-papers").glob("*.md") if path.name not in known]
        old = [path for path, content in files.items() if not path.is_file() or path.read_text(encoding="utf-8") != content] + extra
        for path in old:
            print(f"outdated: {path}", file=sys.stderr)
        return int(bool(old))
    for path, content in files.items():
        path.write_text(content, encoding="utf-8", newline="\n")
    print(f"{len(files) - 2} work papers written")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
