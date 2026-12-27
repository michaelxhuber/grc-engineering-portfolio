#!/usr/bin/env python3
"""Unit and adversarial regression tests for check_adapted.py (standard library only)."""

from __future__ import annotations

import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parent
SKILL_DIR = SCRIPTS_DIR.parent
REPO_ROOT = SKILL_DIR.parents[2]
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
- SOC 2: CC6.1, CC6.2, PI1.1, P1.1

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

    def test_bundled_framework_patterns_match_validate_templates(self) -> None:
        tools_dir = REPO_ROOT / "tools"
        if not (tools_dir / "validate_templates.py").is_file():
            self.skipTest("running outside repository")
        if str(tools_dir) not in sys.path:
            sys.path.insert(0, str(tools_dir))
        import validate_templates  # type: ignore

        repo_pats = {k: v.pattern for k, v in validate_templates.FRAMEWORK_PATTERNS.items()}
        bundled_pats = {k: v.pattern for k, v in check_adapted.DEFAULT_FRAMEWORK_PATTERNS.items()}
        self.assertEqual(repo_pats, bundled_pats)

    def test_skill_frontmatter_meets_spec(self) -> None:
        skill_md = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        parts = skill_md.split("---", 2)
        self.assertGreaterEqual(len(parts), 3)
        fm = parts[1]
        name_m = re.search(r"^name:\s*(.+)$", fm, re.M)
        desc_m = re.search(r"^description:\s*(.+)$", fm, re.M)
        self.assertIsNotNone(name_m)
        self.assertIsNotNone(desc_m)
        self.assertEqual(name_m.group(1).strip(), SKILL_DIR.name)
        self.assertLessEqual(len(desc_m.group(1).strip()), 1024)

    def test_catches_short_long_multiline_and_inline_placeholders_but_ignores_code_syntax(self) -> None:
        long_ph = "{" + "Specify evidence location and custody chain details; " * 4 + "timestamp}"
        self.assertGreater(len(long_ph), 100)
        doc = (
            CLEAN_DOC
            + f"\nOwner: {{Name}}\nDetails: {long_ph}\n"
            + "Wrapped: {Confirm: verify local\nstatutory retention period}\n"
            + "Channel: `{Whistleblower channel contact}`\n"
            + "Code syntax: `https://api.acme.example/v1/users/{id}` `${API_TOKEN}` `{\"effect\": \"deny\"}` `/items/{id}`\n"
            + "\n```json\n{\"key\": \"value\"}\n```\n"
        )
        path = self._write("doc.md", doc)
        issues = check_adapted.check_file(path, self.root, {})
        self.assertTrue(any("{Name}" in i for i in issues), issues)
        self.assertTrue(any(long_ph in i for i in issues), issues)
        self.assertTrue(any("verify local statutory retention period" in i for i in issues), issues)
        self.assertTrue(any("{Whistleblower channel contact}" in i for i in issues), issues)
        for non_ph in ('"key"', "{id}", "{API_TOKEN}", '"effect"'):
            self.assertFalse(any(non_ph in i for i in issues), f"false positive on {non_ph}: {issues}")

    def test_catches_template_markers_phone_banner_and_bracket_placeholders(self) -> None:
        doc = (
            CLEAN_DOC
            + "\nThis is an unfilled template.\n"
            + "Email [contact removed], website `[website removed]`, phone `+XX XXX XXX XXXX`.\n"
            + "Rows: [EXAMPLE], [example], [EXAMPLE — NOT EVIDENCE], [EXAMPLE ROWS], "
            + "[TEMPLATE — complete before use], [Fictional national CERT], [Contact Removed].\n"
            + "Fields: [Legal Entity Name], [Date], [products and services], [ASSUMPTION].\n"
            + "Allowed: [CONFIDENTIAL] [RESTRICTED] [TLP:AMBER+STRICT] [1] [^fn1] `items[\"k\"]` `[0-9]+` `[--keep-german]` `[::1]`.\n"
            + "- [x] Done\n- [ ] Pending\n"
        )
        path = self._write("doc.md", doc)
        issues = check_adapted.check_file(path, self.root, {})
        for expected in (
            "[contact removed]",
            "[website removed]",
            "+XX XXX XXX XXXX",
            "unfilled-template notice",
            "[EXAMPLE]",
            "[example]",
            "[EXAMPLE — NOT EVIDENCE]",
            "[EXAMPLE ROWS]",
            "[TEMPLATE — complete before use]",
            "[Fictional national CERT]",
            "[Contact Removed]",
            "[Legal Entity Name]",
            "[Date]",
            "[products and services]",
            "[ASSUMPTION]",
        ):
            self.assertTrue(any(expected in i for i in issues), f"missed {expected}: {issues}")
        for allowed in ("[CONFIDENTIAL]", "[RESTRICTED]", "[TLP:AMBER+STRICT]", "[1]", "[^fn1]", "[0-9]+", "[--keep-german]", "[::1]"):
            self.assertFalse(any(allowed in i for i in issues), f"false positive on {allowed}: {issues}")

    def test_fenced_code_blocks_handle_single_line_nested_mismatched_unclosed_and_plain_forms(self) -> None:
        # 1. Single-line ```bash``` at col 0 or list-indented must not swallow the rest of the file.
        p1 = self._write(
            "single.md",
            CLEAN_DOC + "\n```bash```\n1. Run:\n   ```sh```\nOwner: {Name} [EXAMPLE] GmbH CISO\n",
        )
        iss1 = check_adapted.check_file(p1, self.root, {"CISO": "Head of Security"})
        for needle in ("{Name}", "[EXAMPLE]", "GmbH", "'CISO'"):
            self.assertTrue(any(needle in i for i in iss1), f"swallowed {needle}: {iss1}")

        # 2. 4-backtick block containing ``` and tilde fence containing ``` must close properly.
        p2 = self._write(
            "nested.md",
            CLEAN_DOC
            + "\n````markdown\n```\n{IgnoredInside}\n````\n"
            + "~~~~markdown\n```\nGmbH\n~~~~\n"
            + "Outside: {CaughtOutside}\n",
        )
        iss2 = check_adapted.check_file(p2, self.root, {})
        self.assertTrue(any("{CaughtOutside}" in i for i in iss2), iss2)
        self.assertFalse(any("IgnoredInside" in i or "GmbH" in i for i in iss2), iss2)

        # 3. Unclosed fence at EOF is flagged as [ERROR].
        p3 = self._write("unclosed.md", CLEAN_DOC + "\n```bash\necho hi\n")
        iss3 = check_adapted.check_file(p3, self.root, {})
        self.assertTrue(any("unclosed fenced code block" in i for i in iss3), iss3)

        # 4. Unlabelled plain form block still checks canonical roles and explicit template markers.
        p4 = self._write("form.md", CLEAN_DOC + "\n```\nCISO template approval ref:\n[EXAMPLE]\n```\n")
        iss4 = check_adapted.check_file(p4, self.root, {"CISO": "Head of Security"})
        self.assertTrue(any("'CISO'" in i for i in iss4), iss4)
        self.assertTrue(any("[EXAMPLE]" in i for i in iss4), iss4)

    def test_catches_missing_and_escaping_links_across_markdown_syntaxes(self) -> None:
        docs = self.root / "adapted"
        docs.mkdir()
        (self.root / "outside.md").write_text(CLEAN_DOC, encoding="utf-8")
        (docs / "sibling doc.md").write_text(CLEAN_DOC, encoding="utf-8")
        (docs / "doc.md").write_text(
            CLEAN_DOC
            + '\nSee [Sibling](sibling%20doc.md), [Ext](https://example.com/a.md), `[Code](fake.md)`, '
            + '[Missing](risk-acceptance-criteria.md#section), '
            + '[Titled](titled.md "Policy (v1)"), '
            + '[Spaced](spaced doc.md), '
            + '[Angle](<angle doc.md#sec> "Title"), '
            + '[Upper](UPPER.MD), '
            + '[Ref][r], and [Escape](../outside.md).\n\n'
            + '[r]: missing-ref.md "Ref title"\n',
            encoding="utf-8",
        )
        issues = check_adapted.check_file(docs / "doc.md", docs, {})
        for expected in (
            "risk-acceptance-criteria.md",
            "titled.md",
            "spaced doc.md",
            "angle doc.md",
            "UPPER.MD",
            "missing-ref.md",
            "link escapes adapted folder: ../outside.md",
        ):
            self.assertTrue(any(expected in i for i in issues), f"missed {expected}: {issues}")
        self.assertFalse(any("sibling%20doc.md" in i or "fake.md" in i or "example.com" in i for i in issues), issues)

    def test_catches_plural_lowercase_hyphenated_and_spelled_out_canonical_roles(self) -> None:
        path = self._write(
            "doc.md",
            CLEAN_DOC
            + "\nAsset Owners and System Owners review access. Line Managers and line-manager leads approve.\n"
            + "| Control owner | Alice |\n"
            + "The Chief Information Security Officer and Data Protection Officer sign off. The COO advises.\n",
        )
        roles = {
            "Asset Owner": "Data Owner",
            "System Owner": "Service Lead",
            "Line Manager": "People Manager",
            "Control Owner": "Control Steward",
            "CISO": "Head of Security",
            "DPO": "Privacy Lead",
            "COO (Chief Operating Officer)": None,
        }
        issues = check_adapted.check_file(path, self.root, roles)
        for role in ("'Asset Owner'", "'System Owner'", "'Line Manager'", "'Control Owner'", "'CISO'", "'DPO'", "'COO (Chief Operating Officer)'"):
            self.assertTrue(any(role in i for i in issues), f"missed {role}: {issues}")

    def test_target_title_containing_canonical_role_and_alias_expansion_not_false_positive(self) -> None:
        doc = CLEAN_DOC.replace("Head of Security", "Fractional CISO")
        path = self._write("doc.md", doc)
        issues = check_adapted.check_file(path, self.root, {"CISO": "Fractional CISO"})
        self.assertEqual(issues, [])

        # Standalone leftover CISO alongside Fractional CISO must still be caught.
        path2 = self._write("doc2.md", doc + "\nThe CISO also signs.\n")
        issues2 = check_adapted.check_file(path2, self.root, {"CISO": "Fractional CISO"})
        self.assertEqual(len(issues2), 1, issues2)
        self.assertIn("canonical role 'CISO'", issues2[0])

        # Mapping CISO -> Chief Information Security Officer must allow the target while catching bare CISO.
        roles_file = self._write(
            "expand.json",
            json.dumps(
                {
                    "CISO": "Chief Information Security Officer",
                    "ISMS Manager": "Chief Information Security Officer",
                }
            ),
        )
        loaded = check_adapted._load_roles(roles_file)
        doc3 = CLEAN_DOC.replace("Head of Security", "Chief Information Security Officer").replace(
            "Security Lead", "Chief Information Security Officer"
        )
        p3 = self._write("doc3.md", doc3)
        self.assertEqual(check_adapted.check_file(p3, self.root, loaded), [])
        p4 = self._write("doc4.md", doc3 + "\nThe CISO approves.\n")
        iss4 = check_adapted.check_file(p4, self.root, loaded)
        self.assertTrue(any("canonical role 'CISO'" in i for i in iss4), iss4)

    def test_role_map_rejects_chains_empty_strings_and_prose_values(self) -> None:
        self._write("doc.md", CLEAN_DOC)
        bad_maps = [
            ("chain.json", {"COO": "CEO", "CEO": "Managing Director"}, "chains"),
            ("empty.json", {"CISO": ""}, "empty string"),
            ("prose1.json", {"COO": "merged into CEO"}, "prose"),
            ("prose2.json", {"COO": "not used"}, "prose"),
        ]
        for fname, payload, needle in bad_maps:
            rp = self._write(fname, json.dumps(payload))
            rc, _, err = self._run_main([str(self.root / "doc.md"), "--roles", str(rp)])
            self.assertEqual(rc, 2, f"{fname} should exit 2: {err}")
            self.assertIn(needle, err)

    def test_sod_role_map_collisions_detected(self) -> None:
        self._write("doc.md", CLEAN_DOC)
        # Hard SoD error: Internal ISMS Auditor shares title with CISO / ISMS Manager.
        bad_sod = self._write(
            "sod-bad.json",
            json.dumps(
                {
                    "CISO": "Head of Security",
                    "ISMS Manager": "Head of Security",
                    "Internal ISMS Auditor": "Head of Security",
                }
            ),
        )
        rc, out, _ = self._run_main([str(self.root / "doc.md"), "--roles", str(bad_sod), "--allow-open"])
        self.assertEqual(rc, 1, out)
        self.assertIn("[ERROR] role-map: SoD conflict (ISO/IEC 27001 9.2.2)", out)
        self.assertIn("[OPEN] role-map: SoD review", out)

        # Merge of ISMS Manager + CISO alone is [OPEN] (passes with --allow-open, fails default).
        warn_sod = self._write(
            "sod-warn.json",
            json.dumps({"CISO": "Head of Security", "ISMS Manager": "Head of Security"}),
        )
        rc_def, out_def, _ = self._run_main([str(self.root / "doc.md"), "--roles", str(warn_sod)])
        self.assertEqual(rc_def, 1, out_def)
        rc_open, out_open, _ = self._run_main(
            [str(self.root / "doc.md"), "--roles", str(warn_sod), "--allow-open"]
        )
        self.assertEqual(rc_open, 0, out_open)

    def test_catches_german_governance_and_statutory_terms_and_respects_keep_german(self) -> None:
        path = self._write(
            "doc.md",
            CLEAN_DOC
            + "\nRetain per § 257 HGB and § 147 AO. Cookies per § 25 (2) TDDDG. "
            + "Approved by Geschäftsführung and Geschäftsführers. Aufsichtsrats and Beirats review. "
            + "Interne Meldestelle under German General Equal Treatment Act (AGG). Align with BSI TR-02102.\n",
        )
        issues = check_adapted.check_file(path, self.root, {})
        for term in ("HGB", "AO", "TDDDG", "Geschäftsführung", "Geschäftsführer", "Aufsichtsrat", "Beirat", "interne Meldestelle", "AGG", "BSI TR"):
            self.assertTrue(any(f"'{term}'" in i for i in issues), f"missing {term}: {issues}")

        # --keep-german allows German organizations to pass cleanly.
        self.assertEqual(check_adapted.check_file(path, self.root, {}, keep_german=True), [])
        rc, out, _ = self._run_main([str(path), "--keep-german"])
        self.assertEqual(rc, 0, out)

    def test_german_short_acronyms_do_not_match_inside_other_words_or_nist_ao(self) -> None:
        path = self._write(
            "doc.md",
            CLEAN_DOC
            + "\nCHAOS engineering and DAO governance.\n"
            + "The Authorizing Official (AO) grants Authority to Operate under NIST RMF.\n",
        )
        issues = check_adapted.check_file(path, self.root, {})
        self.assertEqual(issues, [])

    def test_framework_mapping_checks_case_bullets_empty_extra_and_normative_prose(self) -> None:
        self.assertTrue(check_adapted.FRAMEWORK_PATTERNS, "expected FRAMEWORK_PATTERNS to load")
        doc = (
            "# Policy\n\nBody.\nAdapted from Michael Huber (CC BY 4.0)\n\n"
            "## Framework Mapping\n\n"
            "- ISO 27001: 5.3, A.99.99\n"
            "* UnknownFW: 1.0\n"
            "- ISO 27002: \n"
            "- missing-colon-bullet\n"
            "- ISO 42001: A.2 The organization shall document AI policies verbatim\n"
            "- DORA: Article 6\n"
            "- HIPAA: 164.312(a)(1), The covered entity shall implement technical policies\n"
        )
        path = self._write("doc.md", doc)
        issues = check_adapted.check_file(path, self.root, {}, allow_frameworks={"DORA", "HIPAA"})
        self.assertTrue(any("A.99.99" in i for i in issues), issues)
        self.assertTrue(any("UnknownFW" in i for i in issues), issues)
        self.assertTrue(any("empty framework mapping for 'ISO 27002'" in i for i in issues), issues)
        self.assertTrue(any("malformed" in i for i in issues), issues)
        self.assertTrue(any("ISO 42001" in i for i in issues), issues)
        self.assertTrue(any("normative prose" in i and "HIPAA" in i for i in issues), issues)
        self.assertFalse(any("DORA" in i for i in issues), issues)

        # Empty Framework mapping section is also flagged.
        empty_fw = self._write(
            "empty-fw.md",
            "# Policy\n\n## Framework mapping\n\n## Scope\nAcme.\nAdapted from Michael Huber (CC BY 4.0)\n",
        )
        iss_empty = check_adapted.check_file(empty_fw, self.root, {})
        self.assertTrue(any("empty Framework mapping section" in i for i in iss_empty), iss_empty)

    def test_every_framework_mapping_section_is_checked(self) -> None:
        for heading, newline, first in (
            ("## Framework mapping", "\n", "- ISO 27001: 5.3"),
            ("### FRAMEWORK Mapping ###", "\r\n", "* ISO 27002: 8.13, 8.14"),
            ("## Framework\tmapping", "\n", "- ISO 42001: A.2"),
        ):
            with self.subTest(heading=heading, newline=newline, first=first):
                for ident in ("A.8.13", "A.99.99"):
                    doc = newline.join((
                        "# Policy", "", "Adapted from Michael Huber (CC BY 4.0)", "",
                        "## Framework mapping", "", first, "",
                        heading, "", f"* ISO 27001: {ident}", "",
                        "## Scope", "", "Example.", "",
                    ))
                    path = self._write("two-mappings.md", doc)
                    issues = check_adapted.check_file(path, self.root, {})
                    if ident == "A.8.13":
                        self.assertEqual([], issues)
                    else:
                        self.assertTrue(any("A.99.99" in issue for issue in issues), issues)

    def test_known_framework_in_other_case_and_untidy_id_lists_are_reported(self) -> None:
        def issues(mapping: str) -> list[str]:
            path = self._write(
                "mapping.md",
                f"# Policy\n\n## Framework mapping\n\n{mapping}\n\n## Scope\nAcme.\nAdapted from Michael Huber (CC BY 4.0)\n",
            )
            return check_adapted.check_file(path, self.root, {}, allow_frameworks={"iso 27001", "DORA"})

        self.assertEqual([], issues("- ISO 27001: 5.3, 6.1\n- DORA: Article 6"))
        for mapping, expected in (
            ("- iso 27001: A.99.99", "write the framework 'iso 27001' as 'ISO 27001'"),
            ("- ISO 27002: 8.13, , ", "stray comma"),
            ("- ISO 27002: 8.13, 8.13", "lists an ID twice"),
            ("- ISO 27002: 8.13\n- ISO 27002: 8.14", "two framework mapping lines"),
            ("- DORA: Article 6,", "stray comma"),
        ):
            with self.subTest(mapping=mapping):
                self.assertTrue(any(expected in issue for issue in issues(mapping)), issues(mapping))

    def test_attribution_requires_unnegated_licence_and_author_outside_code_fences(self) -> None:
        # Missing CC BY 4.0.
        p1 = self._write("no-lic.md", CLEAN_DOC.replace("CC BY 4.0", "Proprietary"))
        iss1 = check_adapted.check_file(p1, self.root, {})
        self.assertEqual(len(iss1), 1, iss1)
        self.assertIn("CC BY 4.0", iss1[0])

        # Missing author credit.
        p2 = self._write("no-author.md", CLEAN_DOC.replace("Michael Huber's ISMS templates", "upstream templates"))
        iss2 = check_adapted.check_file(p2, self.root, {})
        self.assertEqual(len(iss2), 1, iss2)
        self.assertIn("author credit", iss2[0])

        # Negated or inside fenced code block fails.
        p3 = self._write(
            "negated.md",
            CLEAN_DOC.replace(
                "Adapted from Michael Huber's ISMS templates (CC BY 4.0)",
                "```txt\nAdapted from Michael Huber (CC BY 4.0)\n```\nNot CC BY 4.0. Michael Huber.",
            ),
        )
        iss3 = check_adapted.check_file(p3, self.root, {})
        self.assertTrue(any("no CC BY 4.0 attribution" in i for i in iss3), iss3)

        # Valid SPDX CC-BY-4.0 and Creative Commons Attribution 4.0 both pass.
        p4 = self._write("spdx.md", CLEAN_DOC.replace("CC BY 4.0", "CC-BY-4.0"))
        self.assertEqual(check_adapted.check_file(p4, self.root, {}), [])
        p5 = self._write("full.md", CLEAN_DOC.replace("CC BY 4.0", "Creative Commons Attribution 4.0"))
        self.assertEqual(check_adapted.check_file(p5, self.root, {}), [])

    def test_single_file_mode_and_allow_open_flag(self) -> None:
        p = self._write("draft.md", CLEAN_DOC + "\nOwner: {Name}\nSee [Other](other.md).\n")
        rc1, out1, _ = self._run_main([str(p)])
        self.assertEqual(rc1, 1, out1)
        self.assertIn("0 error(s), 2 open", out1)

        rc2, out2, _ = self._run_main([str(p), "--allow-open"])
        self.assertEqual(rc2, 0, out2)

        # Adding a hard [ERROR] fails even with --allow-open.
        p_err = self._write("err.md", CLEAN_DOC + "\nOwner: {Name}\n[EXAMPLE]\n")
        rc3, out3, _ = self._run_main([str(p_err), "--allow-open"])
        self.assertEqual(rc3, 1, out3)
        self.assertIn("1 error(s), 1 open", out3)

        # --roles - reads role map JSON from stdin.
        proc = subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "check_adapted.py"), str(p), "--roles", "-", "--allow-open"],
            input=json.dumps({"CISO": "Head of Security"}),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)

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

    def test_handles_broken_symlink_md_directory_and_non_utf8_cleanly(self) -> None:
        self._write("good.md", CLEAN_DOC)
        (self.root / "dir.md").mkdir()
        (self.root / "broken.md").symlink_to(self.root / "does-not-exist.md")
        (self.root / "latin1.md").write_bytes(b"# Policy\nGesch\xe4ftsf\xfchrung\n")

        rc, out, err = self._run_main([str(self.root)])
        self.assertEqual(rc, 1, out + err)
        self.assertIn("broken.md: cannot read file as UTF-8", out)
        self.assertIn("latin1.md: cannot read file as UTF-8", out)
        self.assertNotIn("dir.md", out)

    def test_cli_invalid_inputs_return_exit_2(self) -> None:
        self._write("doc.md", CLEAN_DOC)
        txt_file = self._write("notes.txt", "hello")

        rc, _, err = self._run_main([str(self.root / "does-not-exist")])
        self.assertEqual(rc, 2)
        self.assertIn("not a folder", err)

        rc, _, err = self._run_main([str(txt_file)])
        self.assertEqual(rc, 2)
        self.assertIn("not a Markdown file", err)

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

    def test_standalone_execution_outside_repo_still_validates_frameworks(self) -> None:
        standalone = self.root / "check_adapted.py"
        shutil.copy2(SCRIPTS_DIR / "check_adapted.py", standalone)
        docs = self.root / "docs"
        docs.mkdir()
        (docs / "policy.md").write_text(CLEAN_DOC, encoding="utf-8")

        proc_ok = subprocess.run(
            [sys.executable, str(standalone), str(docs)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_ok.returncode, 0, proc_ok.stdout + proc_ok.stderr)
        self.assertIn("--roles not provided", proc_ok.stderr)

        (docs / "bad.md").write_text(
            CLEAN_DOC.replace("- ISO 27002: 5.3, 5.15, 5.16", "- ISO 27001: A.99.99\n- FakeFW: 1"),
            encoding="utf-8",
        )
        proc_bad = subprocess.run(
            [sys.executable, str(standalone), str(docs)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc_bad.returncode, 1, proc_bad.stdout + proc_bad.stderr)
        self.assertIn("A.99.99", proc_bad.stdout)
        self.assertIn("FakeFW", proc_bad.stdout)

    def test_real_upstream_templates_cannot_slip_past_with_naive_adaptation(self) -> None:
        tpl_dir = REPO_ROOT / "isms-templates"
        if not tpl_dir.is_dir():
            self.skipTest("running outside repository")
        roles = {
            "CISO": "Head of Security",
            "DPO": "Privacy Lead",
            "Control Owner": "Control Steward",
            "ISMS Manager": "Security Lead",
        }
        expectations = {
            "privacy-policy.md": ["[website removed]", "+XX XXX XXX XXXX", "[Legal Entity Name]", "'CISO'", "'DPO'"],
            "project-documentation.md": ["[TEMPLATE — complete before use]", "'CISO'", "'DPO'"],
            "human-resources-security-policy.md": ["'AGG'", "'CISO'"],
            "register-of-agreements-with-external-parties.md": ["'CISO'"],
            "scope-of-the-isms.md": ["unfilled-template notice", "[products and services]", "'CISO'"],
            "ai-agent-governance-control.md": ["'Control Owner'", "'CISO'"],
        }
        for fname, must_catch in expectations.items():
            # Strip only exact short acronym CISO/DPO/ISMS Manager (leaving spelled-out, lowercase, brackets, AGG, fenced forms).
            txt = (tpl_dir / fname).read_text(encoding="utf-8")
            txt = re.sub(r"\b(?:ISMS Manager|DPO)\b", "ReplacedRole", txt)
            txt = re.sub(r"\[(?:contact removed|EXAMPLE)\]", "replaced", txt)
            txt = re.sub(r"\]\([^)]+\.md(?:#[^)]*)?\)", "](https://wiki.acme.example/doc)", txt)
            # Keep CISO inside fenced form in register-of-agreements; replace bare CISO in prose only for that file.
            if fname == "register-of-agreements-with-external-parties.md":
                prose_part, rest = txt.split("```", 1)
                prose_part = re.sub(r"\bCISO\b", "Head of Security", prose_part)
                txt = prose_part + "```" + rest
            else:
                txt = re.sub(r"\bCISO\b", "Head of Security", txt)
            p = self._write(fname, txt)
            issues = check_adapted.check_file(p, self.root, roles)
            for needle in must_catch:
                self.assertTrue(
                    any(needle in i for i in issues),
                    f"{fname}: expected checker to catch {needle!r}, got {issues}",
                )


if __name__ == "__main__":
    unittest.main()
