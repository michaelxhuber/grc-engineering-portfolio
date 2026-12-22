"""A broken fixture or a tool error must never substitute for the expected policy decision."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

PIPELINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIPELINE))
sys.path.insert(0, str(PIPELINE / "oscal"))
import check_s3  # noqa: E402
from validate_models import validate_models  # noqa: E402


class GateTests(unittest.TestCase):
    def test_require_the_exact_s3_decisions(self):
        for ns, reason in check_s3.EMPTY_DENIALS.items():
            base = {"namespace": ns, "filename": "fixture.json", "successes": 1}
            for reasons in ([], [reason], check_s3.MISSING_ENCRYPTION):
                row = dict(base, failures=[{"msg": message} for message in reversed(reasons)])
                proc = subprocess.CompletedProcess([], int(bool(reasons)), json.dumps([row]))
                with self.subTest(ns=ns, reasons=reasons), patch("subprocess.run", return_value=proc):
                    with redirect_stdout(StringIO()):
                        check_s3.check(Path("fixture.json"), ns, reasons)

    def test_errors_or_other_denials_are_not_policy_evidence(self):
        ns = "compliance.sc28_aws"
        expected = check_s3.MISSING_ENCRYPTION
        row = dict(namespace=ns, filename="fixture.json", failures=[{"msg": msg} for msg in expected])
        for code, result in [(2, [row]), (1, []), (1, [row, row]), (1, [dict(row, errors=["missing file"])]),
                             (1, [dict(row, failures=row["failures"][:1])]), (1, [dict(row, namespace=ns.upper())]),
                             (1, [dict(row, filename="other.json")]), (1, [dict(row, failures=[{"msg": "other"}])]),
                             (1, "not json"), (1, json.dumps([row])), (0, [row])]:
            proc = subprocess.CompletedProcess([], code, json.dumps(result))
            with self.subTest(code=code, result=result), patch("subprocess.run", return_value=proc), self.assertRaises(ValueError):
                check_s3.check(Path("fixture.json"), ns, expected)

    def test_model_checker_refuses_a_substitute_schema_before_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("component", "profile"):
                (root / f"oscal_{name}_schema.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "checksum mismatch"):
                validate_models(root)
