"""Every Annex A control has a complete process record, and only a manual test can support a conclusion."""
from __future__ import annotations

import contextlib
import copy
import datetime as dt
import io
import json
from pathlib import Path
import tempfile
import unittest
import unittest.mock

from tools import control_records as cr

ROOT = Path(__file__).resolve().parents[1]
TODAY = dt.date(2027, 3, 1)
NOW = dt.datetime(2027, 3, 1, 12, tzinfo=dt.timezone.utc)
TEST = {"tester": "Internal auditor", "date": "2027-02-01", "evidence": ["Workpaper 1"], "data_source": "live",
        "result": "passed"}
ACTION = {"finding": "One restore failed", "owner": "IT Operations Manager", "due": "2027-04-01",
          "retest": "2027-05-01"}


class ControlRecords(unittest.TestCase):
    def setUp(self):
        self.data = cr.read_json(ROOT / cr.DATA)

    def record(self, control: str = "A.8.13") -> dict:
        return next(row for row in self.data["controls"] if row["control"] == control)

    def conclude(self, status: str, control: str = "A.8.13", **test) -> dict:
        record = self.record(control)
        record["conclusion"].update(status=status, test={**TEST, **test})
        return record

    def assert_error(self, text: str) -> None:
        errors = cr.check(ROOT, self.data, TODAY)
        self.assertEqual(len(errors), 1, errors)
        self.assertIn(text, errors[0])

    def assert_valid(self) -> None:
        self.assertEqual(cr.check(ROOT, self.data, TODAY), [])

    def test_published_records_and_page_are_valid(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(cr.main(["--check"]), 0)
        self.assertIn("93 control records", out.getvalue())

    def test_missing_duplicate_and_unknown_controls_fail(self):
        records = self.data["controls"]
        for changed in (records[1:], records + records[-1:], [*records[:-1], {**records[-1], "control": "A.8.35"}], None):
            with self.subTest(count=len(changed or [])):
                self.assertTrue(cr.check(ROOT, {"controls": changed}, TODAY))

    def test_every_record_states_what_the_script_leaves_open(self):
        for control in ("A.5.1", "A.8.13"):
            for value in ("", "  ", None):
                with self.subTest(control=control, value=value):
                    self.setUp()
                    self.record(control)["script"]["not_proven"] = value
                    self.assert_error("not_proven is empty")

    def test_records_match_the_sources(self):
        cases = {
            "the title differs": lambda r: r.update(title="Backups"),
            "isn't mapped to this control": lambda r: r.update(template="isms-templates/remote-working-policy.md"),
            "checks_now is empty": lambda r: r["script"].update(checks_now=None),
            "max_age_days must be": lambda r: r["manual"].update(max_age_days=366),
            "steps must be null or a list": lambda r: r["manual"].update(steps=[1, 99]),
            "doesn't exist": lambda r: r["manual"].update(test="isms-templates/missing.md#test-procedure"),
            "has no numbered test procedure": lambda r: r["manual"].update(test="portfolio/control-tests.md#nothing"),
            "must have exactly these fields": lambda r: r["script"].update(result="effective"),
        }
        for message, change in cases.items():
            with self.subTest(message):
                self.setUp()
                change(self.record())
                self.assert_error(message)

    def test_a_current_check_needs_a_traceability_entry(self):
        self.record("A.5.1")["script"]["checks_now"] = "Whether the policy exists"
        self.assert_error("checks_now needs an entry")

    def test_conclusions_with_a_complete_manual_test_pass(self):
        self.conclude("effective")
        self.assert_valid()
        self.conclude("not effective", result="failed")["follow_up"] = [ACTION]
        self.assert_valid()

    def test_conclusion_without_a_manual_test_fails(self):
        for status in ("effective", "not effective"):
            with self.subTest(status):
                self.setUp()
                record = self.record()
                record["conclusion"]["status"] = status
                record["follow_up"] = [ACTION]
                self.assert_error("needs a manual test record")

    def test_incomplete_old_or_invented_tests_fail(self):
        for message, change in {
            "has no tester": {"tester": " "},
            "has no evidence": {"evidence": []},
            "date that isn't in the future": {"date": "2027-03-02"},
            "manual test is out of date": {"date": "2026-02-28"},
            "only a test of a real system": {"data_source": "synthetic"},
            "result of the manual test must be": {"result": "pass"},
            "contradicts the test result": {"result": "failed"},
        }.items():
            with self.subTest(message):
                self.setUp()
                self.conclude("effective", **change)
                self.assert_error(message)

    def test_test_is_valid_on_its_last_day(self):
        self.conclude("effective", date="2026-03-01")
        self.assert_valid()

    def test_not_effective_needs_a_complete_follow_up(self):
        for follow_up, message in (([], "needs a follow-up action"), ([{**ACTION, "owner": ""}], "finding and an owner"),
                                   ([{**ACTION, "due": "soon"}], "valid due date"),
                                   ([{**ACTION, "retest": None}], "valid retest date")):
            with self.subTest(message):
                self.setUp()
                self.conclude("not effective", result="failed")["follow_up"] = follow_up
                self.assert_error(message)

    def test_needs_review_needs_a_reason_and_accepts_an_old_test(self):
        record = self.conclude("needs review", date="2025-01-01")
        self.assert_error("needs a reason")
        record["conclusion"]["reason"] = "The live check failed on 2027-02-10"
        self.assert_valid()

    def test_review_must_be_complete(self):
        record = self.conclude("effective")
        review = {"reviewer": "CISO", "date": "2027-02-20", "decision": "A restore test passed after the repair"}
        record["conclusion"]["review"] = {**review, "decision": ""}
        self.assert_error("the review needs")
        record["conclusion"]["review"] = review
        self.assert_valid()

    def findings(self, rows: list[dict], collected: str = "2027-03-01T03:00:00+00:00") -> list[str]:
        return cr.register_findings(ROOT, self.data, {"collected_at": collected, "controls": rows}, NOW)

    def test_register_reports_effective_controls_whose_live_check_does_not_pass(self):
        self.conclude("effective")
        self.assertEqual(self.findings([{"control": "A.8.13", "status": "pass"}]), [])
        for rows in ([{"control": "A.8.13", "status": "fail"}], [{"control": "A.8.13", "status": "stale"}], []):
            with self.subTest(rows=rows):
                self.assertEqual(len(self.findings(rows)), 1)
        self.assertEqual(len(self.findings([{"control": "A.8.13", "status": "pass"}], "2027-02-27T03:00:00+00:00")), 1)

    def test_register_never_changes_other_conclusions(self):
        self.assertEqual(self.findings([{"control": "A.8.13", "status": "fail"}]), [])
        self.conclude("effective", "A.8.3")  # its check uses invented data, so no live result exists
        before = copy.deepcopy(self.data)
        self.assertEqual(self.findings([]), [])
        self.assertEqual(self.data, before)

    def test_page_counts_and_groups_every_control_once(self):
        page = cr.render(self.data, cr.recorded_checks(ROOT))
        for control in cr.CONTROL_IDS:
            self.assertEqual(page.count(f"| **{control}** "), 1, control)
        self.assertNotIn("%", page)

    def test_command_reports_errors_and_lookups(self):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(cr.main(["--id", "A.8.13"]), 0)
        self.assertEqual(json.loads(out.getvalue())["recorded_checks"][0]["control_id"], "A.8.13")
        with contextlib.redirect_stderr(io.StringIO()) as err, tempfile.TemporaryDirectory() as folder:
            self.assertEqual(cr.main(["--id", "A.9.1"]), 2)
            broken = Path(folder) / "register.json"
            broken.write_text("{}", encoding="utf-8")
            self.assertEqual(cr.main(["--check-register", str(broken)]), 2)
            with unittest.mock.patch.object(cr, "render", return_value="old"):
                self.assertEqual(cr.main(["--check"]), 2)
        self.assertIn("out of date", err.getvalue())


if __name__ == "__main__":
    unittest.main()
