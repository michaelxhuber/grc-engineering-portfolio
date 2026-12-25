"""The overview never looks better than its inputs. All inputs here are invented."""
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
sys.path[:0] = [str(LAB), str(LAB.parent / "export-checks")]

import check_exports  # noqa: E402
import control_status as tool  # noqa: E402

AS_OF = dt.date(2026, 12, 1)
REGISTER = LAB / "fixtures/evidence-register.json"
LOG = LAB.parent / "manual-tests/fixtures/example.json"
EXPORTS = check_exports.evaluate(LAB.parent / "export-checks/fixtures/example",
                                 check_exports.load_rules(LAB.parent / "export-checks/rules.json"), AS_OF)


class OverviewTests(unittest.TestCase):
    def setUp(self) -> None:
        self.register = json.loads(REGISTER.read_text(encoding="utf-8"))
        self.exports = copy.deepcopy(EXPORTS)
        self.log = tool.manual_tests.load_log(LOG)

    def view(self, *sources: str) -> dict[str, dict]:
        chosen = {name: getattr(self, name) if name in sources else None for name in ("register", "exports", "log")}
        self.report = tool.evaluate(**chosen, as_of=AS_OF, invented_register=True)
        return {row["control"]: row for row in self.report["controls"]}

    def why(self, control: str, *sources: str) -> str:
        return "\n".join(self.view(*sources)[control]["why"])

    def row(self, control: str) -> dict:
        return next(row for row in self.register["controls"] if row["control"] == control)

    def test_the_published_page_is_current(self) -> None:
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()) as out:
            path = Path(folder) / "export-checks.json"
            path.write_text(json.dumps(self.exports, indent=2) + "\n", encoding="utf-8")
            tool.main(["--register", str(REGISTER), "--exports", str(path), "--tests", str(LOG), "--as-of", "2026-12-01"])
        self.assertEqual((LAB / "reports/example.md").read_text(encoding="utf-8"), out.getvalue())

    def test_every_control_has_one_row(self) -> None:
        for sources in (("register",), ("exports",), ("log",), ("register", "exports", "log")):
            self.assertEqual(93, len(self.view(*sources)))

    def test_a_passed_script_never_finishes_a_control(self) -> None:
        self.assertIn("no test log", self.why("A.8.17", "register"))
        self.assertEqual("no complete manual test", self.why("A.8.17", "register", "log"))

    def test_nothing_to_do_needs_both_the_script_and_the_manual_test(self) -> None:
        test = next(test for test in self.log["tests"].values() if test["control"] == "A.6.1")
        steps = sorted(tool.manual_tests.controls()["A.8.17"]["steps"])
        self.log["tests"]["NEW"] = {**test, "id": "NEW", "control": "A.8.17", "steps": steps, "date": "2026-11-01"}
        self.assertFalse(self.view("register", "exports", "log")["A.8.17"]["needs_attention"])
        self.assertIn("## Nothing to do now\n\n- A.8.17 Clock synchronization\n", tool.render(self.report))
        for status, level in (("fail", 1), ("stale", 2)):
            self.row("A.8.17")["status"] = status
            self.assertEqual(level, self.view("register", "log")["A.8.17"]["level"])

    def test_old_or_missing_results_are_named(self) -> None:
        self.register["controls"].remove(self.row("A.8.17"))
        self.assertIn("no result of the server check", self.why("A.8.17", "register"))
        for when, old in (("2026-11-30T00:00:00Z", False), ("2026-11-29T23:59:00Z", True)):
            self.register["collected_at"] = when
            for row in self.register["controls"]:
                row["evidence_time"] = when
            self.assertEqual(old, "is old" in self.why("A.8.16", "register"), when)
        for when, old in (("2026-11-24", False), ("2026-11-23", True)):  # a new report on old lists is old
            self.exports["lists"][-1]["exported_on"] = when
            self.assertEqual(old, "is old" in self.why("A.6.5", "exports"), when)

    def test_a_report_needs_the_day_of_every_list(self) -> None:
        good = self.exports["lists"]
        for lists in (None, {}, [], [None], good + ["x"], [{**good[0], "exported_on": None}], [{**good[0], "exported_on": "2026-12-02"}], [{**good[0], "exported_on": "soon"}]):
            with self.subTest(lists=str(lists)[:60]), self.assertRaisesRegex(tool.CannotUse, "needs its lists"):
                self.exports["lists"] = lists
                self.view("exports")
        # Nothing was read when every rule ended with an error.
        errors = [{**row, "status": "error", "findings": [], "accepted": [], "error": "x"} for row in self.exports["results"]]
        self.exports.update(lists=[], results=errors)
        self.assertEqual(93, len(self.view("exports")))
        for junk in (None, 5, [], {}):
            self.exports["results"] = [junk]
            with self.assertRaises(tool.CannotUse):
                self.view("exports")

    def test_a_report_with_a_changed_rule_is_never_better(self) -> None:
        results = self.exports["results"]
        failed = next(row for row in results if row["status"] == "fail")
        passed = {**failed, "findings": [], "status": "pass"}
        accepted = {**next(row for row in results if row.get("accepted")), "findings": []}
        for label, rows in {"twice": [*results, passed], "two rules": [{**failed, "evidence_ids": ["A.6.5.leaver-accounts", "A.8.11.masked-values"]}],
                            "passed with findings": [{**failed, "status": "pass"}], "error with findings": [{**failed, "status": "error"}],
                            "accepted with open ones": [{**failed, "status": "accepted"}], "passed with accepted ones": [{**accepted, "status": "pass"}],
                            "not tested with accepted ones": [{**accepted, "status": "not tested"}]}.items():
            with self.subTest(label), self.assertRaisesRegex(tool.CannotUse, "a rule twice|two rules|don't fit|unclear"):
                self.exports["results"] = rows
                self.view("exports")

    def test_a_control_that_a_rule_leaves_out_is_named(self) -> None:
        self.exports["results"] = copy.deepcopy(EXPORTS["results"])
        row = next(row for row in self.exports["results"] if len(row["evidence_ids"]) > 1)
        gone = row["evidence_ids"].pop()
        control, rule = ".".join(gone.split(".")[:3]), ".".join(gone.split(".")[3:])
        self.assertIn(f"leaves out this control for the rule {rule}", self.why(control, "exports"))

    def test_the_four_numbers_add_up_to_all_controls(self) -> None:
        self.log["not_applicable"] = [{"control": control, "reason": "No office", "approved_by": "CISO"} for control in ("A.6.5", "A.7.6")]
        view = self.view("register", "exports", "log")
        self.assertTrue(view["A.6.5"]["needs_attention"])  # its lists have findings, although it doesn't apply
        table = tool.render(self.report).split("| What | Controls |")[1].split("\n\n")[0]
        self.assertEqual(93, sum(int(line.split("|")[2]) for line in table.splitlines()[2:]))

    def test_evidence_from_after_the_run_is_refused(self) -> None:
        for when, fine in (("2026-12-01T03:50:00Z", True), ("2026-12-01T03:51:00Z", False), ("2030-01-01T00:00:00Z", False)):
            self.row("A.8.17")["evidence_time"] = when
            with self.subTest(when), contextlib.nullcontext() if fine else self.assertRaisesRegex(tool.CannotUse, "not later than the register"):
                self.view("register")

    def test_questions_of_the_manual_tests_are_on_the_page(self) -> None:
        test = next(iter(self.log["tests"].values()))
        for number, control in enumerate(("A.5.1", "A.5.2", "A.5.3")):
            self.log["tests"][f"C{number}"] = {**test, "id": f"C{number}", "control": control, "evidence": ["same"]}
        self.view("log")
        self.assertIn("name the same evidence: C0, C1, C2", "\n".join(self.report["questions"]))
        self.assertIn("## Worth a question", tool.render(self.report))

    def test_a_whole_source_that_is_missing_stands_at_every_control_it_checks(self) -> None:
        test = next(test for test in self.log["tests"].values() if test["control"] == "A.6.1")
        for control in ("A.8.17", "A.7.9"):  # one with a server check, one with exported lists
            steps = sorted(tool.manual_tests.controls()[control]["steps"])
            self.log["tests"][control] = {**test, "id": control, "control": control, "steps": steps, "date": "2026-11-01"}
        view = self.view("log")
        self.assertEqual([tool.NO_REGISTER], view["A.8.17"]["why"])
        self.assertIn(tool.NO_EXPORTS, view["A.7.9"]["why"])
        self.assertTrue(view["A.8.17"]["needs_attention"] and view["A.7.9"]["needs_attention"])

    def test_a_passed_server_check_counts_only_as_long_as_its_evidence(self) -> None:
        for control in ("A.8.17", "A.8.32"):  # one hour and 30 days
            self.assertFalse([why for why in self.view("register")[control]["why"] if "counted only until" in why])
        next_day = tool.evaluate(self.register, None, None, AS_OF + tool.dt.timedelta(days=1), invented_register=True)
        why = {row["control"]: "\n".join(row["why"]) for row in next_day["controls"]}
        self.assertIn("the evidence of the server check of 2026-12-01 counted only until 2026-12-01", why["A.8.17"])
        self.assertNotIn("counted only until", why["A.8.32"])
        for change in ({"evidence_time": None}, {"evidence_time": "2026-12-01"}, {"freshness_window_hours": "24"}, {"freshness_window_hours": 1e300}):
            with self.subTest(change), self.assertRaisesRegex(tool.CannotUse, "for the passed check of A.8.17"):
                self.setUp()
                self.row("A.8.17").update(change)
                self.view("register")

    def test_every_problem_of_an_exported_list_is_named(self) -> None:
        self.assertIn("LT-103 still assigned", self.why("A.5.11", "exports"))
        row = next(row for row in self.exports["results"] if "A.5.11.leaver-devices" in row["evidence_ids"])
        row["findings"] = [{"id": f"LT-{number}", "reason": "is late"} for number in range(5)]
        self.assertIn("; and 2 more", self.why("A.5.11", "exports"))
        row.update(status="error", error="devices: cut off", findings=[])
        self.assertIn("not tested, devices: cut off", self.why("A.5.11", "exports"))
        self.assertIn("LT-103 hasn't reported", self.view("exports")["A.7.9"]["accepted"][0])
        self.assertIn("## Accepted for now", tool.render(self.report))

    def test_rule_or_report_that_disappears_is_named(self) -> None:
        self.exports["results"] = [row for row in self.exports["results"] if "A.5.13.labels" not in row["evidence_ids"]]
        self.assertIn("nobody ran the rule labels", self.why("A.5.13", "exports"))
        self.assertIn("nobody ran:** labels", tool.render(self.report))
        for control, row in self.view("register", "log").items():
            self.assertEqual(control in set().union(*tool.export_rules().values()), tool.NO_EXPORTS in row["why"], control)

    def test_passed_check_stands_beside_a_finding(self) -> None:
        row = self.view("register", "exports", "log")["A.8.13"]
        self.assertEqual(1, row["level"])
        self.assertTrue(row["passed"][0].startswith("server check of 2026-12-01 passed: "))

    def test_control_that_does_not_apply_has_no_gaps_but_keeps_failures(self) -> None:
        self.log["not_applicable"] = [{"control": "A.7.13", "reason": "No own equipment", "approved_by": "CISO"}]
        row = next(row for row in self.exports["results"] if "A.7.13.maintenance" in row["evidence_ids"])
        self.assertIn("GEN-1", self.view("exports", "log")["A.7.13"]["why"][0])
        row.update(status="error", error="no list", findings=[])
        self.assertEqual([], self.view("exports", "log")["A.7.13"]["why"])

    def test_an_open_finding_stays_when_its_control_does_not_apply(self) -> None:
        for finding_id, control in [(row["id"], row["control"]) for row in tool.manual_tests.evaluate(self.log, tool.manual_tests.controls(), AS_OF)["findings"]
                                    if row["state"] != "closed"]:
            with self.subTest(finding_id):
                self.log["not_applicable"] = [{"control": control, "reason": "No longer used", "approved_by": "CISO", "since": str(AS_OF)}]
                self.assertIn(finding_id, " ".join(self.view("log")[control]["why"]))

    def test_register_with_an_unknown_kind_of_data_is_refused(self) -> None:
        for kind in ("synthetic", "", None, []):
            with self.subTest(kind), self.assertRaisesRegex(tool.CannotUse, "real or invented"):
                tool.evaluate({**self.register, "data": kind}, None, None, AS_OF)

    def test_marked_example_register_counts_as_invented(self) -> None:
        self.register["data"] = "invented"
        with self.assertRaisesRegex(tool.CannotUse, "invented data"):
            tool.evaluate(self.register, None, {**self.log, "data": "real"}, AS_OF)

    def test_page_names_its_files(self) -> None:
        self.exports["lists"][0]["exported_on"] = "2026-11-28"
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "lists.json"
            path.write_text(json.dumps(self.exports), encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()) as out:
                tool.main(["--exports", str(path), "--as-of", "2026-12-01"])
            digest = tool.hashlib.sha256(path.read_bytes()).hexdigest()[:12]
        self.assertIn(f"| exports | lists.json | 2026-12-01, oldest list from 2026-11-28 | `{digest}` |", out.getvalue())

    def test_an_exception_that_ended_after_the_report_is_a_finding_again(self) -> None:
        kept = next(row for row in self.exports["results"] if row.get("accepted"))["accepted"][0]
        yesterday = (AS_OF - tool.dt.timedelta(days=1)).isoformat()
        for until, accepted in ((AS_OF.isoformat(), 1), (yesterday, 0)):
            with self.subTest(until):
                kept["until"] = until
                row = self.view("exports")["A.7.9"]
                self.assertEqual(accepted, len(row["accepted"]))
                self.assertEqual(not accepted, any(f"accepted only until {until}" in why for why in row["why"]))
        for until in (None, "soon", 5):
            kept["until"] = until
            with self.assertRaisesRegex(tool.CannotUse, "without a valid end date"):
                self.view("exports")

    def test_every_open_item_of_the_manual_tests_is_named(self) -> None:
        view = self.view("log")
        text = json.dumps(view)
        for name in ("F-02", "F-03", "MT-08", "MT-09", "MT-10", "MT-11"):
            self.assertIn(name, text)
        self.assertNotIn("F-01", text)
        self.assertEqual(1, view["A.8.13"]["level"])
        # An older failed test without a finding stays visible after a later test passed.
        failed = self.log["tests"]["MT-10"]
        self.log["tests"]["LATER"] = {**failed, "id": "LATER", "date": "2026-11-30", "result": "passed", "deviations": 0}
        self.assertIn("MT-10 failed, and nobody", self.why(failed["control"], "log"))

    def test_an_entry_without_a_known_control_does_not_disappear(self) -> None:
        self.log["tests"]["MT-09"]["control"] = "A.9.9"
        self.log["findings"]["F-02"]["test"] = "nothing"
        self.view("log")
        self.assertEqual(2, len(self.report["entries_without_control"]))
        self.assertIn("## Entries without a known control", tool.render(self.report))

    def test_a_control_that_does_not_apply_is_shown(self) -> None:
        self.log["not_applicable"] = [{"control": "A.7.8", "reason": "No own site", "approved_by": "CISO"}]
        self.assertFalse(self.view("log")["A.7.8"]["needs_attention"])
        self.assertIn("| No own site |", tool.render(self.report))

    def test_invented_data_is_never_mixed_with_real_results(self) -> None:
        for change in ({"exports": {**self.exports, "data": "real"}}, {"log": {**self.log, "data": "real"}}, {"register": {**self.register, "data": "real"}, "invented_register": False}):
            with self.subTest(change=list(change)), self.assertRaisesRegex(tool.CannotUse, "can't be mixed"):
                tool.evaluate(**{"register": self.register, "exports": self.exports, "log": self.log, "invented_register": True, **change}, as_of=AS_OF)

    def test_a_register_must_say_what_it_is(self) -> None:
        for change in ({}, {"data": None}, {"data": "example"}, {"data": ""}):
            register = {key: value for key, value in self.register.items() if key != "data"} | change
            with self.subTest(change), self.assertRaisesRegex(tool.CannotUse, "whether it is real or invented"):
                tool.evaluate(register, None, None, AS_OF)

    def test_unclear_input_gives_no_overview(self) -> None:
        controls, results = self.register["controls"], self.exports["results"]
        failed = next(row for row in results if row["status"] == "fail")
        for name, change in (("register", {"controls": []}), ("register", {"controls": controls + controls[:1]}), ("register", {"collected_at": None}),
                             ("register", {"collected_at": "2026-12-01T03:35:00"}), ("register", {"collected_at": "2026-12-02T03:35:00Z"}),
                             ("register", {"controls": [{**controls[0], "status": "ok"}]}), ("register", {"controls": [{**controls[0], "control": "A.9.9"}]}),
                             ("register", {"controls": [{"control": "A.5.7"}]}), ("exports", {"results": []}), ("exports", {"as_of": "2026-12-02"}),
                             ("exports", {"data": None}), ("exports", {"results": [{**failed, "status": "good"}]}),
                             ("exports", {"results": [{**failed, "findings": []}]}), ("exports", {"results": [{**failed, "evidence_ids": ["A.9.9.x"]}]})):
            with self.subTest(name=name, change=str(change)[:60]), self.assertRaises(tool.CannotUse):
                self.setUp()
                getattr(self, name).update(change)
                self.view(name)
        with self.assertRaisesRegex(tool.CannotUse, "at least one"):
            self.view()

    def test_a_wrong_type_never_ends_in_a_python_error(self) -> None:
        for name, key in (("register", "controls"), ("exports", "results")):
            source = getattr(self, name)
            failed = next(row for row in source[key] if row["status"] == "fail")
            for field in [*failed, None]:
                for junk in (None, 5, True, "", [], {}, [None], [["x"]], {"a": 1}, "fail"):
                    changed = {**source, key: [junk if field is None else {**failed, field: junk}]}
                    with self.subTest(source=name, field=field, junk=junk):
                        try:
                            setattr(self, name, changed)
                            self.view(name)
                            self.assertTrue(tool.render(self.report))
                        except tool.CannotUse as error:
                            self.assertTrue(str(error))
            for extra in ({"rules_left_out": 5}, {"rules_left_out": None}, {"as_of": 5}, {"collected_at": 5}, {"data": []}):
                with self.subTest(source=name, extra=extra):
                    try:
                        setattr(self, name, {**source, **extra})
                        self.view(name)
                    except tool.CannotUse as error:
                        self.assertTrue(str(error))

    def test_the_page_hides_empty_parts_and_marks_real_data(self) -> None:
        self.view("register")
        page = tool.render(self.report)
        for part in ("Accepted for now", "Nothing to do now\n\n", "## Then", "don't apply\n", "**Confidential.**"):
            self.assertNotIn(part, page)
        self.assertIn("**Not included:** exported lists, manual tests.", page)
        self.assertIn("**Confidential.**", tool.render({**self.report, "data": "real"}))
        self.view("register", "exports", "log")
        self.assertNotIn("Not included", tool.render(self.report))

    def test_text_from_an_input_cannot_change_the_page(self) -> None:
        self.row("A.8.17").update(status="fail", detail="a|b <script>\nc")
        self.view("register")
        self.assertIn("a\\|b &lt;script> c", tool.render(self.report))

    def test_command(self) -> None:
        def run(*args: object) -> int:
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                return tool.main([str(arg) for arg in args])
        self.assertEqual(1, run("--register", REGISTER, "--as-of", AS_OF, "--invented-register", "--tests", LOG, "--json"))
        self.assertEqual(2, run("--register", REGISTER, "--as-of", "today"))
        self.assertEqual(1, run("--register", REGISTER, "--as-of", AS_OF, "--tests", LOG))
        with tempfile.TemporaryDirectory() as folder:
            for content in ("", "null", "[]", "{", "{}"):
                path = Path(folder) / "input.json"
                path.write_text(content, encoding="utf-8")
                for option in ("--register", "--exports", "--tests"):
                    self.assertEqual(2, run(option, path, "--as-of", AS_OF), (option, content))


if __name__ == "__main__":
    unittest.main()
