"""Exercise the rules with invented names. The real names stay out of this file."""
from pathlib import Path
import subprocess
import unittest

from tools import check_commits
from tools import private_mentions as check

ROOT = Path(__file__).resolve().parents[1]
# These files spell out the forms they look for. Names are still checked in them.
DEFINITIONS = {"tools/private_mentions.py", "tools/check_repo.py"}
NAMES = frozenset({check.digest("acme-notes"), check.digest(".acme"), check.digest("acmepad"),
                   check.digest("the binder"), check.digest("private binder"), check.digest("binder notes")})
MAC = "M" + "ac"  # split, so that this file passes its own check
TASK = "Board " + "12"


def kinds(text, suffix=""):
    return [kind for _, kind in check.mentions(text, suffix, NAMES)]


class PrivateMentionTests(unittest.TestCase):
    def test_public_text_passes(self):
        for text in ("Keep one offsite binder. The binders are red.", "Other binder, notes", "Knowledge-based questions and a private route", "Runs on macOS and on a clean " + MAC + " or PC",
                     "See evidence/2026-12-14/report.txt, week_04/ and v1_2/x", "https://example.org/04_x/y",
                     "acmepads and pacmepad are other words", "An acme notes page", "The Python 3 card",
                     "Private data and a private bucket. Repository checks."):
            with self.subTest(text=text):
                self.assertEqual([], kinds(text, ".py"))
        for text in ("# Python 3 only", "// Level 1: read", "/* RFC 822 (mail) */", "# Step 2: run", "x = 'Board 12: a'"):
            with self.subTest(text=text):
                self.assertEqual([], kinds(text, ".js"))

    def test_forms_fail(self):
        for text in ("our private " + "repository", "an internal test " + "repo", "copy to `04_" + "outputs/x`", "[[98_" + "resources/A|A]]", f"Run it on this {MAC}.", f"through my {MAC}",
                     f"The {TASK} card tracks this"):
            with self.subTest(text=text):
                self.assertTrue(kinds(text))
        for text in (f"  // {TASK}: why", f"/* {TASK} / X: why */", f"# {TASK}b: a", f'"""A.8.8 ({TASK}): only"""',
                     f"x();  // {TASK} splits this"):
            with self.subTest(text=text):
                self.assertEqual(["internal task ID"], kinds(text, ".py"))

    def test_names_fail_in_every_spelling(self):
        for text in ("see acme-notes", "ACME-Notes/readme", "x/acme-notes.git", "`.acme/scripts/x.py`", "AcmePad-ready",
                     "acme-notes_v2", "my-acmepad", "Check the binder.", "THE  Binder", "a private\nbinder", "Binder-notes"):
            with self.subTest(text=text):
                self.assertEqual(["private name"], kinds(text))

    def test_finding_names_the_line_and_not_the_text(self):
        self.assertEqual([(3, "private name")], check.mentions("a\nb\nsee acme-notes", "", NAMES))

    def test_commit_texts_use_the_same_rules(self):
        text = "Fix links from our private " + "repo"
        for problems in (check_commits.message_problems, check_commits.title_problems, check_commits.body_problems):
            with self.subTest(check=problems.__name__):
                self.assertTrue(problems(text))
                self.assertNotIn("private", " ".join(problems(text)))

    def test_repository_points_only_at_itself(self):
        names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT, text=True).split("\0")
        found = []
        for name in filter(None, names):
            path = ROOT / name
            found += [f"{name}: file name: {kind}" for _, kind in check.mentions(name)]
            if not path.is_file():
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:  # fonts, images and Wasm; check_repo.py scans Wasm
                continue
            found += [f"{name}:{line}: {kind}" for line, kind in check.mentions(text, path.suffix)
                      if name not in DEFINITIONS or kind == "private name"]
        self.assertEqual([], found, "\n" + "\n".join(found[:80]))


if __name__ == "__main__":
    unittest.main()
