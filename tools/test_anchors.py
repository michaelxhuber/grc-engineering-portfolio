"""A link to a heading must point at a heading that exists."""
from __future__ import annotations

import re
import subprocess
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def prose(text: str) -> list[str]:
    """Lines outside fenced code blocks."""
    lines, fence = [], ""
    for line in text.splitlines():
        marker = re.match(r"\s*(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1].startswith(fence) and not line.strip().strip(fence[0]):
                fence = ""
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
    return lines


def anchors(text: str) -> set[str]:
    """The anchors GitHub creates for the headings, plus explicit id and name attributes."""
    found, seen = set(), {}
    for line in prose(text):
        found.update(re.findall(r'\b(?:id|name)="([^"]+)"', line))
        heading = re.match(r" {0,3}#{1,6}\s+(.*?)\s*#*$", line)
        if heading:
            title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading[1])
            slug = re.sub(r"[^\w\- ]", "", re.sub(r"<[^>]+>", "", title).lower()).replace(" ", "-")
            number = seen.get(slug, 0)
            seen[slug] = number + 1
            found.add(f"{slug}-{number}" if number else slug)
    return found


def problems(path: Path) -> list[str]:
    errors = []
    for link in re.findall(r"\]\(<?([^)\s>]+)", "\n".join(prose(path.read_text(encoding="utf-8")))):
        target, _, anchor = link.partition("#")
        if not anchor or re.match(r"[a-z]+:", link) or re.match(r"L\d", anchor):
            continue  # test_line_links.py checks line numbers
        file = path.parent / unquote(target) if target else path
        if file.suffix == ".md" and (not file.is_file() or unquote(anchor) not in anchors(file.read_text(encoding="utf-8"))):
            errors.append(link)
    return errors


class AnchorTests(unittest.TestCase):
    def test_links_to_headings(self):
        names = subprocess.run(["git", "ls-files", "-z", "*.md"], cwd=ROOT, check=True, capture_output=True, text=True)
        files = [ROOT / name for name in names.stdout.split("\0") if name and (ROOT / name).is_file()]
        self.assertGreater(len(files), 200)
        self.assertEqual({}, {str(f.relative_to(ROOT)): found for f in files if (found := problems(f))})

    def test_good_and_bad_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "page.md"
            page.write_text("# A `b` & c\n## Same\n## Same\n```\n# Code\n```\n<a id=\"x\"></a>\n", encoding="utf-8")
            links = Path(tmp) / "links.md"
            links.write_text("# Top\n[1](page.md#a-b--c) [2](page.md#same-1) [3](page.md#x) [4](#top) [5](page.md#L3)\n",
                             encoding="utf-8")
            self.assertEqual([], problems(links))
            links.write_text("[1](page.md#code) [2](page.md#same-2) [3](#gone) [4](none.md#top)\n", encoding="utf-8")
            self.assertEqual(["page.md#code", "page.md#same-2", "#gone", "none.md#top"], problems(links))


if __name__ == "__main__":
    unittest.main()
