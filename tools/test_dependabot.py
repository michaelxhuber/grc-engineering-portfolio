"""Dependabot covers every folder with dependencies, with one grouped pull request a month for each type."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

from pipeline_check import tracked

ROOT = Path(__file__).resolve().parents[1]
CONFIG = ".github/dependabot.yml"
# Which files show that a folder has dependencies of a type.
MANIFESTS = {
    "pip": ("*requirements*.txt", "*pyproject.toml", "*Pipfile", "*setup.py"),
    "npm": ("*package.json",),
    "terraform": ("*.tf", "*.terraform.lock.hcl"),
}
ENTRY = re.compile(
    r"  - package-ecosystem: (?P<type>[a-z-]+)\n"
    r"    directories:\n(?P<folders>(?:      - /\S*\n)+)"
    r"    schedule:\n      interval: monthly\n"
    r"    groups:\n      [a-z-]+:\n        patterns: \[\"\*\"\]\n"
)


def covered(text: str) -> dict[str, list[str]]:
    """The folders of each type. Any line in another form is an error, so no setting can go unnoticed."""
    body = "".join(line + "\n" for line in text.splitlines() if line.strip() and not line.startswith("#"))
    head = "version: 2\nupdates:\n"
    entries = list(ENTRY.finditer(body))
    if not entries or body != head + "".join(entry[0] for entry in entries):
        raise ValueError(f"{CONFIG} has a setting that this test doesn't know")
    if len({entry["type"] for entry in entries}) != len(entries):
        raise ValueError(f"{CONFIG} names a type twice")
    return {entry["type"]: [line.split("- ", 1)[1] for line in entry["folders"].splitlines()] for entry in entries}


def expected(root: Path) -> dict[str, list[str]]:
    folders = {kind: sorted({"/" + Path(name).parent.as_posix().removeprefix(".") for name in tracked(root, *patterns)})
               for kind, patterns in MANIFESTS.items()}
    return {"github-actions": ["/"], **{kind: found for kind, found in folders.items() if found}}


class DependabotTests(unittest.TestCase):
    def setUp(self):
        self.text = (ROOT / CONFIG).read_text(encoding="utf-8")

    def test_every_folder_with_dependencies_is_covered(self):
        self.assertEqual(expected(ROOT), covered(self.text))

    def test_a_missing_folder_is_found(self):
        for line in ("      - /tools\n", "      - /engineering/compliance-pipeline/monitoring\n"):
            with self.subTest(line=line):
                self.assertIn(line, self.text)
                self.assertNotEqual(expected(ROOT), covered(self.text.replace(line, "")))

    def test_an_unknown_setting_is_an_error(self):
        for old, new in (("monthly", "daily"), ('["*"]', '["boto3"]'), ("version: 2", "version: 1"),
                         ("    schedule:", "    open-pull-requests-limit: 0\n    schedule:"),
                         ("package-ecosystem: npm", "package-ecosystem: pip")):
            with self.subTest(new=new), self.assertRaises(ValueError):
                covered(self.text.replace(old, new, 1))


if __name__ == "__main__":
    unittest.main()
