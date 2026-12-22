"""Change frozen folders in a temporary repository and expect the check to notice."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from tools import check_frozen as check

ENV = {**{k: v for k, v in os.environ.items() if not k.startswith("GIT_")},
       "GIT_AUTHOR_NAME": "A", "GIT_AUTHOR_EMAIL": "a@users.noreply.github.com",
       "GIT_COMMITTER_NAME": "A", "GIT_COMMITTER_EMAIL": "a@users.noreply.github.com"}


class FrozenFolderTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name in ("site/index.html", "isms-templates/a.md", "other.md"):
            (self.root / name).parent.mkdir(exist_ok=True)
            (self.root / name).write_text("one\n", encoding="utf-8")
        (self.root / "traceability.json").write_text('{"frozen_trees": {"site": "", "isms-templates": ""}}', encoding="utf-8")
        self.git("init", "-q")
        self.commit()
        check.update(self.root)
        self.commit()

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True, env=ENV)

    def commit(self):
        self.git("add", "-A")
        self.git("commit", "-q", "--no-gpg-sign", "--allow-empty", "-m", "Change")

    def test_pinned_content_and_other_changes_pass(self):
        self.assertEqual([], check.problems(self.root))
        (self.root / "other.md").write_text("two\n", encoding="utf-8")
        self.commit()
        self.git("commit", "-q", "--no-gpg-sign", "--amend", "-m", "Another commit ID, same content")
        self.assertEqual([], check.problems(self.root))

    def test_changed_added_and_removed_files_fail(self):
        def change(): (self.root / "site/index.html").write_text("two\n", encoding="utf-8")
        def add(): (self.root / "isms-templates/b.md").write_text("new\n", encoding="utf-8")
        def remove(): (self.root / "isms-templates/a.md").unlink()
        for action in (change, add, remove):
            with self.subTest(action=action.__name__):
                action()
                self.assertTrue(check.problems(self.root))  # before the commit
                self.commit()
                self.assertTrue(check.problems(self.root))  # and after it
                check.update(self.root)
                self.commit()
                self.assertEqual([], check.problems(self.root))

    def test_missing_or_partial_pins_fail(self):
        for value in ({}, {"frozen_trees": {}}, {"frozen_trees": {"site": "0"}}, {"frozen_trees": []}):
            (self.root / "traceability.json").write_text(json.dumps(value), encoding="utf-8")
            with self.subTest(value=value):
                self.assertTrue(check.problems(self.root))


if __name__ == "__main__":
    unittest.main()
