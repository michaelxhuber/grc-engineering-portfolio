"""The same list and seed always give the same sample, and an unclear list gives none."""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import draw_sample as tool  # noqa: E402

IDS = [f"CHG-{number:03}" for number in range(400)]


class SampleTests(unittest.TestCase):
    def setUp(self) -> None:
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "list.csv"

    def run_main(self, content: str | bytes, *args: str) -> tuple[int, str, str]:
        self.path.write_bytes(content if isinstance(content, bytes) else content.encode())
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = tool.main([str(self.path), "--key", "id", *(args or ("--seed", "s"))])
        return code, out.getvalue(), err.getvalue()

    def test_the_sample_never_changes(self) -> None:
        """A fixed expected value, so that no later version draws another sample for an old workpaper."""
        self.assertEqual(["CHG-338", "CHG-107", "CHG-252"], tool.draw(IDS, "A.8.32 2026")[:3])

    def test_order_of_the_rows_does_not_matter_but_the_seed_does(self) -> None:
        self.assertEqual(tool.draw(IDS, "a"), tool.draw(IDS[::-1], "a"))
        self.assertNotEqual(tool.draw(IDS, "a"), tool.draw(IDS, "b"))

    def test_size_follows_the_templates(self) -> None:
        self.assertEqual((25, 25, 20), tuple(len(set(tool.draw(IDS[:count], "a"))) for count in (400, 25, 20)))
        self.assertEqual(tool.draw(IDS, "a"), tool.draw(IDS, "a", 50)[:25])

    def test_every_entry_has_the_same_chance(self) -> None:
        hits = dict.fromkeys(IDS[:50], 0)
        for seed in range(1000):
            for item in tool.draw(IDS[:50], str(seed)):
                hits[item] += 1
        self.assertTrue(all(420 < count < 580 for count in hits.values()), hits)

    def test_output_names_everything_that_a_second_tester_needs(self) -> None:
        code, out, _ = self.run_main("\ufeffid;name\r\n" + "".join(f"{item};x, y\r\n" for item in IDS) + "\r\n", "--seed", "s", "--size", "50")
        found = json.loads(out)
        self.assertEqual((0, 400, 50, "s", "id", 64), (code, found["population"], len(found["sample"]), found["seed"], found["key"], len(found["sha256"])))

    def test_a_column_name_may_hold_the_other_separator(self) -> None:
        self.assertEqual(["a"], json.loads(self.run_main('id,"b;c"\na,1\n')[1])["sample"])

    def test_unclear_list_gives_no_sample(self) -> None:
        for content, reason in (("", "needs the column"), ("name\na\n", "needs the column"), ("id,id\na,b\n", "needs the column"), ("id\n", "no entries"),
                                ("id\na\nA\n", "twice"), ("id\na\n a \n", "twice"), ("id\na\n \n", "row 3 has no id"), ("id,b\na,\n,\n", "row 3 has no id"),
                                ("id,b\na\n", "fewer cells"), ('id\n"a\n', "can't read"), (b"id\n\xff\n", "UTF-8")):
            with self.subTest(content=content):
                code, out, err = self.run_main(content)
                self.assertEqual((2, ""), (code, out))
                self.assertIn(reason, err)
        self.assertEqual(2, self.run_main("id\na\n", "--seed", " ")[0])
        self.assertEqual(2, self.run_main("id\na\n", "--seed", "s", "--size", "24")[0])


if __name__ == "__main__":
    unittest.main()
