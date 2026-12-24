"""Checks that stay open for too long, by policy (A.5.36)."""
import json
import unittest
from pathlib import Path
from unittest.mock import patch

import collect
from synthetic_host import SyntheticHost, ago

ROOT = Path(__file__).resolve().parents[1]


class PolicyComplianceTests(unittest.TestCase):
    def judge(self, runs, **statuses):
        """`runs` maps days before now to the status of A.8.5 on that day."""
        with SyntheticHost() as host:
            host.write("state/history.log", "".join(f"{ago(24 * days)} A.8.5={status} A.8.2=pass\n" for days, status in runs))
            rows = [{"control": control.replace("_", "."), "status": status} for control, status in {"A_8_2": "pass", **statuses}.items()]
            return collect.policy_compliance(rows)

    def test_open_checks_fail_after_the_time_limit(self):
        for status in ("fail", "stale"):
            for days, expected in ((14, True), (15, False)):
                with self.subTest(status=status, days=days):
                    ok, detail, _ = self.judge([(20, "pass"), (days, status), (1, status)], A_8_5=status)
                    self.assertEqual(expected, ok, detail)
                    self.assertIn(f"1 of 2 checks for 1 policies pass; open: Access Management Policy: A.8.5 for {days} days", detail)
                    self.assertEqual(not expected, "OPEN FOR MORE THAN 14 DAYS: A.8.5" in detail)

    def test_a_pass_in_between_starts_a_new_period(self):
        self.assertTrue(self.judge([(40, "fail"), (3, "pass"), (2, "fail")], A_8_5="fail")[0])
        self.assertIn("for 0 days", self.judge([(40, "fail"), (3, "pass")], A_8_5="fail")[1])

    def test_a_check_that_passes_again_is_no_longer_open(self):
        ok, detail, _ = self.judge([(40, "fail"), (1, "fail")], A_8_5="pass")
        self.assertTrue(ok)
        self.assertNotIn("open:", detail)

    def test_order_and_damage_of_the_history_do_not_hide_an_open_check(self):
        self.assertFalse(self.judge([(1, "fail"), (20, "fail"), (30, "pass")], A_8_5="fail")[0])
        self.assertFalse(self.judge([(20, "fail"), (10, "x y=z"), (-1, "pass")], A_8_5="fail")[0])

    def test_an_entry_without_the_check_neither_ends_nor_starts_the_period(self):
        for older, newer, days in (("A.8.5=fail", "A.8.2=pass", 20), ("A.8.2=pass", "A.8.5=fail", 1)):
            with self.subTest(days=days), SyntheticHost() as host:
                host.write("state/history.log", f"{ago(24 * 20)} {older}\n{ago(24)} {newer}\n")
                ok, detail, _ = collect.policy_compliance([{"control": "A.8.5", "status": "fail"}])
                self.assertEqual(days <= 14, ok)
                self.assertIn(f"A.8.5 for {days} days", detail)

    def test_a_history_that_no_longer_grows_fails(self):
        with patch.object(collect, "HISTORY", False):
            self.assertFalse(self.judge([(1, "pass")], A_8_5="pass")[0])

    def test_without_history_or_results_nothing_passes(self):
        ok, detail, when = self.judge([], A_8_5="fail")
        self.assertIsNone(when)  # the result is stale, not a pass
        self.assertIn("no earlier run", detail)
        with SyntheticHost():
            self.assertFalse(collect.policy_compliance([])[0])
            for limit in (0.0, float("inf"), float("nan")):
                with patch.object(collect, "OPEN_MAX_DAYS", limit):
                    self.assertFalse(collect.policy_compliance([{"control": "A.8.2", "status": "pass"}])[0])

    def test_the_check_judges_all_others_of_the_same_run(self):
        self.assertEqual("A.5.36", collect.CONTROLS[-1][0])
        with SyntheticHost() as host:
            host.remove_file("sshd.json")
            row = collect.collect()["controls"][-1]
        others = len(collect.CONTROLS) - 1
        self.assertIn(f"{others - 1} of {others} checks", row["detail"])
        self.assertIn("A.8.5 for 0 days", row["detail"])

    def test_each_check_has_a_policy_that_covers_its_control(self):
        self.assertEqual({control[0] for control in collect.CONTROLS[:-1]}, set(collect.POLICIES))
        library = json.loads((ROOT / "portfolio/framework-mappings.json").read_text(encoding="utf-8"))
        templates = next(value for value in library.values() if isinstance(value, list) and "artefact_id" in value[0])
        covered = {template["title"]: template["mappings"].get("ISO 27002", []) for template in templates if template["type"] == "policy"}
        for control, policy in collect.POLICIES.items():
            with self.subTest(control=control):
                self.assertIn(control.removeprefix("A."), covered[policy])


if __name__ == "__main__":
    unittest.main()
