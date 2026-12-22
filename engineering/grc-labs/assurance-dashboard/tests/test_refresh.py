from __future__ import annotations

import json
import sys
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from refresh import annotate_report, load_json, load_open_responses, main


AS_OF = "2026-09-17T12:00:00+00:00"
SLA_HOURS = 168


class RefreshTests(unittest.TestCase):
    def test_stale_when_evidence_older_than_sla(self) -> None:
        report = load_json(ROOT / "fixtures" / "reporter-2026-09-17.json")
        snapshot = annotate_report(
            report, datetime(2026, 9, 17, 12, tzinfo=timezone.utc), SLA_HOURS
        )
        by_id = {row["control_id"]: row for row in snapshot["controls"]}
        self.assertEqual(by_id["IAM-006"]["freshness"], "fresh")
        self.assertEqual(by_id["AC-6"]["freshness"], "stale")
        self.assertEqual(by_id["S3.8"]["freshness"], "stale")
        self.assertEqual(by_id["IAM-004"]["freshness"], "stale")
        self.assertEqual(snapshot["freshness"]["stale_count"], 3)
        self.assertEqual(snapshot["summary"]["stale"], 3)

    def test_missing_or_future_evidence_time_is_not_fresh(self) -> None:
        now = datetime(2026, 9, 17, 12, tzinfo=timezone.utc)
        times = {"now": "2026-09-17T12:00:00Z", "none": None, "future": "2026-09-18T12:00:00Z"}
        report = {"controls": [{"control_id": key, "last_evidence_at": value} for key, value in times.items()]}
        rows = annotate_report(report, now, SLA_HOURS)["controls"]
        self.assertEqual(["fresh", "stale", "stale"], [row["freshness"] for row in rows])

    def test_open_response_case_listed_closed_is_silent(self) -> None:
        overdue = load_open_responses(ROOT / "fixtures" / "response-overdue.json")
        closed = load_open_responses(ROOT / "fixtures" / "response-closed.json")
        self.assertEqual(len(overdue), 1)
        self.assertEqual(overdue[0]["status"], "acknowledged")
        self.assertEqual(closed, [])

    def test_refresh_writes_snapshot_and_html(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            snapshots = out / "snapshots"
            html_dir = out / "html"
            snapshots.mkdir()
            for name in ("snapshot-2026-08-11.json", "snapshot-2026-08-18.json"):
                (snapshots / name).write_text(
                    (ROOT / "fixtures" / name).read_text(encoding="utf-8"),
                    encoding="utf-8",
                )
            code = main(
                [
                    "--report",
                    str(ROOT / "fixtures" / "reporter-2026-09-17.json"),
                    "--responses",
                    str(ROOT / "fixtures" / "response-overdue.json"),
                    "--as-of",
                    AS_OF,
                    "--sla-hours",
                    str(SLA_HOURS),
                    "--snapshots",
                    str(snapshots),
                    "--out",
                    str(html_dir),
                ]
            )
            self.assertEqual(code, 0)
            snapshot_file = snapshots / "snapshot-2026-09-17.json"
            self.assertTrue(snapshot_file.exists())
            payload = json.loads(snapshot_file.read_text(encoding="utf-8"))
            self.assertEqual(payload["freshness"]["stale_count"], 3)
            self.assertEqual(len(payload["open_responses"]), 1)
            html = (html_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="kpi-stale">3<', html)
            self.assertIn('id="kpi-responses">1<', html)
            self.assertIn("04-overdue-state.json", html)
            self.assertIn("AC-6", html)
            self.assertIn("Not published to the ISMS site", html)

    def test_closed_response_writes_zero_open_responses(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            snapshots = out / "snapshots"
            html_dir = out / "html"
            snapshots.mkdir()
            code = main(
                [
                    "--report",
                    str(ROOT / "fixtures" / "reporter-2026-09-17.json"),
                    "--responses",
                    str(ROOT / "fixtures" / "response-closed.json"),
                    "--as-of",
                    AS_OF,
                    "--sla-hours",
                    str(SLA_HOURS),
                    "--snapshots",
                    str(snapshots),
                    "--out",
                    str(html_dir),
                ]
            )
            self.assertEqual(code, 0)
            payload = json.loads(
                (snapshots / "snapshot-2026-09-17.json").read_text(encoding="utf-8")
            )
            self.assertEqual(payload["open_responses"], [])
            html = (html_dir / "index.html").read_text(encoding="utf-8")
            self.assertIn('id="kpi-responses">0<', html)
            self.assertIn("Closed runs stay silent", html)


if __name__ == "__main__":
    unittest.main()
