"""Unit tests and mutation proofs for lookup_control.py."""

from __future__ import annotations

import gzip
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

MODULE_DIR = Path(__file__).resolve().parent.parent
SCRIPT_PATH = MODULE_DIR / "lookup_control.py"
DATA_DIR = MODULE_DIR / "data"

spec = importlib.util.spec_from_file_location("lookup_control", SCRIPT_PATH)
assert spec and spec.loader
lookup_control = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lookup_control)


class TestLookupControlUnit(unittest.TestCase):
    def test_normalize_control_id_variants(self) -> None:
        self.assertEqual(lookup_control.normalize_control_id("AC-2"), ("ac-2", "AC-2"))
        self.assertEqual(lookup_control.normalize_control_id("ac-02"), ("ac-2", "AC-2"))
        self.assertEqual(lookup_control.normalize_control_id("AC-2(1)"), ("ac-2.1", "AC-2(1)"))
        self.assertEqual(lookup_control.normalize_control_id("ac-2.01"), ("ac-2.1", "AC-2(1)"))
        self.assertEqual(lookup_control.normalize_control_id("ac-2-1"), ("ac-2.1", "AC-2(1)"))

    def test_normalize_rejects_malformed_ids(self) -> None:
        for bad in ("", "   ", "AC", "123-4", "AC-2(a)", "AC-2; rm -rf /", "ISO-27001"):
            with self.assertRaises(ValueError, msg=f"Should reject {bad!r}"):
                lookup_control.normalize_control_id(bad)

    def test_a_bridge_is_found_in_both_orders_of_a_pair(self) -> None:
        nist = ["nist-800-53-r5", "nist-csf-v2", {"AC-2": ["PR.AA-01"]}, {"PR.AA-01": ["AC-2"]}]
        for other in (["nist-csf-v2", "x", {"PR.AA-01": ["X1"]}, {"X1": ["PR.AA-01"]}], ["x", "nist-csf-v2", {"X1": ["PR.AA-01"]}, {"PR.AA-01": ["X1"]}]):
            with self.subTest(pair=other[:2]), tempfile.TemporaryDirectory() as directory:
                path = Path(directory) / "crosswalk.json"
                path.write_text(json.dumps({"pairs": [nist, other]}), encoding="utf-8")
                self.assertEqual({"direct": {"nist-csf-v2": ["PR.AA-01"]}, "via_nist_csf_v2": {"x": ["X1"]}},
                                 lookup_control.lookup_crosswalks(path, "AC-2"))

    def test_live_ac2_lookup_and_crosswalk(self) -> None:
        t0 = time.perf_counter()
        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), "AC-2", "--crosswalk", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        elapsed_ms = (time.perf_counter() - t0) * 1000
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["id"], "AC-2")
        self.assertEqual(data["title"], "Account Management")
        self.assertTrue(data["statement"], "Statement must not be empty")
        # Parameter placeholders must be resolved, not left raw.
        joined = "\n".join(data["statement"])
        self.assertNotIn("{{ insert: param", joined)
        # Direct CSF 2.0 mapping and bridged ISO/PCI/CIS mappings must exist.
        self.assertIn("nist-csf-v2", data["crosswalks"]["direct"])
        self.assertTrue(data["crosswalks"]["direct"]["nist-csf-v2"])
        self.assertIn("iso-27001-2022", data["crosswalks"]["via_nist_csf_v2"])
        self.assertLess(elapsed_ms, 1500, f"CLI took too long: {elapsed_ms:.1f} ms")

    def test_live_enhancement_lookup(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), "AC-2(1)", "--json"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, msg=proc.stderr)
        data = json.loads(proc.stdout)
        self.assertEqual(data["id"], "AC-2(1)")
        self.assertEqual(data["parent_id"], "AC-2")
        self.assertIn("Automated", data["title"])

    def test_mutation_unknown_control_fails_nonzero(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), "ZZ-999"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("not found", proc.stderr.lower())

    def test_mutation_malformed_id_fails_nonzero(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(SCRIPT_PATH), "NOT_A_CONTROL"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("malformed", proc.stderr.lower())

    def test_mutation_corrupt_catalog_fails_nonzero(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_cat = Path(tmp) / "broken.json"
            bad_cat.write_text("{not valid json", encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(SCRIPT_PATH), "AC-2", "--catalog", str(bad_cat)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(proc.returncode, 0)
            self.assertIn("cannot read oscal catalog", proc.stderr.lower())

    def test_every_control_renders_without_open_parameters(self) -> None:
        catalog = lookup_control._read_json(lookup_control.DEFAULT_CATALOG, "OSCAL catalog")
        ids = [item["id"] for group in catalog["catalog"]["groups"] for control in group["controls"]
               for item in [control, *control.get("controls", [])]]
        self.assertGreater(len(ids), 1000)
        with patch.object(lookup_control, "_read_json", return_value=catalog):
            for control_id in ids:
                record = lookup_control.find_control(lookup_control.DEFAULT_CATALOG, control_id)
                text = lookup_control.format_text(record, None, True, True)
                self.assertNotRegex(text, r"insert: param|_odp", control_id)
                self.assertTrue(record["withdrawn"] or record["statement"], control_id)

    def test_damaged_data_files_give_an_error_message(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for name, content in (("a.json.gz", b"no archive"), ("b.json.gz", gzip.compress(b"{}" * 99)[:-9]),
                                  ("c.json", b"[]"), ("d.json", b"\xff")):
                path = Path(tmp) / name
                path.write_bytes(content)
                for option in ("--catalog", "--crosswalks"):
                    with self.subTest(file=name, option=option), patch("sys.stderr", io.StringIO()) as err:
                        self.assertEqual(1, lookup_control.main(["AC-2", "--crosswalk", option, str(path)]))
                        self.assertIn("Cannot read", err.getvalue())


if __name__ == "__main__":
    unittest.main()
