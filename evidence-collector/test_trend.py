"""Tests for the Trend section of the evidence status page.

Run: python3 -m unittest discover -s evidence -p 'test_*.py'
No host or network access: runs are built in memory.
"""
import datetime as dt
import unittest
from unittest.mock import patch

import collect

NOW = dt.datetime(2026, 11, 25, 12, 0, tzinfo=dt.timezone.utc)


def run(day, hour, **status):
    when = dt.datetime(2026, 11, day, hour, 0, tzinfo=dt.timezone.utc)
    return when, {k.replace("_", "."): v for k, v in status.items()}


class TrendTests(unittest.TestCase):
    def setUp(self):
        self.patch = patch.object(collect, "NOW", NOW)
        self.patch.start()

    def tearDown(self):
        self.patch.stop()

    def render(self, runs, controls=("A.8.1", "A.8.2")):
        return "\n".join(collect.trend(runs, list(controls), days=3))

    def row(self, text, control):
        return next(l for l in text.splitlines() if l.startswith(f"| {control} |"))

    def test_cells_cover_pass_fail_mixed_and_no_run(self):
        runs = [run(24, 8, A_8_1="pass", A_8_2="pass"),
                run(24, 9, A_8_1="fail", A_8_2="pass"),
                run(25, 8, A_8_1="fail", A_8_2="pass")]
        text = self.render(runs)
        self.assertEqual(self.row(text, "A.8.1"), "| A.8.1 | ⬜ | 🟨 | 🟥 |")
        self.assertIn("| Control | 23 | 24 | 25 |", text)

    def test_always_green_controls_are_counted_not_listed(self):
        runs = [run(25, 8, A_8_1="fail", A_8_2="pass")]
        text = self.render(runs)
        self.assertNotIn("| A.8.2 |", text)
        self.assertIn("1 of 2 checks passed in every run", text)
        self.assertNotIn(" % ", text)  # a rate would read like a compliance score

    def test_all_green_has_no_grid(self):
        text = self.render([run(25, 8, A_8_1="pass", A_8_2="pass")])
        self.assertNotIn("| Control |", text)
        self.assertNotIn("failing", text)

    def test_failing_since_stops_at_last_pass(self):
        runs = [run(23, 8, A_8_1="fail"), run(24, 8, A_8_1="pass"),
                run(24, 9, A_8_1="fail"), run(25, 8, A_8_1="fail")]
        text = self.render(runs, ["A.8.1"])
        self.assertIn("- A.8.1 failing since 2026-11-24 09:00 UTC", text)
        self.assertNotIn("first run", text)

    def test_failing_since_first_run_and_added_check(self):
        runs = [run(23, 8, A_8_1="fail"), run(24, 8, A_8_1="fail", A_8_2="fail")]
        text = self.render(runs)
        self.assertIn("A.8.1 failing since 2026-11-23 08:00 UTC (first run on record)", text)
        self.assertIn("A.8.2 failing since 2026-11-24 08:00 UTC (first run of this check)", text)

    def test_runs_outside_window_are_ignored(self):
        text = self.render([run(20, 8, A_8_1="fail"), run(25, 8, A_8_1="pass")], ["A.8.1"])
        self.assertIn("1 run. 1 of 1 checks passed in every run.", text)

    def test_no_runs(self):
        self.assertIn("No runs recorded", self.render([]))


if __name__ == "__main__":
    unittest.main()
