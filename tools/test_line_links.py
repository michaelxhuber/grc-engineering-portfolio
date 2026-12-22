"""A link to line numbers must name what it points at, so an edit cannot move it to another place.

Write `[text](path/file.py#L10-L20 "expected text")`. The expected text must occur in those lines.
"""
from __future__ import annotations

import re
import subprocess
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'\]\(\s*<?([^)\s>#]+)#L(\d+)(?:C\d+)?(?:-L?(\d+)(?:C\d+)?)?>?(?:\s+"([^"]*)"|\s+\'([^\']*)\')?\s*\)')
ANCHOR = re.compile(r"\]\([^)\s]*#L\d+|^ {0,3}\[[^\]]+\]:\s*\S*#L\d+|href=[\"'][^\"']*#L\d+", re.M)


def problems(text: str, folder: Path) -> list[str]:
    found = []
    links = list(LINK.finditer(text))
    if len(links) != len(ANCHOR.findall(text)):
        found.append("a line link is written in a form this check cannot read")
    for match in links:
        target, first, last, *titles = match.groups()
        title = next((t for t in titles if t), "")
        label = f"{target}#L{first}"
        if re.match(r"[a-z]+://", target):  # a link to a fixed commit cannot move, a branch can
            if not re.search(r"/blob/[0-9a-f]{40}/", target):
                found.append(f"{label}: use a relative link or a full commit SHA")
            continue
        path = folder / unquote(target)
        if not path.is_file():
            found.append(f"{label}: no such file")
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        start, end = int(first), int(last or first)
        if not title:
            found.append(f"{label}: add the expected text as the link title")
        elif not 1 <= start <= end <= len(lines) or title not in "\n".join(lines[start - 1:end]):
            found.append(f"{label}: {title!r} is not in these lines")
    return found


class LineLinkTests(unittest.TestCase):
    def test_line_links_point_at_what_they_name(self):
        names = subprocess.check_output(["git", "ls-files", "-z", "*.md", "*.txt"], cwd=ROOT, text=True).split("\0")
        found = []
        for name in filter(None, names):
            path = ROOT / name
            if path.is_file():
                found += [f"{name}: {p}" for p in problems(path.read_text(encoding="utf-8"), path.parent)]
        self.assertEqual([], found)

    def test_check_accepts_good_links_and_rejects_moved_ones(self):
        here = Path(__file__)
        line = next(i for i, l in enumerate(here.read_text(encoding="utf-8").splitlines(), 1) if l.startswith("ROOT ="))
        good = (f'[a]({here.name}#L{line} "ROOT")', f'[a]({here.name}#L{line - 1}-L{line + 1} "ROOT")',
                f"[a]({here.name}#L{line}-{line + 1} 'ROOT')", f'[a](./{here.name}#L{line}C1-L{line}C5 "ROOT")',
                f'[a]({here.name}#limits)', "[a](https://example.org/blob/" + "a" * 40 + "/x.py#L3)")
        bad = (f'[a]({here.name}#L1 "ROOT =")', f"[a]({here.name}#L{line})", f'[a]({here.name}#L99999 "ROOT")',
               '[a](missing.py#L1 "x")', "[a](https://example.org/blob/main/x.py#L3)",
               f"[a]: {here.name}#L{line}", f'<a href="{here.name}#L{line}">a</a>')
        for text in good:
            with self.subTest(good=text):
                self.assertEqual([], problems(text, here.parent))
        for text in bad:
            with self.subTest(bad=text):
                self.assertNotEqual([], problems(text, here.parent))


if __name__ == "__main__":
    unittest.main()
