from __future__ import annotations

import errno
import io
import json
import sys
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from pathlib import Path
from shutil import copy2
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from serve import LOOPBACK_HOSTS, assert_loopback, build_server, health_payload


class ServeTests(unittest.TestCase):
    def test_refuses_non_loopback_host(self) -> None:
        with self.assertRaises(ValueError):
            assert_loopback("0.0.0.0")  # noqa: S104 - the test expects a refusal

    def test_health_and_refresh_on_loopback(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            snapshots = base / "snapshots"
            html_dir = base / "html"
            snapshots.mkdir()
            html_dir.mkdir()
            for name in (
                "snapshot-2026-08-11.json",
                "snapshot-2026-08-18.json",
                "snapshot-2026-09-17.json",
            ):
                copy2(ROOT / "fixtures" / name, snapshots / name)
            copy2(ROOT / "reports" / "demo" / "index.html", html_dir / "index.html")
            refresh_argv = [
                "--report",
                str(ROOT / "fixtures" / "reporter-2026-09-17.json"),
                "--responses",
                str(ROOT / "fixtures" / "response-overdue.json"),
                "--as-of",
                "2026-09-17T12:00:00+00:00",
                "--sla-hours",
                "168",
                "--snapshots",
                str(snapshots),
                "--out",
                str(html_dir),
            ]
            server = build_server("127.0.0.1", 0, html_dir, snapshots, refresh_argv)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                host, port = server.server_address[:2]
                self.assertEqual(host, "127.0.0.1")
                conn = HTTPConnection(host, port, timeout=5)
                conn.request("GET", "/health")
                health = json.loads(conn.getresponse().read().decode("utf-8"))
                self.assertTrue(health["ok"])
                self.assertEqual(health["latest"], "2026-09-17")
                self.assertEqual(health["stale"], 3)
                self.assertEqual(health["open_responses"], 1)
                conn.request("GET", "/")
                page = conn.getresponse()
                self.assertEqual(page.status, 200)
                body = page.read().decode("utf-8")
                self.assertIn("Not published to the ISMS site", body)
                conn.request("POST", "/refresh")
                refreshed = conn.getresponse()
                self.assertEqual(refreshed.status, 303)
                self.assertEqual(refreshed.getheader("Location"), "/")
                payload = health_payload(snapshots)
                self.assertEqual(payload["stale"], 3)
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=2)

    def test_every_documented_host_can_be_served(self) -> None:
        for host in sorted(LOOPBACK_HOSTS):
            with self.subTest(host=host):
                try:
                    server = build_server(host, 0, ROOT, ROOT, [])
                except OSError as error:
                    if host == "::1" and error.errno in (errno.EADDRNOTAVAIL, errno.EAFNOSUPPORT):
                        self.skipTest("this computer has no IPv6 loopback address")
                    raise
                server.server_close()

    def test_errors_get_a_response(self) -> None:
        with tempfile.TemporaryDirectory() as directory, patch("sys.stderr", io.StringIO()):
            empty = Path(directory)
            for argv in (["--report", str(empty / "missing.json")], ["--unknown"]):
                server = build_server("127.0.0.1", 0, empty, empty, argv)
                thread = threading.Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    for method, path, expected in (("GET", "/", 404), ("GET", "/health", 500),
                                                   ("POST", "/refresh", 500), ("GET", "/other", 404)):
                        with self.subTest(path=path, argv=argv):
                            conn = HTTPConnection(*server.server_address[:2], timeout=5)
                            conn.request(method, path)
                            self.assertEqual(expected, conn.getresponse().status)
                            conn.close()
                finally:
                    server.shutdown()
                    server.server_close()
                    thread.join(timeout=2)


if __name__ == "__main__":
    unittest.main()
