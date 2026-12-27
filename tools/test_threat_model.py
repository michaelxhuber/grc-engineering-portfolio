"""Tests for tools/check_threat_model.py."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

import check_threat_model as ctm

ROOT = Path(__file__).resolve().parents[1]


def _make_minimal_repo(base: Path) -> Path:
    for rel in (
        ".agents/skills",
        ".github/workflows",
        "evidence-collector",
        "isms-templates",
        "portfolio",
        "scripts",
        "tools",
        "engineering/compliance-pipeline",
        "engineering/grc-labs/export-checks",
    ):
        (base / rel).mkdir(parents=True, exist_ok=True)
    (base / "THREAT-MODEL.md").write_text(
        "# Threat Model\n\n"
        "### TM-01: Example\n"
        "- **Fail-closed invariants:**\n"
        "  - `TM-01.1` Reject missing evidence.\n"
        "- **Scope paths:** `evidence-collector`, `engineering/compliance-pipeline`, `engineering/grc-labs/export-checks`\n"
        "- **Scope paths:** `.github/workflows`, `.agents/skills`, `isms-templates`, `portfolio`, `scripts`, `tools`\n",
        encoding="utf-8",
    )
    (base / "QA.md").write_text(
        "## Threat-to-test coverage\n\n"
        "| Threat | Test | Known gap |\n"
        "| --- | --- | --- |\n"
        "| `TM-01.1` Missing evidence | [`test_missing`](tools/test_example.py) | None known |\n"
        "\n## Test levels\n",
        encoding="utf-8",
    )
    (base / "tools/test_example.py").write_text(
        "class EvidenceTests:\n    def test_missing(self):\n        pass\n",
        encoding="utf-8",
    )
    (base / "AGENTS.md").write_text(
        "# Agents\n\n## Code Review Rules\n\nReview against THREAT-MODEL.md.\n",
        encoding="utf-8",
    )
    (base / ".github/pull_request_template.md").write_text(
        "<!-- Updated THREAT-MODEL.md if boundaries changed. -->\n",
        encoding="utf-8",
    )
    return base


class ThreatModelTests(unittest.TestCase):
    def test_real_repository_passes(self):
        self.assertEqual([], ctm.check_all(ROOT))

    def test_uncovered_directory_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            self.assertEqual([], ctm.check_all(repo))
            for new_dir in ("engineering/new-tool", "engineering/grc-labs/new-lab"):
                target = repo / new_dir
                target.mkdir(parents=True)
                try:
                    self.assertTrue(any(new_dir in p for p in ctm.check_all(repo)))
                finally:
                    shutil.rmtree(target)
            top = repo / "new-scanner"
            top.mkdir()
            (top / "scan.py").write_text("print('ok')\n", encoding="utf-8")
            self.assertTrue(any("new-scanner" in p for p in ctm.check_all(repo)))

    def test_missing_or_invalid_scope_path_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            tm = repo / "THREAT-MODEL.md"
            base = tm.read_text(encoding="utf-8")
            for bad in ("engineering/missing", "../escape", "/etc/passwd", "engineering/*"):
                tm.write_text(base.replace("`tools`", f"`tools`, `{bad}`"), encoding="utf-8")
                self.assertTrue(ctm.check_all(repo), bad)

    def test_missing_review_wiring_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            (repo / "AGENTS.md").write_text("# Agents\n\n## Code Review Rules\n\nNo link.\n", encoding="utf-8")
            self.assertTrue(any("AGENTS.md" in p for p in ctm.check_all(repo)))
            (repo / ".github/pull_request_template.md").write_text("## Verification\n", encoding="utf-8")
            self.assertTrue(any("pull_request_template.md" in p for p in ctm.check_all(repo)))

    def test_valid_test_and_gap_cells(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            qa = repo / "QA.md"
            original = qa.read_text(encoding="utf-8")
            rego = repo / "tools/policy_test.rego"
            rego.write_text("package policy\n\ntest_missing if {\n  true\n}\n", encoding="utf-8")
            for test, gap in (
                ("[`EvidenceTests`](tools/test_example.py)", "None known"),
                ("[`test_missing`](tools/policy_test.rego)", "None known"),
                ("[`test_missing`](tools/test_example.py), [`test_missing`](tools/policy_test.rego)", "None known"),
                ("No test", "Missing evidence is untested."),
            ):
                with self.subTest(test=test):
                    qa.write_text(original.replace("[`test_missing`](tools/test_example.py)", test)
                                  .replace("None known", gap), encoding="utf-8")
                    self.assertEqual([], ctm.check_all(repo))

    def test_bad_coverage_rows_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            qa = repo / "QA.md"
            original = qa.read_text(encoding="utf-8")
            row = next(line for line in original.splitlines() if "TM-01.1" in line)
            for changed, expected in (
                ("", "missing row for TM-01.1"),
                (row.replace("TM-01.1", "TM-99.1"), "unknown threat invariant"),
                (row.replace("TM-01.1", "TM-01.8"), "unknown threat invariant"),
                (row.replace("TM-01.1", "tm-01.1"), "unknown threat invariant"),
                (row.replace("[`test_missing`](tools/test_example.py)", "No test"), "needs a stated gap"),
                (row.replace("[`test_missing`](tools/test_example.py)", " "), "nonempty cells"),
                (row.replace("None known", ""), "nonempty cells"),
                (row.replace("`TM-01.1` Missing evidence", ""), "nonempty cells"),
                (row.replace("test_example.py", "test_absent.py"), "test file does not exist"),
                (row.replace("test_missing", "test_absent"), "test test_absent not found"),
                (row.replace("test_missing", "AbsentTests"), "test AbsentTests not found"),
                (row.replace("[`test_missing`]", "[test_missing]"), "needs a named test link"),
                (row.replace("example.py)", "example.py), [`test_absent`](tools/test_example.py)"), "test test_absent not found"),
                (row.replace("example.py)", "example.py), "), "needs a named test link"),
                (row + "\n" + row, "duplicate row"),
            ):
                with self.subTest(changed=changed):
                    qa.write_text(original.replace(row, changed), encoding="utf-8")
                    self.assertTrue(any(expected in problem for problem in ctm.check_all(repo)))

    def test_new_area_and_invariant_need_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            model = repo / "THREAT-MODEL.md"
            original = model.read_text(encoding="utf-8")
            for body, expected in (
                (original.replace("Reject missing evidence.", "Reject missing evidence.\n  - `TM-01.2` Reject old evidence."),
                 "missing row for TM-01.2"),
                (original + "\n### TM-02: New area\n- **Fail-closed invariants:**\n  - `TM-02.1` Reject old evidence.\n",
                 "missing row for TM-02.1"),
                (original.replace("`TM-01.1` ", ""), "number each TM-01 invariant"),
                (original + "\n### TM-02: New area\n", "TM-02 needs numbered invariants"),
            ):
                with self.subTest(expected=expected):
                    model.write_text(body, encoding="utf-8")
                    self.assertTrue(any(expected in problem for problem in ctm.check_all(repo)))

    def test_test_names_in_comments_and_strings_do_not_count(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            py = repo / "tools/test_example.py"
            py.write_text('# def test_missing():\nexample = """\ndef test_missing():\n    pass\n"""\n', encoding="utf-8")
            self.assertEqual(set(), ctm.test_names(py))
            rego = repo / "tools/policy_test.rego"
            rego.write_text("package policy\n# test_missing if { true }\ntext := `\ntest_missing if { true }\n`\n",
                            encoding="utf-8")
            self.assertEqual(set(), ctm.test_names(rego))


if __name__ == "__main__":
    unittest.main()
