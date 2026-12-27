"""Exercise the pinned release audit without contacting OSV."""

import contextlib
import io
import json
import tempfile
import unittest
from http.client import IncompleteRead
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError, URLError

import tool_advisories as scan

CONTROL = {"vulns": [{"id": "GO-2024-3141"}]}


class ToolAdvisoryTests(unittest.TestCase):
    def setUp(self):
        self.workflow = scan.ROOT / scan.CHECKS
        self.results = [{} for _ in range(5)] + [CONTROL]
        patcher = patch.object(scan, "urlopen")
        self.open = patcher.start()
        self.addCleanup(patcher.stop)
        pause = patch.object(scan.time, "sleep")
        pause.start()
        self.addCleanup(pause.stop)

    def run_audit(self, body=None, workflow=None):
        self.open.return_value.__enter__.return_value = io.BytesIO(
            json.dumps({"results": self.results}).encode() if body is None else body
        )
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = scan.main(workflow or self.workflow)
        return status, output.getvalue()

    def test_clean_batch_and_query_content(self):
        self.assertEqual(0, self.run_audit()[0])
        self.open.assert_called_once()
        (request,), kwargs = self.open.call_args
        self.assertEqual(scan.OSV, request.full_url)
        self.assertEqual("POST", request.get_method())
        self.assertGreater(kwargs["timeout"], 0)
        queries = json.loads(request.data)["queries"]
        versions = scan.pinned_versions(self.workflow.read_text(encoding="utf-8"))
        self.assertEqual([
            ({"ecosystem": "Go", "name": module}, version)
            for module, version in (
                ("github.com/open-policy-agent/opa", versions["OPA"]),
                ("github.com/open-policy-agent/conftest", versions["CONFTEST"]),
                ("github.com/gitleaks/gitleaks/v8", versions["GITLEAKS"]),
                ("github.com/zricethezav/gitleaks/v8", versions["GITLEAKS"]),
                ("github.com/hashicorp/terraform", versions["TERRAFORM"]),
                ("github.com/open-policy-agent/opa", "0.60.0"),
            )
        ], [(query["package"], query["version"]) for query in queries])

    def test_findings_include_both_gitleaks_paths_and_are_not_retried(self):
        self.results[2:4] = [{"vulns": [{"id": "GO-TEST-1"}]}, {"vulns": [{"id": "GO-TEST-2"}]}]
        status, output = self.run_audit()
        self.assertEqual(1, status)
        self.assertRegex(output, r"GITLEAKS .*github.com/gitleaks/gitleaks/v8.*GO-TEST-1")
        self.assertRegex(output, r"GITLEAKS .*github.com/zricethezav/gitleaks/v8.*GO-TEST-2")
        self.open.assert_called_once()

    def test_missing_control(self):
        self.results[-1] = {}
        status, output = self.run_audit()
        self.assertEqual(1, status)
        self.assertRegex(output, r"OPA control .*GHSA-c77r-fh37-x2px")

    def test_incomplete_or_unreadable_batch(self):
        for body in (b"", b"\xff", b'{"results":[', b"{}", b"null", b'{"results":[{}]}'):
            with self.subTest(body=body):
                status, output = self.run_audit(body)
                self.assertEqual(1, status)
                self.assertIn("TERRAFORM", output)

    def test_malformed_result_or_pagination(self):
        for result in (None, {"error": "failed"}, {"vulns": None}, {"vulns": [{}]},
                       {"vulns": [{"id": "\n"}]}, {"next_page_token": "more"}):
            with self.subTest(result=result):
                self.results[1] = result
                status, output = self.run_audit()
                self.assertEqual(1, status)
                self.assertIn("CONFTEST", output)

    def test_transport_errors(self):
        for error in (HTTPError(scan.OSV, 503, "unavailable", {}, None), TimeoutError("timed out"),
                      URLError("connection failed"), IncompleteRead(b"partial")):
            with self.subTest(error=error):
                self.open.side_effect = error
                status, output = self.run_audit()
                self.assertEqual(1, status)
                self.assertIn("OPA, CONFTEST, GITLEAKS, TERRAFORM: OSV request failed", output)
                self.assertIn(str(error), output)
                self.assertEqual(3, self.open.call_count)
                self.open.reset_mock()

    def test_a_short_outage_is_repeated(self):
        good = self.open.return_value
        self.open.side_effect = [URLError("connection failed"), good]
        self.assertEqual(0, self.run_audit()[0])
        self.assertEqual(2, self.open.call_count)

    def test_missing_file_or_bad_pin_stops_before_querying(self):
        with tempfile.TemporaryDirectory() as tmp:
            workflow = Path(tmp) / "checks.yml"
            self.assertEqual(1, self.run_audit(workflow=workflow)[0])
            rest = "\n".join(line for line in self.workflow.read_text().splitlines()
                             if "OPA_VERSION:" not in line)
            for pin in ("", '  OPA_VERSION: "1.02.3"', '  OPA_VERSION: "latest"',
                        '  OPA_VERSION: "1.2"', "  OPA_VERSION: 1.2.3",
                        '  OPA_VERSION: "1.2.3"\n  OPA_VERSION: "2.3.4"'):
                with self.subTest(pin=pin):
                    workflow.write_text(rest.replace("env:\n", f"env:\n{pin}\n", 1))
                    status, output = self.run_audit(workflow=workflow)
                    self.assertEqual(1, status)
                    self.assertIn("OPA: expected one", output)
            self.open.assert_not_called()
