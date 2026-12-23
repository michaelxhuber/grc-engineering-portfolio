"""Unit and schema-conformance tests for evidence/oscal.py (NIST OSCAL 1.2.2 AR)."""
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path
import re
import tempfile
import unittest
from unittest import mock
from unittest.mock import patch

import collect
import dashboard
import oscal


def _sample_register(collected_at="2026-12-04T09:30:00+00:00"):
    """Build a realistic 16-control register matching collect.CONTROLS with pass, fail, and stale rows."""
    controls = []
    for idx, (cid, name, _fn, window_h, template) in enumerate(collect.CONTROLS):
        if idx == 0:
            status = "fail"
            ev_time = None
            detail = "1 direct push found without pull request review"
        elif idx == 1:
            status = "stale"
            ev_time = "2026-11-20T08:00:00+00:00"
            detail = "last CI run was 14 days ago"
        else:
            status = "pass"
            ev_time = "2026-12-04T09:00:00+00:00"
            detail = f"{cid} verified clean"
        controls.append(
            {
                "control": cid,
                "name": name,
                "status": status,
                "detail": detail,
                "evidence_time": ev_time,
                "freshness_window_hours": window_h,
                "template": template,
            }
        )
    return {"collected_at": collected_at, "controls": controls}


class OscalAssessmentResultsTests(unittest.TestCase):
    def test_all_16_collector_controls_have_explicit_method_mappings(self):
        control_ids = {cid for cid, *_ in collect.CONTROLS}
        self.assertEqual(control_ids, set(oscal.CONTROL_METHODS.keys()))
        for cid, methods in oscal.CONTROL_METHODS.items():
            self.assertTrue(methods, f"{cid} has no OSCAL methods")
            self.assertTrue(set(methods).issubset(oscal.VALID_OSCAL_METHODS))

    def test_findings_name_the_tested_part_and_match_the_traceability_records(self):
        self.assertEqual({cid for cid, *_ in collect.CONTROLS}, set(oscal.CONTROL_OBJECTIVES))
        result = oscal.build_assessment_results(_sample_register())["assessment-results"]["results"][0]
        names = {cid: name for cid, name, *_ in collect.CONTROLS}
        for finding in result["findings"]:
            props = {p["name"]: p["value"] for p in finding["props"]}
            cid = props["control-id"]
            with self.subTest(control=cid):
                tested = oscal.CONTROL_OBJECTIVES[cid][1]
                self.assertEqual("partial", props["coverage"])
                self.assertEqual(f"{cid} {tested}", finding["target"]["title"])
                self.assertEqual(f"{cid} {tested}: {props['collector-status']}", finding["title"])
                self.assertNotEqual(names[cid], tested)
                self.assertIn("does not show whether the whole control is effective", finding["description"])
        trace = json.loads((Path(__file__).resolve().parents[1] / "traceability.json").read_text(encoding="utf-8"))
        recorded = {r["control_id"]: r["evidence_id"] for r in trace["mappings"]
                    if r["implementation"].startswith("evidence-collector/")}
        emitted = {
            {p["name"]: p["value"] for p in f["props"]}["control-id"]: f["target"]["target-id"]
            for f in result["findings"]
        }
        self.assertEqual(recorded, emitted)

    def test_no_output_says_that_a_control_passed(self):
        """A check covers part of a control, so the outputs count checks and state the limit."""
        claim = re.compile(
            r"\bcontrols?\b[^.|<>\n]{0,20}\b(?:pass(?:es|ed)?|satisfied|met|compliant)\b"
            r"|\b(?:pass(?:ed|ing)|satisfied|met|compliant)\b[^.|<>\n]{0,20}\bcontrols?\b"
            r"|\b\d+\s*%\s*(?:of\s+(?:checks|controls)\b|pass(?:ed)?|satisfied|compliant)"
            r"|% of checks|controls-(?:total|pass|fail|stale)",
            re.I,
        )
        for bad_phrase in (
            "13 of 14 controls satisfied",
            "All 14 controls pass",
            "13 satisfied controls",
            "14 passed controls",
            "COMPLIANT CONTROL",
            "50 % of checks passed",
            "100% passed",
            "controls-pass",
        ):
            with self.subTest(bad_phrase=bad_phrase):
                self.assertRegex(bad_phrase, claim)
        for ok_phrase in (
            "The checks test parts of 14 Annex A controls. A pass does not show that a whole control is effective.",
            "13 of 14 checks passed (1 fail, 0 stale).",
            "Each check tests part of a control. A pass does not show that the whole control is effective.",
            "Wrote 14 checks: A.8.32 pass, A.8.29 pass",
        ):
            with self.subTest(ok_phrase=ok_phrase):
                self.assertNotRegex(ok_phrase, claim)
        for all_pass in (True, False):
            register = _sample_register()
            if all_pass:
                for row in register["controls"]:
                    row.update(status="pass", evidence_time=row["evidence_time"] or register["collected_at"])
            with self.subTest(all_pass=all_pass), tempfile.TemporaryDirectory() as td:
                out = Path(td)
                (out / "evidence-register.json").write_text(json.dumps(register), encoding="utf-8")
                history = "2026-12-04T08:00:00+00:00 " + " ".join(
                    f"{r['control']}={r['status']}" for r in register["controls"]) + "\n"
                (out / "history.log").write_text(history, encoding="utf-8")
                dashboard.build(out)
                now = dt.datetime.fromisoformat("2026-12-04T09:30:00+00:00")
                buf = io.StringIO()
                with (
                    mock.patch.object(collect, "STATE", out),
                    mock.patch.object(collect, "OUT", out),
                    mock.patch.object(collect, "NOW", now),
                    mock.patch.object(collect, "collect", return_value=register),
                    mock.patch.object(collect, "OSCAL", False),
                    mock.patch.object(collect, "SBOM", False),
                    mock.patch.object(collect, "HISTORY", False),
                    mock.patch("sys.stdout", buf),
                ):
                    self.assertEqual(0, collect.main([]))
                page = (out / "Evidence register.md").read_text(encoding="utf-8")
                self.assertIn("checks passed in every run", page)
                self.assertNotRegex(buf.getvalue(), claim)
                self.assertIn("checks:", buf.getvalue())
                texts = {
                    "markdown": page,
                    "dashboard": (out / "dashboard.html").read_text(encoding="utf-8"),
                    "oscal": json.dumps(oscal.build_assessment_results(register)),
                }
                for name, text in texts.items():
                    self.assertIsNone(claim.search(text), name)
                    self.assertIn("does not show that", text, name)
        sample_oscal = (Path(__file__).resolve().parent / "sample" / "oscal-assessment-results.json").read_text(encoding="utf-8")
        self.assertIsNone(claim.search(sample_oscal), "sample/oscal-assessment-results.json")

    def test_builds_valid_oscal_122_document_with_referential_integrity(self):
        reg = _sample_register()
        raw_bytes = (json.dumps(reg, indent=2) + "\n").encode("utf-8")
        expected_sha = hashlib.sha256(raw_bytes).hexdigest()

        doc = oscal.build_assessment_results(reg, register_sha256=expected_sha)
        self.assertEqual([], oscal.validate_document(doc))

        ar = doc["assessment-results"]
        self.assertEqual(ar["metadata"]["oscal-version"], "1.2.2")
        self.assertEqual(ar["metadata"]["published"], "2026-12-04T09:30:00Z")
        self.assertEqual(ar["import-ap"]["href"], f"#{oscal.AP_RESOURCE_UUID}")

        res = ar["results"][0]
        props = {p["name"]: p["value"] for p in res["props"]}
        self.assertEqual(props["framework"], "ISO/IEC 27001:2022")
        self.assertEqual(props["checks-total"], str(len(collect.CONTROLS)))
        self.assertEqual(props["checks-fail"], "1")
        self.assertEqual(props["checks-stale"], "1")
        self.assertEqual(props["checks-pass"], str(len(collect.CONTROLS) - 2))

        selected = [c["control-id"] for c in res["reviewed-controls"]["control-selections"][0]["include-controls"]]
        self.assertEqual(selected, [c["control"] for c in reg["controls"]])
        self.assertEqual(len(res["observations"]), len(collect.CONTROLS))
        self.assertEqual(len(res["findings"]), len(collect.CONTROLS))

        # Back-matter binds the exact SHA-256 of evidence-register.json.
        reg_res = [r for r in ar["back-matter"]["resources"] if r["uuid"] == oscal.REGISTER_RESOURCE_UUID][0]
        self.assertEqual(
            reg_res["rlinks"][0]["hashes"],
            [{"algorithm": "SHA-256", "value": expected_sha}],
        )

    def test_fail_closed_status_and_freshness_expiry_mapping(self):
        reg = _sample_register()
        doc = oscal.build_assessment_results(reg)
        res = doc["assessment-results"]["results"][0]

        findings_by_cid = {
            next(p["value"] for p in f["props"] if p["name"] == "control-id"): f
            for f in res["findings"]
        }
        obs_by_cid = {
            next(p["value"] for p in o["props"] if p["name"] == "control-id"): o
            for o in res["observations"]
        }

        # Fail row (evidence_time=None) -> not-satisfied / fail, falls back to collected_at, no expires
        f_fail = findings_by_cid["A.8.32"]
        self.assertEqual(f_fail["target"]["status"]["state"], "not-satisfied")
        self.assertEqual(f_fail["target"]["status"]["reason"], "fail")
        o_fail = obs_by_cid["A.8.32"]
        self.assertEqual(o_fail["collected"], "2026-12-04T09:30:00Z")
        self.assertNotIn("expires", o_fail)

        # Stale row -> fail-closed not-satisfied / other + explicit remarks + expires timestamp
        f_stale = findings_by_cid["A.8.29"]
        self.assertEqual(f_stale["target"]["status"]["state"], "not-satisfied")
        self.assertEqual(f_stale["target"]["status"]["reason"], "other")
        self.assertIn("freshness window", f_stale["target"]["status"]["remarks"])
        o_stale = obs_by_cid["A.8.29"]
        self.assertEqual(o_stale["collected"], "2026-11-20T08:00:00Z")
        self.assertEqual(o_stale["expires"], "2026-11-27T08:00:00Z")

        # Pass row -> satisfied / pass + exact expires = evidence_time + window_hours
        f_pass = findings_by_cid["A.8.13"]
        self.assertEqual(f_pass["target"]["status"]["state"], "satisfied")
        self.assertEqual(f_pass["target"]["status"]["reason"], "pass")
        o_pass = obs_by_cid["A.8.13"]
        self.assertEqual(o_pass["collected"], "2026-12-04T09:00:00Z")
        self.assertEqual(o_pass["expires"], "2026-12-11T09:00:00Z")

    def test_document_uuid_rotates_on_change_and_is_deterministic_for_identical_input(self):
        reg1 = _sample_register("2026-12-04T09:30:00+00:00")
        reg2 = _sample_register("2026-12-04T10:00:00+00:00")
        doc1a = oscal.build_assessment_results(reg1)
        doc1b = oscal.build_assessment_results(reg1)
        doc2 = oscal.build_assessment_results(reg2)
        self.assertEqual(doc1a["assessment-results"]["uuid"], doc1b["assessment-results"]["uuid"])
        self.assertNotEqual(doc1a["assessment-results"]["uuid"], doc2["assessment-results"]["uuid"])

    def test_rejects_invalid_register_inputs_fail_closed(self):
        for bad in (
            {},
            {"collected_at": "2026-12-04T09:00:00Z", "controls": []},
            {"collected_at": "2026-12-04T09:00:00Z", "controls": [{"control": "A.8.13", "name": "Backup", "status": "skipped", "freshness_window_hours": 24}]},
            {"collected_at": "2026-12-04T09:00:00Z", "controls": [{"control": "123-bad", "name": "Backup", "status": "pass", "freshness_window_hours": 24}]},
            {"collected_at": "2026-12-04T09:00:00Z", "controls": [{"control": "A.8.13", "name": "Backup", "status": "pass", "freshness_window_hours": 0}]},
        ):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                oscal.build_assessment_results(bad)

    def test_validator_catches_dangling_references_and_bad_state(self):
        doc = oscal.build_assessment_results(_sample_register())
        doc["assessment-results"]["import-ap"]["href"] = "#00000000-0000-4000-8000-000000000000"
        doc["assessment-results"]["results"][0]["findings"][0]["target"]["status"]["state"] = "unknown"
        errs = oscal.validate_document(doc)
        self.assertTrue(any("Dangling import-ap" in e for e in errs), errs)
        self.assertTrue(any("invalid target.status.state" in e for e in errs), errs)

    def test_cli_generates_and_validates_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            reg_file = root / "evidence-register.json"
            out_file = root / "oscal-assessment-results.json"
            reg_file.write_text(json.dumps(_sample_register(), indent=2) + "\n", encoding="utf-8")
            self.assertEqual(0, oscal.main([str(reg_file), "-o", str(out_file)]))
            self.assertTrue(out_file.is_file())
            self.assertEqual(0, oscal.main(["--validate", str(out_file)]))

    def test_collect_main_publishes_oscal_to_state_and_out_and_respects_flags(self):
        reg = _sample_register()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            state_dir = root / "state"
            out_dir = root / "out"
            with patch.object(collect, "collect", return_value=reg), \
                 patch.object(collect, "STATE", state_dir), \
                 patch.object(collect, "OUT", out_dir), \
                 patch.object(collect, "HISTORY", True), \
                 patch.object(collect, "OSCAL", True), \
                 patch.object(collect, "SBOM", False):
                # --check --oscal writes nothing and emits valid OSCAL JSON to stdout
                buf = io.StringIO()
                with patch("sys.stdout", buf):
                    rc = collect.main(["--check", "--oscal"])
                self.assertEqual(0, rc)
                self.assertFalse(state_dir.exists())
                self.assertFalse(out_dir.exists())
                checked_doc = json.loads(buf.getvalue())
                self.assertEqual([], oscal.validate_document(checked_doc))

                # Real run writes oscal-assessment-results.json to STATE and publishes copy to OUT
                with patch("sys.stdout", io.StringIO()):
                    rc = collect.main([])
                self.assertEqual(0, rc)
                state_oscal = state_dir / oscal.OUTPUT_NAME
                out_oscal = out_dir / oscal.OUTPUT_NAME
                self.assertTrue(state_oscal.is_file())
                self.assertTrue(out_oscal.is_file())
                self.assertEqual(state_oscal.read_text(encoding="utf-8"), out_oscal.read_text(encoding="utf-8"))
                self.assertEqual([], oscal.validate_document(json.loads(out_oscal.read_text(encoding="utf-8"))))

                # Verify SHA-256 in back-matter matches the written evidence-register.json byte-for-byte
                reg_sha = hashlib.sha256((state_dir / "evidence-register.json").read_bytes()).hexdigest()
                parsed = json.loads(out_oscal.read_text(encoding="utf-8"))
                reg_res = [
                    r for r in parsed["assessment-results"]["back-matter"]["resources"]
                    if r["uuid"] == oscal.REGISTER_RESOURCE_UUID
                ][0]
                self.assertEqual(reg_res["rlinks"][0]["hashes"][0]["value"], reg_sha)

    def test_collect_main_skips_oscal_when_disabled(self):
        reg = _sample_register()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            with patch.object(collect, "collect", return_value=reg), \
                 patch.object(collect, "STATE", root), \
                 patch.object(collect, "OUT", root), \
                 patch.object(collect, "HISTORY", False), \
                 patch.object(collect, "OSCAL", False), \
                 patch.object(collect, "SBOM", False), \
                 patch("sys.stdout", io.StringIO()):
                self.assertEqual(0, collect.main([]))
                self.assertTrue((root / "evidence-register.json").is_file())
                self.assertFalse((root / oscal.OUTPUT_NAME).exists())

    def test_collect_controls_template_and_oscal_identifiers(self):
        """Every collect.CONTROLS row maps to a real ISMS template with matching ISO 27002 clause and OSCAL target-id."""
        import re
        tpl_dir = Path(__file__).resolve().parent.parent / "isms-templates"
        by_title = {}
        for p in tpl_dir.glob("*.md"):
            txt = p.read_text(encoding="utf-8")
            title = txt.splitlines()[0].lstrip("# ").strip()
            m_iso2 = re.search(r"^- ISO 27002: (.+)$", txt, re.M)
            clauses = {c.strip() for c in m_iso2.group(1).split(",")} if m_iso2 else set()
            by_title[title] = clauses

        controls_by_id = {cid: tpl for cid, _, _, _, tpl in collect.CONTROLS}
        self.assertEqual(controls_by_id["A.8.29"], "Secure Development and Testing Control")

        reg_rows = []
        for cid, name, _, window_h, template in collect.CONTROLS:
            self.assertIn(template, by_title, f"{cid} references missing template {template!r}")
            iso2_id = cid.removeprefix("A.")
            self.assertIn(
                iso2_id,
                by_title[template],
                f"{cid} template {template!r} does not map ISO 27002 clause {iso2_id}",
            )
            reg_rows.append(
                {
                    "control": cid,
                    "name": name,
                    "status": "pass",
                    "detail": "synthetic check",
                    "evidence_time": "2026-12-19T00:00:00+00:00",
                    "freshness_window_hours": window_h,
                    "template": template,
                }
            )
        doc = oscal.build_assessment_results(
            {"collected_at": "2026-12-19T00:05:00+00:00", "controls": reg_rows}
        )
        findings = doc["assessment-results"]["results"][0]["findings"]
        emitted_targets = {f["target"]["target-id"] for f in findings}
        for cid, _, _, _, template in collect.CONTROLS:
            target = f"{cid}.{oscal.CONTROL_OBJECTIVES[cid][0]}"
            self.assertIn(target, emitted_targets)
            match = [f for f in findings if f["target"]["target-id"] == target][0]
            props = {p["name"]: p["value"] for p in match["props"]}
            self.assertEqual(props["control-id"], cid)
            self.assertEqual(props["applies-template"], template)

    def test_official_nist_v122_json_schema_conformance(self):
        schema_path = os.environ.get("OSCAL_SCHEMA_PATH", "")
        if not schema_path:
            self.skipTest("OSCAL_SCHEMA_PATH not set (validated in CI against NIST v1.2.2 schema)")
        import jsonschema  # type: ignore[import-untyped]
        import regex as re_unicode  # type: ignore[import-untyped]

        def _unicode_pattern(validator, patrn, instance, schema):
            if validator.is_type(instance, "string") and not re_unicode.search(patrn, instance):
                yield jsonschema.ValidationError(f"{instance!r} does not match {patrn!r}")

        schema = json.loads(Path(schema_path).read_text(encoding="utf-8"))
        validator_cls = jsonschema.validators.extend(
            jsonschema.Draft7Validator, validators={"pattern": _unicode_pattern}
        )
        validator = validator_cls(schema)
        reg = _sample_register()
        reg_bytes = (json.dumps(reg, indent=2) + "\n").encode("utf-8")
        synthetic_doc = oscal.build_assessment_results(
            reg, register_sha256=hashlib.sha256(reg_bytes).hexdigest()
        )
        sample_path = Path(__file__).resolve().parent / "sample" / "oscal-assessment-results.json"
        sample_doc = json.loads(sample_path.read_text(encoding="utf-8"))
        documents = [("synthetic", synthetic_doc), ("sample", sample_doc)]
        if "MCP_OSCAL_PATH" in os.environ:
            path = Path(os.environ["MCP_OSCAL_PATH"])
            documents.append(("mcp-policy-gate", json.loads(path.read_bytes())))
        for label, doc in documents:
            with self.subTest(doc=label):
                self.assertEqual([], oscal.validate_document(doc))
                errors = sorted(validator.iter_errors(doc), key=lambda e: list(e.path))
                self.assertEqual(
                    [],
                    [f"{'/'.join(map(str, e.path))}: {e.message}" for e in errors],
                    f"{label} OSCAL 1.2.2 Assessment Results failed NIST JSON Schema validation",
                )


if __name__ == "__main__":
    unittest.main()
