"""Regression tests for engineering/compliance-pipeline/verify-evidence.sh."""
from __future__ import annotations

import hashlib
import os
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parent.parent
SCRIPT = PIPELINE_DIR / "verify-evidence.sh"


class VerifyEvidenceTests(unittest.TestCase):
    def test_script_syntax_and_no_backticks_in_identity_defaults(self) -> None:
        proc = subprocess.run(["bash", "-n", str(SCRIPT)], capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        for line in SCRIPT.read_text(encoding="utf-8").splitlines():
            if line.startswith(("IDENTITY_DEFAULT=", "IDENTITY_PREFIX=")):
                self.assertNotIn("`", line, f"Unexpected shell backtick in: {line}")

    def test_valid_tampered_and_untrusted_identity_behavior(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            bundle = root / "evidence.tar.gz"
            bundle.write_bytes(b"synthetic-evidence-bundle\n")
            digest = hashlib.sha256(bundle.read_bytes()).hexdigest()
            sidecar = root / "evidence.tar.gz.sha256"
            sidecar.write_text(f"{digest}  evidence.tar.gz\n", encoding="utf-8")
            sigbundle = root / "evidence.sigstore.json"
            sigbundle.write_text("{}\n", encoding="utf-8")

            bin_dir = root / "bin"
            bin_dir.mkdir()
            fake_cosign = bin_dir / "cosign"
            fake_cosign.write_text("#!/usr/bin/env bash\nexit 0\n", encoding="utf-8")
            fake_cosign.chmod(fake_cosign.stat().st_mode | stat.S_IXUSR)

            base_env = dict(os.environ)
            base_env["PATH"] = f"{bin_dir}:{base_env.get('PATH', '')}"
            base_env["VERIFY_SIDECAR"] = str(sidecar)
            base_env["VERIFY_BUNDLE"] = str(sigbundle)

            # 1. Valid bundle + trusted default identity -> CHAIN INTACT
            ok = subprocess.run(
                ["bash", str(SCRIPT), str(bundle)],
                env=base_env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(ok.returncode, 0, ok.stderr)
            self.assertIn("CHAIN INTACT", ok.stdout)

            # 2. Tampered bundle fails closed on SHA-256 check (exit 1)
            tampered = root / "tampered.tar.gz"
            tampered.write_bytes(b"tampered-bundle\n")
            bad_hash = subprocess.run(
                ["bash", str(SCRIPT), str(tampered)],
                env=base_env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(bad_hash.returncode, 1)
            self.assertIn("integrity fail", bad_hash.stderr)

            # 3. Untrusted workflow identity fails closed (exit 1)
            bad_id_env = dict(base_env)
            bad_id_env["COSIGN_CERTIFICATE_IDENTITY"] = "https://github.com/other/repo/.github/workflows/evil.yml@main"
            bad_id = subprocess.run(
                ["bash", str(SCRIPT), str(bundle)],
                env=bad_id_env,
                capture_output=True,
                text=True,
            )
            self.assertEqual(bad_id.returncode, 1)
            self.assertIn("identity is not this workflow", bad_id.stderr)


if __name__ == "__main__":
    unittest.main()
