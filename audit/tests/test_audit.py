from __future__ import annotations

import contextlib
import copy
import datetime as dt
import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

AUDIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(AUDIT))

import collect_changes  # noqa: E402
import plant_faults  # noqa: E402
import work_papers  # noqa: E402

TODAY = dt.date(2027, 1, 2)


class WorkPaperTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.folder = Path(directory.name) / "2026-12"
        shutil.copytree(AUDIT / "2026-12", self.folder)
        for path in (self.folder / "work-papers").glob("*.json"):  # independent of what has been signed
            paper = json.loads(path.read_text(encoding="utf-8"))
            paper["conclusion"] = dict.fromkeys(paper["conclusion"])
            for row in paper["items"]:
                row["decision"] = row["reason"] = None
            path.write_text(json.dumps(paper), encoding="utf-8")
        self.audit = {**work_papers.load(self.folder / "audit.json"), "opinion": None, "signed_by": None, "signed_on": None}
        (self.folder / "audit.json").write_text(json.dumps(self.audit), encoding="utf-8")
        self.paper = work_papers.load(self.folder / "work-papers/A.8.32.json")

    def signed(self) -> dict:
        paper = copy.deepcopy(self.paper)
        for row in paper["items"]:
            row["decision"] = "agree"
        paper["conclusion"] = {"result": paper["proposed"]["result"], "reason": None, "signed_by": "Michael Huber", "signed_on": "2027-01-01"}
        return paper

    def problems(self, paper: dict) -> str:
        return "\n".join(work_papers.paper_problems("A.8.32", paper, self.folder, TODAY))

    def test_a_proposal_is_never_shown_as_a_result(self) -> None:
        self.assertEqual("", self.problems(self.paper))
        shown = work_papers.results(self.audit, {"A.8.32": self.paper}, "audit/2026-12")
        self.assertIsNone(shown["controls"][0]["result"])
        self.assertIn("**Not signed yet.**", work_papers.page(self.paper, self.audit))
        self.assertNotIn("**Result:", work_papers.page(self.paper, self.audit))

    def test_a_signed_paper_counts_and_says_that_it_is_a_self_assessment(self) -> None:
        paper = self.signed()
        self.assertEqual("", self.problems(paper))
        self.assertIn("this is a self-assessment", work_papers.page(paper, self.audit))
        paper["conclusion"]["signed_by"] = "Somebody Else"
        self.assertNotIn("this is a self-assessment", work_papers.page(paper, self.audit))

    def test_a_signature_needs_a_person_a_date_and_every_decision(self) -> None:
        for change, message in (({"signed_by": None}, "name a person"), ({"signed_by": "Claude Opus"}, "name a person"),
                                ({"signed_on": "2027-01-03"}, "past day"), ({"signed_on": "soon"}, "past day"),
                                ({"result": "good"}, "unknown result"), ({"result": None}, "without a result"),
                                ({"result": "effective"}, "needs a reason")):
            with self.subTest(change=change):
                paper = self.signed()
                paper["conclusion"].update(change)
                self.assertIn(message, self.problems(paper))
        paper = self.signed()
        paper["items"][2]["decision"] = None
        self.assertIn("not every item", self.problems(paper))
        paper = self.signed()
        paper["items"][2]["decision"] = "disagree"
        self.assertIn("needs a reason", self.problems(paper))
        paper = self.signed()
        paper["findings"] = []
        self.assertIn("needs a finding", self.problems(paper))

    def test_a_signature_just_after_midnight_local_time_counts(self) -> None:
        now = dt.datetime(2026, 12, 24, 23, 8, tzinfo=dt.timezone.utc)
        self.assertEqual(dt.date(2026, 12, 25), work_papers.latest_day(now))
        self.assertEqual(dt.date(2026, 12, 24), work_papers.latest_day(now.replace(hour=9)))

    def test_missing_or_changed_evidence_is_refused(self) -> None:
        paper = copy.deepcopy(self.paper)
        paper["items"][0]["evidence"] = " "
        self.assertIn("needs evidence", self.problems(paper))
        paper = copy.deepcopy(self.paper)
        paper["evidence"][0]["file"] = "evidence/gone.csv"
        self.assertIn("is missing", self.problems(paper))
        outside = self.folder.parent / "outside.csv"  # exists and has the right checksum
        shutil.copy(self.folder / self.paper["evidence"][0]["file"], outside)
        (self.folder / "evidence/link.csv").symlink_to(outside)
        for name in ("../outside.csv", str(outside), "evidence/link.csv"):
            paper["evidence"][0]["file"] = name
            self.assertIn("is outside the folder", self.problems(paper), name)
        with (self.folder / "evidence/changes.csv").open("a", encoding="utf-8") as file:
            file.write("x")
        self.assertIn("was changed after the test", self.problems(self.paper))

    def test_a_text_cannot_add_a_part_to_the_page(self) -> None:
        added = "x\n\n## Result\n\nEffective"
        for url in (f"https://example.com/){added}", "https://example.com/) [x](y", "https://example.com/ x", "http://example.com"):
            paper = copy.deepcopy(self.paper)
            paper["items"][0]["url"] = url
            self.assertIn("a link", self.problems(paper), url)
        for key in ("title", "question", "against", "steps", "proposed", "evidence", "criteria", "population", "sample", "prepared_by_ai"):
            for bad in (added, "x <!-- hidden", "x\u2028y", "x\ry"):
                paper = copy.deepcopy(self.paper)
                place = paper[key][0] if isinstance(paper[key], list) else paper[key]
                if isinstance(place, dict):
                    place[next(name for name in ("reason", "source", "what", "method", "model") if name in place)] = bad
                elif isinstance(paper[key], list):
                    paper[key][0] = bad
                else:
                    paper[key] = bad
                with self.subTest(key=key, bad=bad):
                    self.assertIn("a text has", self.problems(paper))
        paper = copy.deepcopy(self.paper)
        paper["items"][0]["item"] = "x](https://example.com)"
        self.assertIn("square brackets", self.problems(paper))
        for change in ({"scope": added}, {"opinion": added}, {"opinion": "x\n| a |"}, {"opinion": "x <b>"}):
            self.assertIn("a text has", "\n".join(work_papers.audit_problems({**self.audit, **change}, {}, TODAY)))

    def test_damaged_papers_are_refused_without_a_crash(self) -> None:
        for key in self.paper:
            for value in (None, [], "x", 3, [3], {}):
                if (key, value) in (("against", []), ("supporting", []), ("findings", []), ("title", "x"), ("question", "x")):
                    continue
                with self.subTest(key=key, value=value):
                    self.assertNotEqual("", self.problems({**self.paper, key: value}))
            self.assertIn("missing or unknown", self.problems({name: value for name, value in self.paper.items() if name != key}))

    def test_changed_proposals_are_counted(self) -> None:
        paper = self.signed()
        paper["items"][0].update(decision="disagree", reason="It matters")
        paper["conclusion"].update(result="not effective", reason="Two deviations")
        self.assertEqual("", self.problems(paper))
        self.assertEqual((2, len(paper["items"]) + 1), work_papers.changed(paper))

    def test_the_overall_conclusion_needs_every_signature(self) -> None:
        audit = {**self.audit, "opinion": "Text", "signed_by": "Michael Huber", "signed_on": "2027-01-01"}
        self.assertIn("not signed: A.8.32", work_papers.audit_problems(audit, {"A.8.32": self.paper}, TODAY)[0])
        self.assertEqual([], work_papers.audit_problems(audit, {"A.8.32": self.signed()}, TODAY))
        self.assertEqual(1, len(work_papers.audit_problems({**self.audit, "signed_by": "X"}, {}, TODAY)))

    def test_the_report_shows_only_signed_results(self) -> None:
        shown = work_papers.report(self.audit, {"A.8.32": self.paper})
        self.assertIn("**Not signed yet.**", shown)
        self.assertIn("| not signed yet |  |", shown)
        audit = {**self.audit, "opinion": "Overall text", "signed_by": "Michael Huber", "signed_on": "2027-01-01"}
        shown = work_papers.report(audit, {"A.8.32": self.signed()})
        self.assertIn("Overall text", shown)
        self.assertIn(f"| {self.paper['proposed']['result']} |", shown)
        self.assertIn(f"| {self.paper['findings'][0]['id']} | A.8.32 |", shown)

    def test_check_finds_a_page_changed_by_hand(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(0, work_papers.main([str(self.folder)]))
            self.assertEqual(0, work_papers.main([str(self.folder), "--check"]))
            page = self.folder / "work-papers/A.8.32.md"
            page.write_text(page.read_text(encoding="utf-8").replace("Not signed yet", "Signed"), encoding="utf-8")
            (self.folder / "work-papers/A.9.9.md").write_text("Result: effective", encoding="utf-8")
            self.assertEqual(1, work_papers.main([str(self.folder), "--check"]))
        self.assertIn("A.8.32.md", errors.getvalue())
        self.assertIn("A.9.9.md", errors.getvalue())

    def test_the_audits_in_the_repository_are_valid_and_up_to_date(self) -> None:
        folders = [path.parent for path in AUDIT.glob("*/audit.json")]
        self.assertTrue(folders)
        for folder in folders:
            with contextlib.redirect_stderr(io.StringIO()) as errors:
                self.assertEqual(0, work_papers.main([str(folder), "--check"]), errors.getvalue())


def event(before: str, after: str, kind: str, time: str) -> dict:
    return {"before": before * 40, "after": after * 40, "activity_type": kind, "timestamp": time, "actor": {"login": "owner"}}


class CollectTests(unittest.TestCase):
    start, end = "2026-01-01T00:00:00Z", "2026-01-31T00:00:00Z"

    def collect(self, **changes) -> list[dict]:
        merged = "2026-01-02T00:00:00Z"
        run = {"id": 1, "name": "gate", "app": {"slug": "ci"}, "conclusion": "success", "started_at": "2026-01-01T10:00:00Z", "completed_at": "2026-01-01T11:00:00Z"}
        data = {"activity": [event("b", "c", "push", "2026-01-03T00:00:00Z"), event("a", "b", "pr_merge", merged),
                             event("0", "a", "branch_creation", "2025-12-31T00:00:00Z")],
                "pulls": [{"number": 1, "user": {"login": "owner"}, "head": {"sha": "f" * 40}, "merged_at": merged, "merge_commit_sha": "b" * 40}],
                "reviews": [], "comments": [], "check-runs": [run], **changes}
        head = {"commit": {"sha": changes.get("head", "c" * 40)}}
        with (mock.patch.object(collect_changes, "pages", lambda path, key=None: data[path.split("?")[0].rsplit("/", 1)[1]]),
              mock.patch.object(collect_changes, "get", lambda address: (head, None))):
            return collect_changes.collect("o/r", self.start, self.end)

    def test_pushes_and_merges_are_both_listed(self) -> None:
        rows = self.collect()
        self.assertEqual(["PR-1", "PUSH-ccccccc"], [row["change_id"] for row in rows])
        self.assertEqual(["yes", "no"], [row["checks_before_merge"] for row in rows])

    def test_a_gap_at_either_end_of_the_log_is_refused(self) -> None:
        first, merge = event("0", "a", "branch_creation", "2025-12-31T00:00:00Z"), event("a", "b", "pr_merge", "2026-01-02T00:00:00Z")
        push, later = event("b", "c", "push", "2026-01-03T00:00:00Z"), event("c", "d", "push", "2026-02-03T00:00:00Z")
        self.assertEqual(2, len(self.collect(activity=[later, push, merge, first], head="d" * 40)))
        self.assertEqual(2, len(self.collect(activity=[push, merge, {**first, "timestamp": "2026-01-01T09:00:00Z"}])[1:]))
        for log, head, message in (([merge, first], "c", "current commit"), ([], "c", "current commit"), ([push, merge], "c", "begins after"),
                                   ([later, merge, first], "d", "missing before"), ([push, merge, event("0", "9", "push", first["timestamp"])], "c", "missing before")):
            with self.subTest(log=log), self.assertRaisesRegex(collect_changes.CannotCollect, message):
                self.collect(activity=log, head=head * 40)

    def test_a_log_that_differs_from_the_pull_requests_is_refused(self) -> None:
        only_push = [event("b", "c", "push", "2026-01-03T00:00:00Z"), event("0", "b", "branch_creation", "2025-12-31T00:00:00Z")]
        for change in ({"pulls": []}, {"activity": only_push}):
            with self.subTest(change=change), self.assertRaisesRegex(collect_changes.CannotCollect, "don't match"):
                self.collect(**change)

    def test_only_approvals_by_others_before_the_merge_count(self) -> None:
        review = {"user": {"login": "guest"}, "state": "APPROVED", "submitted_at": "2026-01-01T00:00:00Z"}
        self.assertEqual(1, self.collect(reviews=[review, review])[0]["approvals_by_others"])
        for change in ({"user": {"login": "owner"}}, {"state": "COMMENTED"}, {"submitted_at": "2026-01-03T00:00:00Z"}):
            self.assertEqual(0, self.collect(reviews=[{**review, **change}])[0]["approvals_by_others"])
        later = {**review, "submitted_at": "2026-01-01T05:00:00Z"}
        for state, count in (("CHANGES_REQUESTED", 0), ("DISMISSED", 0), ("COMMENTED", 1)):
            self.assertEqual(count, self.collect(reviews=[{**later, "state": state}, review])[0]["approvals_by_others"], state)
        self.assertEqual(1, self.collect(reviews=[{**review, "state": "CHANGES_REQUESTED"}, later])[0]["approvals_by_others"])
        after = {**review, "state": "CHANGES_REQUESTED", "submitted_at": "2026-01-03T00:00:00Z"}
        self.assertEqual(1, self.collect(reviews=[review, after])[0]["approvals_by_others"])

    def test_unfinished_and_failed_checks_are_shown(self) -> None:
        run = {"id": 2, "name": "gate", "app": {"slug": "ci"}, "conclusion": None, "started_at": "2026-01-01T12:00:00Z", "completed_at": None}
        row = self.collect(**{"check-runs": [run]})[0]
        self.assertEqual((1, "no"), (row["checks_not_passed"], row["checks_before_merge"]))
        self.assertEqual("no", self.collect(**{"check-runs": []})[0]["checks_before_merge"])
        late = {**run, "conclusion": "success", "completed_at": "2026-01-02T00:00:01Z"}
        self.assertEqual("no", self.collect(**{"check-runs": [late]})[0]["checks_before_merge"])


class PlantFaultsTests(unittest.TestCase):
    def test_every_kind_of_fault_is_planted_once(self) -> None:
        for before, after in (("a < b", "a <= b"), ("a <= b", "a < b"), ("a > b", "a >= b"), ("a >= b", "a > b"), ("a == b", "a != b"),
                              ("a != b", "a == b"), ("a in b", "a not in b"), ("a not in b", "a in b"), ("a and b", "a or b"), ("ä or b", "ä and b")):
            with self.subTest(before=before):
                self.assertEqual([after], [line for *_, line in plant_faults.faults(before)])
        self.assertEqual([], plant_faults.faults("a is b\nx = a if b else c\n(a <\n b)"))

    def test_a_noticed_and_an_unnoticed_fault_are_told_apart(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory) / "checkout"
            (root / "tools").mkdir(parents=True)
            (root / "tools/code.py").write_text("def old(age): return age > 30\ndef tall(size): return size > 2\n", encoding="utf-8")
            (root / "tools/test_code.py").write_text("import unittest, code_under_test as code\nclass T(unittest.TestCase):\n"
                                                     "    def test(self): self.assertFalse(code.old(30))\n", encoding="utf-8")
            (root / "tools/code.py").rename(root / "tools/code_under_test.py")
            outside = Path(directory) / "outside.py"
            outside.write_text("def far(age): return age > 30\n", encoding="utf-8")
            (root / "tools/link.py").symlink_to(outside)
            for command in (["init", "-q"], ["add", "."]):
                subprocess.run(["git", "-C", str(root), *command], check=True, capture_output=True)
            out = Path(directory) / "out.csv"
            with mock.patch.object(plant_faults, "SUITES", ("tools",)), contextlib.redirect_stdout(io.StringIO()) as said:
                self.assertEqual(0, plant_faults.main([str(root), "--seed", "x", "--first", "9", "--out", str(out)]))
            self.assertIn("2 possible faults, 2 planted, 1 noticed", said.getvalue())
            self.assertIn("tools/code_under_test.py:1:24,> -> >=,def old(age): return age >= 30,yes", out.read_text(encoding="utf-8"))
            self.assertEqual("def far(age): return age > 30\n", outside.read_text(encoding="utf-8"))
            (root / "tools/test_code.py").write_text("import unittest\nclass T(unittest.TestCase):\n    def test(self): self.fail()\n", encoding="utf-8")
            with mock.patch.object(plant_faults, "SUITES", ("tools",)), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(2, plant_faults.main([str(root), "--seed", "x", "--first", "1", "--out", str(out)]))


if __name__ == "__main__":
    unittest.main()
