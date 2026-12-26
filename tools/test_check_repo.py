"""Every rule of the repository check finds its mistake, and the check doesn't pass because it read nothing."""
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import check_repo

REQUIRED = ("llms.txt", "README.md", "LICENSE", "LICENSE-CODE", ".gitleaks.toml", "portfolio/index.md", "evidence-collector/collect.py",
            "evidence-collector/oscal.py", "engineering/compliance-pipeline/CASE-STUDY.md", "engineering/grc-labs/control-status/README.md",
            "engineering/oscal-control-lookup/lookup_control.py", "tools/validate_templates.py", "scripts/verify-all.sh", "isms-templates/a.md")
# Built from parts, so that this file doesn't break the rules that it tests.
MAC, LINUX, TAILNET, MAIL = "/Us" + "ers/ann", "/ho" + "me/ann", "box.example.ts" + ".net", "ann@gm" + "ail.com"
ACCOUNT = "9876" + "54321098"


class CheckRepoTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for name in REQUIRED:
            self.write(name, "text\n")

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode())

    def check(self):
        with mock.patch.object(check_repo, "ROOT", self.root), contextlib.redirect_stdout(io.StringIO()) as output:
            return check_repo.main(), output.getvalue()

    def test_a_clean_repository_passes(self):
        self.write("portfolio/page.md", "# Title\n[link](index.md) [up](/README.md#top) [web](https://example.com) and so on.\n```\n[[code]]\n```\n")
        self.write("isms-templates/b.md", "# Title\n\n## Part\n[[ no link\n")
        self.write("docs/b.md", "# One\n# Two\ncut off wor...\n")
        self.write("data.json", '{"AwsAccountId": "111122223333"}')
        self.write("node_modules/x.md", MAC)
        self.write("picture.bin", MAC)
        self.assertEqual((0, f"All repository and privacy checks passed ({len(REQUIRED) + 5} files scanned).\n"), self.check())

    def test_every_rule_finds_its_mistake(self):
        cases = [("a.py", MAC, "macOS machine path"), ("a.sh", LINUX, "Linux machine path"), ("a.txt", TAILNET, "tailnet hostname"),
                 ("a.csv", MAIL, "private mailbox address"), ("_headers", MAIL, "private mailbox address"),
                 ("a.tf", f"arn:aws:iam::{ACCOUNT}:role/x", "non-example AWS account ID"),
                 ("a.json", f'"AwsAccountId": "{ACCOUNT}"', "non-example AWS account ID"),
                 ("a.md", f"**Account:** `{ACCOUNT}`", "non-example AWS account ID"),
                 ("a.wasm", b"\0" + LINUX.encode(), "machine path in binary"), ("b.wasm", b"\0" + b"iCloud" + b"~", "synced folder path in binary"),
                 ("c.wasm", b"\0" + TAILNET.encode(), "tailnet host in binary"),
                 ("page.html", '<a href="gone.html">', "missing gone.html"), ("a.md", "[x](gone.md)", "a.md:1: missing Markdown link gone.md"),
                 ("a.md", "text\n[[note]]", "a.md:2: raw wikilink"), ("portfolio/b.md", "cut off wor...", "portfolio/b.md:1: truncated"),
                 ("isms-templates/b.md", "# One\n# Two", "isms-templates/b.md:2: extra H1")]
        cases += [(f"b{suffix}", MAC, "macOS machine path") for suffix in sorted(check_repo.TEXT_SUFFIXES)]
        for name, content, message in cases:
            with self.subTest(name=name, message=message):
                self.write(name, content)
                code, output = self.check()
                self.assertEqual(1, code)
                self.assertIn(message, output)
                self.assertEqual(1, len(output.splitlines()), output)
                (self.root / name).unlink()

    def test_an_open_placeholder_holds_the_website_back(self):
        self.write("a.md", "{{COMPANY}}")
        self.assertEqual(2, self.check()[0])
        self.write("b.md", MAC)
        self.assertEqual(1, self.check()[0])

    def test_every_required_file_is_missed(self):
        for name in REQUIRED[:-1]:
            with self.subTest(name=name):
                (self.root / name).unlink()
                code, output = self.check()
                self.assertEqual((1, f"missing {name}\n"), (code, output))
                self.write(name, "text\n")


if __name__ == "__main__":
    unittest.main()
