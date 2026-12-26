from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from check_tool_checksums import check_workflow


class ToolChecksumCheckTests(unittest.TestCase):
    def test_pinned_release_download_passes(self) -> None:
        workflow = '''  TOOL_SHA256: "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
      - name: Install tool
        run: |
          curl -L "https://github.com/acme/tool/releases/download/v1/tool.tar.gz" -o tool.tar.gz
          printf '%s  %s\\n' "$TOOL_SHA256" tool.tar.gz | sha256sum --check --strict
'''
        self.assertEqual(check_workflow(workflow), [])

    def test_wrapped_and_single_quoted_download_passes(self) -> None:
        workflow = '''  TOOL_SHA256: "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
      - name: Install tool
        run: |
          curl --fail \\
            'https://github.com/acme/tool/releases/download/v1/tool' \\
            -o tool
          printf '%s  %s\\n' "$TOOL_SHA256" tool | sha256sum --check
'''
        self.assertEqual(check_workflow(workflow), [])

    def test_unrelated_release_text_does_not_count_as_download(self) -> None:
        workflow = '''      - name: Print documentation
        run: echo "https://github.com/acme/tool/releases/download/v1/tool"
'''
        self.assertEqual(check_workflow(workflow), [])

    def test_download_without_checksum_fails(self) -> None:
        workflow = '''      - name: Install tool
        run: curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool
'''
        errors = check_workflow(workflow)
        self.assertTrue(any("no stored *_SHA256" in error for error in errors))

    def test_undefined_checksum_reference_fails(self) -> None:
        workflow = '''      - name: Install tool
        run: |
          curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool
          printf '%s  %s\\n' "$TOOL_SHA256" tool | sha256sum --check
'''
        errors = check_workflow(workflow)
        self.assertTrue(any("not stored" in error for error in errors))

    def test_release_download_without_hash_check_fails(self) -> None:
        workflow = '''  TOOL_SHA256: "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"
      - name: Install tool
        run: |
          curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool
          printf '%s' "$TOOL_SHA256"
'''
        errors = check_workflow(workflow)
        self.assertTrue(any("not checked" in error for error in errors))

    def test_wrong_expected_checksum_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            asset = Path(temp_dir) / "tool"
            asset.write_bytes(b"release contents")
            result = subprocess.run(
                ["sha256sum", "--check", "--strict"],
                input=f"{'0' * 64}  tool\\n",
                text=True,
                cwd=temp_dir,
                capture_output=True,
                check=False,
            )
        self.assertNotEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
