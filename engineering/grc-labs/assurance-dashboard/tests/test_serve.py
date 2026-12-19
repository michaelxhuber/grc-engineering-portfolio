from __future__ import annotations

import json
import sys
import tempfile
import threading
import unittest
from http.client import HTTPConnection
from pathlib import Path
from shutil import copy2

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from serve import assert_loopback, build_server, health_payload


class ServeTests(unittest.TestCase):
    def test_refuses_non_loopback_host(self) -> None:
        with self.assertRaises(ValueError):
            assert_loopback("0.0.0.0")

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
                self.assertNotIn(
                    "04_outputs/site",
                    body.replace("Do not copy this page into 04_outputs/site/", ""),
                )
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


if __name__ == "__main__":
    unittest.main()
