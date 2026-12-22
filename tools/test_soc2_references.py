"""Every ISMS template lists related SOC 2 criteria, and every criterion in scope is listed somewhere."""
from __future__ import annotations

from pathlib import Path
import re
import unittest

TEMPLATES = Path(__file__).resolve().parents[1] / "isms-templates"
# Security, Availability and Confidentiality. Processing Integrity (PI1) and Privacy (P1 to P8) are not mapped.
CRITERIA_PER_GROUP = {"CC1": 5, "CC2": 3, "CC3": 4, "CC4": 2, "CC5": 3, "CC6": 8, "CC7": 5, "CC8": 1, "CC9": 2, "A1": 3, "C1": 2}
CRITERIA = [f"{group}.{n}" for group, count in CRITERIA_PER_GROUP.items() for n in range(1, count + 1)]
# Privacy and licensing are outside those three categories. The AI template refers to whole categories.
WITHOUT_CRITERIA = {"intellectual-property-rights-control", "privacy-policy", "protection-of-pii-procedure"}
WHOLE_CATEGORIES = {"ai-supply-chain-security-control"}


def references(path: Path) -> list[str]:
    mapping = path.read_text(encoding="utf-8").split("\n## Framework mapping\n", 1)[1].split("\n## ", 1)[0]
    line = re.search(r"^- SOC 2: (.+)$", mapping, re.M)
    return line[1].split(", ") if line else []


class Soc2ReferenceTests(unittest.TestCase):
    def test_templates_list_criteria_in_scope_in_order(self):
        for path in sorted(TEMPLATES.glob("*.md")):
            if path.stem in WHOLE_CATEGORIES:
                continue
            with self.subTest(template=path.stem):
                found = references(path)
                self.assertEqual(path.stem in WITHOUT_CRITERIA, not found)
                self.assertEqual([c for c in CRITERIA if c in found], found)

    def test_every_criterion_is_listed_in_a_template(self):
        listed = {criterion for path in TEMPLATES.glob("*.md") for criterion in references(path)}
        self.assertEqual([], [c for c in CRITERIA if c not in listed])


if __name__ == "__main__":
    unittest.main()
