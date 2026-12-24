#!/usr/bin/env python3
"""List the manual control tests that are due, the test records that don't count, and the findings that need work.

    python3 manual_tests.py path/to/test-log.json
    python3 manual_tests.py path/to/test-log.json --as-of 2026-12-01 --json

A person does each test and draws the conclusion. This script only runs the routine around them. The tests, their
steps and their time limits come from portfolio/control-records.json. The README explains the format of the log.

Exit code: 0 = nothing to do, 1 = something needs work, 2 = the log can't be read.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from tools.control_records import DATA, filled, past_date, read_json, test_steps, wrong_keys  # noqa: E402

DUE_SOON_DAYS = 30
SAMPLE = 25  # the templates ask for every item up to 25, and for at least 25 of more
LOG_KEYS = {"data", "tests", "findings"}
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


def load_log(path: Path) -> dict:
    try:
        log = read_json(path)
    except (OSError, ValueError) as error:
        raise CannotRead(f"{path.name}: {error}") from error
    if wrong := wrong_keys("the log", log, LOG_KEYS):
        raise CannotRead(wrong[0])
    if log["data"] not in ("real", "invented"):
        raise CannotRead('data must be "real" or "invented"')
    return {"data": log["data"], "tests": by_id("tests", log["tests"]), "findings": by_id("findings", log["findings"])}


def controls() -> dict[str, dict]:
    """For each control: title, manual test, the steps it needs, the extra step and the longest time between tests."""
    found = {}
    for record in read_json(ROOT / DATA)["controls"]:
        manual = record["manual"]
        found[record["control"]] = {
            "title": record["title"], "test": manual["test"], "extra_step": manual["extra_step"],
            "steps": set(manual["steps"] or test_steps(ROOT, manual["test"])), "max_age_days": manual["max_age_days"]}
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
        found.append("the date is missing, wrong or in the future")
    if not (filled(test["tester"]) and filled(test["control_owner"])):
        found.append("the tester or the control owner is missing")
    elif same_person(test["tester"], test["control_owner"]):
        found.append("the tester owns the control")
    steps = test["steps"]
    if not isinstance(steps, list) or not all(type(step) is int for step in steps):
        found.append("steps must be a list of numbers")
    elif missing := sorted(control["steps"] - set(steps)):
        found.append(f"steps not done: {', '.join(map(str, missing))}")
    if control["extra_step"] and test["extra_step_done"] is not True:
        found.append("the extra step of this control isn't done")
    if not (isinstance(test["evidence"], list) and test["evidence"] and all(map(filled, test["evidence"]))):
        found.append("no evidence")
    if test["result"] not in ("passed", "failed"):
        found.append('the result must be "passed" or "failed"')
    numbers = [test[key] for key in ("population", "tested", "deviations")]
    if not all(type(number) is int and number >= 0 for number in numbers):
        return [*found, "population, tested and deviations must be numbers"]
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


def finding_state(finding: dict, tests: dict[str, dict], complete: set[str], as_of: dt.date) -> tuple[str, str]:
    """(state, what to do). The states are closed, open, overdue and incomplete."""
    if wrong := wrong_keys("the finding", finding, FINDING_KEYS):
        return "incomplete", wrong[0]
    if not filled(finding["test"]) or not (finding["retest"] is None or filled(finding["retest"])):
        return "incomplete", "test and retest must be the ids of test records"
    due, retest_due = (past_date(finding[key], dt.date.max) for key in ("due", "retest_due"))
    if not (filled(finding["finding"]) and filled(finding["owner"]) and due and retest_due):
        return "incomplete", "it needs a description, an owner, a due date and a date for the retest"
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
    if retest["control"] != test["control"] or past_date(retest["date"], as_of) < fixed:
        return "incomplete", f"the retest {finding['retest']} is about another control or before the fix"
    if same_person(retest["tester"], finding["owner"]):
        return "incomplete", f"the owner of the fix did the retest {finding['retest']}"
    if retest["result"] == "failed":
        return "overdue", f"the retest {finding['retest']} failed, so the fix didn't work"
    return "closed", f"retest {finding['retest']} passed"


def evaluate(log: dict, known: dict[str, dict], as_of: dt.date) -> dict:
    tests, findings = log["tests"], log["findings"]
    problems = {key: found for key, test in tests.items() if (found := test_problems(test, known, as_of))}
    complete = set(tests) - set(problems)
    rows = []
    for control, info in known.items():
        own = [tests[key] for key in complete if tests[key]["control"] == control]
        # Of two tests on one day, the failed one counts.
        last = max(own, key=lambda test: (test["date"], test["result"] == "failed"), default=None)
        due = last and dt.date.fromisoformat(last["date"]) + dt.timedelta(days=info["max_age_days"])
        state = ("no complete test" if last is None else "overdue" if due < as_of
                 else "due soon" if (due - as_of).days <= DUE_SOON_DAYS else "in date")
        rows.append({"control": control, "title": info["title"], "state": state, "due": due and str(due),
                     "last_test": last and last["id"], "last_result": last and last["result"], "manual_test": info["test"]})
    states = []
    for key, finding in findings.items():
        state, action = finding_state(finding, tests, complete, as_of)
        test = tests.get(finding["test"]) if filled(finding.get("test")) else None
        states.append({"id": key, "control": (test or {}).get("control"), "finding": finding.get("finding"),
                       "owner": finding.get("owner"), "state": state, "action": action})
    covered = {finding[key] for finding in findings.values() for key in ("test", "retest") if filled(finding.get(key))}
    without = sorted(key for key, test in tests.items() if test.get("result") == "failed" and key not in covered)
    return {"as_of": str(as_of), "data": log["data"], "controls": rows, "findings": states,
            "records_that_do_not_count": [{"id": key, "control": tests[key].get("control"), "problems": problems[key]}
                                          for key in sorted(problems)],
            "failed_tests_without_finding": without}


def needs_work(report: dict) -> bool:
    return bool(report["records_that_do_not_count"] or report["failed_tests_without_finding"]
                or any(row["state"] != "in date" for row in report["controls"])
                or any(row["state"] != "closed" for row in report["findings"]))


def cell(value: object) -> str:
    return "" if value is None else str(value).replace("|", "\\|").replace("\n", " ")


def table(head: list[str], rows: list[list[object]]) -> list[str]:
    return ["| " + " | ".join(head) + " |", "|" + "---|" * len(head),
            *("| " + " | ".join(map(cell, row)) + " |" for row in rows), ""]


def render(report: dict) -> str:
    controls, findings = report["controls"], report["findings"]
    count = {state: [row for row in controls if row["state"] == state]
             for state in ("overdue", "due soon", "no complete test", "in date")}
    open_findings = sorted((row for row in findings if row["state"] != "closed"),
                           key=lambda row: (["overdue", "incomplete", "open"].index(row["state"]), row["id"]))
    broken, without = report["records_that_do_not_count"], report["failed_tests_without_finding"]
    lines = ["# Manual control tests", "",
             f"As of {report['as_of']}. " + ("**Invented data.** The report shows how the routine works, and says nothing "
                                            "about a real control." if report["data"] == "invented" else
                                            "A test that is in date doesn't mean that the control is effective. A person "
                                            "draws that conclusion."), "",
             *table(["What", "Number"], [
                 ["Controls with a test that is overdue", len(count["overdue"])],
                 [f"Controls with a test that is due within {DUE_SOON_DAYS} days", len(count["due soon"])],
                 ["Controls without a complete test", len(count["no complete test"])],
                 ["Controls with a complete test that is in date", len(count["in date"])],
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
                  *(f"- {key}" for key in without), ""]
    if broken:
        lines += ["## Test records that don't count", "", *table(["Record", "Control", "Problem"], [
            [row["id"], row["control"], "; ".join(row["problems"])] for row in broken])]
    due = sorted(count["overdue"] + count["due soon"], key=lambda row: row["due"])
    if due:
        lines += ["## Next tests", "", *table(["Control", "Due", "Last result", "Manual test"], [
            [f"{row['control']} {row['title']}", row["due"] + (", overdue" if row["state"] == "overdue" else ""),
             row["last_result"], f"`{row['manual_test']}`"] for row in due])]
    if count["no complete test"]:
        lines += ["## No complete test", "", ", ".join(row["control"] for row in count["no complete test"]), ""]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("log", type=Path, help="JSON file with the test records and findings")
    parser.add_argument("--as-of", help="report as of this date instead of today (UTC)")
    parser.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    args = parser.parse_args(argv)
    try:
        as_of = past_date(args.as_of, dt.date.max) if args.as_of is not None else dt.datetime.now(dt.timezone.utc).date()
        if as_of is None:
            raise CannotRead("--as-of must be a date such as 2026-12-01")
        report = evaluate(load_log(args.log), controls(), as_of)
    except CannotRead as error:
        print(f"No report: {error}", file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False) if args.json else render(report), end="\n" if args.json else "")
    return 1 if needs_work(report) else 0


if __name__ == "__main__":
    sys.exit(main())
