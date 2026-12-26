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
        self.assertTrue(any("needs its own stored checksum check" in error for error in errors))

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
        self.assertTrue(any("needs its own stored checksum check" in error for error in errors))

    def test_wrong_expected_checksum_fails(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            asset = Path(temp_dir) / "tool"
            asset.write_bytes(b"release contents")
            result = subprocess.run(
                ["sha256sum", "--check", "--strict"],
                input=f"{'0' * 64}  tool\n",
                text=True,
                cwd=temp_dir,
                capture_output=True,
                check=False,
            )
        self.assertNotEqual(result.returncode, 0)

    def test_uppercase_url_with_query_passes(self) -> None:
        workflow = '''  TOOL_SHA256: "dddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddddd"
      - name: Install tool
        run: |
          curl -L HTTPS://GITHUB.COM/acme/tool/releases/download/v1/tool?source=ci -o tool
          printf '%s  %s\\n' "$TOOL_SHA256" tool | sha256sum --check
'''
        self.assertEqual(check_workflow(workflow), [])

    def test_checksum_sidecar_download_is_not_a_binary_download(self) -> None:
        workflow = '''      - name: Read release checksum list
        run: curl -L https://github.com/acme/tool/releases/download/v1/checksums.txt -o checksums.txt
'''
        self.assertEqual(check_workflow(workflow), [])

    def test_each_adjacent_release_download_needs_its_own_hash(self) -> None:
        workflow = '''  TOOL_SHA256: "eeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeeee"
      - name: Install two tools
        run: |
          curl -L https://github.com/acme/one/releases/download/v1/one -o one
          curl -L https://github.com/acme/two/releases/download/v1/two -o two
          printf '%s  %s\\n' "$TOOL_SHA256" one | sha256sum --check
'''
        errors = check_workflow(workflow)
        self.assertTrue(any("needs its own stored checksum check" in error for error in errors))

    def test_checked_in_workflow_has_checksum_coverage(self) -> None:
        workflow_path = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "checks.yml"
        self.assertEqual(check_workflow(workflow_path.read_text(encoding="utf-8")), [])

    def test_similar_filename_does_not_cover_download(self) -> None:
        workflow = '''  TOOL_SHA256: "ffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffffff"
      - name: Install tool
        run: |
          curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool
          printf '%s  %s\\n' "$TOOL_SHA256" other-tool | sha256sum --check
'''
        errors = check_workflow(workflow)
        self.assertTrue(any("tool needs its own stored checksum check" in error for error in errors))

    def test_comment_url_does_not_count_as_another_download(self) -> None:
        workflow = '''  TOOL_SHA256: "abababababababababababababababababababababababababababababababab"
      - name: Install tool
        run: |
          # Documentation: https://github.com/acme/docs/releases/download/v1/readme
          curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool
          printf '%s  %s\\n' "$TOOL_SHA256" tool | sha256sum --check
'''
        self.assertEqual(check_workflow(workflow), [])

    def test_unnamed_inline_download_without_checksum_fails(self) -> None:
        workflow = '''      - run: curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool
'''
        errors = check_workflow(workflow)
        self.assertTrue(any("needs its own stored checksum check" in error for error in errors))

    def test_unnamed_block_run_with_checksum_passes(self) -> None:
        workflow = '''  TOOL_SHA256: "cdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcdcd"
      - run: |
          curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool
          printf '%s  %s\\n' "$TOOL_SHA256" tool | sha256sum --check
'''
        self.assertEqual(check_workflow(workflow), [])


if __name__ == "__main__":
    unittest.main()
