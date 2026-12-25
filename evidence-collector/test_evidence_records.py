"""Change, remove or add stored registers and expect A.5.28 or A.5.33 to notice (evidence_records.py)."""
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import hashlib
import io
import json
from pathlib import Path
import tempfile
import time
import unittest
from unittest.mock import patch

import collect
import evidence_records as er
from synthetic_host import NOW, SyntheticHost

DAY = dt.timedelta(days=1)


def name(days):
    return f"{NOW - days * DAY:%Y-%m-%d}.json"


class RecordTests(unittest.TestCase):
    def setUp(self):
        self.host = SyntheticHost()
        self.host.__enter__()
        self.addCleanup(self.host.__exit__)
        self.folder = self.host.dir / "state/records"  # one record for each of the last 40 days
        self.index = self.folder / er.INDEX

    def assert_results(self, integrity, retention, *parts):
        rows = {row["control"]: row for row in collect.collect()["controls"]}
        self.assertEqual((integrity, retention), (rows["A.5.28"]["status"], rows["A.5.33"]["status"]),
                         (rows["A.5.28"]["detail"], rows["A.5.33"]["detail"]))
        for part in parts:
            self.assertIn(part, rows["A.5.28"]["detail"] + rows["A.5.33"]["detail"])

    def rebuild(self, days, size=b"x"):
        for path in self.folder.iterdir():
            path.unlink()
        self.folder.rmdir()
        for number in days:
            self.assertTrue(er.store(self.folder, size, NOW - number * DAY))

    def test_unchanged_records_pass(self):
        self.assert_results("pass", "pass", "40 records since 2025-12-06", "40 records of the last 1095 days")

    def test_a_changed_record_fails_both(self):
        path = self.folder / name(20)
        path.chmod(0o640)
        path.write_text("{}")
        path.chmod(0o440)
        self.assert_results("fail", "fail", f"1 CHANGED: {name(20)}")

    def test_a_record_that_is_no_file_fails(self):
        path = self.folder / name(20)
        data = path.read_bytes()
        for replace in (lambda: path.symlink_to(self.host.dir / "copy"), path.mkdir, lambda: path.symlink_to("gone")):
            path.unlink()
            (self.host.dir / "copy").write_bytes(data)
            replace()
            self.assert_results("fail", "fail", f"1 CHANGED: {name(20)}")
            if path.is_dir():
                path.rmdir()
                path.touch()

    def test_a_missing_record_fails_only_within_the_retention_period(self):
        (self.folder / name(20)).unlink()
        self.assert_results("pass", "fail", f"1 MISSING: {name(20)}")
        with patch.object(collect, "RECORDS_KEEP_DAYS", 21.0):
            self.assert_results("pass", "fail")
        with patch.object(collect, "RECORDS_KEEP_DAYS", 20.0):
            self.assert_results("pass", "pass", "19 records of the last 20 days")

    def test_a_file_that_is_not_in_the_index_fails(self):
        for extra in ("2025-01-01.json", ".hidden", "index.jsonl.new"):
            (self.folder / extra).write_text("{}")
            self.assert_results("fail", "pass", f"1 NOT IN THE INDEX: {extra}")
            (self.folder / extra).unlink()

    def test_every_change_of_the_index_breaks_it(self):
        good = self.index.read_bytes()
        lines = good.splitlines(keepends=True)
        entry = json.loads(lines[20])
        later = json.dumps({**entry, "sha256": er.sha256(b"new")}).encode() + b"\n"
        cases = {
            "empty": b"", "cut off": good[:-1], "other end": good[:-1] + b"X", "half a line": good[:-30] + b"\n", "no JSON": b"x\n" + good, "blank line": good + b"\n",
            "first line removed": b"".join(lines[1:]), "line removed": b"".join(lines[:20] + lines[21:]),
            "line changed": b"".join(lines[:20] + [later] + lines[21:]), "line repeated": good + lines[-1],
            "lines swapped": b"".join(lines[:20] + [lines[21], lines[20]] + lines[22:]), "not UTF-8": good + b"\xff\n",
        }
        link = er.sha256(lines[-1].rstrip())
        when = NOW - dt.timedelta(hours=1)
        new = {"file": f"{when:%Y-%m-%d}.json", "sha256": "0" * 64, "stored_at": when.isoformat(), "previous": link}
        for label, change in {
            "wrong link": {"previous": er.START}, "other file": {"file": "../../x.json"}, "extra field": {"note": "x"},
            "no time zone": {"stored_at": when.replace(tzinfo=None).isoformat()},
            "another time zone": {"stored_at": when.astimezone(dt.timezone(dt.timedelta(hours=1))).isoformat()},
            "second record of a day": {"stored_at": (NOW - DAY + dt.timedelta(minutes=5)).isoformat(), "file": name(1)},
            "older than the last": {"stored_at": entry["stored_at"], "file": entry["file"]},
        }.items():
            cases[label] = good + json.dumps({**new, **change}).encode() + b"\n"
        for label, data in cases.items():
            with self.subTest(label):
                self.index.write_bytes(data)
                self.assert_results("fail", "fail", "index")
                self.assertFalse(er.store(self.folder, b"x", NOW))  # leave the damage as it is
                self.assertEqual(data, self.index.read_bytes())
        self.index.write_bytes(good)
        self.assert_results("pass", "pass")
        self.index.unlink()
        self.assert_results("fail", "fail")

    def test_an_index_that_is_a_link_fails(self):
        self.index.rename(self.host.dir / "index")
        self.index.symlink_to(self.host.dir / "index")
        self.assert_results("fail", "fail", "link")

    def test_removing_the_newest_records_makes_them_stale(self):
        lines = self.index.read_bytes().splitlines(keepends=True)
        self.index.write_bytes(b"".join(lines[:-2]))
        for days in (1, 2):
            (self.folder / name(days)).unlink()
        self.assert_results("stale", "stale")

    def test_a_recent_gap_fails_and_an_old_one_does_not(self):
        self.rebuild([20, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1])
        self.assert_results("pass", "fail", "1 GAPS above 48 hours in the last 30 days: after 2025-12-26")
        self.rebuild([60, *range(31, 0, -1)])
        self.assert_results("pass", "pass")
        self.rebuild([4, 2, 1])
        self.assert_results("pass", "pass")  # exactly 48 hours

    def test_missing_write_protection_fails(self):
        for path, mode, good in ((self.folder / name(5), 0o640, 0o440), (self.folder / name(5), 0o460, 0o440), (self.index, 0o660, 0o640),
                                 (self.folder, 0o770, 0o750), (self.folder, 0o757, 0o750), (self.folder.parent, 0o775, 0o755)):
            with self.subTest(path=path.name, mode=oct(mode)):
                path.chmod(mode)
                self.assert_results("pass", "fail", f"1 NOT WRITE-PROTECTED: {path.name}")
                path.chmod(good)

    def test_a_folder_further_up_that_others_may_change_fails(self):
        base = self.host.dir
        for mode, status in ((0o777, "fail"), (0o770, "fail"), (0o1777, "pass"), (0o755, "pass")):
            with self.subTest(mode=oct(mode)):
                base.chmod(mode)
                self.assert_results("pass", status, *([f"1 NOT WRITE-PROTECTED: {base.name}"] if status == "fail" else []))
        # The state folder can also be a link. Then the folders on both ways count.
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        other = Path(temporary.name)
        (other / "deep").mkdir()
        (base / "state").rename(other / "deep/state")
        (base / "state").symlink_to(other / "deep/state")
        self.assert_results("pass", "pass")
        other.chmod(0o777)
        self.assert_results("pass", "fail", f"1 NOT WRITE-PROTECTED: {other.name}")
        other.chmod(0o755)
        base.chmod(0o777)
        self.assert_results("pass", "fail", f"1 NOT WRITE-PROTECTED: {base.name}")

    def test_a_time_in_the_future_does_not_pass(self):
        self.assertTrue(er.store(self.folder, b"x", NOW + DAY))
        self.assert_results("fail", "fail", "future")

    def test_limits_that_make_no_sense_fail(self):
        for setting in ("RECORDS_KEEP_DAYS", "RECORDS_MAX_GAP_HOURS"):
            for value in (0.0, -1.0, float("inf"), float("nan")):
                with self.subTest(setting=setting, value=value), patch.object(collect, setting, value):
                    self.assertFalse(collect.evidence_integrity()[0])
                    self.assertFalse(collect.record_retention()[0])


class RunTests(unittest.TestCase):
    def test_the_first_run_of_a_day_is_stored_and_the_next_one_is_not(self):
        with SyntheticHost() as host, patch("sys.stdout", io.StringIO()):
            folder = host.dir / "state/records"
            for path in folder.iterdir():
                path.unlink()
            folder.rmdir()
            status = host.statuses()
            self.assertEqual({"stale"}, {status["A.5.28"], status["A.5.33"]})
            self.assertEqual(0, collect.main(["--check"]))
            self.assertFalse(folder.exists())
            self.assertEqual(0, collect.main([]))
            first = (host.dir / "state/evidence-register.json").read_bytes()
            for hours, count in ((0, 1), (1, 1), (24, 2)):
                with patch.object(collect, "NOW", NOW + dt.timedelta(hours=hours)):
                    self.assertEqual(0, collect.main([]))
                self.assertEqual(count, len(er.read_index(folder)[0]))
            self.assertEqual(first, (folder / name(0)).read_bytes())
            self.assertEqual(0o440, (folder / name(0)).stat().st_mode & 0o777)
            with patch.object(collect, "NOW", NOW + dt.timedelta(hours=25)):
                status = host.statuses()
            self.assertEqual({"pass"}, {status["A.5.28"], status["A.5.33"]})

    def test_a_run_never_replaces_or_repeats_a_record(self):
        with SyntheticHost() as host:
            folder = host.dir / "state/records"
            (folder / name(0)).write_bytes(b"somebody else's")  # not in the index
            self.assertFalse(er.store(folder, b"x", NOW))
            self.assertEqual(b"somebody else's", (folder / name(0)).read_bytes())
            (folder / name(1)).unlink()  # in the index
            self.assertFalse(er.store(folder, b"x", NOW - DAY + dt.timedelta(minutes=5)))
            self.assertFalse((folder / name(1)).exists())

    def test_two_runs_at_the_same_time_store_one_record(self):
        def slow(data):  # leaves the other runs time to get in between
            time.sleep(0.05)
            return hashlib.sha256(data).hexdigest()
        for before in (0, 1):
            with self.subTest(before=before), tempfile.TemporaryDirectory() as base:
                folder = Path(base) / "records"
                if before:
                    er.store(folder, b"x", NOW - DAY)
                with patch.object(er, "sha256", slow), ThreadPoolExecutor(4) as pool:
                    stored = [run.result() for run in [pool.submit(er.store, folder, b"%d" % number, NOW) for number in range(4)]]
                self.assertEqual(1, stored.count(True))
                self.assertEqual(b"%d" % stored.index(True), (folder / name(0)).read_bytes())
                self.assertEqual(before + 1, len(er.read_index(folder)[0]))

    def test_a_clock_that_went_back_stores_nothing(self):
        with SyntheticHost() as host:
            folder = host.dir / "state/records"
            before = (folder / er.INDEX).read_bytes()
            self.assertFalse(er.store(folder, b"x", NOW - 50 * DAY))
            self.assertEqual(before, (folder / er.INDEX).read_bytes())


class PeriodTests(unittest.TestCase):
    FIRST, LAST = dt.date(2026, 1, 1), dt.date(2026, 1, 10)

    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name) / "records"
        for day in range(1, 13):
            if day in (4, 5):
                continue
            status = {2: "fail", 3: "stale"}.get(day, "pass")
            register = {"collected_at": f"2026-01-{day:02}T03:00:00+00:00", "ran_on": "example-host", "settings": {"LIMIT": 30 if day < 7 else 5}, "controls": [{"control": "A.8.13", "status": status}]}
            if day > 8:
                register["controls"].append({"control": "A.8.24", "status": "pass"})
            er.store(self.folder, json.dumps(register).encode(), dt.datetime(2026, 1, day, 3, tzinfo=dt.timezone.utc))

    def run_main(self, *args):
        with patch("sys.stdout", io.StringIO()) as out, patch("sys.stderr", io.StringIO()):
            return er.main([str(self.folder), "--from", str(self.FIRST), "--to", str(self.LAST), *args]), out.getvalue()

    def test_results_gaps_and_changed_limits_are_counted(self):
        code, text = self.run_main("--json")
        report = json.loads(text)
        self.assertEqual((1, 10, ["2026-01-04", "2026-01-05"]), (code, report["days"], report["days_without_record"]))
        self.assertEqual({"pass": 6, "fail": 1, "stale": 1, "missing": 2, "days_not_passed": ["2026-01-02 fail", "2026-01-03 stale"]},
                         report["controls"]["A.8.13"])
        self.assertEqual((2, 8), (report["controls"]["A.8.24"]["pass"], report["controls"]["A.8.24"]["missing"]))
        self.assertEqual(["2026-01-07: LIMIT was 30 and is now 5"], report["changes"])
        text = self.run_main("--control", "A.8.13")[1]
        self.assertIn("8 of 10 days have an unchanged record of real data", text)
        self.assertNotIn("A.8.24", text)

    def test_a_limit_that_changed_just_before_the_period_is_named(self):
        self.FIRST = dt.date(2026, 1, 7)
        report = json.loads(self.run_main("--json")[1])
        self.assertEqual(("2026-01-06", ["2026-01-07: LIMIT was 30 and is now 5"], {"LIMIT": 5}),
                         (report["compared_with"], report["changes"], report["settings_at_the_end"]))
        text = self.run_main()[1]
        self.assertIn("Record before the period: 2026-01-06", text)
        self.assertIn("Limits on the last day: LIMIT 5", text)
        # A changed or invented record is no basis for the comparison.
        self.rewrite(6, data="invented")
        path = self.folder / "2026-01-03.json"
        path.chmod(0o640)
        path.write_text(path.read_text(encoding="utf-8").replace("30", "5"), encoding="utf-8")
        self.assertEqual("2026-01-02", json.loads(self.run_main("--json")[1])["compared_with"])
        self.rewrite(2, settings=None)
        self.assertEqual("2026-01-01", json.loads(self.run_main("--json")[1])["compared_with"])
        self.FIRST = dt.date(2026, 1, 1)
        self.assertIn("Record before the period: none", self.run_main()[1])

    def test_a_changed_or_deleted_record_is_never_a_pass(self):
        (self.folder / "2026-01-08.json").unlink()
        path = self.folder / "2026-01-02.json"
        path.chmod(0o640)
        path.write_text(path.read_text(encoding="utf-8").replace("fail", "pass"), encoding="utf-8")
        report = json.loads(self.run_main("--json")[1])
        self.assertEqual(["2026-01-02"], report["days_with_changed_record"])
        self.assertIn("2026-01-08", report["days_without_record"])
        self.assertEqual((5, 4), (report["controls"]["A.8.13"]["pass"], report["controls"]["A.8.13"]["missing"]))

    def rewrite(self, day, **fields):
        """Change a record and all links after it, as the owner of the folder could."""
        path = self.folder / f"2026-01-{day:02}.json"
        path.chmod(0o640)
        path.write_text(json.dumps({**json.loads(path.read_text(encoding="utf-8")), **fields}), encoding="utf-8")
        lines, link = [], er.START
        for line in (self.folder / er.INDEX).read_text(encoding="utf-8").splitlines():
            entry = {**json.loads(line), "previous": link}
            if entry["file"] == path.name:
                entry["sha256"] = er.sha256(path.read_bytes())
            lines.append(json.dumps(entry).encode())
            link = er.sha256(lines[-1])
        (self.folder / er.INDEX).write_bytes(b"\n".join(lines) + b"\n")

    def test_invented_data_another_program_and_another_computer_are_named(self):
        self.FIRST = dt.date(2026, 1, 7)
        self.assertEqual(0, self.run_main()[0])
        self.rewrite(8, data="invented")
        code, text = self.run_main()
        self.assertEqual(1, code)
        self.assertIn("Days with invented data: 2026-01-08", text)
        report = json.loads(self.run_main("--json")[1])["controls"]["A.8.13"]
        self.assertEqual((3, 1), (report["pass"], report["missing"]))
        self.rewrite(9, ran_on="other-host")
        self.assertIn("2026-01-09: computer was example-host and is now other-host", self.run_main()[1])
        self.rewrite(9, collector={"sha256": "a" * 64})
        self.rewrite(10, collector={"sha256": "b" * 64})
        self.assertIn("2026-01-10: collector (SHA-256) was aaaaaaaaaaaa and is now bbbbbbbbbbbb", self.run_main()[1])

    def test_an_invented_record_never_names_a_limit_of_the_real_system(self):
        self.rewrite(6, data="invented", settings={"LIMIT": 99}, ran_on="example")
        self.rewrite(10, data="invented", settings={"LIMIT": 99}, ran_on="example")
        report = json.loads(self.run_main("--json")[1])
        self.assertEqual((["2026-01-07: LIMIT was 30 and is now 5"], {"LIMIT": 5}), (report["changes"], report["settings_at_the_end"]))
        # A period of only invented records isn't compared with a real one before it.
        self.FIRST = dt.date(2026, 1, 10)
        report = json.loads(self.run_main("--json")[1])
        self.assertEqual((None, [], {"LIMIT": 99}), (report["compared_with"], report["changes"], report["settings_at_the_end"]))

    def test_a_limit_that_disappears_is_named_once(self):
        self.rewrite(8, settings={})
        self.rewrite(9, settings={})
        report = json.loads(self.run_main("--json")[1])
        self.assertEqual(["2026-01-07: LIMIT was 30 and is now 5", "2026-01-08: LIMIT was 5 and is no longer named"], report["changes"])

    def test_a_period_of_only_invented_records_is_marked_as_an_example(self):
        self.FIRST = dt.date(2026, 1, 9)
        self.rewrite(9, data="invented")
        self.assertNotIn("EXAMPLE", self.run_main()[1])
        self.assertIn("1 of 2 days have an unchanged record of real data", self.run_main()[1])
        self.rewrite(10, data="invented")
        code, text = self.run_main()
        self.assertEqual((1, True), (code, text.startswith("EXAMPLE: every record in this period holds invented data")))
        self.assertNotIn("real data", text)
        self.assertEqual("invented", json.loads(self.run_main("--json")[1])["data"])

    def test_a_record_that_does_not_fit_gives_no_answer(self):
        row = {"control": "A.8.13", "status": "pass"}
        for fields in ({"collected_at": "2026-01-07T03:00:00+00:00"}, {"controls": [row, row]}, {"controls": [{**row, "status": "ok"}]},
                       {"controls": None}, {"collected_at": None}):
            with self.subTest(fields):
                self.setUp()
                self.rewrite(8, **fields)
                self.assertEqual(2, self.run_main()[0])

    def test_a_complete_period_ends_with_zero(self):
        self.FIRST = dt.date(2026, 1, 6)
        self.assertEqual(0, self.run_main()[0])

    def test_no_answer_without_records_or_a_real_period(self):
        self.assertEqual(2, self.run_main("--control", "A.8.99")[0])
        self.FIRST = dt.date(2026, 2, 1)
        self.assertEqual(2, self.run_main()[0])
        self.FIRST, self.LAST = dt.date(2026, 1, 1), dt.date(9000, 1, 1)
        self.assertEqual(2, self.run_main()[0])
        self.LAST = dt.date(2026, 1, 10)
        index = self.folder / er.INDEX
        index.write_bytes(index.read_bytes().replace(b"2026-01-09", b"2026-01-19"))
        self.assertEqual(2, self.run_main()[0])
        index.unlink()
        self.assertEqual(2, self.run_main()[0])


if __name__ == "__main__":
    unittest.main()
