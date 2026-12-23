"""Verify the live demo, OSCAL links and fail-closed reconciliation."""
import hashlib
import io
import json
import os
from contextlib import redirect_stdout
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

GATE = Path(__file__).resolve().parents[1]
ROOT = GATE.parents[1]
sys.path.insert(0, str(GATE))
from demo.evidence import assessment_results
from demo.run import exercise


class DemoTests(unittest.TestCase):
    def test_demo_matches_dispatch_and_traceability(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "run"
            subprocess.run(["make", "demo", f"OUT={out}", f"PYTHON={sys.executable}"],
                           cwd=GATE, check=True, timeout=300)
            doc = out / "oscal-assessment-results.json"
            subprocess.run([sys.executable, "-B", ROOT / "evidence-collector/oscal.py",
                            "--validate", doc], check=True)
            ar = json.loads(doc.read_bytes())["assessment-results"]
            result, = ar["results"]
            finding, = result["findings"]
            self.assertEqual(finding["target"]["status"]["state"], "satisfied")
            props = {p["name"]: p["value"] for p in finding["props"]}
            trace = json.loads((ROOT / "traceability.json").read_bytes())["mappings"]
            row, = [r for r in trace if r["test"].endswith(":" + self._testMethodName)]
            self.assertEqual(row["evidence_id"], finding["target"]["target-id"])
            self.assertEqual((row["artefact_id"], props["artefact-id"]), ("ART-AF60662E",) * 2)
            self.assertEqual((row["coverage"], props["coverage"]), ("partial", "partial"))
            audit = [json.loads(line) for line in (out / "audit.jsonl").read_bytes().splitlines()]
            self.assertEqual([o["props"][0]["value"] for o in result["observations"]],
                             [a["evaluation_id"] for a in audit])
            calls = [json.loads(line) for line in (out / "dispatch.jsonl").read_bytes().splitlines()]
            self.assertEqual([c["name"] for c in calls], ["read_ticket", "deploy_release"])
            links = [link for r in ar["back-matter"]["resources"] for link in r.get("rlinks", [])]
            self.assertCountEqual([link["href"] for link in links], ["audit.jsonl", "dispatch.jsonl"])
            for link in links:
                digest = hashlib.sha256((out / link["href"]).read_bytes()).hexdigest()
                self.assertEqual(link["hashes"], [{"algorithm": "SHA-256", "value": digest}])

    def test_slow_opa_does_not_change_the_result(self):
        """OPA can need more than the proxy's default limit of one second, for example right after a restart."""
        opa = shutil.which("opa")
        self.assertIsNotNone(opa, "opa not found on PATH")
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp).resolve()
            stub = out / "opa"
            stub.write_text(f"#!/bin/sh\n/bin/sleep 1.1\nexec '{opa}' \"$@\"\n")
            stub.chmod(0o700)
            (out / "dispatch.jsonl").touch()
            expected = []
            with mock.patch.dict(os.environ, PATH=f"{out}{os.pathsep}{os.environ['PATH']}"):
                exercise(out, "employee-042", expected, [])
            self.assertEqual([matched for *_, matched in expected], [True] * 3, (out / "audit.jsonl").read_text())

    def test_changed_or_missing_evidence_cannot_pass(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(io.StringIO()):
            out = Path(tmp).resolve()
            audit, log = out / "audit.jsonl", out / "dispatch.jsonl"
            log.touch()
            start, expected, calls = time.time(), [], []
            for human in ("employee-042", "employee-017"):
                exercise(out, human, expected, calls)
            args = out, start, expected, calls
            self.assertTrue(assessment_results(*args)[1], audit.read_text(encoding="utf-8"))
            for path, changed in [(log, log.read_bytes() * 2),
                                  (audit, audit.read_bytes().replace(b'"deny"', b'"allow"', 1))]:
                original = path.read_bytes()
                path.write_bytes(changed)
                doc, passed = assessment_results(*args)
                self.assertFalse(passed)
                finding = doc["assessment-results"]["results"][0]["findings"][0]
                self.assertEqual(finding["target"]["status"]["state"], "not-satisfied")
                path.write_bytes(original)
            for bad in (b"", b"{"):
                audit.write_bytes(bad)
                with self.assertRaises(ValueError):
                    assessment_results(*args)
            audit.unlink()
            with self.assertRaises(FileNotFoundError):
                assessment_results(*args)
