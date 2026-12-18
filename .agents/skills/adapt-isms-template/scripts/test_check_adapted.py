#!/usr/bin/env python3
"""Unit tests for check_adapted.py (standard library only)."""

from __future__ import annotations

import io
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_adapted  # noqa: E402


CLEAN_DOC = """# Access Management Policy

- Type: policy
- Requirement: supporting
- PDCA phase: plan
- Artefact ID: ART-18FABD34

## Framework mapping

- ISO 27002: 5.3, 5.15, 5.16
- SOC 2: CC6.1, CC6.2

## Template

### Scope
Applies to Acme Cloud Ltd.

### Roles & Responsibilities
The Head of Security approves this policy. The Security Lead owns and maintains it.
Data Owners and Service Leads review access quarterly.

---
Adapted from Michael Huber's ISMS templates (CC BY 4.0)
"""


class CheckAdaptedTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory(prefix="test-check-adapted-")
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _write(self, rel: str, content: str) -> pathlib.Path:
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def _run_main(self, argv: list[str]) -> tuple[int, str, str]:
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = check_adapted.main(argv)
        return rc, out.getvalue(), err.getvalue()

    def test_clean_adapted_document_passes(self) -> None:
        self._write("access-management-policy.md", CLEAN_DOC)
        roles = self._write(
            "roles.json",
            json.dumps(
                {
                    "CISO": "Head of Security",
                    "ISMS Manager": "Security Lead",
                    "Asset Owner": "Data Owner",
                    "System Owner": "Service Lead",
                    "COO": None,
                }
            ),
        )
        rc, out, err = self._run_main([str(self.root), "--roles", str(roles)])
        self.assertEqual(rc, 0, out + err)
        self.assertIn("1 file(s) checked, 0 item(s) to review", out)

    def test_catches_short_and_long_placeholders_but_ignores_fenced_code(self) -> None:
        long_ph = "{" + "Specify evidence location and custody chain details; " * 4 + "timestamp}"
        self.assertGreater(len(long_ph), 100)
        doc = (
            CLEAN_DOC
            + f"\nOwner: {{Name}}\nDetails: {long_ph}\n"
            + "\n```json\n{\"key\": \"value\"}\n```\n"
        )
        path = self._write("doc.md", doc)
        issues = check_adapted.check_file(path, self.root, {})
        self.assertTrue(any("{Name}" in i for i in issues), issues)
        self.assertTrue(any(long_ph in i for i in issues), issues)
        self.assertFalse(any('"key"' in i for i in issues), issues)

    def test_catches_template_markers(self) -> None:
        path = self._write(
            "doc.md",
            CLEAN_DOC + "\nEmail [contact removed] or see [EXAMPLE] Acme [EXAMPLE].\n",
        )
        issues = check_adapted.check_file(path, self.root, {})
        self.assertTrue(any("[contact removed]" in i for i in issues), issues)
        self.assertTrue(any("[EXAMPLE]" in i for i in issues), issues)

    def test_catches_missing_local_links_and_allows_existing_or_http_links(self) -> None:
        self._write("sibling doc.md", CLEAN_DOC)
        path = self._write(
            "doc.md",
            CLEAN_DOC
            + "\nSee [Sibling](sibling%20doc.md), [Ext](https://example.com/a.md), "
            + "and [Missing](risk-acceptance-criteria.md#section).\n",
        )
        issues = check_adapted.check_file(path, self.root, {})
        self.assertEqual(len(issues), 1, issues)
        self.assertIn("risk-acceptance-criteria.md", issues[0])

    def test_catches_plural_canonical_roles(self) -> None:
        path = self._write(
            "doc.md",
            CLEAN_DOC + "\nAsset Owners and System Owners review access. Line Managers approve.\n",
        )
        roles = {
            "Asset Owner": "Data Owner",
            "System Owner": "Service Lead",
            "Line Manager": "People Manager",
        }
        issues = check_adapted.check_file(path, self.root, roles)
        self.assertEqual(len(issues), 3, issues)
        self.assertTrue(any("'Asset Owner'" in i for i in issues))
        self.assertTrue(any("'System Owner'" in i for i in issues))
        self.assertTrue(any("'Line Manager'" in i for i in issues))

    def test_target_title_containing_canonical_role_is_not_false_positive(self) -> None:
        doc = CLEAN_DOC.replace("Head of Security", "Fractional CISO")
        path = self._write("doc.md", doc)
        issues = check_adapted.check_file(path, self.root, {"CISO": "Fractional CISO"})
        self.assertEqual(issues, [])

        # Standalone leftover CISO alongside Fractional CISO must still be caught.
        path2 = self._write("doc2.md", doc + "\nThe CISO also signs.\n")
        issues2 = check_adapted.check_file(path2, self.root, {"CISO": "Fractional CISO"})
        self.assertEqual(len(issues2), 1, issues2)
        self.assertIn("canonical role 'CISO'", issues2[0])

    def test_catches_german_governance_and_statutory_terms(self) -> None:
        path = self._write(
            "doc.md",
            CLEAN_DOC
            + "\nRetain per § 257 HGB and § 147 AO. Cookies per § 25 (2) TDDDG. "
            + "Approved by Geschäftsführung.\n",
        )
        issues = check_adapted.check_file(path, self.root, {})
        for term in ("HGB", "AO", "TDDDG", "Geschäftsführung"):
            self.assertTrue(any(f"'{term}'" in i for i in issues), f"missing {term}: {issues}")

    def test_german_short_acronyms_do_not_match_inside_other_words(self) -> None:
        path = self._write("doc.md", CLEAN_DOC + "\nCHAOS engineering and DAO governance.\n")
        issues = check_adapted.check_file(path, self.root, {})
        self.assertEqual(issues, [])

    def test_framework_mapping_checks_eof_invalid_unknown_and_malformed(self) -> None:
        self.assertTrue(check_adapted.FRAMEWORK_PATTERNS, "expected repo FRAMEWORK_PATTERNS to load")
        doc = (
            "# Policy\n\nBody.\nLicence: CC BY 4.0\n\n"
            "## Framework mapping\n\n"
            "- ISO 27001: 5.3, A.99.99\n"
            "- UnknownFW: 1.0\n"
            "- ISO 27002: \n"
            "- missing-colon-bullet\n"
        )
        path = self._write("doc.md", doc)
        issues = check_adapted.check_file(path, self.root, {})
        self.assertTrue(any("A.99.99" in i for i in issues), issues)
        self.assertTrue(any("UnknownFW" in i for i in issues), issues)
        self.assertTrue(any("malformed" in i for i in issues), issues)

    def test_missing_attribution_flagged(self) -> None:
        path = self._write("doc.md", CLEAN_DOC.replace("CC BY 4.0", "Proprietary"))
        issues = check_adapted.check_file(path, self.root, {})
        self.assertEqual(len(issues), 1)
        self.assertIn("CC BY 4.0", issues[0])

    def test_exclude_skips_companion_docs(self) -> None:
        self._write("policy.md", CLEAN_DOC)
        self._write("change-log.md", "# Change log\nReplaced CISO and removed GmbH.\n")
        roles = self._write("roles.json", json.dumps({"CISO": "Head of Security"}))

        rc_all, _, _ = self._run_main([str(self.root), "--roles", str(roles)])
        self.assertEqual(rc_all, 1)

        rc_excl, out_excl, _ = self._run_main(
            [str(self.root), "--roles", str(roles), "--exclude", "change-log.md"]
        )
        self.assertEqual(rc_excl, 0, out_excl)
        self.assertIn("1 file(s) checked, 0 item(s) to review", out_excl)

    def test_cli_invalid_inputs_return_exit_2(self) -> None:
        self._write("doc.md", CLEAN_DOC)

        rc, _, err = self._run_main([str(self.root / "does-not-exist")])
        self.assertEqual(rc, 2)
        self.assertIn("not a folder", err)

        empty = self.root / "empty"
        empty.mkdir()
        rc, _, err = self._run_main([str(empty)])
        self.assertEqual(rc, 2)
        self.assertIn("no Markdown files", err)

        bad_json = self._write("bad.json", "{not valid")
        rc, _, err = self._run_main([str(self.root), "--roles", str(bad_json)])
        self.assertEqual(rc, 2)
        self.assertIn("cannot read role map", err)

        list_json = self._write("list.json", '["CISO"]')
        rc, _, err = self._run_main([str(self.root), "--roles", str(list_json)])
        self.assertEqual(rc, 2)
        self.assertIn("JSON object", err)

        rc, _, err = self._run_main([str(self.root), "--roles", str(self.root / "missing.json")])
        self.assertEqual(rc, 2)
        self.assertIn("role map file not found", err)

    def test_standalone_execution_outside_repo(self) -> None:
        standalone = self.root / "check_adapted.py"
        shutil.copy2(SCRIPTS_DIR / "check_adapted.py", standalone)
        docs = self.root / "docs"
        docs.mkdir()
        (docs / "policy.md").write_text(CLEAN_DOC, encoding="utf-8")

        proc = subprocess.run(
            [sys.executable, str(standalone), str(docs)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)


if __name__ == "__main__":
    unittest.main()
