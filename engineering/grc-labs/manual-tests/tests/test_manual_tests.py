"""What is due, which records count, and when a finding is closed. All records here are invented."""
from __future__ import annotations

import contextlib
import copy
import csv
import datetime as dt
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import manual_tests as tool  # noqa: E402

AS_OF = dt.date(2026, 12, 1)
KNOWN = {"A.5.1": {"title": "One", "test": "one.md#test-procedure", "extra_step": None, "steps": {1, 3}, "max_age_days": 365},
         "A.5.2": {"title": "Two", "test": "two.md#test-procedure", "extra_step": "Ask.", "steps": {1}, "max_age_days": 90}}
TEST = {"id": "T", "control": "A.5.1", "control_owner": "owner", "tester": "auditor", "date": "2026-11-01", "steps": [1, 2, 3],
        "extra_step_done": None, "population": 25, "tested": 25, "deviations": 0, "evidence": ["file"], "result": "passed"}
FINDING = {"id": "F", "test": "T", "finding": "what", "owner": "owner", "due": "2026-12-01", "fixed_on": None,
           "retest_due": "2026-12-20", "retest": None}


def test(**changes):
    return {**TEST, **changes}


def report(tests, findings=(), known=None, as_of=AS_OF, out=()):
    log = {"data": "invented", "tests": {row["id"]: row for row in tests}, "findings": {row["id"]: row for row in findings}, "not_applicable": list(out)}
    return tool.evaluate(log, known or {"A.5.1": KNOWN["A.5.1"]}, as_of)


class RecordTests(unittest.TestCase):
    def problems(self, **changes):
        return tool.test_problems(test(**changes), KNOWN, AS_OF)

    def test_complete_records_count(self):
        for changes in ({}, {"steps": [3, 1]}, {"date": "2026-12-01"}, {"population": 400}, {"population": 3, "tested": 3},
                        {"population": 60, "tested": 50, "deviations": 1}, {"population": 30, "tested": 30, "deviations": 1},
                        {"result": "failed", "deviations": 2, "population": 60}, {"result": "failed", "deviations": 1},
                        {"control": "A.5.2", "extra_step_done": True}):
            with self.subTest(changes=changes):
                self.assertEqual([], self.problems(**changes))

    def test_incomplete_records_do_not_count(self):
        cases = [("unknown control", {"control": "A.9.9"}), ("unknown control", {"control": ["A.5.1"]}),
                 ("date", {"date": "2026-12-02"}), ("date", {"date": "1.11.2026"}), ("date", {"date": None}),
                 ("missing", {"tester": " "}), ("missing", {"control_owner": None}), ("owns", {"tester": " Owner"}),
                 ("not done: 3", {"steps": [1, 2]}), ("list of numbers", {"steps": None}), ("list of numbers", {"steps": ["1", "3"]}),
                 ("list of numbers", {"steps": [True, 3]}), ("extra step", {"control": "A.5.2"}), ("extra step", {"control": "A.5.2", "extra_step_done": "yes"}),
                 ("no evidence", {"evidence": []}), ("no evidence", {"evidence": [""]}), ("no evidence", {"evidence": "file"}),
                 *(("placeholder", {key: value}) for value in ("TBD", "n/a", "...", "x", "None") for key in ("tester", "control_owner")),
                 *(("placeholder", {"evidence": ["file", value]}) for value in ("todo", "N.A.", "-", "?")), ("2026-12-01", {"date": "1/11/2026"}),
                 ("quotation marks", {"tested": "25"}),
                 ("result", {"result": "ok"}), ("numbers", {"population": None}), ("numbers", {"deviations": True}), ("numbers", {"deviations": -1}),
                 ("nothing to test", {"population": 0, "tested": 0}), ("fit together", {"tested": 26}), ("fit together", {"tested": 0}),
                 ("fit together", {"deviations": 26, "result": "failed"}), ("needed 25", {"tested": 24}), ("needed 25", {"population": 400, "tested": 24}),
                 ("needed 50", {"population": 400, "deviations": 1}), ("needed 50", {"population": 400, "deviations": 1, "result": "failed"}),
                 ("2 deviations", {"population": 400, "tested": 50, "deviations": 2}), ("every item", {"deviations": 1}),
                 ("exactly these fields", {"note": "x"})]
        for reason, changes in cases:
            with self.subTest(reason=reason, changes=changes):
                found = self.problems(**changes)
                self.assertEqual(1, len(found), found)
                self.assertIn(reason, found[0])


class DueTests(unittest.TestCase):
    def state(self, *tests, **kwargs):
        row = report(tests, **kwargs)["controls"][0]
        return row["state"], row["due"], row["last_result"]

    def test_the_time_limit_of_the_control_decides(self):
        for date, state in (("2025-11-30", "overdue"), ("2025-12-01", "due soon"), ("2025-12-31", "due soon"), ("2026-01-01", "in date")):
            with self.subTest(date=date):
                self.assertEqual(state, self.state(test(date=date))[0])
        self.assertEqual("overdue", self.state(test(control="A.5.2", extra_step_done=True, date="2026-09-01"), known={"A.5.2": KNOWN["A.5.2"]})[0])

    def test_only_complete_tests_of_the_control_count_and_the_last_one_decides(self):
        self.assertEqual(("no complete test", None, None), self.state())
        self.assertEqual("no complete test", self.state(test(evidence=[]), test(id="U", control="A.5.2"))[0])
        old, new = test(date="2025-10-01"), test(id="U", date="2026-10-01", result="failed", deviations=2)
        for tests in ((old, new), (new, old)):
            self.assertEqual(("in date", "2027-10-01", "failed"), self.state(*tests))
        self.assertEqual("overdue", self.state(old, {**new, "steps": []})[0])
        same_day = test(date="2026-10-01")
        for tests in ((same_day, new), (new, same_day)):
            self.assertEqual("failed", self.state(*tests)[2])


class NotApplicableTests(unittest.TestCase):
    OUT = {"control": "A.5.1", "reason": "No such work", "approved_by": "CISO"}

    def test_a_control_that_does_not_apply_is_shown_with_its_reason(self):
        found = report([], out=[self.OUT])
        self.assertEqual(("not applicable", "No such work", "CISO"), tuple(found["controls"][0][key] for key in ("state", "reason", "approved_by")))
        self.assertFalse(tool.needs_work(found))
        self.assertIn("| A.5.1 One | No such work | CISO |", tool.render(found))
        self.assertNotIn("don't apply", tool.render(report([])))

    def test_a_gap_refuses_the_log(self):
        for change in ({"reason": "n/a"}, {"approved_by": " "}, {"control": "A.9.9"}, {"control": []}, {"since": None}, {"since": "2026-12-02"}, {"note": "x"}):
            with self.subTest(change=change), self.assertRaises(tool.CannotRead):
                report([], out=[{**self.OUT, **change}])
        for out in ([self.OUT, self.OUT], ["A.5.1"]):
            with self.assertRaises(tool.CannotRead):
                report([], out=out)

    def test_a_control_with_a_test_needs_a_later_date(self):
        for tests, change in (([test()], {}), ([test()], {"since": "2026-11-01"}), ([test(date="soon")], {"since": "2026-11-02"})):
            with self.assertRaisesRegex(tool.CannotRead, "has the test T"):
                report(tests, out=[{**self.OUT, **change}])
        self.assertEqual("not applicable", report([test(control="A.5.2")], known=KNOWN, out=[self.OUT])["controls"][0]["state"])
        self.assertEqual("not applicable", report([test()], out=[{**self.OUT, "since": "2026-11-02"}])["controls"][0]["state"])


class FindingTests(unittest.TestCase):
    FAILED = test(result="failed", deviations=2)
    RETEST = test(id="R", date="2026-11-20")
    FIXED = {**FINDING, "fixed_on": "2026-11-10"}
    CLOSED = {**FIXED, "retest": "R"}

    def state(self, finding, retest=None, failed=None, as_of=AS_OF):
        return report([failed or self.FAILED, retest or self.RETEST], [finding], KNOWN, as_of)["findings"][0]["state"]

    def test_a_retest_on_the_same_day_replaces_the_failed_test_only_after_every_finding_is_closed(self):
        day = self.FAILED["date"]
        tests = [self.FAILED, {**self.RETEST, "date": day}]
        closed = {**self.CLOSED, "fixed_on": day}
        for findings, last in (([closed], "R"), ([], self.FAILED["id"]), ([{**closed, "retest": None}], self.FAILED["id"]),
                               ([closed, {**self.FIXED, "id": "F2", "fixed_on": None}], self.FAILED["id"])):
            for order in (tests, tests[::-1]):
                with self.subTest(findings=findings, first=order[0]["id"]):
                    result = report(order, findings, KNOWN)
                    self.assertEqual([last], [row["last_test"] for row in result["controls"] if row["last_test"]])

    def test_a_failed_test_with_a_missing_field_never_stops_the_report(self):
        for field in self.FAILED:
            if field == "id":
                continue
            with self.subTest(missing=field):
                failed = {key: value for key, value in self.FAILED.items() if key != field}
                result = report([failed, self.RETEST], [self.CLOSED], KNOWN)
                self.assertEqual([failed["id"]], [row["id"] for row in result["records_that_do_not_count"]])
                if field in ("control", "date", "result"):
                    self.assertEqual("incomplete", result["findings"][0]["state"])

    def test_a_finding_is_closed_only_by_a_retest_that_passed(self):
        self.assertEqual("open", self.state(FINDING))
        self.assertEqual("overdue", self.state({**FINDING, "due": "2026-11-30"}))
        self.assertEqual("open", self.state({**self.FIXED, "due": "2026-11-30"}))
        self.assertEqual("open", self.state({**self.FIXED, "retest_due": "2026-12-01"}))
        self.assertEqual("overdue", self.state({**self.FIXED, "retest_due": "2026-11-30"}))
        self.assertEqual("closed", self.state(self.CLOSED))
        self.assertEqual("closed", self.state(self.CLOSED, {**self.RETEST, "date": "2026-11-10"}))
        self.assertEqual("incomplete", self.state(FINDING, failed=test()))
        self.assertEqual("overdue", self.state(self.CLOSED, {**self.RETEST, "result": "failed", "deviations": 2}))

    def test_a_finding_with_gaps_stays_open(self):
        for changes in ({"finding": ""}, {"owner": None}, {"owner": "tbd"}, {"finding": "..."}, {"due": "soon"}, {"retest_due": None}, {"test": "X"}, {"test": "R"}, {"test": []},
                        {"retest": []}, {"retest": "X"}, {"fixed_on": None}, {"fixed_on": "2026-12-02"}, {"fixed_on": "2026-10-31"}, {"note": "x"}):
            with self.subTest(changes=changes):
                self.assertEqual("incomplete", self.state({**self.CLOSED, **changes}))
        for changes in ({"control": "A.5.2", "extra_step_done": True}, {"date": "2026-11-09"}, {"evidence": []}, {"control_owner": "x", "tester": "Owner"}):
            with self.subTest(retest=changes):
                self.assertEqual("incomplete", self.state(self.CLOSED, {**self.RETEST, **changes}))

    def test_every_failed_test_needs_a_finding(self):
        self.assertEqual(["T"], report([self.FAILED])["failed_tests_without_finding"])
        self.assertEqual(["T"], report([{**self.FAILED, "evidence": []}])["failed_tests_without_finding"])
        failed_again = {**self.RETEST, "result": "failed", "deviations": 2}
        self.assertEqual([], report([self.FAILED, failed_again], [self.CLOSED])["failed_tests_without_finding"])

    def test_nothing_to_do_only_if_everything_is_done(self):
        self.assertFalse(tool.needs_work(report([self.FAILED, self.RETEST], [self.CLOSED])))
        for tests, findings in (([], []), ([self.FAILED, self.RETEST], [self.FIXED]), ([self.FAILED, self.RETEST], []),
                                ([test(), test(id="U", evidence=[])], []), ([test(date="2025-12-10")], [])):
            with self.subTest(tests=len(tests), findings=len(findings)):
                self.assertTrue(tool.needs_work(report(tests, findings)))


class WorkListTests(unittest.TestCase):
    TESTS = [test(result="failed", deviations=2), test(id="U", control="A.5.2", control_owner="other", tester="helper", evidence=[]),
             test(id="V", control="A.5.2", control_owner="third", tester="helper", date="2026-10-01", result="failed", deviations=2, extra_step_done=True)]
    FINDINGS = [{**FINDING, "owner": "Fixer"}, {**FINDING, "id": "G", "owner": "other"}]

    def mine(self, name):
        log = {"data": "invented", "tests": {row["id"]: row for row in self.TESTS}, "findings": {row["id"]: row for row in self.FINDINGS},
               "not_applicable": []}
        found = tool.only_for(tool.evaluate(log, KNOWN, AS_OF), log, name)
        return found, ([row["control"] for row in found["controls"]], [row["id"] for row in found["findings"]],
                       [row["id"] for row in found["records_that_do_not_count"]], found["failed_tests_without_finding"])

    def test_each_person_sees_only_the_own_work(self):
        self.assertEqual(([], ["F"], [], []), self.mine(" fixer")[1])
        self.assertEqual((["A.5.2"], ["G"], [], []), self.mine("other")[1])  # the newest record names the owner of a control
        self.assertEqual(([], [], [], []), self.mine("third")[1])
        self.assertEqual(([], [], ["U"], ["V"]), self.mine("helper")[1])
        self.assertIn("Only the work of helper", tool.render(self.mine("helper")[0]))
        with self.assertRaisesRegex(tool.CannotRead, "nobody in the log is called 'fixr'"):
            self.mine("fixr")

    def test_a_draft_never_changes_the_owner_of_a_control(self):
        for draft in ({"date": None}, {"date": "soon"}, {"date": "2027-01-01"}, {"date": "2026-11-30", "control_owner": "TBD"}, {"date": "2026-11-30", "control_owner": None}):
            with self.subTest(draft), unittest.mock.patch.object(self, "TESTS", [*self.TESTS, test(**{"id": "D", "control": "A.5.2", "control_owner": "third", **draft})]):
                self.assertEqual((["A.5.2"], ["G"]), self.mine("other")[1][:2])

    def test_the_list_of_one_person_says_when_nobody_compared_the_evidence(self):
        self.assertIsNone(self.mine("helper")[0]["evidence_without_checksum"])

    def test_csv_has_every_open_item_and_no_formula(self):
        for bad in ("=1+1", "+1", "-1", "@x", " \t=1", "\r=1"):
            found = report(self.TESTS, [{**FINDING, "finding": bad + ", a\nb"}], KNOWN)
            rows = list(csv.reader(io.StringIO(tool.render_csv(found))))
            self.assertEqual({8}, {len(row) for row in rows})
            self.assertEqual({"invented"}, {row[7] for row in rows[1:]})
            self.assertTrue(rows[1][3].startswith("'"), rows[1])
            self.assertFalse([value for row in rows for value in row if value[:1] in tuple("=+-@\t\r") and value])
        self.assertEqual(["finding", "failed test without a finding", "test record that doesn't count", "test"], [row[0] for row in rows[1:5]])
        self.assertEqual("other", rows[4][4])
        self.assertEqual(1, len(tool.render_csv(report([test()])).splitlines()))

    def test_csv_and_owner_filter_resolve_control_owner_from_newest_dated_record(self):
        old = test(id="T1", date="2025-10-01", control_owner="old lead")
        new = test(id="T2", date="2025-11-15", control_owner="current lead")
        drafts = (
            test(id="D1", date=None, control_owner="draft lead"),
            test(id="D2", date="soon", control_owner="draft lead"),
            test(id="D3", date="2026-12-02", control_owner="future lead"),
            test(id="D4", date="2026-11-30", control_owner="TBD"),
            test(id="D5", date="2026-11-30", control_owner="unknown"),
            test(id="D6", date="2026-11-30", control_owner=None),
        )
        for ordered in ([old, new, *drafts], [new, old, *drafts]):
            found = report(ordered, known={"A.5.1": KNOWN["A.5.1"]})
            self.assertEqual("current lead", found["controls"][0]["owner"])
            rows = [row for row in list(csv.reader(io.StringIO(tool.render_csv(found))))[1:] if row[0] == "test"]
            self.assertEqual([["test", "", "A.5.1", "One", "current lead", "overdue", "due on 2026-11-15", "invented"]], rows)
            log = {"data": "invented", "tests": {row["id"]: row for row in ordered}, "findings": {}, "not_applicable": []}
            filtered = tool.only_for(found, log, "Current Lead")
            self.assertEqual(["A.5.1"], [row["control"] for row in filtered["controls"]])
            self.assertEqual("current lead", list(csv.reader(io.StringIO(tool.render_csv(filtered))))[1][4])
            self.assertEqual([], tool.only_for(found, log, "old lead")["controls"])

    def test_same_day_records_pick_control_owner_deterministically(self):
        complete = test(id="A", date="2025-11-01", control_owner="complete owner")
        incomplete = test(id="Z", date="2025-11-01", control_owner="incomplete owner", evidence=[])
        for ordered in ([complete, incomplete], [incomplete, complete]):
            self.assertEqual("complete owner", report(ordered)["controls"][0]["owner"])
        failed = test(id="T", date="2025-11-01", result="failed", deviations=2, control_owner="before retest")
        retest = test(id="R", date="2025-11-01", result="passed", control_owner="after retest")
        closed = {**FINDING, "test": "T", "fixed_on": "2025-11-01", "retest": "R"}
        for ordered in ([failed, retest], [retest, failed]):
            self.assertEqual("after retest", report(ordered, [closed])["controls"][0]["owner"])
            self.assertEqual("before retest", report(ordered, [])["controls"][0]["owner"])
        first = test(id="T1", date="2025-11-01", control_owner="first owner")
        second = test(id="T2", date="2025-11-01", control_owner="second owner")
        for ordered in ([first, second], [second, first]):
            self.assertEqual("second owner", report(ordered)["controls"][0]["owner"])

    def test_csv_and_owner_filter_use_control_record_owner_when_log_has_no_dated_test(self):
        known = {"A.5.1": {**KNOWN["A.5.1"], "owner": "policy lead"}, "A.5.2": {**KNOWN["A.5.2"], "owner": "TBD"}}
        draft = test(id="D", control="A.5.1", date=None, control_owner="draft lead")
        found = report([draft], known=known)
        rows = {row[2]: row for row in list(csv.reader(io.StringIO(tool.render_csv(found))))[1:] if row[0] == "test"}
        self.assertEqual("policy lead", found["controls"][0]["owner"])
        self.assertIsNone(found["controls"][1]["owner"])
        self.assertEqual("policy lead", rows["A.5.1"][4])
        self.assertEqual(tool.UNKNOWN_OWNER, rows["A.5.2"][4])
        log = {"data": "invented", "tests": {"D": draft}, "findings": {}, "not_applicable": []}
        mine = tool.only_for(found, log, "policy lead")
        self.assertEqual(["A.5.1"], [row["control"] for row in mine["controls"]])
        self.assertEqual("policy lead", list(csv.reader(io.StringIO(tool.render_csv(mine))))[1][4])
        # A dated test record overrides the control record owner.
        dated = test(id="T", control="A.5.1", date="2025-11-01", control_owner="log lead")
        self.assertEqual("log lead", report([dated], known=known)["controls"][0]["owner"])
        # controls() reads optional owner from either the control record or its manual block.
        fake = {"controls": [
            {"control": "A.5.1", "title": "One", "owner": "top owner",
             "manual": {"test": "one.md#test-procedure", "steps": [1], "extra_step": None, "max_age_days": 365}},
            {"control": "A.5.2", "title": "Two", "owner": "TBD",
             "manual": {"test": "two.md#test-procedure", "steps": [1], "extra_step": None, "max_age_days": 90, "owner": "manual owner"}},
            {"control": "A.5.3", "title": "Three",
             "manual": {"test": "three.md#test-procedure", "steps": [1], "extra_step": None, "max_age_days": 90, "owner": None}},
        ]}
        with unittest.mock.patch.object(tool, "read_json", return_value=fake):
            loaded = tool.controls()
        self.assertEqual(("top owner", "manual owner", None), (loaded["A.5.1"]["owner"], loaded["A.5.2"]["owner"], loaded["A.5.3"]["owner"]))

    def test_csv_marks_unknown_control_owner_explicitly_and_never_matches_owner_filter(self):
        found = report([], known={"A.5.1": KNOWN["A.5.1"]})
        self.assertIsNone(found["controls"][0]["owner"])
        rows = list(csv.reader(io.StringIO(tool.render_csv(found))))
        self.assertEqual(["test", "", "A.5.1", "One", "unknown", "no complete test", "do the first test", "invented"], rows[1])
        log = {"data": "invented", "tests": {}, "findings": {}, "not_applicable": []}
        with self.assertRaisesRegex(tool.CannotRead, "nobody in the log is called 'unknown'"):
            tool.only_for(found, log, "unknown")

    def test_csv_neutralizes_formula_characters_in_control_owner(self):
        for bad in ("=1+1", "+owner", "-owner", "@owner", " \t=owner", "\r+owner", "\n-owner", "=owner, a\nb"):
            with self.subTest(bad=bad):
                from_log = report([test(date="2025-11-01", control_owner=bad)], known={"A.5.1": KNOWN["A.5.1"]})
                from_record = report([], known={"A.5.1": {**KNOWN["A.5.1"], "owner": bad}})
                for found in (from_log, from_record):
                    rows = list(csv.reader(io.StringIO(tool.render_csv(found))))
                    owner_cell = rows[1][4]
                    self.assertNotEqual(tool.UNKNOWN_OWNER, owner_cell)
                    self.assertTrue(owner_cell.startswith("'"), owner_cell)
                    self.assertFalse(any(ch in owner_cell for ch in "\t\r\n"))

    def test_plan_has_every_test_once_before_its_due_date(self):
        known = {f"A.5.{number}": KNOWN["A.5.1"] for number in range(1, 13)}
        tests = [test(id="1", control="A.5.10", date="2025-10-01"), test(id="2", control="A.5.11", date="2026-01-20"),
                 test(id="3", control="A.5.12", date="2026-04-05"), test(id="4", control="A.5.9", date="2025-09-01")]
        plan = tool.make_plan(report(tests, known=known), 2)
        self.assertEqual({"month": "2026-12", "controls": ["A.5.9", "A.5.10"], "after_due": ["A.5.9", "A.5.10"]}, plan[0])
        months = {control: row["month"] for row in plan for control in row["controls"]}
        self.assertEqual((set(known), 12), (set(months), sum(len(row["controls"]) for row in plan)))
        self.assertEqual(("2027-01", "2027-03"), (months["A.5.11"], months["A.5.12"]))  # December is full
        self.assertTrue(all(len(row["controls"]) <= 2 for row in plan))
        self.assertEqual("2027-01", tool.add_months("2026-12", 1))
        self.assertEqual("2025-12", tool.add_months("2026-01", -1))
        # Tests that are all due in one month move forward, not behind the date.
        tests = [test(id=str(number), control=f"A.5.{number}", date="2026-05-10") for number in range(1, 6)]
        plan = tool.make_plan(report(tests, known={f"A.5.{number}": KNOWN["A.5.1"] for number in range(1, 6)}), 2)
        self.assertEqual([("2027-02", 1), ("2027-03", 2), ("2027-04", 2)], [(row["month"], len(row["controls"])) for row in plan])
        self.assertIn("## Plan", tool.render({**report(tests), "plan": plan}))


class HonestyTests(unittest.TestCase):
    def changes(self, change):
        old = {"data": "invented", "tests": {"T": test(), "GAP": test(id="GAP", tester=None)},
               "findings": {"F": dict(FINDING), "OLD": {**FINDING, "id": "OLD", "fixed_on": "2026-11-10", "retest": "R"}}, "not_applicable": []}
        new = copy.deepcopy(old)
        change(new)
        return [(row["kind"], row["id"], row["change"].split()[0]) for row in tool.changed_records(old, new)]

    def test_a_changed_or_deleted_entry_is_found(self):
        for change, expected in ((lambda log: log["tests"]["T"].update(result="failed"), ("test", "T", "result")),
                                 (lambda log: log["tests"]["T"].update(tested=True), ("test", "T", "tested")),
                                 (lambda log: log["tests"]["T"].update(note="x"), ("test", "T", "note")),
                                 (lambda log: log["tests"].pop("T"), ("test", "T", "was")),
                                 (lambda log: log["findings"].pop("F"), ("finding", "F", "was")),
                                 (lambda log: log["findings"]["F"].update(due="2027-12-01"), ("finding", "F", "due")),
                                 (lambda log: log["findings"]["F"].update(owner="other"), ("finding", "F", "owner")),
                                 (lambda log: log["findings"]["OLD"].update(fixed_on="2026-11-20"), ("finding", "OLD", "fixed_on")),
                                 (lambda log: log["findings"]["OLD"].update(retest=None), ("finding", "OLD", "retest")),
                                 (lambda log: log["tests"]["GAP"].update(tester="auditor"), ("test", "GAP", "tester")),
                                 (lambda log: log["not_applicable"].append({"control": "A.5.1"}), ("control", "A.5.1", "doesn't"))):
            with self.subTest(expected=expected):
                self.assertEqual([expected], self.changes(change))

    def test_normal_work_is_no_change(self):
        def work(log):
            log["tests"]["U"] = test(id="U")
            log["findings"]["G"] = dict(FINDING)
            log["findings"]["F"].update(fixed_on="2026-11-10", retest="U")
        self.assertEqual([], self.changes(work))

    def test_a_changed_or_deleted_exclusion_is_found(self):
        row = {"control": "A.5.1", "reason": "No office", "approved_by": "CISO"}
        old = {"data": "invented", "tests": {}, "findings": {}, "not_applicable": [row]}
        for rows, expected in (([row], []), ([], ["applies again"]), ([{**row, "reason": "Too much work"}], ['reason was "No office" and is now "Too much work"']),
                               ([{**row, "approved_by": "Me"}], ['approved_by was "CISO" and is now "Me"']),
                               ([{**row, "since": "2026-11-01"}], ['since was null and is now "2026-11-01"'])):
            self.assertEqual(expected, [found["change"] for found in tool.changed_records(old, {**old, "not_applicable": rows})])

    def test_a_damaged_exclusion_never_hides_a_change(self):
        row = {"control": "A.5.1", "reason": "No office", "approved_by": "CISO"}
        for rows in (None, {}, [row, row], [None], ["A.5.1"], [{"control": "A.5.1"}], [{**row, "note": "x"}], [{**row, "control": None}], [{**row, "control": ["A.5.1"]}]):
            with self.subTest(rows=rows), tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "log.json"
                path.write_text(json.dumps({"data": "invented", "tests": [], "findings": [], "not_applicable": rows}), encoding="utf-8")
                with self.assertRaisesRegex(tool.CannotRead, "not_applicable"):
                    tool.load_log(path)

    def test_a_change_needs_work_and_is_in_the_report(self):
        found = report([test()])
        self.assertFalse(tool.needs_work(found))
        self.assertNotIn("older log", tool.render(found))
        self.assertIn("Nobody changed", tool.render({**found, "changed_records": []}))
        found["changed_records"] = [{"kind": "test", "id": "T", "change": "was deleted"}]
        self.assertTrue(tool.needs_work(found))
        self.assertIn("| test | T | was deleted |", tool.render(found))
        with self.assertRaises(tool.CannotRead):
            tool.changed_records({"data": "real"}, {"data": "invented"})

    def test_the_same_evidence_for_three_controls_is_a_question(self):
        rows = [test(id=str(number), control=f"A.5.{number}", evidence=["b", "a"] if number % 2 else ["a", "b"]) for number in range(1, 4)]
        self.assertEqual([], report(rows[:2])["looks_copied"])
        self.assertEqual([], report([{**row, "control": "A.5.1"} for row in rows])["looks_copied"])
        found = report(rows)
        self.assertEqual([["1", "2", "3"]], [row["tests"] for row in found["looks_copied"]])
        self.assertIn("name the same evidence: 1, 2, 3", tool.render(found))

    def test_many_tests_on_one_day_are_a_question(self):
        rows = [test(id=str(number), tester="Auditor" if number % 2 else "auditor ") for number in range(11)]
        self.assertEqual([], report(rows[:10])["many_on_one_day"])
        self.assertEqual([{"tester": "auditor", "date": "2026-11-01", "tests": 11}], report(rows)["many_on_one_day"])
        self.assertIn("auditor recorded 11 tests on 2026-11-01", tool.render(report(rows)))


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name) / "evidence"
        self.folder.mkdir()
        (self.folder / "a.csv").write_text("rows")
        (self.folder.parent / "secret").write_text("rows")
        self.sum = hashlib.sha256(b"rows").hexdigest()

    def check(self, *evidence):
        return tool.evaluate({"data": "invented", "tests": {"T": test(evidence=list(evidence))}, "findings": {}, "not_applicable": []},
                             {"A.5.1": KNOWN["A.5.1"]}, AS_OF, self.folder)

    def test_unchanged_evidence_counts(self):
        for value in (self.sum, self.sum.upper()):
            found = self.check(f"a.csv#sha256={value}")
            self.assertEqual(([], []), (found["records_that_do_not_count"], found["evidence_without_checksum"]))

    def test_missing_or_changed_evidence_does_not_count(self):
        (self.folder / "reports").mkdir()
        (self.folder / "link").symlink_to(self.folder.parent / "secret")
        for entry, reason in ((f"b.csv#sha256={self.sum}", "missing"), ("b.csv", "missing"), (f"a.csv#sha256={'0' * 64}", "changed"),
                              ("a.csv#sha256=", "64 characters"), (f".#sha256={self.sum}", "must be a file"), ("reports", "must be a file"),
                              (f"../secret#sha256={self.sum}", "outside"), (f"link#sha256={self.sum}", "outside"),
                              (f"{self.folder.parent}/secret#sha256={self.sum}", "outside")):
            with self.subTest(entry=entry):
                found = self.check(f"a.csv#sha256={self.sum}", entry)
                self.assertEqual("no complete test", found["controls"][0]["state"])
                self.assertIn(reason, found["records_that_do_not_count"][0]["problems"][0])

    def test_evidence_that_nobody_can_check_is_named(self):
        found = self.check("a.csv", "https://tickets.example/1")
        self.assertEqual(["a.csv", "https://tickets.example/1"], [row["evidence"] for row in found["evidence_without_checksum"]])
        self.assertIn("## Evidence without a checksum", tool.render(found))
        self.assertIsNone(report([test()])["evidence_without_checksum"])


class DamagedLogTests(unittest.TestCase):
    def test_a_wrong_type_never_stops_the_report_with_a_python_error(self):
        """People edit the log by hand, so every field can hold anything."""
        good = {"tests": [test(result="failed", deviations=2), test(id="R", date="2026-11-20")], "findings": [{**FINDING, "fixed_on": "2026-11-10", "retest": "R"}],
                "not_applicable": [{"control": "A.5.2", "reason": "why", "approved_by": "CISO", "since": "2026-01-01"}]}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "log.json"
            for part, rows in good.items():
                for number, row in enumerate(rows):
                    for field in [*row, None]:
                        for junk in (None, 5, True, "", [], {}, [None], [["x"]], {"a": 1}, "A.5.1", "R"):
                            log = copy.deepcopy({"data": "invented", **good})
                            if field is None:
                                log[part][number] = junk
                            else:
                                log[part][number][field] = junk
                            path.write_text(json.dumps(log), encoding="utf-8")
                            with self.subTest(part=part, field=field, junk=junk):
                                try:
                                    loaded = tool.load_log(path)
                                    found = tool.evaluate(loaded, KNOWN, AS_OF, Path(folder))
                                    for text in (tool.render(found), tool.render_csv(found), tool.render(tool.only_for(found, loaded, "auditor"))):
                                        self.assertTrue(text)
                                    tool.make_plan(found, 1)
                                    tool.changed_records(loaded, loaded)
                                except tool.CannotRead as error:
                                    self.assertTrue(str(error))


class CommandTests(unittest.TestCase):
    EXAMPLE = LAB / "fixtures/example.json"

    def run_main(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = tool.main([str(arg) for arg in args])
        return code, out.getvalue(), err.getvalue()

    def test_the_published_report_is_current(self):
        code, out, _ = self.run_main(self.EXAMPLE, "--as-of", AS_OF)
        self.assertEqual(1, code)
        self.assertEqual((LAB / "reports/example.md").read_text(encoding="utf-8"), out)

    def test_every_option_reaches_the_report(self):
        plan = json.loads(self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--plan", "1", "--json")[1])["plan"]
        self.assertGreater(len(plan), 80)
        csv_text = self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--csv")[1]
        self.assertTrue(csv_text.startswith("kind,id,control"))
        test_rows = {row[2]: row for row in list(csv.reader(io.StringIO(csv_text)))[1:] if row[0] == "test"}
        self.assertEqual("identity manager", test_rows["A.5.16"][4])
        self.assertEqual("HR manager", test_rows["A.6.1"][4])
        self.assertEqual("unknown", test_rows["A.5.1"][4])
        self.assertTrue(all(row[4] for row in test_rows.values()))
        owner_csv = list(csv.reader(io.StringIO(self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--owner", "identity manager", "--csv")[1])))
        self.assertEqual([["test", "", "A.5.16", "Identity management", "identity manager", "overdue", "due on 2026-11-10", "invented"]], owner_csv[1:])
        self.assertIn("Nobody changed", self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--previous", self.EXAMPLE)[1])

    def test_report_on_real_data_names_its_log(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "log.json"
            path.write_text(json.dumps({"data": "real", "tests": [], "findings": []}), encoding="utf-8")
            made = json.loads(self.run_main(str(path), "--as-of", AS_OF, "--json")[1])["made"]
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), made["log_sha256"])
            self.assertIn(f"log.json {made['log_sha256'][:12]}", self.run_main(str(path), "--as-of", AS_OF)[1])
        self.assertIsNone(json.loads(self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--json")[1])["made"])

    def test_report_arrives_in_utf8_or_counts_as_an_error(self):
        with tempfile.TemporaryDirectory() as folder:
            log = json.loads(Path(self.EXAMPLE).read_text(encoding="utf-8"))
            log["findings"][1]["owner"] = "Jürgen <b>\x1b[31m"
            path = Path(folder) / "log.json"
            path.write_text(json.dumps(log), encoding="utf-8")
            command = [sys.executable, tool.__file__, str(path), "--as-of", str(AS_OF)]
            plain = {**os.environ, "LC_ALL": "C", "PYTHONUTF8": "0", "PYTHONCOERCECLOCALE": "0"}
            out = subprocess.run(command, env=plain, capture_output=True, check=False).stdout.decode("utf-8")  # noqa: S603 - runs only this repository's own code
            self.assertIn("Jürgen &lt;b> [31m", out)
            with open("/dev/full", "w", encoding="ascii") as full:
                result = subprocess.run(command, stdout=full, stderr=subprocess.PIPE, check=False)  # noqa: S603 - runs only this repository's own code
            self.assertEqual((2, b"Can't write the report: No space left on device\n"), (result.returncode, result.stderr))

    def test_the_report_covers_every_control(self):
        found = json.loads(self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--json")[1])
        self.assertEqual(93, len(found["controls"]))
        self.assertTrue(all(control["steps"] for control in tool.controls().values()))

    def test_controls_without_steps_fail_closed_in_step_validation(self):
        without_steps = tool.controls(with_steps=False)
        self.assertEqual(93, len(without_steps))
        self.assertTrue(all(control["steps"] is None for control in without_steps.values()))
        untested = test(control="A.8.13", steps=[])
        with self.assertRaisesRegex(tool.CannotRead, "no loaded test steps"):
            tool.test_problems(untested, without_steps, AS_OF)
        with self.assertRaisesRegex(tool.CannotRead, "no loaded test steps"):
            tool.evaluate({"data": "invented", "tests": {"T-1": untested}, "findings": {}, "not_applicable": []},
                          without_steps, AS_OF)

    def test_a_log_that_cannot_be_read_gives_no_report(self):
        good = json.loads(self.EXAMPLE.read_text(encoding="utf-8"))
        double, unnamed = copy.deepcopy(good), copy.deepcopy(good)
        double["tests"].append(double["tests"][0])
        del unnamed["findings"][0]["id"]
        for log in (double, unnamed, {**good, "data": "live"}, {**good, "tests": None}, {**good, "findings": ["x"]}, {**good, "not_applicable": {}}, [], {},
                    {key: value for key, value in good.items() if key != "findings"}):
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "log.json"
                path.write_text(json.dumps(log), encoding="utf-8")
                self.assertEqual((2, ""), self.run_main(path)[:2])
                path.write_text(json.dumps(good)[:-20], encoding="utf-8")
                self.assertEqual((2, ""), self.run_main(path)[:2])
        self.assertEqual(2, self.run_main("missing.json")[0])
        self.assertEqual(2, self.run_main(self.EXAMPLE, "--json", "--previous", "missing.json")[0])
        self.assertEqual(2, self.run_main(self.EXAMPLE, "--plan", "0")[0])
        self.assertEqual(2, self.run_main(self.EXAMPLE, "--evidence", "missing")[0])
        self.assertEqual(2, self.run_main(self.EXAMPLE, "--previous", "missing.json")[0])
        self.assertEqual(2, self.run_main(self.EXAMPLE, "--owner", "")[0])
        # These two forms leave out changed records, so they must not look like an answer.
        for form in (("--owner", "platform lead"), ("--csv",), ("--owner", "platform lead", "--json")):
            code, out, *_ = self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--previous", self.EXAMPLE, *form)
            self.assertEqual((2, ""), (code, out))
        self.assertEqual(2, self.run_main(self.EXAMPLE, "--as-of", "today")[0])


if __name__ == "__main__":
    unittest.main()
