"""Keep the SOC 2 mapping in portfolio/soc2-mapping.md and .json complete, valid and in step."""
from __future__ import annotations

import json
from pathlib import Path
import re
import unittest

PORTFOLIO = Path(__file__).resolve().parents[1] / "portfolio"
CRITERIA_PER_GROUP = {"CC1": 5, "CC2": 3, "CC3": 4, "CC4": 2, "CC5": 3, "CC6": 8, "CC7": 5, "CC8": 1, "CC9": 2, "A1": 3, "C1": 2}


def rows(markdown: str, first_cell: str) -> dict[str, list[str]]:
    """Return the table rows whose first cell matches the pattern, by that cell."""
    lines = re.findall(rf"^\| ((?:{first_cell}) \| .*) \|$", markdown, re.M)
    cells = [line.split(" | ") for line in lines]
    return {row[0]: row[1:] for row in cells}


def ids(cell: str) -> list[str]:
    return [] if cell == "—" else cell.split(", ")


class Soc2MappingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.criteria = json.loads((PORTFOLIO / "soc2-mapping.json").read_text(encoding="utf-8"))["criteria"]
        cls.markdown = (PORTFOLIO / "soc2-mapping.md").read_text(encoding="utf-8")
        cls.soa = rows((PORTFOLIO / "soa.md").read_text(encoding="utf-8"), r"A\.[5-8]\.\d+")

    def test_every_criterion_is_listed_and_maps_to_real_controls(self):
        expected = [f"{group}.{n}" for group, count in CRITERIA_PER_GROUP.items() for n in range(1, count + 1)]
        self.assertEqual(expected, list(self.criteria))
        self.assertEqual(93, len(self.soa))
        for criterion, entry in self.criteria.items():
            with self.subTest(criterion=criterion):
                self.assertTrue(entry["iso27001_annex_a"])
                self.assertLessEqual(set(entry["iso27001_annex_a"]), set(self.soa))

    def test_criteria_table_matches_the_json(self):
        table = rows(self.markdown, r"(?:CC\d|A1|C1)\.\d")
        self.assertEqual(list(self.criteria), list(table))
        for criterion, entry in self.criteria.items():
            with self.subTest(criterion=criterion):
                summary, clauses, controls = table[criterion]
                self.assertEqual(entry["summary"], summary)
                self.assertEqual(entry["iso27001_clauses"], ids(clauses))
                self.assertEqual(entry["iso27001_annex_a"], ids(controls))

    def test_annex_a_table_is_the_reverse_of_the_criteria_table(self):
        table = rows(self.markdown, r"A\.[5-8]\.\d+")
        self.assertEqual(list(self.soa), list(table))
        for control, (title, criteria) in table.items():
            with self.subTest(control=control):
                self.assertEqual(self.soa[control][0], title)
                self.assertEqual([c for c, e in self.criteria.items() if control in e["iso27001_annex_a"]], ids(criteria))


if __name__ == "__main__":
    unittest.main()
