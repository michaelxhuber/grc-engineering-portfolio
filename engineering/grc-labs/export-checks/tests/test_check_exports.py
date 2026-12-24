"""Each rule passes on clean lists, names each problem, and never passes on a list that it can't trust."""
from __future__ import annotations

import contextlib
import csv
import datetime as dt
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
ROOT = LAB.parents[2]
sys.path.insert(0, str(LAB))

import check_exports as tool  # noqa: E402

EXAMPLE = LAB / "fixtures" / "example"
AS_OF = dt.date(2026, 12, 1)
RULES = tool.load_rules(LAB / "rules.json")
# What each rule compares on lists without a problem.
CLEAN = {
    "accounts": {"acc-03": {"status": "disabled", "disabled_on": "2026-11-14"},
                 "acc-04-admin": {"disabled_on": "2026-10-31"}, "acc-99": {"person_id": "P-01"}},
    "devices": {"LT-103": {"status": "returned", "returned_on": "2026-11-20"}},
    "badges": {"B-04": {"status": "blocked", "blocked_on": "2026-11-02"}},
    "badge_log": {"B-04": {"badge_id": "B-01", "person_id": "P-01"}},
    "role_assignments": {"P-02": {"role": "read reports"}},
}


class ExportChecksTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name) / "exports"
        shutil.copytree(EXAMPLE, self.folder)
        for name, changes in CLEAN.items():
            for key, values in changes.items():
                self.change(name, key, **values)

    def manifest(self, **lists: dict | None) -> None:
        path = self.folder / "manifest.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        for name, values in lists.items():
            if values is None:
                del data["lists"][name]
            else:
                data["lists"][name].update(values)
        path.write_text(json.dumps(data), encoding="utf-8")

    def table(self, name: str) -> tuple[list[str], list[dict]]:
        with (self.folder / f"{name}.csv").open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            return list(reader.fieldnames), list(reader)

    def write(self, name: str, columns: list[str], rows: list[dict]) -> None:
        with (self.folder / f"{name}.csv").open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, columns)
            writer.writeheader()
            writer.writerows(rows)
        self.manifest(**{name: {"rows": len(rows)}})

    def change(self, name: str, key: str, **values: str) -> None:
        columns, rows = self.table(name)
        hits = [row for row in rows if key in row.values()]
        self.assertTrue(hits, key)
        for row in hits:
            row.update(values)
        self.write(name, columns, rows)

    def add(self, name: str, *cells: str) -> None:
        columns, rows = self.table(name)
        self.write(name, columns, [*rows, dict(zip(columns, cells, strict=True))])

    def result(self, evidence_id: str) -> dict:
        report = tool.evaluate(self.folder, RULES, AS_OF)
        return next(row for row in report["results"] if evidence_id in row["evidence_ids"])

    def found(self, evidence_id: str) -> dict[str, str]:
        row = self.result(evidence_id)
        self.assertIsNone(row["error"])
        self.assertEqual("fail" if row["findings"] else "pass", row["status"])
        return {item["id"]: item["reason"] for item in row["findings"]}

    def refused(self, evidence_id: str, reason: str) -> None:
        row = self.result(evidence_id)
        self.assertEqual("error", row["status"])
        self.assertIn(reason, row["error"])

    def test_clean_lists_pass_every_rule(self) -> None:
        report = tool.evaluate(self.folder, RULES, AS_OF)
        self.assertEqual({"pass"}, {row["status"] for row in report["results"]}, report)
        self.assertTrue(all(row["cases"] for row in report["results"]))
        self.assertEqual(0, tool.exit_code(report))

    def test_published_report_matches_the_example(self) -> None:
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = tool.main([str(EXAMPLE), "--as-of", "2026-12-01"])
        self.assertEqual(1, code)
        self.assertEqual((LAB / "reports" / "example.md").read_text(encoding="utf-8"), out.getvalue())

    def test_account_of_a_leaver_is_found(self) -> None:
        for evidence_id in ("A.6.5.leaver-accounts", "A.5.18.leaver-accounts"):
            self.assertEqual({}, self.found(evidence_id))
        # P-05 left on 30 November. One day is allowed, so the account isn't due on 1 December.
        self.change("people", "P-05", last_day="2026-11-29")
        self.assertIn("still active 2 days", self.found("A.6.5.leaver-accounts")["acc-05"])
        self.change("accounts", "acc-04-admin", disabled_on="2026-11-01")
        self.assertIn("disabled 2 days", self.found("A.5.18.leaver-accounts")["acc-04-admin"])

    def test_late_closing_is_reported_for_a_year(self) -> None:
        for left, closed, expected in (("2025-11-20", "2025-12-01", True), ("2025-11-20", "2025-11-30", False)):
            with self.subTest(closed=closed):
                self.change("people", "P-04", last_day=left)
                for account in ("acc-04", "acc-04-admin"):
                    self.change("accounts", account, disabled_on=closed)
                self.assertEqual(expected, "acc-04" in self.found("A.6.5.leaver-accounts"))

    def test_open_item_without_a_known_person_is_found(self) -> None:
        self.add("accounts", "acc-98", "P-98", "active", "")
        self.add("accounts", "acc-97", "", "active", "")
        self.add("accounts", "acc-96", "P-96", "disabled", "2026-01-01")
        self.assertEqual({"acc-97", "acc-98"}, set(self.found("A.6.5.leaver-accounts")))

    def test_device_of_a_leaver_is_found(self) -> None:
        self.assertEqual({}, self.found("A.5.11.leaver-devices"))
        for left, expected in (("2026-11-24", False), ("2026-11-23", True)):
            with self.subTest(left=left):
                self.change("people", "P-05", last_day=left)
                self.assertEqual(expected, "LT-105" in self.found("A.5.11.leaver-devices"))

    def test_badge_of_a_leaver_is_found(self) -> None:
        self.assertEqual({}, self.found("A.7.2.leaver-badges"))
        for left, expected in (("2026-11-28", False), ("2026-11-27", True)):
            with self.subTest(left=left):
                self.change("people", "P-05", last_day=left)
                self.assertEqual(expected, "B-05" in self.found("A.7.2.leaver-badges"))

    def test_badge_used_after_the_last_day_is_found(self) -> None:
        self.assertEqual({}, self.found("A.7.2.badge-use-after-leaving"))
        self.add("badge_log", "2026-11-14", "B-03", "P-03", "main")
        self.add("badge_log", "2026-11-15", "B-03", "P-03", "main")
        self.add("badge_log", "2026-11-15", "B-77", "P-77", "main")
        found = self.found("A.7.2.badge-use-after-leaving")
        self.assertEqual({"B-03", "B-77"}, set(found))
        self.assertIn("(2 entries)", found["B-03"])

    def test_forbidden_role_pair_is_found(self) -> None:
        self.assertEqual({}, self.found("A.5.3.role-conflicts"))
        self.add("role_assignments", "P-02", "approve payment")
        self.add("role_assignments", "P-02", "create payment")
        self.add("role_assignments", "P-55", "read reports")
        found = self.found("A.5.3.role-conflicts")
        self.assertEqual({"P-02", "P-55"}, set(found))
        self.assertEqual("holds both approve payment and create payment", found["P-02"])

    def test_misspelled_role_is_refused(self) -> None:
        for name, column in (("role_conflicts", "role_a"), ("role_assignments", "role")):
            for wrong in ("Create payment", "create payment ", "create paymnt", ""):
                with self.subTest(list=name, wrong=wrong):
                    columns, rows = self.table(name)
                    self.write(name, columns, [*rows[:-1], {**rows[-1], column: wrong}])
                    self.refused("A.5.3.role-conflicts", "isn't in the catalogue")
                    self.write(name, columns, rows)

    def test_entry_that_exists_twice_is_refused(self) -> None:
        # Two spellings of one entry could hide a match, for example a role that no forbidden pair names.
        for name, evidence_id, cells in (("roles", "A.5.3.role-conflicts", ("Create payment",)),
                                         ("people", "A.5.3.role-conflicts", ("p-02", "")),
                                         ("accounts", "A.6.5.leaver-accounts", ("ACC-01", "P-01", "active", "")),
                                         ("devices", "A.5.11.leaver-devices", ("lt-101", "P-01", "assigned", "")),
                                         ("badges", "A.7.2.leaver-badges", ("b-01", "P-01", "active", ""))):
            with self.subTest(list=name):
                columns, rows = self.table(name)
                self.add(name, *cells)
                self.refused(evidence_id, "exists twice")
                self.write(name, columns, rows)

    def test_unusual_id_or_role_is_refused_in_every_list(self) -> None:
        for name, column, evidence_id in (("people", "person_id", "A.5.3.role-conflicts"),
                                          ("devices", "person_id", "A.5.11.leaver-devices"),
                                          ("badge_log", "badge_id", "A.7.2.badge-use-after-leaving"),
                                          ("badge_log", "person_id", "A.7.2.badge-use-after-leaving"),
                                          ("roles", "role", "A.5.3.role-conflicts"),
                                          ("role_assignments", "person_id", "A.5.3.role-conflicts")):
            for wrong in ("P-01 ", "a|b", "line\nbreak"):
                with self.subTest(list=name, column=column, wrong=wrong):
                    columns, rows = self.table(name)
                    self.write(name, columns, [*rows[:-1], {**rows[-1], column: wrong}])
                    self.refused(evidence_id, "unusual characters")
                    self.write(name, columns, rows)

    def test_untrusted_list_is_refused(self) -> None:
        original = (self.folder / "accounts.csv").read_bytes()
        text = original.decode()
        cases = {
            "cut off": (text.rsplit("acc-99", 1)[0], "may be cut off"),
            "empty": ("", "must exist exactly once"),
            "only a header": (text.splitlines()[0] + "\n", "may be cut off"),
            "semicolons": (text.replace(",", ";"), "must exist exactly once"),
            "column twice": (text.replace("disabled_on", "status", 1), "must exist exactly once"),
            "row too short": (text.replace("acc-01,P-01,active,", "acc-01,P-01,active"), "fewer cells"),
            "open quote": (text.replace("acc-99", '"acc-99'), "can't read"),
            "not UTF-8": (original.replace(b"acc-99", b"acc-\xff"), "can't read"),
            "account twice": (text.replace("acc-99", "ACC-01"), "exists twice"),
            "outer space": (text.replace("acc-99", " acc-99"), "outer spaces"),
            "Markdown in an ID": (text.replace("acc-99", "acc|99"), "unusual characters"),
            "space in a person ID": (text.replace("acc-03,P-03", "acc-03,P-03 "), "outer spaces"),
            "unknown status": (text.replace("acc-01,P-01,active", "acc-01,P-01,Active"), "unknown status"),
            "disabled without a date": (text.replace("acc-01,P-01,active,", "acc-01,P-01,disabled,"), "needs disabled_on"),
            "active with a date": (text.replace("acc-01,P-01,active,", "acc-01,P-01,active,2026-11-01"), "needs disabled_on"),
            "date after the export": (text.replace("2026-11-14", "2026-12-02"), "after the export"),
            "other date format": (text.replace("2026-11-14", "14.11.2026"), "must be a date"),
            "impossible date": (text.replace("2026-11-14", "2026-11-31"), "must be a date"),
        }
        for label, (content, reason) in cases.items():
            with self.subTest(case=label):
                data = content.encode() if isinstance(content, str) else content
                self.assertNotEqual(original, data)
                (self.folder / "accounts.csv").write_bytes(data)
                self.refused("A.6.5.leaver-accounts", reason)
                self.assertEqual("pass", self.result("A.7.2.leaver-badges")["status"])
        (self.folder / "accounts.csv").unlink()
        self.refused("A.6.5.leaver-accounts", "can't read")

    def test_untrusted_manifest_entry_is_refused(self) -> None:
        path = self.folder / "manifest.json"
        original = path.read_text(encoding="utf-8")
        for values, reason in (
            ({"rows": 0}, "rows must be"), ({"rows": True}, "rows must be"), ({"rows": "9"}, "rows must be"),
            ({"exported_on": "2026-12-02"}, "in the future"), ({"exported_on": "2026-11-23"}, "older than 7 days"),
            ({"exported_on": None}, "must be a date"), ({"file": "../exports/accounts.csv"}, "same folder"),
            ({"file": 5}, "file must be text"),
            ({"note": "x"}, "needs file"), (None, "has no list"),
        ):
            with self.subTest(values=values):
                self.manifest(accounts=values)
                self.refused("A.6.5.leaver-accounts", reason)
                path.write_text(original, encoding="utf-8")

    def test_whole_folder_with_an_unknown_manifest_is_refused(self) -> None:
        path = self.folder / "manifest.json"
        original = json.loads(path.read_text(encoding="utf-8"))
        for change in ({"schema_version": 2}, {"data": "production"}, {"lists": []}, {"extra": 1}):
            with self.subTest(change=change):
                path.write_text(json.dumps({**original, **change}), encoding="utf-8")
                with self.assertRaises(tool.CannotTest):
                    tool.evaluate(self.folder, RULES, AS_OF)

    def test_first_and_last_allowed_days_are_accepted(self) -> None:
        self.manifest(accounts={"exported_on": "2026-11-24"}, badge_log={"from": "2026-11-02"})
        self.assertEqual({}, self.found("A.6.5.leaver-accounts"))
        self.change("accounts", "acc-03", disabled_on="2026-11-24")
        self.assertIn("acc-03", self.found("A.6.5.leaver-accounts"))
        self.add("badge_log", "2026-12-01", "B-01", "P-01", "main")
        self.assertEqual({}, self.found("A.7.2.badge-use-after-leaving"))
        columns, rows = self.table("badge_log")
        self.write("badge_log", columns, [row for row in rows if row["used_on"] == "2026-12-01"])
        self.manifest(badge_log={"from": "2026-12-01"})
        self.assertEqual({}, self.found("A.7.2.badge-use-after-leaving"))

    def test_leaver_counts_only_if_the_log_goes_past_the_last_day(self) -> None:
        for person in ("P-03", "P-04"):
            self.change("people", person, last_day="")
        self.assertEqual("pass", self.result("A.7.2.badge-use-after-leaving")["status"])
        self.change("people", "P-05", last_day="2026-12-01")
        self.assertEqual("not tested", self.result("A.7.2.badge-use-after-leaving")["status"])

    def test_role_that_excludes_itself_is_refused(self) -> None:
        self.add("role_conflicts", "read reports", "read reports", "")
        self.refused("A.5.3.role-conflicts", "can't exclude itself")

    def test_people_list_must_be_complete_and_current(self) -> None:
        self.manifest(people={"exported_on": "2026-11-30"})
        self.refused("A.6.5.leaver-accounts", "older than the list")
        self.manifest(people={"exported_on": "2026-12-01"})
        self.add("people", "p-03", "")
        self.refused("A.6.5.leaver-accounts", "exists twice")

    def test_log_must_cover_its_period(self) -> None:
        for start, reason in ((None, "must be a date"), ("2026-12-02", "starts after"), ("2026-11-10", "outside the period")):
            with self.subTest(start=start):
                self.manifest(badge_log={"from": start})
                self.refused("A.7.2.badge-use-after-leaving", reason)

    def test_no_leaver_is_not_a_pass(self) -> None:
        columns, rows = self.table("people")
        self.write("people", columns, [{**row, "last_day": ""} for row in rows])
        report = tool.evaluate(self.folder, RULES, AS_OF)
        self.assertEqual({"not tested": 4, "pass": 1}, {
            status: sum(row["status"] == status for row in report["results"]) for status in ("not tested", "pass")})
        self.assertEqual(2, tool.exit_code(report))

    def test_exit_code_puts_missing_answers_first(self) -> None:
        for statuses, expected in ((["pass"], 0), (["pass", "fail"], 1), (["fail", "error"], 2), ([], 2)):
            self.assertEqual(expected, tool.exit_code({"results": [{"status": status} for status in statuses]}))

    def test_other_columns_stay_out_of_the_report(self) -> None:
        columns, rows = self.table("people")
        self.write("people", [*columns, "name"], [{**row, "name": "Example Name"} for row in rows])
        self.change("people", "P-05", last_day="2026-11-01")
        report = tool.evaluate(self.folder, RULES, AS_OF)
        self.assertEqual(1, tool.exit_code(report))
        self.assertNotIn("Example Name", json.dumps(report) + tool.render(report))

    def test_weak_rules_file_is_refused(self) -> None:
        original = json.loads((LAB / "rules.json").read_text(encoding="utf-8"))
        path = self.folder / "rules.json"
        for change in ({"not_proven": ""}, {"grace_days": -1}, {"grace_days": True}, {"grace_days": 9999}, {"late_within_days": 0}, {"open": " "}, {"closed": ""}, {"type": "other"},
                       {"closed": "active"}, {"controls": []}, {"controls": ["A.9.1"]}, {"id": "role-conflicts"},
                       {"extra": 1}):
            with self.subTest(change=change):
                rules = json.loads(json.dumps(original))
                rules["rules"][0].update(change)
                path.write_text(json.dumps(rules), encoding="utf-8")
                with self.assertRaises(tool.CannotTest):
                    tool.load_rules(path)
        for rules in ({**original, "rules": []}, {**original, "max_export_age_days": 400}, [], {**original, "schema_version": 2}):
            path.write_text(json.dumps(rules), encoding="utf-8")
            with self.assertRaises(tool.CannotTest):
                tool.load_rules(path)

    def test_command_reports_unreadable_input(self) -> None:
        for args in ([str(self.folder / "missing")], [str(self.folder), "--as-of", "yesterday"], [str(self.folder)]):
            with self.subTest(args=args[1:]), contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(2, tool.main(args))

    def test_every_rule_is_recorded_as_synthetic(self) -> None:
        rows = [row for row in json.loads((ROOT / "traceability.json").read_text(encoding="utf-8"))["mappings"]
                if "/export-checks/" in row["implementation"]]
        self.assertEqual({(control, f"{control}.{rule['id']}", rule["type"])
                          for rule in RULES["rules"] for control in rule["controls"]},
                         {(row["control_id"], row["evidence_id"], row["implementation"].rsplit(":", 1)[1]) for row in rows})
        self.assertEqual({"synthetic"}, {row["data_source"] for row in rows})


if __name__ == "__main__":
    unittest.main()
