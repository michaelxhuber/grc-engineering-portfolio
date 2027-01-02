#!/usr/bin/env python3
"""List the manual control tests that are due, the test records that don't count, and the findings that need work.

    python3 manual_tests.py path/to/test-log.json
    python3 manual_tests.py path/to/test-log.json --as-of 2026-12-01 --json
    python3 manual_tests.py path/to/test-log.json --owner "platform lead"
    python3 manual_tests.py path/to/test-log.json --csv > open-work.csv
    python3 manual_tests.py path/to/test-log.json --plan 8
    python3 manual_tests.py path/to/test-log.json --evidence path/to/evidence
    python3 manual_tests.py path/to/test-log.json --previous path/to/older-log.json

A person does each test and draws the conclusion. This script only runs the routine around them. The tests, their
steps and their time limits come from portfolio/control-records.json. The README explains the format of the log.

Exit code: 0 = nothing to do, 1 = something needs work, 2 = the log can't be read.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import io
import json
import platform
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from tools.control_records import DATA, answered, filled, past_date, read_json, test_steps, wrong_keys  # noqa: E402

DUE_SOON_DAYS = 30
UNKNOWN_OWNER = "unknown"
SAMPLE = 25  # the templates ask for every item up to 25, and for at least 25 of more
SAME_EVIDENCE_CONTROLS = 3  # the same evidence for this many controls looks copied
TESTS_PER_DAY = 10  # more tests by one person on one day look as if nobody did them
CHECKSUM = "#sha256="  # evidence/file.csv#sha256=0123...
LOG_KEYS = {"data", "tests", "findings"}
NOT_APPLICABLE_KEYS = {"control", "reason", "approved_by"}  # and optionally "since"
TEST_KEYS = {"id", "control", "control_owner", "tester", "date", "steps", "extra_step_done", "population", "tested",
             "deviations", "evidence", "result"}
FINDING_KEYS = {"id", "test", "finding", "owner", "due", "fixed_on", "retest_due", "retest"}


class CannotRead(ValueError):
    """The log can't be used at all, so every answer would be a guess."""


def by_id(name: str, rows: object) -> dict[str, dict]:
    if not isinstance(rows, list) or not all(isinstance(row, dict) and filled(row.get("id")) for row in rows):
        raise CannotRead(f"{name} must be a list of objects with an id")
    found = {row["id"]: row for row in rows}
    if len(found) != len(rows):
        raise CannotRead(f"{name} has the same id twice")
    return found


def entries_left_out(rows: object) -> list[dict]:
    if not isinstance(rows, list):
        raise CannotRead("not_applicable must be a list")
    for row in rows:
        optional = {"since"} & set(row) if isinstance(row, dict) else set()
        if wrong := wrong_keys("each entry of not_applicable", row, NOT_APPLICABLE_KEYS | optional):
            raise CannotRead(wrong[0])
    names = [row["control"] for row in rows]
    if not all(map(filled, names)) or len(set(names)) != len(names):
        raise CannotRead("not_applicable: a control is unknown or listed twice")
    return rows


def load_log(path: Path) -> dict:
    try:
        log = read_json(path)
    except (OSError, ValueError) as error:
        raise CannotRead(f"{path.name}: {error}") from error
    optional = {"not_applicable"} & set(log) if isinstance(log, dict) else set()
    if wrong := wrong_keys("the log", log, LOG_KEYS | optional):
        raise CannotRead(wrong[0])
    if log["data"] not in ("real", "invented"):
        raise CannotRead('data must be "real" or "invented"')
    return {"data": log["data"], "tests": by_id("tests", log["tests"]), "findings": by_id("findings", log["findings"]),
            "not_applicable": entries_left_out(log.get("not_applicable", []))}


def controls(*, with_steps: bool = True) -> dict[str, dict]:
    """For each control: title, manual test, the steps it needs, the extra step, the longest time between tests and optional owner."""
    found = {}
    for record in read_json(ROOT / DATA)["controls"]:
        manual = record["manual"]
        owner = record.get("owner") if answered(record.get("owner")) else manual.get("owner")
        steps = set(manual["steps"] or test_steps(ROOT, manual["test"])) if with_steps else None
        found[record["control"]] = {
            "title": record["title"], "test": manual["test"], "extra_step": manual["extra_step"],
            "steps": steps, "max_age_days": manual["max_age_days"],
            "owner": owner if answered(owner) else None}
    return found


def left_out(log: dict, known: dict[str, dict], as_of: dt.date) -> dict[str, dict]:
    """Controls that don't apply. A gap here refuses the log, because the control would leave the list without a decision."""
    found: dict[str, dict] = {}
    for row in entries_left_out(log["not_applicable"]):
        control = row["control"]
        if control not in known:
            raise CannotRead(f"not_applicable: {control!r} is unknown")
        if not (answered(row["reason"]) and answered(row["approved_by"])):
            raise CannotRead(f"not_applicable: {control} needs a reason and the person who approved it")
        since = past_date(row.get("since"), as_of)
        if "since" in row and since is None:
            raise CannotRead(f"not_applicable: since of {control} must be a past date such as 2026-12-01")
        for test in log["tests"].values():
            done = past_date(test.get("date"), dt.date.max)
            if test.get("control") == control and (since is None or done is None or done >= since):
                raise CannotRead(f"not_applicable: {control} has the test {test['id']}. If it applied until then, add since with a later date")
        found[control] = row
    return found


def same_person(one: str, other: str) -> bool:
    return " ".join(one.split()).casefold() == " ".join(other.split()).casefold()


def test_problems(test: dict, known: dict[str, dict], as_of: dt.date) -> list[str]:
    """Why this test record doesn't count. An empty list means that it is complete."""
    if wrong := wrong_keys("the record", test, TEST_KEYS):
        return wrong
    if not filled(test["control"]) or test["control"] not in known:
        return [f"unknown control {test['control']!r}"]
    control, found = known[test["control"]], []
    if past_date(test["date"], as_of) is None:
        found.append(f"the date must be a past day such as 2026-12-01, not {test['date']!r}")
    if not (answered(test["tester"]) and answered(test["control_owner"])):
        found.append("the tester or the control owner is missing or only a placeholder")
    elif same_person(test["tester"], test["control_owner"]):
        found.append("the tester owns the control")
    steps = test["steps"]
    if not control.get("steps"):
        raise CannotRead(f"{test['control']} has no loaded test steps")
    if not isinstance(steps, list) or not all(type(step) is int for step in steps):
        found.append("steps must be a list of numbers")
    elif missing := sorted(control["steps"] - set(steps)):
        found.append(f"steps not done: {', '.join(map(str, missing))}")
    if control["extra_step"] and test["extra_step_done"] is not True:
        found.append("the extra step of this control isn't done")
    if not (isinstance(test["evidence"], list) and test["evidence"] and all(map(answered, test["evidence"]))):
        found.append("no evidence, or only a placeholder")
    if test["result"] not in ("passed", "failed"):
        found.append(f'the result must be "passed" or "failed", not {test["result"]!r}')
    numbers = [test[key] for key in ("population", "tested", "deviations")]
    if not all(type(number) is int and number >= 0 for number in numbers):
        return [*found, "population, tested and deviations must be whole numbers without quotation marks"]
    population, tested, deviations = numbers
    if population == 0:
        return [*found, "there was nothing to test, so the record shows nothing"]
    if not 0 < tested <= population or deviations > tested:
        return [*found, "population, tested and deviations don't fit together"]
    needed = min(population, SAMPLE if deviations == 0 else 2 * SAMPLE)
    if test["result"] == "passed" and deviations and population <= SAMPLE:
        found.append("a deviation means that the test failed, because every item was tested")
    elif test["result"] == "passed" and deviations > 1:
        found.append(f"{deviations} deviations mean that the test failed")
    elif tested < needed and not (test["result"] == "failed" and deviations > 1):
        found.append(f"the sample is too small: {tested} of {population}, needed {needed}"
                     + (", because one deviation needs a second sample" if deviations else ""))
    return found


def check_evidence(test: dict, folder: Path) -> tuple[list[str], list[str]]:
    """(problems, entries that nobody can check) of the evidence of one record, compared with the files in the folder."""
    problems, unchecked = [], []
    for entry in test["evidence"] if isinstance(test.get("evidence"), list) else []:
        if not answered(entry):
            continue  # test_problems reports it
        name, mark, expected = entry.partition(CHECKSUM)
        if re.match(r"[a-z][a-z0-9+.-]*://", name, re.I):
            unchecked.append(entry)
            continue
        path = folder / name
        if not path.resolve().is_relative_to(folder.resolve()):
            problems.append(f"the evidence {name} is outside the evidence folder")
        elif not path.exists():
            problems.append(f"the evidence {name} is missing")
        elif not path.is_file():
            problems.append(f"the evidence {name} must be a file")
        elif not mark:
            unchecked.append(entry)
        elif not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
            problems.append(f"the evidence {name} needs a SHA-256 checksum of 64 characters")
        else:
            try:
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
            except OSError:
                problems.append(f"the evidence {name} can't be read")
                continue
            if digest != expected.lower():
                problems.append(f"the evidence {name} was changed after the test")
    return problems, unchecked


def finding_state(finding: dict, tests: dict[str, dict], complete: set[str], as_of: dt.date) -> tuple[str, str]:
    """(state, what to do). The states are closed, open, overdue and incomplete."""
    if wrong := wrong_keys("the finding", finding, FINDING_KEYS):
        return "incomplete", wrong[0]
    if not filled(finding["test"]) or not (finding["retest"] is None or filled(finding["retest"])):
        return "incomplete", "test and retest must be the ids of test records"
    due, retest_due = (past_date(finding[key], dt.date.max) for key in ("due", "retest_due"))
    if not (answered(finding["finding"]) and answered(finding["owner"]) and due and retest_due):
        return "incomplete", "it needs a description, an owner, and dates for the fix and the retest such as 2026-12-01"
    test = tests.get(finding["test"])
    if test is None or test.get("result") != "failed":
        return "incomplete", f"{finding['test']!r} is no failed test"
    if finding["fixed_on"] is None:
        if finding["retest"] is not None:
            return "incomplete", "it has a retest but no date of the fix"
        return ("overdue" if due < as_of else "open"), f"fix due on {due}"
    fixed = past_date(finding["fixed_on"], as_of)
    tested = past_date(test.get("date"), as_of)
    if fixed is None or tested is None or fixed < tested:
        return "incomplete", "the date of the fix is wrong, in the future or before the test"
    if finding["retest"] is None:
        return ("overdue" if retest_due < as_of else "open"), f"fixed on {fixed}, retest due on {retest_due}"
    retest = tests.get(finding["retest"])
    if retest is None or finding["retest"] not in complete:
        return "incomplete", f"the retest {finding['retest']!r} is missing or incomplete"
    if retest["control"] != test.get("control") or past_date(retest["date"], as_of) < fixed:
        return "incomplete", f"the retest {finding['retest']} is about another control or before the fix"
    if same_person(retest["tester"], finding["owner"]):
        return "incomplete", f"the owner of the fix did the retest {finding['retest']}"
    if retest["result"] == "failed":
        return "overdue", f"the retest {finding['retest']} failed, so the fix didn't work"
    return "closed", f"retest {finding['retest']} passed"


def evaluate(log: dict, known: dict[str, dict], as_of: dt.date, folder: Path | None = None) -> dict:
    tests, findings = log["tests"], log["findings"]
    problems = {key: found for key, test in tests.items() if (found := test_problems(test, known, as_of))}
    unchecked = []
    for key, test in tests.items() if folder else ():
        found, open_entries = check_evidence(test, folder)
        if found:
            problems[key] = problems.get(key, []) + found
        unchecked += [{"id": key, "evidence": entry} for entry in open_entries]
    complete, excluded = set(tests) - set(problems), left_out(log, known, as_of)
    progress = {key: finding_state(finding, tests, complete, as_of) for key, finding in findings.items()}
    open_tests = {str(finding.get("test")) for key, finding in findings.items() if progress[key][0] != "closed"}
    settled = {finding["test"] for key, finding in findings.items() if progress[key][0] == "closed"} - open_tests

    def newest(test: dict) -> tuple[str, int, str]:
        """Of two tests on one day, the failed one counts, unless a retest closed all of its findings."""
        return test["date"], 1 if test["result"] != "failed" else 0 if test["id"] in settled else 2, test["id"]

    owners: dict[str, tuple[tuple[str, int, int, str], str]] = {}
    for key, test in tests.items():
        control = test.get("control")
        if filled(control) and control in known and past_date(test.get("date"), as_of) and answered(test.get("control_owner")):
            rank = (test["date"], int(key in complete), newest(test)[1] if key in complete else 0, key)
            if control not in owners or rank > owners[control][0]:
                owners[control] = (rank, test["control_owner"])

    rows = []
    for control, info in known.items():
        own = [tests[key] for key in complete if tests[key]["control"] == control]
        last = max(own, key=newest, default=None)
        due = last and dt.date.fromisoformat(last["date"]) + dt.timedelta(days=info["max_age_days"])
        state = ("not applicable" if control in excluded else "no complete test" if last is None else "overdue" if due < as_of
                 else "due soon" if (due - as_of).days <= DUE_SOON_DAYS else "in date")
        fallback = info.get("owner")
        owner = owners[control][1] if control in owners else (fallback if answered(fallback) else None)
        rows.append({"control": control, "title": info["title"], "owner": owner, "state": state, "due": due and str(due),
                     "last_test": last and last["id"], "last_result": last and last["result"], "manual_test": info["test"],
                     "reason": excluded[control]["reason"] if control in excluded else None,
                     "approved_by": excluded[control]["approved_by"] if control in excluded else None})
    states = []
    for key, finding in findings.items():
        state, action = progress[key]
        test = tests.get(finding["test"]) if filled(finding.get("test")) else None
        states.append({"id": key, "control": (test or {}).get("control"), "finding": finding.get("finding"),
                       "owner": finding.get("owner"), "state": state, "action": action})
    covered = {finding[key] for finding in findings.values() for key in ("test", "retest") if filled(finding.get(key))}
    without = sorted(key for key, test in tests.items() if test.get("result") == "failed" and key not in covered)
    return {"as_of": str(as_of), "data": log["data"], "controls": rows, "findings": states,
            "records_that_do_not_count": [{"id": key, "control": tests[key].get("control"), "problems": problems[key]}
                                          for key in sorted(problems)],
            "failed_tests_without_finding": without, "made": None, "owner": None, "plan": None,
            "evidence_without_checksum": unchecked if folder else None,
            "changed_records": None, "looks_copied": looks_copied(tests), "many_on_one_day": many_on_one_day(tests)}


def changed_records(old: dict, new: dict) -> list[dict]:
    """What somebody changed or deleted since the older log. New entries, a first fix and a first retest are normal work."""
    if old["data"] != new["data"]:
        raise CannotRead("the older log has another kind of data")
    found = []
    for kind, key in (("test", "tests"), ("finding", "findings"), ("control", "not_applicable")):
        rows = [{row["control"]: row for row in log[key]} if kind == "control" else log[key]
                for log in (old, new)]
        for name, before in rows[0].items():
            after = rows[1].get(name)
            if after is None:
                found.append({"kind": kind, "id": name, "change": "applies again" if kind == "control" else "was deleted"})
                continue
            for field in sorted(set(before) | set(after)):
                one, other = before.get(field), after.get(field)
                if json.dumps(one) != json.dumps(other) and not (kind == "finding" and field in ("fixed_on", "retest") and one is None):
                    found.append({"kind": kind, "id": name, "change": f"{field} was {json.dumps(one, ensure_ascii=False)} "
                                                                      f"and is now {json.dumps(other, ensure_ascii=False)}"})
        if kind == "control":  # unlike a new test, this takes a control off the list
            found += [{"kind": kind, "id": name, "change": "doesn't apply any more"} for name in sorted(set(rows[1]) - set(rows[0]))]
    return found


def looks_copied(tests: dict[str, dict]) -> list[dict]:
    """The same evidence for several controls. This can be right, for example for one long report, so it's a question."""
    groups: dict[str, dict[str, str]] = {}
    for key, test in tests.items():
        if isinstance(test.get("evidence"), list) and test["evidence"]:
            groups.setdefault(json.dumps(sorted(map(str, test["evidence"]))), {})[key] = str(test.get("control"))
    return [{"evidence": json.loads(evidence), "tests": sorted(group)} for evidence, group in sorted(groups.items())
            if len(set(group.values())) >= SAME_EVIDENCE_CONTROLS]


def many_on_one_day(tests: dict[str, dict]) -> list[dict]:
    days: dict[tuple[str, str], int] = {}
    for test in tests.values():
        if filled(test.get("tester")):
            key = (" ".join(test["tester"].split()).casefold(), str(test.get("date")))
            days[key] = days.get(key, 0) + 1
    return [{"tester": tester, "date": date, "tests": count} for (tester, date), count in sorted(days.items()) if count > TESTS_PER_DAY]


def only_for(report: dict, log: dict, name: str) -> dict:
    """The work of one person: own findings, tests of own controls, and own test records with a gap or without a finding."""
    tests, findings = log["tests"], log["findings"]
    people = ({str(row[key]) for rows, keys in ((tests, ("tester", "control_owner")), (findings, ("owner",)))
               for row in rows.values() for key in keys if filled(row.get(key))}
              | {row["owner"] for row in report["controls"] if filled(row.get("owner"))})
    if not any(same_person(name, person) for person in people):
        raise CannotRead(f"nobody in the log is called {name!r}. The names are: {', '.join(sorted(people))}")

    def own(row: dict, key: str) -> bool:
        return filled(row.get(key)) and same_person(row[key], name)

    unchecked = report["evidence_without_checksum"]  # None: nobody compared the files
    return {**report, "owner": name,
            "controls": [row for row in report["controls"] if own(row, "owner")],
            "findings": [row for row in report["findings"] if own(row, "owner")],
            "records_that_do_not_count": [row for row in report["records_that_do_not_count"] if own(tests[row["id"]], "tester")],
            "failed_tests_without_finding": [key for key in report["failed_tests_without_finding"] if own(tests[key], "tester")],
            "changed_records": None, "looks_copied": [],
            "evidence_without_checksum": unchecked and [row for row in unchecked if own(tests[row["id"]], "tester")], "many_on_one_day": []}  # questions about others don't belong in a work list


def add_months(month: str, count: int) -> str:
    total = int(month[:4]) * 12 + int(month[5:]) - 1 + count
    return f"{total // 12:04}-{total % 12 + 1:02}"


def make_plan(report: dict, per_month: int) -> list[dict]:
    """Spread the tests: overdue ones first, those with a due date before it, and the missing ones into the free places."""
    this_month, months = report["as_of"][:7], {}

    def place(control: str, latest: str | None = None) -> None:
        month = latest or this_month
        while latest and month > this_month and len(months.get(month, [])) >= per_month:
            month = add_months(month, -1)
        while len(months.get(month, [])) >= per_month:
            month = add_months(month, 1)
        months.setdefault(month, []).append(control)

    rows = report["controls"]
    for row in sorted((row for row in rows if row["state"] == "overdue"), key=lambda row: row["due"]):
        place(row["control"])
    for row in sorted((row for row in rows if row["state"] in ("due soon", "in date")), key=lambda row: row["due"]):
        place(row["control"], max(this_month, add_months(row["due"][:7], -1)))  # the month before leaves time for problems
    for row in rows:
        if row["state"] == "no complete test":
            place(row["control"])
    due = {row["control"]: row["due"][:7] for row in rows if row["due"]}
    return [{"month": month, "controls": months[month], "after_due": [item for item in months[month] if due.get(item, month) < month]}
            for month in sorted(months)]


def open_work(report: dict) -> list[list[str]]:
    """One line for each open item, for a ticket system or a spreadsheet."""
    lines = [["finding", row["id"], row["control"], row["finding"], row["owner"], row["state"], row["action"]]
             for row in report["findings"] if row["state"] != "closed"]
    lines += [["failed test without a finding", key, "", "", "", "open", "add a finding with an owner and dates"]
              for key in report["failed_tests_without_finding"]]
    lines += [["test record that doesn't count", row["id"], row["control"], "", "", "open", "; ".join(row["problems"])]
              for row in report["records_that_do_not_count"]]
    lines += [["test", "", row["control"], row["title"], row["owner"] if answered(row.get("owner")) else UNKNOWN_OWNER,
               row["state"], f"due on {row['due']}" if row["due"] else "do the first test"]
              for row in report["controls"] if row["state"] not in ("in date", "not applicable")]
    return lines


def render_csv(report: dict) -> str:
    def safe(value: object) -> str:
        """A spreadsheet runs a cell that starts with one of these characters as a formula."""
        plain = printable(value)
        return "'" + plain if plain[:1] in tuple("=+-@") else plain

    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["kind", "id", "control", "what", "owner", "state", "next", "data"])
    writer.writerows([safe(value) for value in [*row, report["data"]]] for row in open_work(report))
    return out.getvalue()


def questions(report: dict) -> list[str]:
    return [*(f"{len(row['tests'])} tests of different controls name the same evidence: {', '.join(row['tests'])}" for row in report["looks_copied"]),
            *(f"{row['tester']} recorded {row['tests']} tests on {row['date']}" for row in report["many_on_one_day"])]


def needs_work(report: dict) -> bool:
    return bool(report["changed_records"] or report["records_that_do_not_count"] or report["failed_tests_without_finding"]
                or any(row["state"] not in ("in date", "not applicable") for row in report["controls"])
                or any(row["state"] != "closed" for row in report["findings"]))


def printable(value: object) -> str:
    """Text on one line. Characters that control a terminal or the direction of writing become spaces."""
    text = "" if value is None else str(value)
    if not text.isprintable():
        text = "".join(char if char.isprintable() else " " for char in text)
    return " ".join(text.split())


def cell(value: object) -> str:
    """Text for a table, without HTML. A list gets one line for each item."""
    if isinstance(value, list):
        return "<br>".join(map(cell, value))
    return printable(value).replace("|", "\\|").replace("<", "&lt;")


def made(log: Path) -> dict:
    """When, where and from which files somebody made a report on real data. Examples stay the same on every computer."""
    return {"at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "ran_on": platform.node(), "log": log.name,
            **{f"{name}_sha256": hashlib.sha256(path.read_bytes()).hexdigest()
               for name, path in (("log", log), ("manual_tests", Path(__file__)), ("control_records", ROOT / DATA))}}


def write_out(content: str) -> bool:
    """Print a report in UTF-8, also from a scheduler without a language setting. False if it didn't arrive as a whole."""
    if isinstance(sys.stdout, io.TextIOWrapper):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(content, end="", flush=True)
    except OSError as error:
        print(f"Can't write the report: {error.strerror}", file=sys.stderr)
        sys.stdout = None  # Python would try to write the rest again at the end
        return False
    return True


def table(head: list[str], rows: list[list[object]]) -> list[str]:
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head),
            *("| " + " | ".join(map(cell, row)) + " |" for row in rows), ""]


def render(report: dict) -> str:
    controls, findings = report["controls"], report["findings"]
    count = {state: [row for row in controls if row["state"] == state]
             for state in ("overdue", "due soon", "no complete test", "in date", "not applicable")}
    open_findings = sorted((row for row in findings if row["state"] != "closed"),
                           key=lambda row: (["overdue", "incomplete", "open"].index(row["state"]), row["id"]))
    broken, without = report["records_that_do_not_count"], report["failed_tests_without_finding"]
    lines = ["# Manual control tests", "",
             f"As of {report['as_of']}. " + ("**Invented data.** The report shows how the routine works, and says nothing "
                                            "about a real control." if report["data"] == "invented" else
                                            "A test that is in date doesn't mean that the control is effective. A person "
                                            "draws that conclusion."), "",
             *([f"Made on {report['made']['at']} on {cell(report['made']['ran_on'])} from {cell(report['made']['log'])} "
                f"{report['made']['log_sha256'][:12]}, with `manual_tests.py` {report['made']['manual_tests_sha256'][:12]} and the control records "
                f"{report['made']['control_records_sha256'][:12]} (start of the SHA-256).", ""] if report["made"] else []),
             *([f"**Only the work of {cell(report['owner'])}.** A control without a known owner isn't listed here.", ""]
               if report["owner"] else []),
             *table(["What", "Number"], [
                 ["Controls with a test that is overdue", len(count["overdue"])],
                 [f"Controls with a test that is due within {DUE_SOON_DAYS} days", len(count["due soon"])],
                 ["Controls without a complete test", len(count["no complete test"])],
                 ["Controls with a complete test that is in date", len(count["in date"])],
                 *([["Controls that don't apply", len(count["not applicable"])]] if count["not applicable"] else []),
                 ["Controls whose last complete test failed", sum(row["last_result"] == "failed" for row in controls)],
                 ["Test records that don't count", len(broken)],
                 ["Failed tests without a finding", len(without)],
                 ["Findings that aren't closed", f"{len(open_findings)} of {len(findings)}"]])]
    if open_findings:
        lines += ["## Findings", "", *table(["Finding", "Control", "What", "Owner", "State", "Next"], [
            [row["id"], row["control"], row["finding"], row["owner"], row["state"].capitalize(), row["action"]]
            for row in open_findings])]
    if without:
        lines += ["## Failed tests without a finding", "",
                  "Add a finding with an owner, a due date and a date for the retest.", "",
                  *(f"- {cell(key)}" for key in without), ""]
    if broken:
        lines += ["## Test records that don't count", "", *table(["Record", "Control", "Problem"], [
            [row["id"], row["control"], "; ".join(row["problems"])] for row in broken])]
    if report["evidence_without_checksum"] is None:
        lines += ["Nobody compared the evidence files with their checksums for this report. `--evidence` does that.", ""]
    elif report["evidence_without_checksum"]:
        lines += ["## Evidence without a checksum", "", "Nobody can tell whether it changed after the test.", "", *table(["Record", "Evidence"], [
            [row["id"], row["evidence"]] for row in report["evidence_without_checksum"]])]
    if report["changed_records"] is not None:
        lines += ["## Changed since the older log", ""]
        lines += table(["Kind", "ID", "Change"], [[row["kind"], row["id"], row["change"]] for row in report["changed_records"]]) \
            if report["changed_records"] else ["Nobody changed or deleted an old entry.", ""]
    if report["looks_copied"] or report["many_on_one_day"]:
        lines += ["## Worth a question", "", *(f"- {cell(item)}" for item in questions(report)), ""]
    due = sorted(count["overdue"] + count["due soon"], key=lambda row: row["due"])
    if due:
        lines += ["## Next tests", "", *table(["Control", "Due", "Last result", "Manual test"], [
            [f"{row['control']} {row['title']}", row["due"] + (", overdue" if row["state"] == "overdue" else ""),
             row["last_result"], f"`{row['manual_test']}`"] for row in due])]
    if report["plan"]:
        lines += ["## Plan", "", *table(["Month", "Tests", "After the due date"], [
            [row["month"], ", ".join(row["controls"]), ", ".join(row["after_due"])] for row in report["plan"]])]
    if count["no complete test"]:
        lines += ["## No complete test", "", ", ".join(row["control"] for row in count["no complete test"]), ""]
    if count["not applicable"]:
        lines += ["## Controls that don't apply", "", *table(["Control", "Reason", "Approved by"], [
            [f"{row['control']} {row['title']}", row["reason"], row["approved_by"]] for row in count["not applicable"]])]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("log", type=Path, help="JSON file with the test records and findings")
    parser.add_argument("--as-of", help="report as of this date instead of today (UTC)")
    parser.add_argument("--owner", metavar="NAME", help="show only the work of this person")
    parser.add_argument("--plan", type=int, metavar="N", help="spread the tests over the coming months, at most N in each")
    parser.add_argument("--evidence", type=Path, metavar="FOLDER", help="check that the evidence files exist there and match their checksums")
    parser.add_argument("--previous", type=Path, metavar="LOG", help="an older copy of the log: list what somebody changed or deleted since then")
    form = parser.add_mutually_exclusive_group()
    form.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    form.add_argument("--csv", action="store_true", help="print the open work as CSV, for example for a ticket system")
    args = parser.parse_args(argv)
    try:
        as_of = past_date(args.as_of, dt.date.max) if args.as_of is not None else dt.datetime.now(dt.timezone.utc).date()
        if as_of is None:
            raise CannotRead("--as-of must be a date such as 2026-12-01")
        if args.plan is not None and args.plan < 1:
            raise CannotRead("--plan must be at least 1")
        if args.previous is not None and (args.owner is not None or args.csv):
            raise CannotRead("--previous needs the whole report, so it can't be used with --owner or --csv. "
                             "Somebody could change the owner of a record, and a list of one person would hide that")
        log = load_log(args.log)
        if args.evidence is not None and not args.evidence.is_dir():
            raise CannotRead(f"--evidence must be a folder: {args.evidence}")
        report = evaluate(log, controls(), as_of, args.evidence)
        if args.previous is not None:
            report["changed_records"] = changed_records(load_log(args.previous), log)
        if args.owner is not None:
            report = only_for(report, log, args.owner)
        if args.plan is not None:
            report["plan"] = make_plan(report, args.plan)
        if report["data"] == "real":
            report["made"] = made(args.log)
    except CannotRead as error:
        print(f"No report: {error}", file=sys.stderr)
        return 2
    content = json.dumps(report, indent=2, ensure_ascii=False) + "\n" if args.json else render_csv(report) if args.csv else render(report)
    return int(needs_work(report)) if write_out(content) else 2


if __name__ == "__main__":
    sys.exit(main())
