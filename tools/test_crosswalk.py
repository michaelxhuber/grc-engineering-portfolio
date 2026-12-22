"""Keep the SOC 2 mapping in portfolio/cis-crosswalk.md and .json complete, valid and in step."""
from __future__ import annotations

import json
from pathlib import Path
import re
import unittest

PORTFOLIO = Path(__file__).resolve().parents[1] / "portfolio"
CRITERIA_PER_GROUP = {"CC1": 5, "CC2": 3, "CC3": 4, "CC4": 2, "CC5": 3, "CC6": 8, "CC7": 5, "CC8": 1, "CC9": 2, "A1": 3, "C1": 2}


def rows(markdown: str, heading: str) -> dict[str, list[str]]:
    """Return the table rows below an H2 that starts with `heading`, by their first cell."""
    section = re.split(r"^## ", markdown.split(f"\n## {heading}", 1)[1], flags=re.M)[0]
    cells = [[c.strip() for c in line.strip("|").split(" | ")] for line in section.splitlines() if line.startswith("| ")]
    return {row[0]: row[1:] for row in cells}


def ids(cell: str) -> list[str]:
    return [] if cell == "—" else cell.split(", ")


class Soc2CrosswalkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((PORTFOLIO / "cis-crosswalk.json").read_text(encoding="utf-8"))
        cls.markdown = (PORTFOLIO / "cis-crosswalk.md").read_text(encoding="utf-8")
        cls.criteria = cls.data["soc2_criteria"]
        soa = (PORTFOLIO / "soa.md").read_text(encoding="utf-8")
        cls.controls = set(re.findall(r"^\| (A\.\d\.\d+) \|", soa, re.M))

    def criteria_of(self, control: str) -> list[str]:
        return [c for c, entry in self.criteria.items() if control in entry["iso27001_annex_a"]]

    def test_every_criterion_is_listed_once_and_maps_to_real_controls(self):
        expected = [f"{group}.{n}" for group, count in CRITERIA_PER_GROUP.items() for n in range(1, count + 1)]
        self.assertEqual(expected, list(self.criteria))
        self.assertEqual(93, len(self.controls))
        for criterion, entry in self.criteria.items():
            with self.subTest(criterion=criterion):
                self.assertTrue(entry["iso27001_annex_a"])
                self.assertLessEqual(set(entry["iso27001_annex_a"]), self.controls)

    def test_recommendations_reach_soc2_through_their_primary_control(self):
        table = rows(self.markdown, "All 274 recommendations")
        for number, entry in self.data["recommendations"].items():
            with self.subTest(recommendation=number):
                self.assertEqual(self.criteria_of(entry["iso_primary"]), entry["soc2"])
                self.assertEqual(entry["soc2"], ids(table[number][5]))

    def test_tables_match_the_json(self):
        soc2 = rows(self.markdown, "SOC 2 Trust Services Criteria")
        annex = rows(self.markdown, "ISO/IEC 27001:2022 Annex A")
        for criterion, entry in self.criteria.items():
            with self.subTest(criterion=criterion):
                summary, clauses, controls, linked = soc2[criterion]
                self.assertEqual(entry["summary"], summary)
                self.assertEqual(entry["iso27001_clauses"], ids(clauses))
                self.assertEqual(entry["iso27001_annex_a"], ids(controls))
                count = sum(criterion in r["soc2"] for r in self.data["recommendations"].values())
                self.assertTrue(linked.endswith(f"({count})") if count else linked == "—")
        for control in self.controls:
            with self.subTest(control=control):
                self.assertEqual(self.criteria_of(control), ids(annex[control][1]))


if __name__ == "__main__":
    unittest.main()
