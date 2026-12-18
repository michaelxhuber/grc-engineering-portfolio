from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import unittest
from csv import DictReader
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from access_review_exception_reporter import REQUIRED as ACCESS_REVIEW_COLUMNS
from access_review_pack_generator import build_pack
from grc_common import markdown_table, parse_bool, parse_int, read_csv, write_csv

# Build pattern at runtime so this test file does not match its own path check.
MACHINE_HOME_RE = re.compile(
    r"(?:/" + "Users" + r"|/" + "home" + r")/[A-Za-z0-9._-]+/"
)


class GrcToolTests(unittest.TestCase):
    def test_read_csv_rejects_missing_required_columns(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            path.write_text("control_id,owner\nAC-01,IAM\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                read_csv(path, ["control_id", "owner", "status"])

    def test_read_csv_rejects_duplicate_columns_and_extra_values(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            duplicate_path = root / "duplicate.csv"
            duplicate_path.write_text("owner,owner\nIAM,GRC\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate columns"):
                read_csv(duplicate_path, ["owner"])

            extra_value_path = root / "extra.csv"
            extra_value_path.write_text("owner\nIAM,unexpected\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "more values than columns"):
                read_csv(extra_value_path, ["owner"])

    def test_write_csv_neutralizes_spreadsheet_formulas(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "safe.csv"
            write_csv(path, [{"owner": "=HYPERLINK(\"https://example.invalid\")"}], ["owner"])

            with path.open(newline="", encoding="utf-8") as handle:
                row = next(DictReader(handle))

            self.assertEqual(row["owner"], "'=HYPERLINK(\"https://example.invalid\")")

    def test_scalar_parsers_reject_ambiguous_values(self) -> None:
        self.assertEqual(parse_int("4.0"), 4)
        self.assertFalse(parse_bool("no"))
        with self.assertRaisesRegex(ValueError, "Expected an integer"):
            parse_int("4.5")
        with self.assertRaisesRegex(ValueError, "Expected an integer"):
            parse_int("")
        with self.assertRaisesRegex(ValueError, "Expected a boolean"):
            parse_bool("truthy")

    def test_markdown_table_escapes_untrusted_cell_content(self) -> None:
        table = markdown_table([{"value": "A | B\n<script>"}], ["value"])

        self.assertIn(r"A \| B<br>&lt;script&gt;", table)

    def test_access_review_packets_do_not_overwrite_colliding_manager_names(self) -> None:
        rows = []
        for user_id, manager in (("u-1", "A/B"), ("u-2", "A-B")):
            row = dict.fromkeys(ACCESS_REVIEW_COLUMNS, "")
            row.update(
                {
                    "user_id": user_id,
                    "display_name": user_id,
                    "manager": manager,
                    "account_status": "disabled",
                }
            )
            rows.append(row)

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            input_path = root / "access.csv"
            output_dir = root / "packets"
            report_dir = root / "reports"
            write_csv(input_path, rows, ACCESS_REVIEW_COLUMNS)
            stale_packet = output_dir / "former-manager-access-review.csv"
            stale_packet.parent.mkdir(parents=True)
            stale_packet.write_text("stale data\n", encoding="utf-8")

            with patch("access_review_pack_generator.REPORTS", report_dir):
                result = build_pack(input_path, output_dir, as_of="2026-06-05")

            packet_paths = [Path(path) for path in result["packet_paths"]]
            self.assertEqual(len(packet_paths), 2)
            self.assertEqual(len({path.name for path in packet_paths}), 2)
            self.assertTrue(all(path.exists() for path in packet_paths))
            self.assertEqual(result["removed_stale_packets"], 1)
            self.assertFalse(stale_packet.exists())

    def test_evidence_freshness_tool_creates_report(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "report.md"
            result = subprocess.run(
                [
                    sys.executable,
                    str(TOOLS / "evidence_freshness_checker.py"),
                    str(ROOT / "datasets" / "evidence_register.csv"),
                    "--output",
                    str(output),
                    "--as-of",
                    "2026-06-05",
                ],
                text=True,
                capture_output=True,
                check=True,
            )
            self.assertIn("Created", result.stdout)
            self.assertIn("Evidence Freshness Report", output.read_text(encoding="utf-8"))

    def test_capstone_assurance_report_creates_report(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "assurance.md"
            result = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "capstone" / "grc_workbench.py"),
                    "assurance-report",
                    "--output",
                    str(output),
                    "--as-of",
                    "2026-06-05",
                ],
                text=True,
                capture_output=True,
                check=True,
            )
            self.assertIn("Created", result.stdout)
            report_text = output.read_text(encoding="utf-8")
            self.assertIn("Capstone GRC Assurance Report", report_text)
            self.assertIsNone(MACHINE_HOME_RE.search(report_text))

    def test_committed_reports_contain_no_machine_home_paths(self) -> None:
        hits = []
        for path in sorted((ROOT / "reports").rglob("*.md")):
            if MACHINE_HOME_RE.search(path.read_text(encoding="utf-8")):
                hits.append(path.relative_to(ROOT).as_posix())
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
