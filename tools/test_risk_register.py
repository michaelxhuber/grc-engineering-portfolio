"""Every example risk leads to a decision and to controls, and every Annex A control has a reason."""
from __future__ import annotations

import contextlib
import datetime as dt
import io
import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest
import unittest.mock

from tools import control_records as cr
from tools import risk_register as rr

ROOT = Path(__file__).resolve().parents[1]


class RiskRegister(unittest.TestCase):
    def setUp(self):
        self.data = cr.read_json(ROOT / cr.RISKS)

    def risk(self, risk_id: str = "EX-04") -> dict:
        return next(risk for risk in self.data["risks"] if risk["id"] == risk_id)

    def assert_error(self, text: str) -> None:
        errors = rr.check(ROOT, self.data)
        self.assertTrue(any(text in error for error in errors), errors)

    def run_main(self, *args: str) -> tuple[int, str, str]:
        with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as err:
            code = rr.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_published_register_and_pages_are_valid(self):
        self.assertEqual(rr.check(ROOT, self.data), [])
        code, out, err = self.run_main("--check")
        self.assertEqual((code, err), (0, ""))
        self.assertIn("16 example risks", out)

    def test_the_documents_state_the_right_number_of_risks(self):
        for path in ("README.md", "llms.txt", "portfolio/index.md"):
            with self.subTest(path=path):
                found = re.findall(r"(\d+) invented risks", (ROOT / path).read_text(encoding="utf-8"))
                self.assertEqual(found, [str(len(self.data["risks"]))])

    def test_every_decision_and_theme_has_an_example(self):
        self.assertEqual({risk["treatment"]["decision"] for risk in self.data["risks"]}, set(rr.DECISIONS))
        linked = {item["control"].rsplit(".", 1)[0] for risk in self.data["risks"] for item in risk["controls"]}
        self.assertEqual(linked, set(cr.THEMES))
        self.assertTrue(any(risk["compensating_control"] for risk in self.data["risks"]))

    def test_broken_links_between_risks_and_controls_fail(self):
        self.risk()["controls"][0]["control"] = "A.5.38"
        self.assert_error("EX-04: unknown control 'A.5.38'")
        self.setUp()
        self.risk()["controls"].append(self.risk()["controls"][0])
        self.assert_error("EX-04: a control is linked twice")
        self.setUp()
        self.data["other_reasons"][0]["control"] = "A.9.1"
        self.assert_error("unknown control 'A.9.1'")
        self.setUp()
        self.risk()["scenarios"] = ["RS-99"]
        self.assert_error("EX-04: scenarios must be")
        self.setUp()
        self.risk()["scenarios"].append(self.risk()["scenarios"][0])
        self.assert_error("EX-04: a scenario is listed twice")

    def test_a_treated_risk_without_a_control_fails(self):
        for risk_id in ("EX-04", "EX-09", "EX-16"):  # reduce, share, avoid
            with self.subTest(risk=risk_id):
                self.setUp()
                self.risk(risk_id)["controls"] = []
                self.assert_error(f"{risk_id}: a treated risk needs at least one Annex A control")

    def test_a_higher_or_unchanged_score_after_treatment_fails(self):
        self.risk("EX-14")["residual"]["impact"] = 5
        self.assert_error("EX-14: the residual likelihood, impact or score is higher")
        self.setUp()
        self.risk("EX-14")["residual"].update(likelihood=3, impact=4)
        self.assert_error("EX-14: a treated risk must end with a lower score")
        self.setUp()
        self.risk("EX-04")["residual"].update(likelihood=3, impact=4)
        self.assert_error("EX-04: the residual score 12 can't be accepted")
        self.setUp()
        self.assertEqual(10, self.data["criteria"]["treat_from"])  # the limit itself needs treatment too
        risk = self.risk("EX-04")
        risk["residual"].update(likelihood=2, impact=5)
        risk["controls"] = [control for control in risk["controls"] if control["lowers"] == "likelihood"]
        self.assert_error("EX-04: the residual score 10 can't be accepted")

    def test_controls_explain_exactly_what_changes(self):
        self.risk("EX-14")["controls"][0]["lowers"] = "impact"
        self.assert_error("EX-14: the likelihood falls, but no control lowers it")
        self.setUp()
        self.risk("EX-14")["residual"]["likelihood"] = 3
        self.assert_error("EX-14: a control lowers the likelihood, but the likelihood stays the same")
        self.setUp()
        self.risk("EX-14")["controls"][0]["how"] = " "
        self.assert_error("how is empty")

    def test_accepted_risks_stay_below_the_limit_and_need_a_reason(self):
        risk = self.risk("EX-15")
        for part in ("inherent", "residual"):
            risk[part].update(likelihood=5, impact=2)
        self.assert_error("EX-15: a score of 10 must be treated")
        for part in ("inherent", "residual"):
            risk[part].update(likelihood=3, impact=3)
        self.assertEqual(rr.check(ROOT, self.data), [])
        risk["residual"]["likelihood"] = 2
        self.assert_error("EX-15: an accepted risk keeps its score")
        self.setUp()
        self.risk("EX-15")["treatment"]["reason"] = ""
        self.assert_error("EX-15: treatment reason is empty")
        self.setUp()
        self.risk("EX-15")["controls"] = [{"control": "A.5.30", "lowers": "impact", "how": "Text"}]
        self.assert_error("EX-15: an accepted risk can't list controls")

    def test_acceptance_needs_the_right_roles_and_a_review_in_time(self):
        for roles in (["Facilities Manager"], ["COO", "CFO"], ["Facilities Manager", "Facilities Manager"], [], "COO"):
            with self.subTest(roles=roles):
                self.setUp()
                self.risk("EX-15")["accepted_by"] = roles
                self.assert_error("EX-15: accepted_by must list 2 different roles")
        for name in ("facilities manager", "Facilities Manager ", "Facilities  Manager", " COO"):
            with self.subTest(name=name):
                self.setUp()
                self.risk("EX-15")["accepted_by"] = ["Facilities Manager", name]
                self.assert_error("EX-15: accepted_by must list 2 different roles")
        for role in ("Intern", "coo", "HR Manager"):
            with self.subTest(role=role):
                self.setUp()
                self.risk("EX-15")["accepted_by"] = ["Facilities Manager", role]
                self.assert_error("EX-15: accepted_by needs the risk owner and one of: CEO, CFO, COO")
        self.setUp()
        self.risk("EX-03")["accepted_by"] = ["CFO", "HR Manager"]  # a manager can't sign for both roles
        self.assert_error("EX-03: accepted_by needs the risk owner and one of")
        for date in ("2027-06-02", "2026-12-01", "2027-02-30", None):
            with self.subTest(date=date):
                self.setUp()
                self.risk("EX-15")["next_review"] = date
                self.assert_error("EX-15: next_review must be a date within 6 months")
        self.setUp()
        self.risk("EX-15")["next_review"] = "2027-06-01"
        self.assertEqual(rr.check(ROOT, self.data), [])

    def test_a_compensating_control_must_be_complete(self):
        self.risk("EX-03")["compensating_control"]["limit"] = ""
        self.assert_error("EX-03: compensating_control limit is empty")
        self.setUp()
        self.risk("EX-03")["compensating_control"]["control"] = "A.8.13"
        self.assert_error("EX-03: compensating_control must name a control of this risk")

    def test_a_control_without_a_risk_or_valid_reason_fails(self):
        reasons = self.data["other_reasons"]
        self.data["other_reasons"] = [reason for reason in reasons if reason["control"] != "A.5.1"]
        self.assert_error("A.5.1: no risk and no other reason")
        for key, value, text in (("type", "other", "A.5.1: unknown reason 'other'"), ("justification", "", "is empty")):
            with self.subTest(key=key):
                self.setUp()
                self.data["other_reasons"][0][key] = value
                self.assert_error(text)

    def test_criteria_cover_every_score_once(self):
        for index, key, value in ((1, "from", 6), (3, "to", 24), (1, "to", 10), (0, "signers", None), (2, "signers", 2)):
            with self.subTest(index=index, key=key):
                self.setUp()
                self.data["criteria"]["levels"][index][key] = value
                self.assertTrue(rr.check(ROOT, self.data))
        for management in ([], None, ["COO", "coo"], ["COO "]):
            with self.subTest(management=management):
                self.setUp()
                self.data["criteria"]["management"] = management
                self.assert_error("management must list different roles")
        self.setUp()
        self.data["criteria"]["impact"].pop()
        self.assert_error("each of the 5 impact values")

    def test_unknown_schema_versions_fail(self):
        for value in (0, 2, True, 1.0, "1", None):
            with self.subTest(value=value):
                self.data["schema_version"] = value
                self.assert_error("schema_version must be 1")

    def test_real_or_malformed_registers_fail(self):
        self.data["invented"] = False
        self.assert_error("invented must be true")
        for changed in ([], None, {}, {**self.data, "risks": [None]}, {**self.data, "invented": True, "risks": []}):
            with self.subTest(changed=type(changed)):
                self.assertTrue(rr.check(ROOT, changed))
        self.setUp()
        for value in (0, 6, True, "3", None):
            with self.subTest(value=value):
                self.risk()["inherent"]["likelihood"] = value
                self.assert_error("inherent likelihood must be a number from 1 to 5")

    def test_every_control_links_to_its_risks_on_both_pages(self):
        linked = cr.applies_because(self.data)
        anchors = {cr.slug(h) for h in re.findall(r"^### (.+)$", (ROOT / rr.PAGE).read_text(encoding="utf-8"), re.M)}
        for page, pattern in ((cr.SOA, r"^\| {} \|.*$"), (cr.PAGE, r"^\| \*\*{}\*\* .*$")):
            text = (ROOT / page).read_text(encoding="utf-8")
            for control in cr.CONTROL_IDS:
                rows = re.findall(pattern.format(re.escape(control)), text, re.M)
                self.assertEqual(len(rows), 1, (page, control))
                found = re.findall(r"\[(EX-\d+)\]\(risk-register\.md#([^)]+)\)", rows[0])
                self.assertEqual([risk for risk, _ in found], [risk["id"] for risk in linked[control]["risks"]])
                self.assertLessEqual({anchor for _, anchor in found}, anchors)
                for reason in linked[control]["other"]:
                    self.assertIn(cr.REASON_TYPES[reason["type"]][0], rows[0])

    @contextlib.contextmanager
    def copy_of_the_repository(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for path in ("portfolio", "isms-templates"):
                shutil.copytree(ROOT / path, root / path)
            shutil.copy(ROOT / cr.TRACEABILITY, root)
            yield root

    def test_neither_tool_writes_a_page_from_invalid_data(self):
        def conclude(data):
            data["controls"][0]["conclusion"]["status"] = "effective"

        def raise_risk(data):
            data["risks"][0]["residual"].update(likelihood=5, impact=5)

        for path, change, error in ((cr.DATA, conclude, '"effective" needs a manual test record'),
                                    (cr.RISKS, raise_risk, "EX-01: the residual likelihood")):
            with self.copy_of_the_repository() as root:
                data = cr.read_json(root / path)
                change(data)
                (root / path).write_text(json.dumps(data), encoding="utf-8")
                pages = {page: (root / page).read_text(encoding="utf-8") for page in (rr.PAGE, cr.SOA, cr.PAGE)}
                for tool in (rr, cr):
                    for mode in ("--update", "--check"):
                        with (self.subTest(path=path, tool=tool.__name__, mode=mode),
                              unittest.mock.patch.object(tool, "ROOT", root),
                              contextlib.redirect_stderr(io.StringIO()) as err):
                            self.assertEqual(tool.main([mode]), 2)
                            self.assertIn(error, err.getvalue())
                self.assertEqual(pages, {page: (root / page).read_text(encoding="utf-8") for page in pages})

    def test_the_walkthrough_compares_the_score_with_the_limit(self):
        records = {record["control"]: record for record in cr.read_json(ROOT / cr.DATA)["controls"]}
        risk = self.risk(self.data["walkthrough"]["risk"])
        for likelihood, impact, text in ((4, 5, "20 is above that limit."), (2, 5, "10 reaches that limit."),
                                         (2, 4, "8 is below that limit, but the company treats the risk anyway.")):
            with self.subTest(score=likelihood * impact):
                risk["inherent"].update(likelihood=likelihood, impact=impact)
                self.assertIn(text, rr.render(self.data, records))

    def test_update_repairs_pages_and_keeps_the_statement_of_applicability(self):
        with self.copy_of_the_repository() as root:
            soa = root / cr.SOA
            before = soa.read_text(encoding="utf-8")
            soa.write_text(before.replace("Risk [EX-04]", "Risk [EX-01]"), encoding="utf-8")
            with unittest.mock.patch.object(rr, "ROOT", root):
                self.assertEqual(self.run_main("--check")[0], 2)
                self.assertEqual(self.run_main("--update")[0], 0)
                self.assertEqual(self.run_main("--check")[0], 0)
            self.assertEqual(soa.read_text(encoding="utf-8"), before)

    def test_a_changed_statement_of_applicability_fails(self):
        text = (ROOT / cr.SOA).read_text(encoding="utf-8")
        row = next(line for line in text.splitlines() if line.startswith("| A.8.13 |"))
        header = f"{rr.SOA_HEADER} {rr.SOA_COLUMN} |"
        cases = {"missing row": (text.replace(row + "\n", ""), "Missing: ['A.8.13']"),
                 "row twice": (text.replace(row, f"{row}\n{row}"), "Listed twice: ['A.8.13']"),
                 "changed header": (text.replace(header, header.replace("Status", "State"), 1), "Missing: ['A.5.1',"),
                 "row with another format": (text.replace("| A.8.13 |", "|A.8.13 |"), "not a complete control row"),
                 "extra text after the row": (text.replace(row, f"{row} Extra"), "not a complete control row"),
                 "extra column without a closing pipe": (text.replace(row, f"{row} Extra | More"), "not a complete"),
                 "text below the table": (text.replace(row, f"{row}\nExtra"), "not a complete control row"),
                 "missing delimiter": (text.replace("|---" * 6 + "|\n", "", 1), "the line below the table header"),
                 "short delimiter": (text.replace("|---" * 6 + "|", "|---" * 5 + "|", 1), "must have 6 columns"),
                 "missing column": (text.replace("| A.8.13 | Information backup |", "| A.8.13 |"), "has 5 columns"),
                 "extra column": (text.replace("| A.8.13 |", "| A.8.13 | Extra |"), "has 7 columns"),
                 "unknown control": (text.replace("| A.8.13 |", "| A.8.35 |"), "unknown control 'A.8.35'")}
        for name, (changed, error) in cases.items():
            with self.subTest(case=name):
                self.assertNotEqual(changed, text)
                with self.assertRaises(ValueError) as caught:
                    rr.soa_page(changed, self.data)
                self.assertIn(error, str(caught.exception))
        self.assertEqual(rr.soa_page(text, self.data), text)

    def test_a_statement_of_applicability_without_the_column_gets_it(self):
        text = (ROOT / cr.SOA).read_text(encoding="utf-8")
        plain = text.replace(f" {rr.SOA_COLUMN} |", "").replace("|---" * 6 + "|", "|---" * 5 + "|")
        plain = re.sub(r"^(\| A\..*\|) [^|]* \|$", r"\1", plain, flags=re.M)
        self.assertNotEqual(plain, text)
        self.assertEqual(rr.soa_page(plain, self.data), text)

    def test_lookup_reads_in_both_directions(self):
        code, out, _ = self.run_main("--id", "EX-04")
        self.assertEqual(code, 0)
        self.assertIn("A.8.13", [item["control"] for item in json.loads(out)["controls"]])
        code, out, _ = self.run_main("--id", "A.8.13")
        self.assertEqual([risk["id"] for risk in json.loads(out)["risks"]], ["EX-04"])
        self.assertEqual(self.run_main("--id", "EX-99")[0], 2)

    def test_add_months_handles_short_months_and_year_ends(self):
        for start, months, end in (("2026-12-01", 12, "2027-12-01"), ("2026-08-31", 6, "2027-02-28"),
                                   ("2026-06-15", 6, "2026-12-15"), ("2026-11-30", 1, "2026-12-30")):
            self.assertEqual(rr.add_months(dt.date.fromisoformat(start), months), dt.date.fromisoformat(end))


if __name__ == "__main__":
    unittest.main()
