"""Unit tests and mutation proofs for tools/validate_templates.py traceability checks."""
from __future__ import annotations

import copy
import json
import pathlib
import shutil
import tempfile
import unittest

from tools import validate_templates as vt

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


class TraceabilityValidationTests(unittest.TestCase):
    def test_live_repository_passes_templates_and_traceability(self) -> None:
        self.assertEqual([], vt.validate_templates(REPO_ROOT))

    def _stage_minimal_root(self, td: str) -> tuple[pathlib.Path, dict[str, dict[str, object]], dict]:
        root = pathlib.Path(td)
        shutil.copytree(REPO_ROOT / "evidence-collector", root / "evidence-collector")
        shutil.copytree(REPO_ROOT / "engineering" / "compliance-pipeline" / "policies",
                        root / "engineering" / "compliance-pipeline" / "policies")
        shutil.copytree(REPO_ROOT / "engineering" / "grc-labs" / "grc-policy-as-code" / "agent" / "policies",
                        root / "engineering" / "grc-labs" / "grc-policy-as-code" / "agent" / "policies")
        shutil.copytree(REPO_ROOT / "engineering" / "grc-labs" / "iam-audit",
                        root / "engineering" / "grc-labs" / "iam-audit")
        trace = json.loads((REPO_ROOT / "traceability.json").read_text(encoding="utf-8"))
        (root / "traceability.json").write_text(json.dumps(trace), encoding="utf-8")

        # Parse live artefacts directly from repo isms-templates/
        artefacts: dict[str, dict[str, object]] = {}
        for p in sorted((REPO_ROOT / "isms-templates").glob("*.md")):
            txt = p.read_text(encoding="utf-8")
            lines = txt.splitlines()
            title = lines[0][2:].strip()
            art_id = next(l.split(": ", 1)[1].strip() for l in lines[1:12] if l.startswith("- Artefact ID: "))
            iso1 = set()
            iso2 = set()
            for l in lines:
                if l.startswith("- ISO 27001: "):
                    iso1 = {c.strip() for c in l.split(": ", 1)[1].split(",") if c.strip()}
                elif l.startswith("- ISO 27002: "):
                    iso2 = {c.strip() for c in l.split(": ", 1)[1].split(",") if c.strip()}
            artefacts[art_id] = {
                "rel": p.relative_to(REPO_ROOT).as_posix(),
                "title": title,
                "iso27001": iso1,
                "iso27002": iso2,
            }
        return root, artefacts, trace

    def test_malformed_mapping_lines_are_reported(self) -> None:
        good = "- ISO 27002: 8.13, 8.14"
        cases = {
            "": "no framework mappings",
            "- ISO 27002: ": "malformed",
            "- ISO 27002: \n- SOC 2: CC6.1": "invalid ISO 27002",
            "- ISO 27002: ,": "invalid ISO 27002",
            "- ISO 27002: 8.13,": "invalid ISO 27002",
            "- ISO 27002: 8.13, , 8.14": "invalid ISO 27002",
            "- ISO 27002: 8.13, 8.13": "lists an ID twice",
            "- ISO 27002: 8.13\n- ISO 27002: 8.14": "two framework mapping lines",
        }
        with tempfile.TemporaryDirectory() as td:
            root = pathlib.Path(td)
            for name in ("isms-templates", "portfolio"):
                (root / name).mkdir()
            source = (REPO_ROOT / "isms-templates" / "backup-policy.md").read_text(encoding="utf-8")
            head, rest = source.split("\n## Framework mapping\n\n", 1)
            body = rest.split("\n\n## Template\n", 1)[1]
            words = ("malformed", "invalid ISO", "twice", "two framework", "no framework mappings")

            def mapping_problems(block: str) -> list[str]:
                (root / "isms-templates" / "backup-policy.md").write_text(
                    f"{head}\n## Framework mapping\n\n{block}\n\n## Template\n{body}", encoding="utf-8")
                return [p for p in vt.validate_templates(root) if any(word in p for word in words)]

            self.assertEqual([], mapping_problems(good))
            for block, expected in cases.items():
                with self.subTest(block=block):
                    self.assertTrue(any(expected in p for p in mapping_problems(block)), mapping_problems(block))

    def test_mutation_mismatched_clause_like_a829_to_a834_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root, artefacts, trace = self._stage_minimal_root(td)
            # Find the Audit Testing Security Control ART ID (maps 8.34, not 8.29)
            audit_art = next(k for k, v in artefacts.items() if v["title"] == "Audit Testing Security Control")
            mutated = copy.deepcopy(trace)
            for row in mutated["mappings"]:
                if row["control_id"] == "A.8.29":
                    row["artefact_id"] = audit_art
            (root / "traceability.json").write_text(json.dumps(mutated), encoding="utf-8")
            problems = vt.validate_traceability(root, artefacts)
            self.assertTrue(any("A.8.29" in p and "not mapped" in p for p in problems), problems)

    def test_mutation_missing_symbol_and_unmapped_control_fail(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root, artefacts, trace = self._stage_minimal_root(td)
            mutated = copy.deepcopy(trace)
            mutated["mappings"][0]["test"] = "evidence-collector/test_collect.py:test_does_not_exist"
            mutated["mappings"] = [r for r in mutated["mappings"] if r["control_id"] != "A.8.15"]
            (root / "traceability.json").write_text(json.dumps(mutated), encoding="utf-8")
            problems = vt.validate_traceability(root, artefacts)
            self.assertTrue(any("test_does_not_exist" in p for p in problems), problems)
            self.assertTrue(any("unmapped evidence-collector check A.8.15" in p for p in problems), problems)

    def test_wrong_or_missing_data_source_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root, artefacts, trace = self._stage_minimal_root(td)
            index = {r["evidence_id"]: i for i, r in enumerate(trace["mappings"])}

            def source_problems(evidence_id: str, value: str | None) -> list[str]:
                mutated = copy.deepcopy(trace)
                row = mutated["mappings"][index[evidence_id]]
                if value is None:
                    del row["data_source"]
                else:
                    row["data_source"] = value
                (root / "traceability.json").write_text(json.dumps(mutated), encoding="utf-8")
                return [p for p in vt.validate_traceability(root, artefacts) if "data_source" in p]

            for evidence_id, right in (("A.8.24.tls-certificates", "live"), ("IAM-010", "synthetic"),
                                       ("compliance.sc28_aws", "historical"),
                                       ("A.8.25.required-tests", "repository")):
                self.assertEqual([], source_problems(evidence_id, right))
                for wrong in {"live", "repository", "synthetic", "historical", "real", None} - {right}:
                    with self.subTest(evidence_id=evidence_id, data_source=wrong):
                        self.assertTrue(source_problems(evidence_id, wrong))

            # Top-level data_sources legend must match VALID_DATA_SOURCES with non-empty descriptions.
            legend_mutations = (
                ("missing legend", lambda d: d.pop("data_sources")),
                ("missing key", lambda d: d["data_sources"].pop("live")),
                ("extra key", lambda d: d["data_sources"].__setitem__("extra", "nope")),
                ("blank description", lambda d: d["data_sources"].__setitem__("live", "   ")),
                ("non-string description", lambda d: d["data_sources"].__setitem__("live", 42)),
            )
            for label, mutate in legend_mutations:
                with self.subTest(legend=label):
                    mutated = copy.deepcopy(trace)
                    mutate(mutated)
                    (root / "traceability.json").write_text(json.dumps(mutated), encoding="utf-8")
                    problems = vt.validate_traceability(root, artefacts)
                    self.assertTrue(any("data_sources" in p for p in problems), problems)

            # Duplicate evidence_id and collector evidence_id mismatch with oscal.py must fail.
            dup = copy.deepcopy(trace)
            dup["mappings"][index["IAM-008"]]["evidence_id"] = "IAM-010"
            (root / "traceability.json").write_text(json.dumps(dup), encoding="utf-8")
            problems = vt.validate_traceability(root, artefacts)
            self.assertTrue(any("duplicate evidence_id" in p for p in problems), problems)

            stale_ev = copy.deepcopy(trace)
            stale_ev["mappings"][index["A.8.24.tls-certificates"]]["evidence_id"] = "A.8.24_obj"
            (root / "traceability.json").write_text(json.dumps(stale_ev), encoding="utf-8")
            problems = vt.validate_traceability(root, artefacts)
            self.assertTrue(any("does not match oscal.py target-id" in p for p in problems), problems)

    def test_framework_patterns_accept_valid_soc2_and_iso42001_and_reject_titles_and_prose(self) -> None:
        soc2 = vt.FRAMEWORK_PATTERNS["SOC 2"]
        for valid in (
            "Security (CC)",
            "Availability (A1)",
            "Confidentiality (C1)",
            "Processing Integrity (PI1)",
            "Privacy (P1)",
            "CC1.1",
            "CC6.8",
            "A1.3",
            "C1.2",
            "PI1.1",
            "PI1.5",
            "P1.1",
            "P6.7",
            "P8.1",
        ):
            self.assertIsNotNone(soc2.match(valid), f"SOC 2 should accept {valid!r}")
        for invalid in ("CC0.1", "CC99.99", "A1.9", "C1.5", "PI1.9", "P9.1", "CC6.1 copied prose"):
            self.assertIsNone(soc2.match(invalid), f"SOC 2 should reject {invalid!r}")

        iso42001 = vt.FRAMEWORK_PATTERNS["ISO 42001"]
        for valid in (
            "4.1",
            "6.1.2",
            "10.2",
            "A.2",
            "A.6.1.2",
            "A.6",
            "A.10",
        ):
            self.assertIsNotNone(iso42001.match(valid), f"ISO 42001 should accept {valid!r}")
        for invalid in (
            "A.1",
            "A.11",
            "A.6 AI system life cycle",
            "A.2 The organization shall document AI policies",
            "A.6.1.2 trailing prose",
            "A.2 " + "x" * 50,
            "A.2 Sentence with period.",
        ):
            self.assertIsNone(iso42001.match(invalid), f"ISO 42001 should reject {invalid!r}")


if __name__ == "__main__":
    unittest.main()
