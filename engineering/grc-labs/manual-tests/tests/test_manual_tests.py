"""What is due, which records count, and when a finding is closed. All records here are invented."""
from __future__ import annotations

import contextlib
import copy
import datetime as dt
import io
import json
import sys
import tempfile
import unittest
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


def report(tests, findings=(), known=None, as_of=AS_OF):
    log = {"data": "invented", "tests": {row["id"]: row for row in tests}, "findings": {row["id"]: row for row in findings}}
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


class FindingTests(unittest.TestCase):
    FAILED = test(result="failed", deviations=2)
    RETEST = test(id="R", date="2026-11-20")
    FIXED = {**FINDING, "fixed_on": "2026-11-10"}
    CLOSED = {**FIXED, "retest": "R"}

    def state(self, finding, retest=None, failed=None, as_of=AS_OF):
        return report([failed or self.FAILED, retest or self.RETEST], [finding], KNOWN, as_of)["findings"][0]["state"]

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
        for changes in ({"finding": ""}, {"owner": None}, {"due": "soon"}, {"retest_due": None}, {"test": "X"}, {"test": "R"}, {"test": []},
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

    def test_the_report_covers_every_control(self):
        found = json.loads(self.run_main(self.EXAMPLE, "--as-of", AS_OF, "--json")[1])
        self.assertEqual(93, len(found["controls"]))
        self.assertTrue(all(control["steps"] for control in tool.controls().values()))

    def test_a_log_that_cannot_be_read_gives_no_report(self):
        good = json.loads(self.EXAMPLE.read_text(encoding="utf-8"))
        double, unnamed = copy.deepcopy(good), copy.deepcopy(good)
        double["tests"].append(double["tests"][0])
        del unnamed["findings"][0]["id"]
        for log in (double, unnamed, {**good, "data": "live"}, {**good, "tests": None}, {**good, "findings": ["x"]}, [], {},
                    {key: value for key, value in good.items() if key != "findings"}):
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "log.json"
                path.write_text(json.dumps(log), encoding="utf-8")
                self.assertEqual((2, ""), self.run_main(path)[:2])
                path.write_text(json.dumps(good)[:-20], encoding="utf-8")
                self.assertEqual((2, ""), self.run_main(path)[:2])
        self.assertEqual(2, self.run_main("missing.json")[0])
        self.assertEqual(2, self.run_main(self.EXAMPLE, "--as-of", "today")[0])


if __name__ == "__main__":
    unittest.main()
