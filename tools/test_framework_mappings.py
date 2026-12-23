"""Framework IDs exist, the JSON copy matches the templates, and the lookup returns what the templates cite."""
from __future__ import annotations

import contextlib
import csv
import io
import json
from pathlib import Path
import re
import subprocess
import unittest
import unittest.mock

from tools import framework_mappings as fm

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = fm.FRAMEWORK_PATTERNS
# An ID of the right shape that the framework doesn't contain, next to the closest one that it does.
NEAR_MISSES = {
    "ISO 27001": ("A.8.34", "A.8.35"), "ISO 27002": ("7.14", "7.15"), "ISO 22301": ("8.4.5", "8.4.6"),
    "ISO 42001": ("A.6.2.8", "A.6.2.9"), "NIS2": ("Article 21(2)(j)", "Article 21(2)(k)"),
    "PCI DSS": ("12.10.7", "12.10.8"), "NIST CSF": ("DE.CM-09", "DE.CM-08"), "NIST RMF": ("S-6", "S-7"),
    "GDPR": ("Article 99", "Article 100"), "CIS Controls v8": ("17.9", "17.10"), "SOC 2": ("CC1.5", "CC1.6"),
}
# How framework IDs are written in the code, data and body texts of this repository.
IN_TEXT = {
    "ISO 27001": r"\b(A\.\d{1,2}\.\d{1,2})\b(?!\.)",
    "ISO 22301": r"\bISO 22301 (\d+(?:\.\d+)+)",
    "SOC 2": r"\bSOC 2 (CC\d+\.\d+)",
    "GDPR": r"\bGDPR (Article \d+)",
    "NIST CSF": r"\b((?:GV|ID|PR|DE|RS|RC)\.[A-Z]{2}-\d+)\b",
}


def unknown_in_text(text: str) -> list[str]:
    return [f"{framework} {item}" for framework, shape in IN_TEXT.items()
            for item in re.findall(shape, text) if not PATTERNS[framework].match(item)]


class FrameworkIdTests(unittest.TestCase):
    def test_every_framework_rejects_an_id_that_does_not_exist(self):
        self.assertEqual(set(PATTERNS), set(NEAR_MISSES))
        for framework, (real, unreal) in NEAR_MISSES.items():
            with self.subTest(framework=framework):
                self.assertTrue(PATTERNS[framework].match(real))
                self.assertFalse(PATTERNS[framework].match(unreal))

    def test_id_lists_have_the_published_size(self):
        def count(framework, names):
            return sum(bool(PATTERNS[framework].match(name)) for name in names)

        pairs = [(a, b) for a in range(1, 20) for b in range(1, 40)]
        self.assertEqual(93, count("ISO 27002", (f"{a}.{b}" for a, b in pairs)))
        self.assertEqual(93, count("ISO 27001", (f"A.{a}.{b}" for a, b in pairs)))
        self.assertEqual(153, count("CIS Controls v8", (f"{a}.{b}" for a, b in pairs)))
        self.assertEqual(33, count("SOC 2", (f"CC{a}.{b}" for a, b in pairs)))

    def test_csf_ids_match_the_nist_crosswalk_in_this_repository(self):
        path = ROOT / "engineering/oscal-control-lookup/data/nist-olir-crosswalks.json"
        seen = 0
        for pair in json.loads(path.read_text(encoding="utf-8"))["pairs"]:
            if pair[0] == "nist-csf-v2":
                seen += len(pair[2])
                self.assertEqual([], [item for item in pair[2] if not PATTERNS["NIST CSF"].match(item)])
        self.assertGreater(seen, 100)

    def test_ids_in_code_data_and_texts_exist(self):
        names = subprocess.run(
            ["git", "ls-files", "-z", "--", "isms-templates", "portfolio", "engineering", "evidence-collector"],
            cwd=ROOT, check=True, capture_output=True, text=True).stdout.split("\0")
        files = [ROOT / name for name in names
                 if not Path(name).name.startswith("test_") and name.endswith((".md", ".csv", ".json", ".py", ".rego", ".yml"))]
        self.assertGreater(len(files), 300)
        for path in files:
            with self.subTest(file=path.relative_to(ROOT).as_posix()):
                self.assertEqual([], unknown_in_text(path.read_text(encoding="utf-8")))
        self.assertEqual(["ISO 27001 A.8.35", "ISO 22301 8.7", "SOC 2 CC1.6"],
                         unknown_in_text("A.8.35, ISO 22301 8.7, SOC 2 CC1.6, A.8.34, GDPR Article 32"))

    def test_workbook_references_exist(self):
        names = {"ISO/IEC 27002": "ISO 27002", "ISO 22301": "ISO 22301"}
        path = ROOT / "engineering/grc-labs/itgc-workbook/workbook/framework-mappings.csv"
        with path.open(encoding="utf-8", newline="") as handle:
            rows = [row for row in csv.DictReader(handle) if row["framework"] in names]
        self.assertGreater(len(rows), 10)
        self.assertEqual([], [row for row in rows if not PATTERNS[names[row["framework"]]].match(row["code"])])

    def test_supplier_paragraph_of_nis2_is_cited_for_supplier_topics_only(self):
        """Article 21(3) is about the security practices of suppliers, not about a company's own development."""
        for row in fm.build()["templates"]:
            if "Article 21(3)" in row["mappings"].get("NIS2", []):
                with self.subTest(template=row["path"]):
                    body = (ROOT / row["path"]).read_text(encoding="utf-8").split("\n## Template\n", 1)[1]
                    self.assertRegex(body, r"(?i)\b(?:supplier|vendor)s?\b[^\n]*\b(?:develop|assess|security)")


class MappingFileTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads((ROOT / fm.DATA).read_text(encoding="utf-8"))

    def test_file_matches_the_templates(self):
        self.assertEqual(fm.render(fm.build()), (ROOT / fm.DATA).read_text(encoding="utf-8"))
        self.assertEqual(set(PATTERNS), set(self.data["frameworks"]))

    def test_a_changed_mapping_is_noticed(self):
        changed = json.loads(json.dumps(self.data))
        changed["templates"][0]["mappings"]["ISO 27002"].append("8.34")
        self.assertNotEqual(fm.render(fm.build()), fm.render(changed))

    def test_reader_rejects_bad_lines(self):
        head = "# T\n\n- Type: policy\n- Artefact ID: ART-00000000\n\nText.\n"
        path = unittest.mock.Mock()
        path.name = "t.md"
        path.read_text.return_value = head + "\n## Framework mapping\n\n- SOC 2: CC6.1\n\n## Template\n"
        self.assertEqual({"SOC 2": ["CC6.1"]}, fm.read_template(path)["mappings"])
        for lines in ("- SOC 2: CC1.6", "- Other: 1", "- SOC 2: CC6.1, CC6.1", "- SOC 2: CC6.1\n- SOC 2: CC6.2"):
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                path.read_text.return_value = f"{head}\n## Framework mapping\n\n{lines}\n\n## Template\n"
                fm.read_template(path)
        path.read_text.return_value = head
        with self.assertRaises(ValueError):
            fm.read_template(path)

    def test_lookup_finds_exact_broader_and_narrower_references(self):
        def matches(framework, item):
            return {(row["match"], row["cited"]) for row in fm.find(self.data, framework, item)}

        self.assertIn(("exact", "16"), matches("CIS Controls v8", "16"))
        self.assertIn(("broader", "16"), matches("CIS Controls v8", "16.1"))
        self.assertIn(("narrower", "Article 21(2)(c)"), matches("NIS2", "Article 21(2)"))
        self.assertIn(("broader", "Security (CC)"), matches("SOC 2", "CC9.2"))
        self.assertNotIn(("broader", "Confidentiality (C1)"), matches("SOC 2", "CC1.1"))
        self.assertEqual({("exact", "8.1")}, matches("ISO 27002", "8.1"))  # not 8.13
        self.assertEqual(matches("ISO 27002", "8.13"), matches("ISO 27001", "A.8.13"))

    def test_command_line(self):
        def run(*args):
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                return fm.main(list(args)), out.getvalue(), err.getvalue()

        code, out, _ = run("--id", "ISO 22301", "8.5")
        self.assertEqual(0, code)
        self.assertIn("isms-templates/business-continuity-exercise-programme.md", {row["path"] for row in json.loads(out)})
        code, out, _ = run("--template", "backup-policy.md")
        self.assertEqual((0, "Backup Policy"), (code, json.loads(out)["title"]))
        for args in (("--id", "NIS2", "Article 99"), ("--id", "HIPAA", "1"), ("--template", "missing")):
            with self.subTest(args=args):
                code, out, err = run(*args)
                self.assertEqual((2, ""), (code, out))
                self.assertTrue(err)
        self.assertEqual(0, run("--check")[0])


if __name__ == "__main__":
    unittest.main()
