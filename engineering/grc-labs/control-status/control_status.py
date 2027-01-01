#!/usr/bin/env python3
"""Show for all 93 Annex A controls what needs attention, from the server checks, the exported lists and the manual tests.

    python3 control_status.py --register evidence-register.json --exports export-checks.json --tests test-log.json
    python3 control_status.py --tests test-log.json --as-of 2026-12-01 --json

--register is the output of evidence-collector/collect.py, --exports the output of check_exports.py --json, and --tests
the log of the manual tests. Leave out what you don't have. The page then says what is missing.

The page never sets a conclusion. A script that passed doesn't replace the manual test, and invented data can't be
mixed with real results. The output can name people and weaknesses, so keep it confidential.

Exit code: 0 = no control needs attention, 1 = at least one does, 2 = an input can't be used.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "engineering/grc-labs/manual-tests")]

import manual_tests  # noqa: E402
from tools.control_records import parse_timestamp, past_date, read_json, recorded_checks  # noqa: E402

RULES = ROOT / "engineering/grc-labs/export-checks/rules.json"
EXPORT_MAX_DAYS = 7
CLOCK_TOLERANCE = dt.timedelta(minutes=15)  # a run of the collector takes a few minutes
SHOWN = 3  # findings of one rule before "and 4 more"
# What to do first. The number sorts the page.
NOW, SOON, LATER = 1, 2, 3
NO_EXPORTS = "the page has no report on exported lists, and a rule covers a part of this control"
NO_REGISTER = "the page has no results of the evidence collector, and it checks a part of this control"
LABELS = {NOW: "Do first", SOON: "Then", LATER: "Plan"}


class CannotUse(ValueError):
    """An input is missing, damaged or of the wrong kind, so an overview could look better than it is."""


def load(path: Path) -> dict:
    try:
        data = read_json(path)
    except (OSError, ValueError) as error:
        raise CannotUse(f"can't read {path.name}: {error}") from error
    if not isinstance(data, dict):
        raise CannotUse(f"{path.name} must be a JSON object")
    return data


def rows_of(name: str, data: object, key: str, fields: dict[str, type | tuple[type, ...]]) -> list[dict]:
    rows = data.get(key) if isinstance(data, dict) else None
    if not isinstance(rows, list) or not rows:
        raise CannotUse(f"{name} has no {key}")
    for row in rows:
        if not isinstance(row, dict) or not all(isinstance(row.get(field), kind) for field, kind in fields.items()):
            raise CannotUse(f"{name}: each entry of {key} needs {', '.join(fields)}")
    return rows


def live_controls() -> list[str]:
    """The controls with a check of the evidence collector."""
    return [control for control, checks in recorded_checks(ROOT).items() if any(check["data_source"] == "live" for check in checks)]


def evidence_end(row: dict, collected: dt.datetime) -> dt.date:
    """The last day on which the evidence of a passed check is recent enough. The collector decides how long that is."""
    try:
        hours = dt.timedelta(hours=row["freshness_window_hours"])
        start = parse_timestamp(row["evidence_time"])
        if start > collected + CLOCK_TOLERANCE:
            raise ValueError("later than the register")
        return (start + hours).astimezone(dt.timezone.utc).date()
    except (KeyError, TypeError, ValueError, OverflowError) as error:
        raise CannotUse(f"the register needs evidence_time, not later than the register, and freshness_window_hours for the passed check of {row['control']}") from error


def from_register(data: object, known: dict[str, dict], as_of: dt.date) -> dict[str, list[tuple[int, str]]]:
    """Failed, stale and missing results of the evidence collector."""
    rows = rows_of("the register", data, "controls", {"control": str, "status": str, "detail": str})
    try:
        collected = parse_timestamp(data["collected_at"])
        day = collected.astimezone(dt.timezone.utc).date()
    except (KeyError, ValueError) as error:
        raise CannotUse("the register needs collected_at, a time with a time zone") from error
    if day > as_of:
        raise CannotUse(f"the register is from {day}, which is after {as_of}")
    results = {row["control"]: row for row in rows}
    if len(results) != len(rows) or not set(results) <= set(known) or not {row["status"] for row in rows} <= {"pass", "fail", "stale"}:
        raise CannotUse("the register has a control twice, an unknown control or an unknown status")
    found: dict[str, list[tuple[int, str]]] = {}
    for control, row in results.items():
        if row["status"] == "fail":
            found[control] = [(NOW, f"the server check of {day} failed: {row['detail']}")]
        elif row["status"] == "stale":
            found[control] = [(SOON, f"the server check of {day} is stale: {row['detail']}")]
        elif (end := evidence_end(row, collected)) < as_of:
            found[control] = [(SOON, f"the evidence of the server check of {day} counted only until {end}")]
        if (as_of - day).days > 1:
            found.setdefault(control, []).append((SOON, f"the result of the server check is old, from {day}"))
    for control in live_controls():
        if control not in results:
            found[control] = [(SOON, "the register has no result of the server check")]
    return found


def export_rules() -> dict[str, set[str]]:
    """The controls of each rule in rules.json. A rule that disappears from a report must not disappear from the page."""
    return {rule["id"]: set(rule["controls"]) for rule in read_json(RULES)["rules"]}


def ended(item: dict, as_of: dt.date) -> bool:
    """Whether the exception for a finding is over. Its last day still counts."""
    return dt.date.fromisoformat(item["until"]) < as_of


def from_exports(data: object, known: dict[str, dict], as_of: dt.date) -> tuple[dict[str, list[tuple[int, str]]], list[str]]:
    """Findings and errors of check_exports.py, and the rules that nobody ran."""
    if isinstance(data, dict) and data.get("schema_version") != 1:
        raise CannotUse("the export report has an unknown schema_version")
    rows = rows_of("the export report", data, "results", {"evidence_ids": list, "title": str, "status": str, "findings": list})
    day = past_date(data.get("as_of"), as_of)
    if day is None:
        raise CannotUse(f"the export report needs as_of, a day that isn't after {as_of}")
    exported = [past_date(item.get("exported_on"), day) for item in data["lists"] if isinstance(item, dict)] if isinstance(data.get("lists"), list) else [None]
    if None in exported or len(exported) != len(data["lists"]) or (not exported and {row["status"] for row in rows} != {"error"}):
        raise CannotUse("the export report needs its lists, each with exported_on, a day that isn't after the report")
    oldest = min(exported, default=day)
    found: dict[str, list[tuple[int, str]]] = {}
    ran: dict[str, set[str]] = {}
    for row in rows:
        controls = [".".join(str(item).split(".")[:3]) for item in row["evidence_ids"]]
        if not controls or not set(controls) <= set(known) or row["status"] not in ("pass", "accepted", "fail", "error", "not tested"):
            raise CannotUse(f"the export report has an unknown control or status in {row['title']!r}")
        kept = row.get("accepted", [])
        if not isinstance(kept, list) or not all(isinstance(item, dict) for item in kept) or (row["status"] == "accepted" and not kept):
            raise CannotUse(f"the export report has unclear accepted findings in {row['title']!r}")
        if not all(past_date(item.get("until"), dt.date.max) for item in kept):
            raise CannotUse(f"the export report has an accepted finding without a valid end date in {row['title']!r}")
        named = {".".join(str(item).split(".")[3:]) for item in row["evidence_ids"]}
        rule = min(named)
        if len(named) != 1 or not rule or rule in ran:
            raise CannotUse(f"the export report has a rule twice or an unclear one in {row['title']!r}")
        ran[rule] = set(controls)
        if (row["findings"] and row["status"] != "fail") or (kept and row["status"] not in ("accepted", "fail")):
            raise CannotUse(f"the export report has findings that don't fit the status {row['status']!r} in {row['title']!r}")
        name = f'exported lists of {day}, {rule}, "{row["title"]}"'
        # The report can be some days old, so an exception that was valid then may have ended since.
        why = [(NOW, f"{name}: {item.get('id')} {item.get('reason')}, accepted only until {item['until']}")
               for item in kept if ended(item, as_of)]
        if row["status"] == "fail":
            if not row["findings"] or not all(isinstance(item, dict) and {"id", "reason"} <= set(item) for item in row["findings"]):
                raise CannotUse(f"the export report has no findings for the failed rule {row['title']!r}")
            shown = [f"{item['id']} {item['reason']}" for item in row["findings"][:SHOWN]]
            more = len(row["findings"]) - SHOWN
            why.append((NOW, f"{name}: " + "; ".join(shown) + (f"; and {more} more" if more > 0 else "")))
        elif row["status"] in ("error", "not tested"):
            why.append((SOON, f"{name}: not tested" + (f", {row['error']}" if row.get("error") else "")))
        if (as_of - oldest).days > EXPORT_MAX_DAYS:  # the data is as old as its oldest list, not as the report
            why.append((SOON, f"{name}: the result is old, with a list from {oldest}"))
        for control in dict.fromkeys(controls):
            found[control] = found.get(control, []) + why
    rules = export_rules()
    left_out = [rule for rule in rules if rule not in ran]
    for rule in left_out:
        for control in rules[rule]:
            found.setdefault(control, []).append((LATER, f"nobody ran the rule {rule} for exported lists"))
    for rule, controls in rules.items():
        for control in controls - ran.get(rule, controls):
            found.setdefault(control, []).append((SOON, f"the export report leaves out this control for the rule {rule}"))
    return found, left_out


def finding_line(row: dict) -> tuple[int, str]:
    return SOON if row["state"] == "open" else NOW, f"finding {row['id']} is {row['state']}: {row['action']}"


def from_tests(report: dict, tests: dict[str, dict]) -> tuple[dict[str, list[tuple[int, str]]], list[str]]:
    """Open findings, records with gaps and due tests of the manual routine, and entries without a known control."""
    found: dict[str, list[tuple[int, str]]] = {}
    unknown = []
    known_controls = {row["control"] for row in report["controls"]}

    def add(control: object, level: int, why: str) -> None:
        if isinstance(control, str) and control in known_controls:
            found.setdefault(control, []).append((level, why))
        else:
            unknown.append(why)

    for row in report["findings"]:
        if row["state"] != "closed":
            add(row["control"], *finding_line(row))
    for row in report["records_that_do_not_count"]:
        add(row["control"], SOON, f"the test record {row['id']} doesn't count: {'; '.join(row['problems'])}")
    for key in report["failed_tests_without_finding"]:
        add(tests[key].get("control"), NOW, f"the manual test {key} failed, and nobody recorded a finding")
    for row in report["controls"]:
        control = row["control"]
        if row["last_result"] == "failed" and row["last_test"] not in report["failed_tests_without_finding"]:
            add(control, SOON, f"the last manual test {row['last_test']} failed")
        if row["state"] == "overdue":
            add(control, SOON, f"the manual test is overdue since {row['due']}")
        elif row["state"] == "due soon":
            add(control, LATER, f"the manual test is due on {row['due']}")
        elif row["state"] == "no complete test":
            add(control, LATER, "no complete manual test")
    return found, unknown


def passed_checks(register: dict | None, exports: dict | None, states: dict[str, dict]) -> dict[str, list[str]]:
    """What went well. It stands beside a finding of another source and never removes it."""
    found: dict[str, list[str]] = {}
    for row in register["controls"] if register else []:
        if row["status"] == "pass":
            found.setdefault(row["control"], []).append(f"server check of {register['collected_at'][:10]} passed: {row['detail']}")
    for row in exports["results"] if exports else []:
        if row["status"] == "pass":
            for control in dict.fromkeys(".".join(str(name).split(".")[:3]) for name in row["evidence_ids"]):
                found.setdefault(control, []).append(f'exported lists of {exports["as_of"]} passed: "{row["title"]}"')
    for control, state in states.items():
        if state["last_result"] == "passed":
            found.setdefault(control, []).append(f"last manual test {state['last_test']} passed, next one due on {state['due']}")
    return found


def files_of(paths: dict[str, Path | None], register: dict | None, exports: dict | None) -> list[dict]:
    """The files behind the page, so that somebody can go back from a line to its source."""
    dates = {"register": register and str(register.get("collected_at")), "exports": exports and str(exports.get("as_of"))}
    lists = exports.get("lists") if exports else None
    if isinstance(lists, list) and lists and all(isinstance(row, dict) for row in lists):
        dates["exports"] = f"{dates['exports']}, oldest list from {min(str(row.get('exported_on')) for row in lists)}"
    return [{"source": name, "file": path.name, "sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "date": dates.get(name)}
            for name, path in paths.items() if path]


def evaluate(register: object, exports: object, log: dict | None, as_of: dt.date, invented_register: bool = False) -> dict:
    known = manual_tests.controls(with_steps=log is not None)
    kinds = {}
    if register is not None:
        marked = isinstance(register, dict) and register.get("data") == "invented"
        if isinstance(register, dict) and not invented_register and register.get("data") not in ("real", "invented"):
            raise CannotUse('the register must say in "data" whether it is real or invented. Every newer version of the evidence collector does that. '
                            "Use --invented-register for an older example")
        kinds["register"] = "invented" if invented_register or marked else "real"
    if exports is not None:
        source = exports.get("data") if isinstance(exports, dict) else None
        if source not in ("real", "synthetic"):
            raise CannotUse("the export report must say whether its data is real or synthetic")
        kinds["exports"] = "invented" if source == "synthetic" else "real"
    if log is not None:
        kinds["tests"] = log["data"]
    if not kinds:
        raise CannotUse("give at least one of --register, --exports and --tests")
    if len(set(kinds.values())) > 1:
        raise CannotUse("invented data can't be mixed with real results: " + ", ".join(f"{name} is {kind}" for name, kind in kinds.items()))
    parts, left_out = [], []
    if register is not None:
        parts.append(from_register(register, known, as_of))
    else:
        parts.append({control: [(LATER, NO_REGISTER)] for control in live_controls()})
    if exports is not None:
        found, left_out = from_exports(exports, known, as_of)
        parts.append(found)
    else:
        parts.append({control: [(LATER, NO_EXPORTS)] for controls in export_rules().values() for control in controls})
    states, unknown, open_findings, questions = {}, [], {}, []
    if log is not None:
        report = manual_tests.evaluate(log, known, as_of)
        states = {row["control"]: row for row in report["controls"]}
        found, unknown = from_tests(report, log["tests"])
        parts.append(found)
        questions = manual_tests.questions(report)
        for row in report["findings"]:
            if row["state"] != "closed":
                open_findings.setdefault(row["control"], []).append(finding_line(row))
    accepted: dict[str, list[str]] = {}
    for row in exports["results"] if exports is not None else []:
        for item in (item for item in row.get("accepted", []) if not ended(item, as_of)):
            for control in dict.fromkeys(".".join(str(name).split(".")[:3]) for name in row["evidence_ids"]):
                accepted.setdefault(control, []).append(f"{item.get('id')} {item.get('reason')}, until {item.get('until')} by "
                                                        f"{item.get('approved_by')}: {item.get('accepted_because')}")
    passed = passed_checks(register, exports, states)
    rows = []
    for control, info in known.items():
        why = sorted((item for part in parts for item in part.get(control, [])), key=lambda item: item[0])
        if log is None:
            why.append((LATER, "nobody can tell whether the manual test was done, because there is no test log"))
        out = states.get(control, {}).get("state") == "not applicable"
        if out:  # a gap doesn't matter for this control, but a failure or an open finding shows that it may apply after all
            why = [item for item in why if item[0] == NOW or item in open_findings.get(control, [])]
        rows.append({"control": control, "title": info["title"], "needs_attention": bool(why), "level": why[0][0] if why else None,
                     "why": [text for _, text in why], "passed": passed.get(control, []), "accepted": accepted.get(control, []),
                     "not_applicable": states[control]["reason"] if out else None})
    return {"as_of": str(as_of), "data": next(iter(kinds.values())), "sources": sorted(kinds), "rules_left_out": left_out, "files": [],
            "entries_without_control": unknown, "questions": questions, "controls": rows}


def render(report: dict) -> str:
    cell = manual_tests.cell

    def named(chosen: list[dict]) -> list[str]:
        return [*(f"- {row['control']} {cell(row['title'])}" for row in chosen), ""]

    rows = report["controls"]
    open_rows = [row for row in rows if row["needs_attention"]]
    missing = [name for name, key in (("server checks", "register"), ("exported lists", "exports"), ("manual tests", "tests"))
               if key not in report["sources"]]
    lines = ["# Annex A overview", "",
             f"As of {report['as_of']}. " + ("**Invented data.** The page shows how the overview works, and says nothing about a real control."
                                            if report["data"] == "invented" else "**Confidential.** The page can name people and weaknesses."), "",
             "The page sets no conclusion. A passed script doesn't replace the manual test, and a person decides whether a control works.", ""]
    if missing:
        lines += [f"**Not included:** {', '.join(missing)}.", ""]
    if report["rules_left_out"]:
        lines += [f"**Rules for exported lists that nobody ran:** {', '.join(report['rules_left_out'])}.", ""]
    if report["entries_without_control"]:  # nothing may disappear only because its control isn't clear
        lines += ["## Entries without a known control", "", *(f"- {cell(why)}" for why in report["entries_without_control"]), ""]
    # Controls that only wait for their first test would hide the others, so they share one line.
    waiting = [row for row in open_rows if row["level"] == LATER and all(why.startswith(("no complete", "nobody can tell")) for why in row["why"])]
    clear = [row for row in rows if not row["needs_attention"] and not row["not_applicable"]]
    out = [row for row in rows if row["not_applicable"]]
    counts = [[label, sum(row["level"] == level and row not in waiting for row in open_rows)] for level, label in LABELS.items()]
    quiet = [row for row in out if not row["needs_attention"]]  # the others are already counted above
    lines += manual_tests.table(["What", "Controls"], [*counts, ["Only the manual test is missing", len(waiting)],
                                                       ["Nothing to do now", len(clear)], ["Don't apply", len(quiet)]])
    lines += ["The word \"stale\" means that the evidence of a check is older than its limit, so nobody knows the state of today.", ""]
    for level, label in LABELS.items():
        chosen = [row for row in open_rows if row["level"] == level and row not in waiting]
        if chosen:
            lines += [f"## {label}", "", *manual_tests.table(["Control", "Why", "What passed"], [
                [f"{row['control']} {row['title']}", row["why"], row["passed"]] for row in chosen])]
    if waiting:
        lines += ["## Only the manual test is missing", "", *named(waiting)]
    if clear:
        lines += ["## Nothing to do now", "", *named(clear)]
    if any(row["accepted"] for row in rows):
        lines += ["## Accepted for now", "", *manual_tests.table(["Control", "Finding"], [
            [f"{row['control']} {row['title']}", row["accepted"]]
            for row in rows if row["accepted"]])]
    if report["questions"]:
        lines += ["## Worth a question", "", *(f"- {cell(item)}" for item in report["questions"]), ""]
    if out:
        lines += ["## Controls that don't apply", "", *manual_tests.table(["Control", "Reason"], [
            [f"{row['control']} {row['title']}", row["not_applicable"]] for row in out])]
    if report["files"]:
        lines += ["## Files behind this page", "", *manual_tests.table(["Source", "File", "Date", "SHA-256"], [
            [row["source"], row["file"], row["date"] or "see each test", f"`{row['sha256'][:12]}`"] for row in report["files"]])]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--register", type=Path, help="evidence-register.json of the evidence collector")
    parser.add_argument("--exports", type=Path, help="JSON report of check_exports.py")
    parser.add_argument("--tests", type=Path, help="log of the manual tests")
    parser.add_argument("--as-of", help="show the state on this date instead of today (UTC)")
    parser.add_argument("--invented-register", action="store_true", help="the register is an example, not the result of a real server")
    parser.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    args = parser.parse_args(argv)
    try:
        as_of = past_date(args.as_of, dt.date.max) if args.as_of is not None else dt.datetime.now(dt.timezone.utc).date()
        if as_of is None:
            raise CannotUse("--as-of must be a date such as 2026-12-01")
        register, exports = args.register and load(args.register), args.exports and load(args.exports)
        report = evaluate(register, exports, manual_tests.load_log(args.tests) if args.tests else None, as_of, args.invented_register)
        report["files"] = files_of({"register": args.register, "exports": args.exports, "tests": args.tests}, register, exports)
    except (CannotUse, manual_tests.CannotRead) as error:
        print(f"No overview: {error}", file=sys.stderr)
        return 2
    if not manual_tests.write_out(json.dumps(report, indent=2, ensure_ascii=False) + "\n" if args.json else render(report)):
        return 2
    return 1 if report["entries_without_control"] or any(row["needs_attention"] for row in report["controls"]) else 0


if __name__ == "__main__":
    sys.exit(main())
