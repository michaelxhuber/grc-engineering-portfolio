"""Keep the collector's documentation in sync with its code, tests and CI."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLLECTOR = ROOT / "evidence-collector"
# ENV("NAME", default): the default is a string literal or an expression.
SETTING = re.compile(r'(?:ENV|number|switch|environ\.get|getenv)\(\s*["\'](ISMS_[A-Z0-9_]+)["\']\s*(?:,\s*("[^"]*"|\'[^\']*\'))?')
NAME = re.compile(r"\bISMS_[A-Z0-9_]*[A-Z0-9]\b")


def settings_in_code():
    found, mentioned = {}, set()
    for path in COLLECTOR.glob("*.py"):
        if path.name.startswith("test_") or path.name == "synthetic_host.py":
            continue
        text = path.read_text(encoding="utf-8")
        mentioned |= set(NAME.findall(text))
        for name, default in SETTING.findall(text):
            found[name] = default[1:-1] if default else None
    return found, mentioned


def settings_in_docs(text):
    """First two cells of each table row that starts with a setting name."""
    return {m[1]: m[2] for m in re.finditer(r"^\| `(ISMS_[A-Z0-9_]+)` \| (.*?) \|", text, flags=re.M)}


class CollectorDocumentationTests(unittest.TestCase):
    def test_published_collector_test_counts(self):
        loader = unittest.TestLoader()
        count = loader.discover(str(COLLECTOR), pattern="test_*.py").countTestCases()
        self.assertEqual([], loader.errors)
        self.assertGreater(count, 0)
        for path in (ROOT / "README.md", COLLECTOR / "README.md", ROOT / "llms.txt"):
            with self.subTest(path=path.name, directory=path.parent.name):
                self.assertRegex(path.read_text(encoding="utf-8"), rf"\b{count} collector tests\b")

    def test_published_number_of_checks(self):
        code = (COLLECTOR / "collect.py").read_text(encoding="utf-8")
        table = re.search(r"^CONTROLS = \[\n(.*?)^\]", code, flags=re.M | re.S)[1]
        count = len(re.findall(r'^    \("A\.', table, flags=re.M))
        self.assertGreater(count, 10)
        for name, phrase in (("README.md", "parts of {} Annex A controls"), ("llms.txt", "Review {} Annex A checks"),
                             ("portfolio/soa.md", "part of {} controls"), ("evidence-collector/CASE-STUDY.md", "All {} collector checks"),
                             ("evidence-collector/README.md", "parts of {} ISO/IEC 27001:2022 Annex A controls"),
                             ("evidence-collector/README.md", "on which all {} checks pass")):
            with self.subTest(document=name, phrase=phrase):
                self.assertIn(phrase.format(count), (ROOT / name).read_text(encoding="utf-8"))
        guide = (COLLECTOR / "README.md").read_text(encoding="utf-8")
        self.assertEqual(sorted(re.findall(r'^    \("(A\.[\d.]+)"', table, flags=re.M)),
                         sorted(re.findall(r"^\| `(A\.[\d.]+)` ", guide, flags=re.M)))

    def test_every_setting_is_documented_with_its_default(self):
        code, mentioned = settings_in_code()
        docs = settings_in_docs((COLLECTOR / "CONFIGURATION.md").read_text(encoding="utf-8"))
        self.assertGreater(len(code), 40)
        self.assertEqual(set(), mentioned - set(code), "read in a way this test cannot see")
        self.assertEqual(set(code), set(docs))
        for name, default in code.items():
            with self.subTest(setting=name):
                if default:
                    self.assertEqual(f"`{default}`", docs[name])
                elif default == "":
                    self.assertEqual("not set", docs[name])
                else:  # computed in code, described in words
                    self.assertTrue(docs[name].strip())

    def test_documented_minimum_python_runs_in_ci(self):
        guide = (COLLECTOR / "CONFIGURATION.md").read_text(encoding="utf-8")
        minimum = re.findall(r"Python (3\.\d+) or newer", guide)
        self.assertEqual(1, len(minimum), "state the minimum version once")
        workflow = (ROOT / ".github" / "workflows" / "checks.yml").read_text(encoding="utf-8")
        job = re.search(r"^  oldest-python:\n(.*?)(?=^  \S|\Z)", workflow, flags=re.M | re.S)
        self.assertIsNotNone(job)
        self.assertIn(f'python-version: "{minimum[0]}"', job[1])
        self.assertIn("discover -s evidence-collector", job[1])

    def test_setting_parser_handles_realistic_code(self):
        for line, expected in (
                ('A = ENV("ISMS_A", "x")', ("ISMS_A", '"x"')),
                ("A = ENV('ISMS_A', 'x')", ("ISMS_A", "'x'")),
                ('A = float(ENV("ISMS_A", "10"))  # note', ("ISMS_A", '"10"')),
                ('A = Path(ENV("ISMS_A", str(OUT)))', ("ISMS_A", "")),
                ('A = os.environ.get("ISMS_A")', ("ISMS_A", "")),
                ('A = ENV(\n    "ISMS_A", "")', ("ISMS_A", '""'))):
            with self.subTest(line=line):
                self.assertEqual([expected], SETTING.findall(line))


if __name__ == "__main__":
    unittest.main()
