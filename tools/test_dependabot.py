"""The settings of Dependabot cover every folder with dependencies."""
from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path

from pipeline_check import DEPENDABOT, ROOT, dependency_updates

FILES = (".github/workflows/checks.yml", "tools/requirements.txt", "lab/package.json", "lab/main.tf")
ENTRY = """  - package-ecosystem: {}
    directories:
      - {}
    schedule:
      interval: monthly
    groups:
      all:
        patterns: ["*"]
"""
SETTINGS = "# A comment\nversion: 2\nupdates:\n" + "\n".join(
    ENTRY.format(*pair) for pair in (("github-actions", "/"), ("pip", "/tools"), ("npm", "/lab"), ("terraform", "/lab")))


class DependabotTests(unittest.TestCase):
    def problems(self, settings: str | None, *more: str, content: dict[str, str] | None = None) -> list[str]:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            subprocess.run(["git", "init", "-q", folder], check=True)
            for name in FILES + more:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_text((content or {}).get(name, "x\n"), encoding="utf-8")
            if settings is not None:
                (root / DEPENDABOT).write_text(settings, encoding="utf-8")
            return dependency_updates(root)

    def test_this_repository_and_complete_settings_pass(self):
        self.assertEqual([], dependency_updates(ROOT))
        self.assertEqual([], self.problems(SETTINGS))

    def test_a_folder_without_updates_fails(self):
        self.assertEqual([f"{DEPENDABOT} is missing"], self.problems(None))
        for name, missing in (("requirements.txt", "pip in /"), ("tools/deep/requirements-dev.txt", "pip in /tools/deep"),
                              ("other/package.json", "npm in /other"), ("other/x.tf", "terraform in /other"),
                              ("other/pyproject.toml", "pip in /other"), ("other/setup.cfg", "pip in /other"),
                              ("other/requirements.in", "pip in /other"), ("other/uv.lock", "uv in /other"),
                              ("other/Dockerfile", "docker in /other"), ("other/go.mod", "gomod in /other"),
                              ("other/Cargo.toml", "cargo in /other"), ("other/Gemfile", "bundler in /other"),
                              (".gitmodules", "gitsubmodule in /"), (".pre-commit-config.yaml", "pre-commit in /"),
                              (".hidden/requirements.txt", "pip in /.hidden"),
                              (".github/actions/x/action.yml", "github-actions in /.github/actions/x")):
            with self.subTest(name=name):
                self.assertEqual([f"{DEPENDABOT}: {missing} is missing"], self.problems(SETTINGS, name))
        for kind, folder in (("github-actions", "/"), ("pip", "/tools"), ("npm", "/lab"), ("terraform", "/lab")):
            with self.subTest(kind=kind):
                self.assertEqual(1, len(self.problems(SETTINGS.replace(ENTRY.format(kind, folder), ""))))

    def test_a_provider_on_one_line_fails(self):
        # Dependabot can't change such a line. Its update then ends with an error, or leaves out the folder.
        one_line = 'terraform {\n  required_providers {\n    aws = { source = "hashicorp/aws", version = "~> 5.0" }\n  }\n}\n'
        several = one_line.replace("{ source", "{\n      source").replace(", version", "\n      version").replace('" }', '"\n    }')
        for text, count in ((one_line, 1), (several, 0), (one_line.replace("    aws", "    # aws"), 0)):
            with self.subTest(text=text):
                self.assertEqual(count, len(self.problems(SETTINGS, content={"lab/main.tf": text})))

    def test_settings_that_switch_updates_off_fail(self):
        for old, new in (("monthly", "yearly"), ('["*"]', '["boto3"]'), ("version: 2", "version: 1"),
                         ("    schedule:", "    open-pull-requests-limit: 0\n    schedule:"),
                         ("    groups:", "    ignore:\n      - dependency-name: \"*\"\n    groups:"),
                         ("  - package-ecosystem: npm", "#  - package-ecosystem: npm"),
                         ("package-ecosystem: npm", "package-ecosystem: pip"), ("- /tools", "- /tool"),
                         (SETTINGS, ""), (SETTINGS, "version: 2\nupdates: []\n")):
            with self.subTest(new=new):
                self.assertIn(old, SETTINGS)
                self.assertTrue(self.problems(SETTINGS.replace(old, new, 1)))


if __name__ == "__main__":
    unittest.main()
