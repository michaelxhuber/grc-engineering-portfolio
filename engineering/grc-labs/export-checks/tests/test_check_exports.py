"""Each rule passes on clean lists, names each problem, and never passes on a list that it can't trust."""
from __future__ import annotations

import contextlib
import csv
import datetime as dt
import hashlib
import io
import json
import re
import shutil
import subprocess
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
    "devices": {"LT-103": {"person_id": "P-02"}},
    "badges": {"B-04": {"status": "blocked", "blocked_on": "2026-11-02"}},
    "badge_log": {"B-04": {"badge_id": "B-01", "person_id": "P-01"}},
    "role_assignments": {"P-02": {"role": "read reports"}},
    "documents": {"DOC-4": {"label": "internal"}},
    "discovered": {"cam-unknown": {"asset_id": "srv-old-1"}},
    "transfer_services": {"file-share": {"anonymous_sharing": "off"}, "partner-sftp-web": {"lowest_tls": "1.3"}},
    "events": {"EV-3": {"assessed_at": "2026-11-20T13:00Z"}, "EV-4": {"assessed_at": "2026-11-28T09:00Z"}},
    "incidents": {"INC-2": {"contained_at": "2026-11-12T09:00Z", "reviewed_at": "2026-11-28T10:00Z"}},
    "incident_actions": {"ACT-3": {"due_on": "2026-12-01"}},
    "training": {"P-02": {"completed_on": "2025-12-01"}},
    "remote_access": {"acc-02": {"mfa": "yes"}, "acc-06": {"managed_device_only": "yes"}},
    "sensors": {"DOOR-1": {"status": "online", "last_data_on": "2026-12-01"}, "WATER-1": {"alarm_tested_on": "2026-06-02"}},
    "managed_devices": {"LT-102": {"os_version": "ExampleOS 14.1"}, "LT-103": {"last_check_in": "2026-11-17"},
                        "LT-105": {"encrypted": "yes", "lock_after_minutes": "10", "removable_media": "encrypted"}},
    "power_supplies": {"UPS-2": {"battery_percent": "80", "last_test_on": "2026-09-02", "last_test_result": "passed"}},
    "maintenance": {"GEN-1": {"next_due_on": "2026-12-01"}},
    "erasure_certificates": {"SN-1009": {"serial_number": "SN-1002"}},
    "critical_services": {"login": {"healthy_instances": "2"}},
    "connection_tests": {"guest/server:22": {"result": "blocked"}},
    "allowed_paths": {"office/printer:631": {"path": "office/server:443"}},
    "web_filter_tests": {"LT-102": {"result": "blocked"}, "LT-105": {"tested_on": "2026-10-31"}},
    "supplier_changes": {"CHG-2": {"reviewed_by": "own staff"}, "CHG-3": {"tests": "passed"}},
    "audit_accounts": {"audit-3": {"access": "read", "audit_ends_on": "2026-12-01"}},
    "stored_records": {"REC-2": {"created_on": "2024-12-01"}, "REC-3": {"created_on": "2026-06-04"}},
    "masked_customers": {"M-2": {"phone": "555-0192"}},
    "test_customers": {"T-2": {"email": "test2@test.example"}},
}
# Entries that the example leaves out of a list on purpose.
MISSING = {"training": [("P-06", "2026-03-10"), ("P-07", "2026-03-10")],
           "sensors": [("CAM-2", "camera", "online", "2026-11-30", "")],
           "managed_devices": [("LT-106", "laptop", "ExampleOS 14.2", "yes", "1", "blocked", "2026-12-01")]}
# One change for each thing that a rule asks for: evidence ID, list, entry, column, value and part of the reason.
BROKEN = [
    ("A.5.9.unknown-assets", "discovered", "srv-old-1", "asset_id", "cam-9", "not in the inventory"),
    ("A.5.13.labels", "documents", "DOC-1", "label", "", "no label"),
    ("A.5.14.transfer-settings", "transfer_services", "file-share", "lowest_tls", "1.1", "without TLS 1.2"),
    ("A.5.14.transfer-settings", "transfer_services", "file-share", "anonymous_sharing", "on", "without a login"),
    ("A.5.25.triage-time", "events", "EV-1", "assessed_at", "2026-11-05T12:01Z", "after 5 hours, and the limit is 4"),
    ("A.5.25.triage-time", "events", "EV-2", "assessed_at", "", "still empty after the limit of 24 hours"),
    ("A.5.26.response-time", "incidents", "INC-1", "contained_at", "2026-11-06T10:31Z", "the limit is 24"),
    ("A.5.27.incident-review", "incidents", "INC-1", "reviewed_at", "", "still empty"),
    ("A.5.27.incident-actions", "incident_actions", "ACT-2", "due_on", "2026-11-30", "overdue"),
    ("A.5.27.incident-actions", "incident_actions", "ACT-2", "due_on", "", "overdue"),
    ("A.6.3.training", "training", "P-01", "completed_on", "2025-11-30", "no training"),
    ("A.6.3.training", "training", "P-01", "completed_on", "", "no training"),
    ("A.6.7.remote-access", "remote_access", "acc-01", "mfa", "no", "without MFA"),
    ("A.6.7.remote-access", "remote_access", "acc-01", "managed_device_only", "no", "any device"),
    ("A.7.4.cameras-and-doors", "sensors", "CAM-1", "status", "offline", "offline"),
    ("A.7.4.cameras-and-doors", "sensors", "CAM-1", "last_data_on", "2026-11-29", "no data"),
    ("A.7.5.environment-sensors", "sensors", "TEMP-1", "status", "offline", "offline"),
    ("A.7.5.environment-sensors", "sensors", "TEMP-1", "last_data_on", "", "no data"),
    ("A.7.5.environment-sensors", "sensors", "TEMP-1", "alarm_tested_on", "2025-11-30", "no alarm test"),
    ("A.7.7.screen-lock", "managed_devices", "LT-101", "lock_after_minutes", "0", "no screen lock"),
    ("A.7.7.screen-lock", "managed_devices", "LT-101", "lock_after_minutes", "11", "more than 10"),
    ("A.7.9.portable-devices", "managed_devices", "LT-101", "encrypted", "no", "encrypted"),
    ("A.7.9.portable-devices", "managed_devices", "LT-101", "last_check_in", "2026-11-16", "14 days"),
    ("A.7.10.removable-media", "managed_devices", "LT-101", "removable_media", "allowed", "removable media"),
    ("A.7.11.power-supplies", "power_supplies", "UPS-1", "battery_percent", "79", "80%"),
    ("A.7.11.power-supplies", "power_supplies", "UPS-1", "last_test_on", "2026-09-01", "90 days"),
    ("A.7.11.power-supplies", "power_supplies", "UPS-1", "last_test_result", "failed", "failed"),
    ("A.7.13.maintenance", "maintenance", "AC-1", "next_due_on", "2026-11-30", "overdue"),
    ("A.7.14.erasure-certificates", "erasure_certificates", "SN-1001", "serial_number", "SN-7", "no erasure certificate"),
    ("A.8.1.managed-devices", "managed_devices", "LT-101", "os_version", "ExampleOS 13", "supported"),
    ("A.8.1.managed-devices", "managed_devices", "LT-101", "last_check_in", "", "14 days"),
    ("A.8.14.second-instance", "critical_services", "shop", "healthy_instances", "1", "two healthy"),
    ("A.8.22.network-paths", "connection_tests", "guest/server:22", "result", "connected", "isn't allowed"),
    ("A.8.22.network-paths", "connection_tests", "office/server:443", "result", "blocked", "didn't work"),
    ("A.8.23.web-filter", "web_filter_tests", "LT-101", "result", "opened", "opened"),
    ("A.8.23.web-filter", "web_filter_tests", "LT-101", "tested_on", "2026-10-30", "31 days"),
    ("A.8.30.supplier-changes", "supplier_changes", "CHG-1", "reviewed_by", "supplier", "own staff"),
    ("A.8.30.supplier-changes", "supplier_changes", "CHG-1", "tests", "not run", "passed tests"),
    ("A.8.34.audit-accounts", "audit_accounts", "audit-2", "access", "write", "change data"),
    ("A.8.34.audit-accounts", "audit_accounts", "audit-2", "audit_ends_on", "", "no end date"),
]


class ExportChecksTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name) / "exports"
        shutil.copytree(EXAMPLE, self.folder)
        for name, changes in CLEAN.items():
            for key, values in changes.items():
                self.change(name, key, **values)
        for name, rows in MISSING.items():
            for row in rows:
                self.add(name, *row)
        columns, rows = self.table("allowed_paths")
        self.write("allowed_paths", columns, rows[:1])
        columns, rows = self.table("environment_resources")
        self.write("environment_resources", columns, [row for row in rows if row != {
            "resource_id": "net-10", "kind": "network", "environment": "test"}])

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

    def test_last_day_at_date_max_is_never_due(self) -> None:
        self.change("people", "P-05", last_day="9999-12-31")
        self.assertEqual({}, self.found("A.6.5.leaver-accounts"))

    def test_timing_deadline_beyond_date_max_is_never_due(self) -> None:
        self.manifest(events={"from": "9999-12-30", "exported_on": "9999-12-31"})
        for key in ("EV-1", "EV-2", "EV-3", "EV-4"):
            self.change("events", key, reported_at="9999-12-31T23:00Z", assessed_at="")
        report = tool.evaluate(self.folder, RULES, dt.date.max, ["triage-time"])
        self.assertEqual(0, tool.exit_code(report), report)
        self.assertEqual("pass", report["results"][0]["status"])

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
                self.refused(evidence_id, "exist twice")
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
            "empty": ("", "accounts.csv is empty"),
            "only a header": (text.splitlines()[0] + "\n", "may be cut off"),
            "semicolons only in the first line": (text.replace(",", ";", 3), "cells, but the header has 4"),
            "tabs": (text.replace(",", "\t"), "must exist exactly once"),
            "renamed column": (text.replace("account_id", "Konto", 1), "account_id. The file has in line 1: 'Konto', 'person_id'"),
            "no column names": (text.split("\n", 1)[1], "Line 1 doesn't look like column names"),
            "column twice": (text.replace("disabled_on", "status", 1), "must exist exactly once"),
            "row too short": (text.replace("acc-01,P-01,active,", "acc-01,P-01,active"), "cells, but the header has 4"),
            "open quote": (text.replace("acc-99", '"acc-99'), "can't read"),
            "not UTF-8": (original.replace(b"acc-99", b"acc-\xff"), "it isn't UTF-8"),
            "account twice": (text.replace("acc-99", "ACC-01"), "exist twice"),
            "outer space": (text.replace("acc-99", " acc-99"), "outer spaces"),
            "Markdown in an ID": (text.replace("acc-99", "acc|99"), "unusual characters"),
            "space in a person ID": (text.replace("acc-03,P-03", "acc-03,P-03 "), "outer spaces"),
            "unknown status": (text.replace("acc-01,P-01,active", "acc-01,P-01,Active"),
                               "acc-01 has an unknown value in status: 'Active'. Accepted: active, disabled"),
            "empty status": (text.replace("acc-01,P-01,active", "acc-01,P-01,"), "status: an empty cell"),
            "address as first line": (text.replace("account_id", "a@b.example", 1).replace("disabled_on", "x", 1), "doesn't look like column names"),
            "status with a line break": (text.replace("acc-01,P-01,active", 'acc-01,P-01,"a\nb"'), "a value with unusual characters"),
            "disabled without a date": (text.replace("acc-01,P-01,active,", "acc-01,P-01,disabled,"), "needs disabled_on"),
            "active with a date": (text.replace("acc-01,P-01,active,", "acc-01,P-01,active,2026-11-01"), "needs disabled_on"),
            "date after the export": (text.replace("2026-11-14", "2026-12-02"), "after the export"),
            "other date format": (text.replace("2026-11-14", "14.11.2026"), "acc-03 must be a date such as 2026-12-01"),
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

    def test_list_saved_by_excel_gives_the_same_result(self) -> None:
        self.add("accounts", "acc-03-old", "P-03", "active", "")
        expected = self.found("A.6.5.leaver-accounts")
        path = self.folder / "accounts.csv"
        text = path.read_text(encoding="utf-8")
        for label, content in {"byte order mark": "\ufeff" + text, "line ends": text.replace("\n", "\r\n"),
                               "semicolons": text.replace(",", ";"), "empty rows": text + "\n,,,\n,,,\n",
                               "all": ("\ufeff" + text + ",,,\n").replace(",", ";").replace("\n", "\r\n")}.items():
            with self.subTest(label):
                path.write_bytes(content.encode())
                self.assertEqual(expected, self.found("A.6.5.leaver-accounts"))
        self.assertIn("acc-03-old", expected)
        header, *rows = text.splitlines()  # a semicolon in a header with commas separates nothing
        path.write_text("\n".join([f"{header},note;more", *(f"{row}," for row in rows)]) + "\n", encoding="utf-8")
        self.assertEqual(expected, self.found("A.6.5.leaver-accounts"))

    def test_an_empty_row_never_hides_a_missing_one(self) -> None:
        path = self.folder / "accounts.csv"
        path.write_text(path.read_text(encoding="utf-8").rsplit("acc-99", 1)[0] + ",,,\n", encoding="utf-8")
        self.refused("A.6.5.leaver-accounts", "may be cut off")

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
        self.refused("A.6.5.leaver-accounts", "exist twice")

    def test_log_must_cover_its_period(self) -> None:
        for start, reason in ((None, "must be a date"), ("2026-12-02", "starts after"), ("2026-11-10", "outside the period")):
            with self.subTest(start=start):
                self.manifest(badge_log={"from": start})
                self.refused("A.7.2.badge-use-after-leaving", reason)

    def test_no_leaver_is_not_a_pass(self) -> None:
        columns, rows = self.table("people")
        self.write("people", columns, [{**row, "last_day": ""} for row in rows])
        for person in ("P-04", "P-05"):
            self.add("training", person, "2026-03-10")
        report = tool.evaluate(self.folder, RULES, AS_OF)
        self.assertEqual({"not tested": 4, "pass": len(RULES["rules"]) - 4}, {
            status: sum(row["status"] == status for row in report["results"]) for status in ("not tested", "pass")})
        self.assertEqual(2, tool.exit_code(report))

    def test_every_requirement_of_every_row_rule_can_fail(self) -> None:
        for evidence_id, name, entry, column, value, reason in BROKEN:
            with self.subTest(evidence_id=evidence_id, column=column, value=value):
                before = self.table(name)
                self.assertEqual({}, self.found(evidence_id))
                columns, rows = before
                self.write(name, columns, [{**row, column: value} if entry in row.values() else row for row in rows])
                self.assertIn(reason, " ".join(self.found(evidence_id).values()))
                self.write(name, *before)
        for rule in RULES["rules"]:
            if rule["type"] == "row_values":
                tried = [row[3] for row in BROKEN if row[0] == f"{rule['controls'][0]}.{rule['id']}"]
                self.assertEqual(set(tried), {item["column"] for item in rule["require"]}, rule["id"])

    def test_entry_that_a_list_leaves_out_is_found(self) -> None:
        for evidence_id, name, entry in (("A.6.3.training", "training", "P-07"), ("A.7.4.cameras-and-doors", "sensors", "CAM-1"),
                                         ("A.7.5.environment-sensors", "sensors", "SMOKE-1"),
                                         ("A.7.7.screen-lock", "managed_devices", "LT-101"),
                                         ("A.7.10.removable-media", "managed_devices", "LT-101"),
                                         ("A.8.1.managed-devices", "managed_devices", "LT-101"),
                                         ("A.8.23.web-filter", "web_filter_tests", "LT-101")):
            with self.subTest(evidence_id=evidence_id):
                before = self.table(name)
                columns, rows = before
                self.write(name, columns, [row for row in rows if entry not in row.values()])
                self.assertIn("is missing", self.found(evidence_id)[entry])
                self.write(name, *before)

    def test_entry_that_nobody_expects_is_found(self) -> None:
        self.add("managed_devices", "LT-900", "laptop", "ExampleOS 14.2", "yes", "5", "blocked", "2026-12-01")
        self.assertIn("isn't expected", self.found("A.8.1.managed-devices")["LT-900"])
        self.change("sensor_plan", "CAM-1", kind="door")
        self.change("sensor_plan", "TEMP-1", kind="camera")
        self.assertEqual({"TEMP-1"}, set(self.found("A.7.4.cameras-and-doors")))
        self.assertEqual({"TEMP-1"}, set(self.found("A.7.5.environment-sensors")))
        # The training of people who left stays in the list and isn't a problem.
        self.change("people", "P-01", last_day="2026-11-30")
        self.change("training", "P-01", completed_on="2024-01-01")
        self.assertEqual({}, self.found("A.6.3.training"))

    def test_person_is_found_in_upper_and_lower_case(self) -> None:
        self.change("accounts", "acc-04", person_id="p-04", status="active", disabled_on="")
        self.assertIn("after the last day of P-04", self.found("A.6.5.leaver-accounts")["acc-04"])
        self.change("role_assignments", "P-01", person_id="p-01")
        self.assertEqual({}, self.found("A.5.3.role-conflicts"))

    def test_two_lists_may_spell_an_entry_in_another_case(self) -> None:
        before = tool.evaluate(self.folder, RULES, AS_OF)["results"]
        for name, key in (("training", "person_id"), ("managed_devices", "device_id"), ("erasure_certificates", "serial_number"),
                          ("sensors", "sensor_id")):
            columns, rows = self.table(name)
            self.write(name, columns, [{**row, key: row[key].lower()} for row in rows])
        for old, new in zip(before, tool.evaluate(self.folder, RULES, AS_OF)["results"], strict=True):
            with self.subTest(rule=old["title"]):
                seen = [[(item["id"].casefold(), item["reason"]) for item in row["findings"] + row["accepted"]] for row in (old, new)]
                self.assertEqual(sorted(seen[0]), sorted(seen[1]))
                self.assertEqual(old["error"], new["error"])

    def test_message_names_the_line_the_value_and_the_double_entries(self) -> None:
        self.change("people", "P-04", last_day="30.10.2026")
        self.refused("A.6.5.leaver-accounts", "last_day of P-04 must be a date such as 2026-12-01, not '30.10.2026'")
        self.change("people", "P-04", last_day="2026-10-30")
        self.add("people", "Total: 7", "")
        self.refused("A.6.5.leaver-accounts", "line 9 looks like a total")
        self.change("people", "Total: 7", person_id="Total-7")
        for number in range(7):
            self.add("accounts", f"twin-{number}", "P-01", "active", "")
            self.add("accounts", f"twin-{number}", "P-01", "active", "")
        self.refused("A.6.5.leaver-accounts", "'twin-0', 'twin-1', 'twin-2', 'twin-3', 'twin-4' and 2 more")

    def test_person_needs_training_until_the_last_day(self) -> None:
        for last_day, expected in (("2026-11-30", False), ("2026-12-01", True), ("", True)):
            with self.subTest(last_day=last_day):
                self.change("people", "P-05", last_day=last_day)
                self.assertEqual(expected, "P-05" in self.found("A.6.3.training"))

    def test_record_older_than_its_store_allows_is_found(self) -> None:
        self.assertEqual({}, self.found("A.8.10.retention"))
        self.change("stored_records", "REC-3", created_on="2026-06-03")
        self.change("stored_records", "REC-1", created_on="2026-12-01")  # the day of the export
        self.assertEqual({"REC-3": "is 181 days old, and applications keeps records for 180 days"}, self.found("A.8.10.retention"))
        self.change("stored_records", "REC-3", legal_hold="yes")
        self.assertEqual({}, self.found("A.8.10.retention"))

    def test_untrusted_retention_list_is_refused(self) -> None:
        for name, entry, change, reason in (("retention_limits", "applications", {"store": "Applications"}, "without a limit"),
                                            ("retention_limits", "applications", {"store": "Support tickets"}, "exist twice"),
                                            ("retention_limits", "applications", {"keep_days": "0"}, "number of days"),
                                            ("retention_limits", "applications", {"keep_days": ""}, "number of days"),
                                            ("stored_records", "REC-1", {"created_on": ""}, "must be a date"),
                                            ("stored_records", "REC-1", {"created_on": "2026-12-02"}, "after the export"),
                                            ("stored_records", "REC-4", {"legal_hold": "maybe"}, "unknown value")):
            with self.subTest(list=name, change=change):
                before = self.table(name)
                self.change(name, entry, **change)
                self.refused("A.8.10.retention", reason)
                self.write(name, *before)

    def test_real_value_is_found_and_never_shown(self) -> None:
        for evidence_id, name, entry in (("A.8.11.masked-values", "masked_customers", "M-1"),
                                         ("A.8.33.test-data", "test_customers", "T-1")):
            for column, value in (("email", " BEN@customer.example"), ("phone", "(555) 01 02")):
                with self.subTest(evidence_id=evidence_id, column=column):
                    before = self.table(name)
                    self.assertEqual({}, self.found(evidence_id))
                    self.change(name, entry, **{column: value})
                    self.assertEqual({entry: f"has a real value in {column}"}, self.found(evidence_id))
                    self.write(name, *before)

    def test_real_value_in_another_column_is_found(self) -> None:
        self.change("test_customers", "T-1", phone="ben@customer.example", email="555-0102")
        self.assertEqual({"T-1"}, set(self.found("A.8.33.test-data")))
        self.assertEqual(2, len(self.result("A.8.33.test-data")["findings"]))

    def test_real_data_without_values_is_refused(self) -> None:
        columns, rows = self.table("production_customers")
        self.write("production_customers", columns, [{**row, "phone": " - "} for row in rows])
        self.refused("A.8.33.test-data", "no values to compare in phone")

    def test_resource_in_two_environments_is_found(self) -> None:
        self.assertEqual({}, self.found("A.8.31.separate-environments"))
        self.add("environment_resources", "NET-10", "network", "test")
        self.add("environment_resources", "key-deploy", "credential", "production")
        self.assertEqual({"net-10": "is used in production and test"}, self.found("A.8.31.separate-environments"))

    def test_untrusted_environment_list_is_refused(self) -> None:
        for entry, change, reason in (("acct-dev", {"environment": "dev"}, "unknown value"), ("acct-dev", {"kind": "key"}, "unknown value"),
                                      ("acct-test", {"environment": "production"}, "no entry for test"),
                                      ("acct-test", {"resource_id": ""}, "is empty")):
            with self.subTest(change=change):
                before = self.table("environment_resources")
                self.change("environment_resources", entry, **change)
                self.refused("A.8.31.separate-environments", reason)
                self.write("environment_resources", *before)

    def test_open_entry_counts_after_its_limit(self) -> None:
        for reported, expected in (("2026-11-29T23:59Z", True), ("2026-11-30T00:00Z", False)):
            with self.subTest(reported=reported):
                self.change("events", "EV-4", reported_at=reported, assessed_at="")
                self.assertEqual(expected, "EV-4" in self.found("A.5.25.triage-time"))

    def test_exact_limit_is_in_time(self) -> None:
        self.change("events", "EV-1", assessed_at="2026-11-05T12:00Z")
        self.assertEqual({}, self.found("A.5.25.triage-time"))

    def test_filtered_rows_still_need_known_values(self) -> None:
        for evidence_id, name, entry, column in (("A.5.9.unknown-assets", "inventory", "LT-101", "scanned"),
                                                 ("A.5.27.incident-review", "incidents", "INC-3", "status"),
                                                 ("A.5.27.incident-actions", "incident_actions", "ACT-1", "status"),
                                                 ("A.7.4.cameras-and-doors", "sensors", "TEMP-1", "kind"),
                                                 ("A.7.4.cameras-and-doors", "sensor_plan", "TEMP-1", "kind"),
                                                 ("A.7.7.screen-lock", "devices", "LT-104", "status"),
                                                 ("A.8.22.network-paths", "connection_tests", "guest/server:443", "result"),
                                                 ("A.8.34.audit-accounts", "audit_accounts", "audit-1", "status"),
                                                 ("A.5.25.triage-time", "events", "EV-1", "priority")):
            for wrong in ("", "Yes", "other"):
                with self.subTest(evidence_id=evidence_id, wrong=wrong):
                    before = self.table(name)
                    self.change(name, entry, **{column: wrong})
                    self.refused(evidence_id, "unknown value")
                    self.write(name, *before)

    def test_value_that_cannot_be_read_is_refused(self) -> None:
        for evidence_id, name, entry, column, wrong, reason in (
            ("A.7.7.screen-lock", "managed_devices", "LT-101", "lock_after_minutes", "", "whole number"),
            ("A.7.7.screen-lock", "managed_devices", "LT-101", "lock_after_minutes", "-5", "whole number"),
            ("A.7.11.power-supplies", "power_supplies", "UPS-1", "battery_percent", "96%", "whole number"),
            ("A.7.9.portable-devices", "managed_devices", "LT-101", "last_check_in", "2026-12-02", "after the export"),
            ("A.7.9.portable-devices", "managed_devices", "LT-101", "last_check_in", "yesterday", "must be a date"),
            ("A.6.3.training", "people", "P-01", "last_day", "soon", "must be a date"),
            ("A.8.1.managed-devices", "supported_systems", "ExampleOS 14.1", "os_version", "", "is empty"),
            ("A.8.14.second-instance", "critical_services", "shop", "service_id", "sh|op", "unusual characters"),
            ("A.5.25.triage-time", "events", "EV-1", "assessed_at", "2026-11-05 10:30", "must be a UTC time"),
            ("A.5.25.triage-time", "events", "EV-1", "assessed_at", "2026-11-05T25:30Z", "must be a UTC time"),
            ("A.5.25.triage-time", "events", "EV-1", "assessed_at", "2026-11-05T07:59Z", "wrong order"),
            ("A.5.25.triage-time", "events", "EV-1", "assessed_at", "2026-12-02T00:00Z", "outside the period"),
            ("A.5.25.triage-time", "events", "EV-1", "reported_at", "2026-10-31T23:59Z", "outside the period"),
        ):
            with self.subTest(evidence_id=evidence_id, wrong=wrong):
                before = self.table(name)
                self.change(name, entry, **{column: wrong})
                self.refused(evidence_id, reason)
                self.write(name, *before)

    def test_comparison_without_values_or_with_older_real_data_is_refused(self) -> None:
        for evidence_id, name, other in (("A.8.11.masked-values", "masked_customers", None), ("A.8.33.test-data", "test_customers", "production_customers")):
            rule = next(rule for rule in RULES["rules"] if rule["id"] == evidence_id.split(".", 3)[3])
            self.assertIn(other, (None, rule["other"]))
            columns, rows = before = self.table(name)
            self.write(name, columns, [{**row, **dict.fromkeys(rule["columns"], " - ")} for row in rows])
            self.refused(evidence_id, f"{name}: no values to compare")
            self.write(name, *before)
            self.manifest(**{rule["other"]: {"exported_on": "2026-11-30"}})
            self.refused(evidence_id, "older than the list")
            self.manifest(**{name: {"exported_on": "2026-11-30"}})
            self.assertEqual({}, self.found(evidence_id))
            self.manifest(**{rule["other"]: {"exported_on": "2026-12-01"}})

    def test_unreadable_value_is_refused_in_a_row_that_does_not_count(self) -> None:
        self.assertEqual({}, self.found("A.6.3.training"))
        self.add("training", "P-99", "soon")
        self.refused("A.6.3.training", "must be a date")
        self.change("training", "P-99", completed_on="2020-01-01")  # old training of somebody who left
        self.assertEqual({}, self.found("A.6.3.training"))

    def test_entry_that_exists_twice_is_refused_in_row_rules(self) -> None:
        for evidence_id, name, column in (("A.8.1.managed-devices", "managed_devices", "device_id"),
                                          ("A.8.1.managed-devices", "devices", "device_id"),
                                          ("A.7.14.erasure-certificates", "erasure_certificates", "serial_number"),
                                          ("A.5.26.response-time", "incidents", "incident_id")):
            with self.subTest(list=name):
                before = self.table(name)
                columns, rows = before
                self.write(name, columns, [*rows, {**rows[0], column: rows[0][column].lower()}])
                self.refused(evidence_id, "exist twice")
                self.write(name, *before)

    def test_list_of_expected_entries_must_be_current(self) -> None:
        self.manifest(devices={"exported_on": "2026-11-30"})
        self.refused("A.8.1.managed-devices", "older than the list")

    def test_filter_without_a_match_is_not_a_pass(self) -> None:
        columns, rows = self.table("audit_accounts")
        self.write("audit_accounts", columns, [{**row, "status": "disabled"} for row in rows])
        self.assertEqual("not tested", self.result("A.8.34.audit-accounts")["status"])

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
        numbers = {rule["id"]: index for index, rule in enumerate(original["rules"])}
        for rule_id, change in (
            ("labels", {"require": []}), ("labels", {"only": []}), ("labels", {"known": {}}), ("labels", {"population": []}),
            ("labels", {"known": {"label": ["public", "internal", "confidential"]}}),  # nothing could fail
            ("labels", {"require": [{"column": "label", "problem": "x"}]}),
            ("labels", {"require": [{"column": "label", "is": ["public"], "at_most": 1, "problem": "x"}]}),
            ("labels", {"require": [{"column": "label", "is": ["Public"], "problem": "x"}]}),
            ("labels", {"require": [{"column": "label", "is": ["public"], "problem": ""}]}),
            ("labels", {"require": ["label"]}),
            ("maintenance", {"require": [{"column": "next_due_on", "not_past": False, "problem": "x"}]}),
            ("maintenance", {"require": [{"column": "next_due_on", "within_days": 0, "problem": "x"}]}),
            ("maintenance", {"require": [{"column": "next_due_on", "at_least": 0, "problem": "x"}]}),
            ("managed-devices", {"require": [{"column": "os_version", "in_list": "supported_systems", "problem": "x"}]}),
            ("audit-accounts", {"only": {"status": ["Active"]}}), ("audit-accounts", {"only": {"status": ["active", "disabled"]}}),
            ("screen-lock", {"population": {"list": "devices", "key": "device_id"}}),
            ("screen-lock", {"population": {**original["rules"][numbers["screen-lock"]]["population"], "report_extra": "no"}}),
            ("screen-lock", {"population": {**original["rules"][numbers["screen-lock"]]["population"], "until": ""}}),
            ("screen-lock", {"population": {**original["rules"][numbers["screen-lock"]]["population"], "known": {}}}),
            ("triage-time", {"limit_hours": {"high": 4}}), ("triage-time", {"limit_hours": {}}), ("triage-time", {"end": ""}),
            ("triage-time", {"limit_hours": {"high": 4, "normal": 0}}), ("network-paths", {"missing": ""}),
            ("retention", {"limits": ""}), ("retention", {"only": {"legal_hold": ["No"]}}), ("test-data", {"columns": []}),
            ("test-data", {"columns": "email"}), ("test-data", {"columns": [""]}), ("test-data", {"other": ""}),
            ("separate-environments", {"known": {}}), ("separate-environments", {"known": {"environment": ["test"]}}),
            ("separate-environments", {"group": "kinds"}),
        ):
            with self.subTest(rule=rule_id, change=change):
                rules = json.loads(json.dumps(original))
                rules["rules"][numbers[rule_id]].update(change)
                path.write_text(json.dumps(rules), encoding="utf-8")
                with self.assertRaises(tool.CannotTest):
                    tool.load_rules(path)
        for rules in ({**original, "rules": []}, {**original, "max_export_age_days": 400}, [], {**original, "schema_version": 2}):
            path.write_text(json.dumps(rules), encoding="utf-8")
            with self.assertRaises(tool.CannotTest):
                tool.load_rules(path)

    def test_wrong_path_or_broken_manifest_says_what_to_do(self) -> None:
        path = self.folder / "manifest.json"
        path.write_text(path.read_text(encoding="utf-8").replace("{", "{,", 1), encoding="utf-8")
        for target, reason in ((self.folder, "in line 1"), (self.folder / "people.csv", "must be a folder with a manifest.json"),
                               (self.folder / "nothing", "must be a folder with a manifest.json")):
            with self.subTest(reason), contextlib.redirect_stderr(io.StringIO()) as shown:
                self.assertEqual(2, tool.main([str(target)]))
                self.assertIn(reason, shown.getvalue())

    def test_real_data_is_marked_as_confidential(self) -> None:
        path = self.folder / "manifest.json"
        path.write_text(path.read_text(encoding="utf-8").replace('"synthetic"', '"real"'), encoding="utf-8")
        report = tool.evaluate(self.folder, RULES, AS_OF)
        self.assertIn("confidential", report["notice"])
        self.assertIn(report["notice"].split(". ", 1)[1], tool.render(report))

    EXCEPTION = {"evidence_id": "A.7.9.portable-devices", "entry": "LT-103", "problem": "hasn't reported",
                 "reason": "In repair", "approved_by": "CISO", "until": "2026-12-18"}

    def accept(self, *rows: dict) -> None:
        (self.folder / "exceptions.json").write_text(json.dumps([{**self.EXCEPTION, **row} for row in rows]), encoding="utf-8")

    def test_accepted_finding_is_shown_but_not_open(self) -> None:
        self.change("managed_devices", "LT-103", last_check_in="2026-11-01")
        row = self.result("A.7.9.portable-devices")
        self.assertEqual(("accepted", [], ["LT-103"]), (row["status"], row["findings"], [item["id"] for item in row["accepted"]]))
        report = tool.evaluate(self.folder, RULES, AS_OF, ["portable-devices"])
        self.assertEqual(0, tool.exit_code(report))
        self.assertIn("Accepted until 2026-12-18 by CISO: ", tool.render(report))
        # The same device in another rule stays open.
        self.assertEqual({"LT-103"}, set(self.found("A.8.1.managed-devices")))
        self.change("managed_devices", "LT-101", encrypted="no")
        self.assertEqual({"LT-101"}, set(self.found("A.7.9.portable-devices")))

    def test_report_names_every_list_it_read(self) -> None:
        self.manifest(accounts={"source": "Example | directory", "exported_by": "IT", "exported_on": "2026-11-30"}, people={"exported_on": "2026-11-30"})
        report = tool.evaluate(self.folder, RULES, AS_OF, ["leaver-accounts"])
        self.assertEqual(["accounts", "people"], [row["list"] for row in report["lists"]])
        accounts = report["lists"][0]
        self.assertEqual(hashlib.sha256((self.folder / "accounts.csv").read_bytes()).hexdigest(), accounts["sha256"])
        page = tool.render(report)
        self.assertIn(f"| accounts | 2026-11-30 | {accounts['rows']} | Example \\| directory | IT | `{accounts['sha256'][:12]}` |", page)
        self.assertIn("| not named | not named |", tool.render(tool.evaluate(self.folder, RULES, AS_OF, ["labels"])))
        self.assertNotIn("different days", page)
        self.assertIn(f"1 of {len(RULES['rules'])} rules ran on 2 lists.", page)
        self.assertIn(f"{report['people_without_last_day']} people have no last day", page)
        self.manifest(people={"exported_on": "2026-12-01"})
        self.assertIn("different days", tool.render(tool.evaluate(self.folder, RULES, AS_OF, ["leaver-accounts"])))
        self.manifest(accounts={"source": " "})
        self.refused("A.6.5.leaver-accounts", "accounts: source must be text")

    def test_report_on_real_data_says_when_where_and_with_which_rules(self) -> None:
        self.assertIsNone(tool.evaluate(self.folder, RULES, AS_OF)["made"])
        path = self.folder / "manifest.json"
        path.write_text(path.read_text(encoding="utf-8").replace('"synthetic"', '"real"'), encoding="utf-8")
        looser = self.folder / "looser.json"
        looser.write_text((LAB / "rules.json").read_text(encoding="utf-8").replace('"grace_days": 1,', '"grace_days": 60,'), encoding="utf-8")
        reports = []
        for rules in (LAB / "rules.json", looser):
            with contextlib.redirect_stdout(io.StringIO()) as out:
                tool.main([str(self.folder), "--as-of", "2026-12-01", "--json", "--rules", str(rules)])
            reports.append(json.loads(out.getvalue()))
        self.assertNotEqual(reports[0]["made"]["rules_sha256"], reports[1]["made"]["rules_sha256"])
        self.assertEqual([1, 60], [report["results"][0]["limits"]["grace_days"] for report in reports])
        self.assertIn(reports[1]["made"]["rules_sha256"][:12], tool.render(reports[1]))

    def test_every_number_of_a_rule_is_a_limit_in_the_report(self) -> None:
        for rule in RULES["rules"]:
            numbers = re.findall(r": ([0-9]+)", json.dumps({key: value for key, value in rule.items() if key != "title"}))
            self.assertEqual(sorted(map(int, numbers)), sorted(tool.limits(rule).values()), rule["id"])

    def test_page_stays_readable_with_many_findings(self) -> None:
        for number in range(60):
            self.add("accounts", f"acc-{number:03}x", "nobody", "active", "")
        report = tool.evaluate(self.folder, RULES, AS_OF, ["leaver-accounts"])
        self.assertEqual(60, len(report["results"][0]["findings"]))
        self.assertIn("- and 10 more of 60. The JSON report", tool.render(report))
        self.assertNotIn("acc-055x", tool.render(report))
        columns, rows = self.table("accounts")
        self.write("accounts", columns, rows[:-60 + tool.SHOWN_ON_PAGE])
        report = tool.evaluate(self.folder, RULES, AS_OF, ["leaver-accounts"])
        self.assertEqual(tool.SHOWN_ON_PAGE, len(report["results"][0]["findings"]))
        self.assertNotIn(" more of ", tool.render(report))

    def test_report_that_does_not_arrive_is_an_error(self) -> None:
        with open("/dev/full", "w", encoding="ascii") as full:
            result = subprocess.run([sys.executable, str(LAB / "check_exports.py"), str(self.folder), "--as-of", "2026-12-01"],  # noqa: S603 - runs only this repository's own code
                                    stdout=full, stderr=subprocess.PIPE, text=True)
        self.assertEqual((2, "Can't write the report: No space left on device\n"), (result.returncode, result.stderr))

    def test_exception_ends(self) -> None:
        self.change("managed_devices", "LT-103", last_check_in="2026-11-01")
        self.accept({"until": "2026-12-01"})
        self.assertEqual("accepted", self.result("A.7.9.portable-devices")["status"])
        self.accept({"until": "2026-11-30"})
        self.assertEqual({"LT-103"}, set(self.found("A.7.9.portable-devices")))
        report = tool.evaluate(self.folder, RULES, AS_OF)
        self.assertEqual(["it expired on 2026-11-30"], [row["why"] for row in report["exceptions_without_effect"]])
        self.assertIn("it expired on 2026-11-30", tool.render(report))

    def test_exception_must_name_the_problem(self) -> None:
        self.change("managed_devices", "LT-103", last_check_in="2026-11-01")
        finding = self.result("A.7.9.portable-devices")["accepted"][0]["reason"]
        for problem in ("e", "last", "asn't reported", "hasn't repor"):
            with self.subTest(problem):
                self.accept({"problem": problem})
                self.assertEqual({"LT-103"}, set(self.found("A.7.9.portable-devices")))
                self.assertIn("whole words", tool.evaluate(self.folder, RULES, AS_OF)["exceptions_without_effect"][0]["why"])
        self.assertEqual(5, tool.PROBLEM_MIN_LETTERS)
        self.assertTrue(tool.names_problem("since", "hasn't reported since May"))  # exactly as long as needed
        self.assertFalse(tool.names_problem("last", "hasn't reported in the last days"))
        self.accept({"problem": finding})
        self.assertEqual("accepted", self.result("A.7.9.portable-devices")["status"])

    def test_exception_without_a_finding_is_named(self) -> None:
        self.assertEqual(["LT-103"], [row["entry"] for row in tool.evaluate(self.folder, RULES, AS_OF)["exceptions_without_effect"]])
        self.assertEqual([], tool.evaluate(self.folder, RULES, AS_OF, ["labels"])["exceptions_without_effect"])

    def test_exception_never_covers_a_second_problem(self) -> None:
        self.change("managed_devices", "LT-103", last_check_in="2026-11-01", encrypted="no")
        row = self.result("A.7.9.portable-devices")
        self.assertEqual((["isn't encrypted"], 1), ([item["reason"] for item in row["findings"]], len(row["accepted"])))
        self.change("remote_access", "acc-01", mfa="no", managed_device_only="no")
        self.accept({"evidence_id": "A.6.7.remote-access", "entry": "acc-01", "problem": "can connect"})
        self.assertEqual(2, len(self.result("A.6.7.remote-access")["findings"]))
        self.assertIn("more than one finding", tool.evaluate(self.folder, RULES, AS_OF, ["remote-access"])["exceptions_without_effect"][0]["why"])

    def test_two_exceptions_for_one_finding_are_refused(self) -> None:
        self.change("managed_devices", "LT-103", last_check_in="2026-11-01")
        finding = self.result("A.7.9.portable-devices")["accepted"][0]["reason"]
        self.accept({}, {"problem": finding, "until": "2027-01-31", "approved_by": "CEO"})
        self.refused("A.7.9.portable-devices", "two exceptions accept the same finding of LT-103")
        self.accept({"until": "2026-11-30"}, {"problem": finding})  # the old decision has ended
        self.assertEqual("accepted", self.result("A.7.9.portable-devices")["status"])

    def test_exception_never_covers_a_problem_that_replaces_the_accepted_one(self) -> None:
        self.change("managed_devices", "LT-103", last_check_in="2026-12-01", encrypted="no")
        self.assertEqual({"LT-103"}, set(self.found("A.7.9.portable-devices")))
        without = {key: value for key, value in self.EXCEPTION.items() if key != "problem"}
        (self.folder / "exceptions.json").write_text(json.dumps([without]), encoding="utf-8")
        with self.assertRaisesRegex(tool.CannotTest, "unknown or missing: .problem."):
            tool.evaluate(self.folder, RULES, AS_OF)

    def test_exception_with_gaps_refuses_the_folder(self) -> None:
        for change, reason in (({"reason": " "}, "must be text"), ({"approved_by": "TBD"}, "placeholder"), ({"reason": "n/a"}, "placeholder"),
                               ({"until": "2027-12-02"}, "within 365 days"), ({"until": "soon"}, "must be a date"), ({"note": "x"}, "exactly these fields"),
                               ({"evidence_id": "A.7.9.laptops"}, "unknown evidence ID"), ({"entry": 5}, "must be text"),
                               ({"problem": ""}, "must be text")):
            with self.subTest(change=change), self.assertRaisesRegex(tool.CannotTest, reason):
                self.accept(change)
                tool.evaluate(self.folder, RULES, AS_OF)
        self.accept({}, {})
        with self.assertRaisesRegex(tool.CannotTest, "accepted twice"):
            tool.evaluate(self.folder, RULES, AS_OF)
        self.accept({"until": "2027-12-01"})
        tool.evaluate(self.folder, RULES, AS_OF)
        for content in ("{}", "", "[", "[1]", "[[]]", "[null]"):
            (self.folder / "exceptions.json").write_text(content, encoding="utf-8")
            with self.assertRaises(tool.CannotTest):
                tool.evaluate(self.folder, RULES, AS_OF)

    def test_no_file_means_no_exceptions_but_a_broken_link_is_an_error(self) -> None:
        path = self.folder / "exceptions.json"
        path.unlink()
        self.assertEqual([], tool.evaluate(self.folder, RULES, AS_OF)["exceptions_without_effect"])
        path.symlink_to(self.folder / "nothing")
        with self.assertRaisesRegex(tool.CannotTest, "can't read exceptions.json"):
            tool.evaluate(self.folder, RULES, AS_OF)

    def test_free_text_of_an_exception_cannot_change_the_report(self) -> None:
        self.assertEqual("a \\[b\\](c) \\<i\\> \\| d", tool.line("a [b](c)\n<i> |\x1b d"))

    def test_only_the_chosen_rules_run_and_the_report_says_so(self) -> None:
        self.manifest(accounts=None)
        report = tool.evaluate(self.folder, RULES, AS_OF, ["leaver-badges", "leaver-devices"])
        self.assertEqual((2, 0), (len(report["results"]), tool.exit_code(report)))
        self.assertIn("leaver-accounts", report["rules_left_out"])
        self.assertIn(f"Only 2 of {len(RULES['rules'])} rules ran", tool.render(report))
        self.assertNotIn("**Only ", tool.render(tool.evaluate(self.folder, RULES, AS_OF)))
        with self.assertRaisesRegex(tool.CannotTest, "unknown rule 'badges'"):
            tool.evaluate(self.folder, RULES, AS_OF, ["leaver-badges", "badges"])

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
