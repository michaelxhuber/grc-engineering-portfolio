from __future__ import annotations

import hashlib
import os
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
        # Run the workflow's own OPA verification command, not sha256sum in
        # isolation: if checks.yml ignored a mismatch (``|| true``, no
        # ``--check``, a broken printf), the wrong digest would pass here.
        workflow_path = Path(__file__).resolve().parents[1] / ".github" / "workflows" / "checks.yml"
        commands = [
            line.strip()
            for line in workflow_path.read_text(encoding="utf-8").splitlines()
            if "$OPA_SHA256" in line and "sha256sum" in line
        ]
        self.assertEqual(len(commands), 1, commands)
        command = commands[0]
        self.assertNotIn("||", command)
        with tempfile.TemporaryDirectory() as temp_dir:
            asset = Path(temp_dir) / "opa"
            asset.write_bytes(b"release contents")
            correct = hashlib.sha256(b"release contents").hexdigest()
            for digest, should_pass in (("0" * 64, False), (correct, True)):
                result = subprocess.run(
                    ["bash", "-c", command],
                    cwd=temp_dir,
                    env={**os.environ, "OPA_SHA256": digest},
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if should_pass:
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                else:
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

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

    def test_quoted_inline_and_non_github_downloads_need_stored_checksum(self) -> None:
        declared = '  TOOL_SHA256: "' + "a" * 64 + '"\n'
        verify = "printf '%s  %s\\n' \"$TOOL_SHA256\" tool | sha256sum --check"
        failing = {
            "double-quoted inline": '      - run: "curl -L https://github.com/acme/tool/releases/download/v1/tool -o tool"\n',
            "single-quoted key and value": "      - 'run': 'curl -L https://example.com/v1/tool -o tool'\n",
            "non-GitHub host": (
                "      - name: Install tool\n"
                "        run: curl -L https://releases.hashicorp.com/tool/1.0/tool.zip -o tool.zip\n"
            ),
            "wget": "      - name: Install tool\n        run: wget https://example.com/v1/tool -O tool\n",
            "variable URL": (
                declared
                + "      - name: Install tool\n        run: |\n"
                + '          curl -L "$TOOL_URL" -o tool\n          ' + verify + "\n"
            ),
            "piped to shell": "      - name: Install tool\n        run: curl -L https://example.com/v1/install.sh | bash\n",
            "bash -c": "      - name: Install tool\n        run: bash -c 'curl -L https://example.com/v1/tool -o tool'\n",
        }
        for label, workflow in failing.items():
            with self.subTest(label=label):
                self.assertNotEqual(check_workflow(workflow), [])
        passing = {
            "double-quoted inline with check": (
                declared
                + '      - run: "curl -L https://example.com/v1/tool -o tool && '
                + 'printf \"%s  %s\\\\n\" \"$TOOL_SHA256\" tool | sha256sum --check"\n'
            ),
            "non-GitHub host with check": (
                declared
                + "      - name: Install tool\n        run: |\n"
                + "          curl -L https://releases.hashicorp.com/tool/1.0/tool -o tool\n"
                + "          " + verify + "\n"
            ),
            "braced digest variable": (
                declared
                + "      - name: Install tool\n        run: |\n"
                + "          curl -L https://example.com/v1/tool -o tool\n"
                + "          printf '%s  %s\\n' \"${TOOL_SHA256}\" tool | sha256sum --check\n"
            ),
        }
        for label, workflow in passing.items():
            with self.subTest(label=label):
                self.assertEqual(check_workflow(workflow), [])

    def test_comment_or_echo_cannot_satisfy_verification(self) -> None:
        declared = '  TOOL_SHA256: "' + "a" * 64 + '"\n'
        download = "          curl -L https://example.com/v1/tool -o tool\n"
        check = "printf '%s  %s\\n' \"$TOOL_SHA256\" tool | sha256sum --check"
        failing = {
            "commented-out check": declared + "      - name: Install tool\n        run: |\n" + download + "          # " + check + "\n",
            "trailing comment check": declared + "      - name: Install tool\n        run: |\n" + download + "          true # " + check + "\n",
            "echoed check": declared + "      - name: Install tool\n        run: |\n" + download + '          echo "' + check + '"\n',
            "check in step name": declared + "      - name: " + check + "\n        run: curl -L https://example.com/v1/tool -o tool\n",
            "sidecar digest": (
                "      - name: Install tool\n        run: |\n" + download
                + "          curl -L https://example.com/v1/checksums.txt -o checksums.txt\n"
                + '          grep " tool$" checksums.txt | sha256sum --check -\n'
            ),
            "digest overwritten from sidecar": (
                declared + "      - name: Install tool\n        run: |\n" + download
                + "          TOOL_SHA256=$(cat checksums.txt)\n          " + check + "\n"
            ),
            "check ignored with or-true": (
                declared + "      - name: Install tool\n        run: |\n" + download
                + "          " + check + " || true\n"
            ),
        }
        for label, workflow in failing.items():
            with self.subTest(label=label):
                self.assertNotEqual(check_workflow(workflow), [])

    def test_verification_must_come_after_download_and_before_use(self) -> None:
        declared = '  TOOL_SHA256: "' + "a" * 64 + '"\n'
        download = "          curl -L https://example.com/v1/tool -o tool\n"
        check = "          printf '%s  %s\\n' \"$TOOL_SHA256\" tool | sha256sum --check\n"
        failing = {
            "check before download": declared + "      - name: Install tool\n        run: |\n" + check + download,
            "chmod before check": declared + "      - name: Install tool\n        run: |\n" + download + "          chmod +x tool\n" + check,
            "execute before check": declared + "      - name: Install tool\n        run: |\n" + download + "          ./tool --version\n" + check,
            "check in a later step": (
                declared + "      - name: Install tool\n        run: curl -L https://example.com/v1/tool -o tool\n"
                + "      - name: Check tool\n        run: " + check.strip() + "\n"
            ),
        }
        for label, workflow in failing.items():
            with self.subTest(label=label):
                errors = check_workflow(workflow)
                self.assertTrue(any("stored checksum check" in error for error in errors), errors)
        passing = declared + "      - name: Install tool\n        run: |\n" + download + check + "          chmod +x tool\n          ./tool --version\n"
        self.assertEqual(check_workflow(passing), [])

    def test_block_scalar_indentation_indicators_are_parsed(self) -> None:
        declared = '  TOOL_SHA256: "' + "a" * 64 + '"\n'
        download = "          curl -L https://example.com/v1/tool -o tool\n"
        check = "          printf '%s  %s\\n' \"$TOOL_SHA256\" tool | sha256sum --check\n"
        for header in ("|2", ">-2", "|+2", "|2-", ">2+", "|-", ">", "| # comment"):
            with self.subTest(header=header):
                unverified = declared + f"      - name: Install tool\n        run: {header}\n" + download
                self.assertNotEqual(check_workflow(unverified), [])
                verified = unverified + check
                self.assertEqual(check_workflow(verified), [])

    def test_step_env_override_of_stored_digest_fails(self) -> None:
        declared = '  TOOL_SHA256: "' + "a" * 64 + '"\n'
        download = "          curl -L https://example.com/v1/tool -o tool\n"
        check = "          printf '%s  %s\\n' \"$TOOL_SHA256\" tool | sha256sum --check\n"
        failing = {
            "step env from vars": (
                declared + "      - name: Install tool\n        env:\n"
                + "          TOOL_SHA256: ${{ vars.TOOL_SHA256 }}\n        run: |\n" + download + check
            ),
            "step env flow mapping": (
                declared + "      - name: Install tool\n"
                + "        env: {TOOL_SHA256: '${{ secrets.TOOL_SHA256 }}'}\n        run: |\n" + download + check
            ),
            "job env from vars": (
                declared + "    env:\n      TOOL_SHA256: ${{ vars.TOOL_SHA256 }}\n"
                + "      - name: Install tool\n        run: |\n" + download + check
            ),
            "unnamed step env after run": (
                declared + "      - run: |\n" + download + check
                + "        env:\n          TOOL_SHA256: ${{ vars.TOOL_SHA256 }}\n"
            ),
        }
        for label, workflow in failing.items():
            with self.subTest(label=label):
                self.assertNotEqual(check_workflow(workflow), [])
        passing = {
            "step env restates a stored digest": (
                declared + "      - name: Install tool\n        env:\n"
                + '          TOOL_SHA256: "' + "b" * 64 + '"\n        run: |\n' + download + check
            ),
            "override in another step does not taint this one": (
                declared + "      - name: Other\n        env:\n"
                + "          TOOL_SHA256: ${{ vars.TOOL_SHA256 }}\n        run: echo hi\n"
                + "      - name: Install tool\n        run: |\n" + download + check
            ),
        }
        for label, workflow in passing.items():
            with self.subTest(label=label):
                self.assertEqual(check_workflow(workflow), [])


if __name__ == "__main__":
    unittest.main()
