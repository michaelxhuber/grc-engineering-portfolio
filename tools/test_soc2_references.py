"""Every ISMS template lists related SOC 2 criteria, and every criterion in scope is listed somewhere."""
from __future__ import annotations

from pathlib import Path
import re
import unittest

TEMPLATES = Path(__file__).resolve().parents[1] / "isms-templates"
# Security, Availability and Confidentiality. Processing Integrity (PI1) and Privacy (P1 to P8) are not mapped.
CRITERIA_PER_GROUP = {"CC1": 5, "CC2": 3, "CC3": 4, "CC4": 2, "CC5": 3, "CC6": 8, "CC7": 5, "CC8": 1, "CC9": 2, "A1": 3, "C1": 2}
CRITERIA = [f"{group}.{n}" for group, count in CRITERIA_PER_GROUP.items() for n in range(1, count + 1)]
# Primary topic is Privacy (P1-P8) or IP licensing, outside the three mapped categories even where secondary ISO controls overlap.
WITHOUT_CRITERIA = {"intellectual-property-rights-control", "privacy-policy", "protection-of-pii-procedure"}
# The AI supply chain template cites whole Trust Services Categories rather than individual criterion IDs.
WHOLE_CATEGORIES = {"ai-supply-chain-security-control"}
REQUIRED_WHOLE_CATEGORIES = ("Security (CC)", "Availability (A1)", "Confidentiality (C1)")


def soc2_lines(text: str) -> list[str]:
    parts = text.split("\n## Framework mapping\n", 1)
    if len(parts) != 2:
        raise ValueError("Missing '## Framework mapping' section")
    mapping = parts[1].split("\n## ", 1)[0]
    return re.findall(r"^- SOC 2:[ \t]*(.*)$", mapping, re.M)


def parse_references(text: str) -> list[str]:
    lines = soc2_lines(text)
    if len(lines) > 1:
        raise ValueError(f"Duplicate SOC 2 mapping lines: {len(lines)}")
    if not lines:
        return []
    raw = lines[0].strip()
    if not raw:
        raise ValueError("Empty SOC 2 mapping line")
    return raw.split(", ")


def references(path: Path) -> list[str]:
    return parse_references(path.read_text(encoding="utf-8"))


def validate_template_text(stem: str, text: str) -> list[str]:
    try:
        found = parse_references(text)
    except ValueError as exc:
        return [f"{stem}: {exc}"]
    if stem in WHOLE_CATEGORIES:
        missing = [cat for cat in REQUIRED_WHOLE_CATEGORIES if cat not in found]
        return [f"{stem}: missing whole-category references {missing}"] if missing else []
    if stem in WITHOUT_CRITERIA:
        return [f"{stem}: unexpected SOC 2 criteria {found}"] if found else []
    if not found:
        return [f"{stem}: missing SOC 2 line"]
    expected = [c for c in CRITERIA if c in found]
    if expected != found:
        return [f"{stem}: invalid, duplicate, or out-of-order SOC 2 criteria {found}"]
    return []


class Soc2ReferenceTests(unittest.TestCase):
    def test_templates_list_criteria_in_scope_in_order(self):
        for path in sorted(TEMPLATES.glob("*.md")):
            with self.subTest(template=path.stem):
                self.assertEqual([], validate_template_text(path.stem, path.read_text(encoding="utf-8")))

    def test_every_criterion_is_listed_in_a_template(self):
        listed = {
            criterion
            for path in TEMPLATES.glob("*.md")
            if path.stem not in WHOLE_CATEGORIES
            for criterion in references(path)
        }
        self.assertEqual([], [c for c in CRITERIA if c not in listed])

    def test_validator_accepts_valid_inputs(self):
        cases = [
            ("backup-policy", "# T\n\n## Framework mapping\n\n- ISO 27002: 8.13\n- SOC 2: CC7.5, CC9.1, A1.2, A1.3\n\n## Template\n"),
            ("secure-coding", "# T\n\n## Framework mapping\n\n- SOC 2: CC8.1\n\n## Template\n"),
            ("privacy-policy", "# T\n\n## Framework mapping\n\n- ISO 27002: 5.34\n\n## Template\n"),
            ("ai-supply-chain-security-control", "# T\n\n## Framework mapping\n\n- SOC 2: Security (CC), Availability (A1), Confidentiality (C1), Processing Integrity (PI1)\n\n## Template\n"),
        ]
        for stem, text in cases:
            with self.subTest(stem=stem):
                self.assertEqual([], validate_template_text(stem, text))

    def test_validator_rejects_malformed_and_edge_cases(self):
        cases = [
            ("duplicate-lines", "backup-policy", "# T\n\n## Framework mapping\n\n- SOC 2: CC6.1\n- SOC 2: A1.2\n\n## Template\n"),
            ("duplicate-criterion", "backup-policy", "# T\n\n## Framework mapping\n\n- SOC 2: CC6.1, CC6.1\n\n## Template\n"),
            ("out-of-order", "backup-policy", "# T\n\n## Framework mapping\n\n- SOC 2: A1.2, CC6.1\n\n## Template\n"),
            ("out-of-scope-privacy", "backup-policy", "# T\n\n## Framework mapping\n\n- SOC 2: CC6.1, P1.1\n\n## Template\n"),
            ("empty-soc2-line", "backup-policy", "# T\n\n## Framework mapping\n\n- SOC 2:   \n\n## Template\n"),
            ("missing-section", "backup-policy", "# T\n\n## Template\n"),
            ("missing-whole-category", "ai-supply-chain-security-control", "# T\n\n## Framework mapping\n\n- SOC 2: Security (CC)\n\n## Template\n"),
            ("unexpected-on-excluded", "privacy-policy", "# T\n\n## Framework mapping\n\n- SOC 2: CC6.1\n\n## Template\n"),
        ]
        for label, stem, text in cases:
            with self.subTest(case=label):
                self.assertTrue(validate_template_text(stem, text), f"Expected failure for {label}")


if __name__ == "__main__":
    unittest.main()
