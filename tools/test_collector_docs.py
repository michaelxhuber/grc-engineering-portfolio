"""Keep both public collector test counts in sync with unittest discovery."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CollectorDocumentationTests(unittest.TestCase):
    def test_published_collector_test_counts(self):
        loader = unittest.TestLoader()
        collector = ROOT / "evidence-collector"
        count = loader.discover(str(collector), pattern="test_*.py").countTestCases()
        self.assertEqual([], loader.errors)
        self.assertGreater(count, 0)
        for path in (ROOT / "README.md", collector / "README.md"):
            with self.subTest(path=path.name, directory=path.parent.name):
                self.assertRegex(path.read_text(encoding="utf-8"), rf"\b{count} collector tests\b")
