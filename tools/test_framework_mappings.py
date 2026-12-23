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
    "ISO 22301": r"\bISO 22301(?::2019)? (?:clause )?(\d+(?:\.\d+)+)",
    "SOC 2": r"\bSOC 2 (CC\d+\.\d+)",
    "GDPR": r"\bGDPR (Article \d+)",
    "NIST CSF": r"\b((?:GV|ID|PR|DE|RS|RC)\.[A-Z]{2}-\d+)\b",
}
ANNEX_A_IN_TEXT = re.compile(r"\b(A\.\d{1,2}\.\d{1,2}(?:\.\d+)?)\b(?!\.\d)")
ISO_CONTEXT = re.compile(r"\b(?:27001|42001)\b")


def unknown_in_text(text: str) -> list[str]:
    unknown = [f"{framework} {item}" for framework, shape in IN_TEXT.items()
               for item in re.findall(shape, text) if not PATTERNS[framework].match(item)]
    for line in text.splitlines():
        for match in ANNEX_A_IN_TEXT.finditer(line):
            item = match.group(1)
            prior = ISO_CONTEXT.findall(line[:match.start()])
            if prior and prior[-1] == "42001":
                if not PATTERNS["ISO 42001"].match(item):
                    unknown.append(f"ISO 42001 {item}")
            elif item.count(".") == 2 and not PATTERNS["ISO 27001"].match(item):
                unknown.append(f"ISO 27001 {item}")
    return unknown


class FrameworkIdTests(unittest.TestCase):
    def test_every_framework_rejects_an_id_that_does_not_exist(self):
        self.assertEqual(set(PATTERNS), set(NEAR_MISSES))
        for framework, (real, unreal) in NEAR_MISSES.items():
            with self.subTest(framework=framework):
                self.assertTrue(PATTERNS[framework].match(real))
                self.assertFalse(PATTERNS[framework].match(unreal))
                self.assertFalse(PATTERNS[framework].match(real + "\n"))

    def test_paragraph_and_fourth_level_edge_cases(self):
        valid = [
            ("ISO 22301", "9.3.3.1"), ("ISO 22301", "9.3.3.2"),
            ("NIS2", "Article 23(3)(b)"), ("NIS2", "Article 23(4)(e)"), ("NIS2", "Article 22(1)"),
            ("GDPR", "Article 5(1)(e)"), ("GDPR", "Article 32(1)"),
            ("GDPR", "Article 50(d)"), ("GDPR", "Article 4(12)"), ("GDPR", "Article 70(1)(y)"),
            ("NIS2", "Article 23(4)(d)(iv)"), ("NIS2", "Article 6(41)"), ("NIS2", "Article 32(7)(a)(v)"),
        ]
        invalid = [
            ("ISO 22301", "9.3.3.3"),
            ("NIS2", "Article 23(1)(e)"), ("NIS2", "Article 23(3)(c)"), ("NIS2", "Article 23(11)(e)"),
            ("NIS2", "Article 22(0)"), ("NIS2", "Article 22(00)"), ("NIS2", "Article 22(01)"), ("NIS2", "Article 22(a)"),
            ("GDPR", "Article 32(0)"), ("GDPR", "Article 32(00)"), ("GDPR", "Article 32(01)"), ("GDPR", "Article 32(a)"),
            ("GDPR", "Article 1(99)(z)"), ("GDPR", "Article 32(5)"), ("GDPR", "Article 32(1)(e)"), ("GDPR", "Article 50(1)"),
            ("NIS2", "Article 46(1)"), ("NIS2", "Article 23(4)(d)(v)"), ("NIS2", "Article 21(2)(a)(i)"),
        ]
        for framework, item in valid:
            with self.subTest(valid=(framework, item)):
                self.assertTrue(PATTERNS[framework].match(item))
        for framework, item in invalid:
            with self.subTest(invalid=(framework, item)):
                self.assertFalse(PATTERNS[framework].match(item))

    def test_id_lists_have_the_published_size(self):
        def count(framework, names):
            return sum(bool(PATTERNS[framework].match(name)) for name in names)

        pairs = [(a, b) for a in range(1, 20) for b in range(1, 40)]
        self.assertEqual(93, count("ISO 27002", (f"{a}.{b}" for a, b in pairs)))
        self.assertEqual(93, count("ISO 27001", (f"A.{a}.{b}" for a, b in pairs)))
        self.assertEqual(153, count("CIS Controls v8", (f"{a}.{b}" for a, b in pairs)))
        self.assertEqual(33, count("SOC 2", (f"CC{a}.{b}" for a, b in pairs)))
        # Paragraphs, points and sub-points counted in the official texts.
        letters = "abcdefghijklmnopqrstuvwxyz"
        for framework, articles, expected in (("GDPR", 99, 757), ("NIS2", 46, 460)):
            below = [f"Article {a}{first}" for a in range(1, articles + 1)
                     for first in [f"({n})" for n in range(1, 50)] + [f"({c})" for c in letters]]
            points = [f"{name}({c})" for name in below for c in letters]
            subpoints = [f"{name}({r})" for name in points for r in ("i", "ii", "iii", "iv", "v", "vi")]
            with self.subTest(framework=framework):
                self.assertEqual(articles, count(framework, (f"Article {a}" for a in range(0, 200))))
                self.assertEqual(expected, count(framework, below + points + subpoints))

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
        self.assertEqual(
            ["ISO 22301 8.7", "ISO 22301 9.3.3.3", "SOC 2 CC1.6", "ISO 27001 A.8.35", "ISO 42001 A.2.9", "ISO 42001 A.6.2.9"],
            unknown_in_text(
                "A.8.35., ISO 22301 8.7, ISO 22301:2019 9.3.3.2, ISO 22301:2019 9.3.3.3, "
                "SOC 2 CC1.6, A.8.34, GDPR Article 32\n"
                "ISO/IEC 42001:2023 A.2.2, A.4.2, A.6.2.8, A.2.9, A.6.2.9"
            ),
        )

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

    def test_soa_states_the_number_of_mapped_controls(self):
        text = (ROOT / "isms-templates/statement-of-applicability-soa.md").read_text(encoding="utf-8")
        stated = re.search(r"has (\d+) control artefacts with ISO 27002 mappings", text)
        self.assertIsNotNone(stated)
        mapped = [t for t in self.data["templates"] if t["type"] == "control" and "ISO 27002" in t["mappings"]]
        self.assertEqual(len(mapped), int(stated[1]))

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
        for lines in ("- SOC 2: CC1.6", "- Other: 1", "- SOC 2: CC6.1, CC6.1", "- SOC 2: CC6.1\n- SOC 2: CC6.2",
                      "SOC 2: CC6.1", "", "- SOC 2: CC6.1,", "- SOC 2: "):
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                path.read_text.return_value = f"{head}\n## Framework mapping\n\n{lines}\n\n## Template\n"
                fm.read_template(path)
        path.read_text.return_value = "# T\n\n- Type: policy\n\n## Framework mapping\n\n- SOC 2: CC6.1\n\n## Template\n"
        with self.assertRaisesRegex(ValueError, "Artefact ID"):
            fm.read_template(path)
        path.read_text.return_value = head
        with self.assertRaises(ValueError):
            fm.read_template(path)

    def test_lookup_finds_exact_broader_and_narrower_references(self):
        def matches(framework, item):
            return {(row["match"], cited) for row in fm.find(self.data, framework, item) for cited in row["cited"]}

        self.assertIn(("exact", "16"), matches("CIS Controls v8", "16"))
        self.assertIn(("broader", "16"), matches("CIS Controls v8", "16.1"))
        self.assertIn(("narrower", "Article 21(2)(c)"), matches("NIS2", "Article 21(2)"))
        self.assertIn(("broader", "Security (CC)"), matches("SOC 2", "CC9.2"))
        self.assertNotIn(("broader", "Confidentiality (C1)"), matches("SOC 2", "CC1.1"))
        self.assertEqual({("exact", "8.1")}, matches("ISO 27002", "8.1"))  # not 8.13
        self.assertEqual(matches("ISO 27002", "8.13"), matches("ISO 27001", "A.8.13"))
        self.assertIn(("broader", "Prepare"), matches("NIST RMF", "P-1"))
        self.assertIn(("broader", "Authorize"), matches("NIST RMF", "R-4"))

        # Each template appears once per lookup, with its strongest match and all matching cited IDs.
        for framework, item in (("ISO 22301", "8.4"), ("NIST CSF", "DE.CM-01"), ("NIS2", "Article 21(2)")):
            with self.subTest(lookup=(framework, item)):
                rows = fm.find(self.data, framework, item)
                self.assertEqual(len(rows), len({row["path"] for row in rows}))
        monitoring = [row for row in fm.find(self.data, "NIST CSF", "DE.CM-01") if row["path"] == "isms-templates/monitoring-procedure.md"]
        self.assertEqual(1, len(monitoring))
        self.assertEqual(("exact", ["DE.CM-01", "DE.CM"]), (monitoring[0]["match"], monitoring[0]["cited"]))

        # Direct ISO 27001 Annex A citations and NIST RMF task citations are matched too.
        synth = {"templates": [
            {"artefact_id": "ART-00000001", "title": "Direct", "type": "control", "path": "isms-templates/direct.md",
             "mappings": {"ISO 27001": ["A.8.13"], "NIST RMF": ["P-1", "P-10"]}},
        ]}
        self.assertEqual([("exact", "ISO 27001", ["A.8.13"])],
                         [(r["match"], r["framework"], r["cited"]) for r in fm.find(synth, "ISO 27001", "A.8.13")])
        self.assertEqual([("exact", "ISO 27001", ["A.8.13"])],
                         [(r["match"], r["framework"], r["cited"]) for r in fm.find(synth, "ISO 27002", "8.13")])
        self.assertEqual([("narrower", ["P-1", "P-10"])],
                         [(r["match"], r["cited"]) for r in fm.find(synth, "NIST RMF", "Prepare")])
        self.assertEqual([("exact", ["P-1"])], [(r["match"], r["cited"]) for r in fm.find(synth, "NIST RMF", "P-1")])

    def test_command_line(self):
        def run(*args):
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                return fm.main(list(args)), out.getvalue(), err.getvalue()

        code, out, _ = run("--id", "ISO 22301", "8.5")
        self.assertEqual(0, code)
        self.assertIn("isms-templates/business-continuity-exercise-programme.md", {row["path"] for row in json.loads(out)})
        for name in ("backup-policy", "backup-policy.md", "isms-templates/backup-policy.md", "./isms-templates/backup-policy.md"):
            with self.subTest(template=name):
                code, out, _ = run("--template", name)
                self.assertEqual((0, "Backup Policy"), (code, json.loads(out)["title"]))
        for args in (("--id", "NIS2", "Article 99"), ("--id", "HIPAA", "1"), ("--template", "missing"),
                     ("--template", "backup-policy.txt"), ("--template", "other/backup-policy.md")):
            with self.subTest(args=args):
                code, out, err = run(*args)
                self.assertEqual((2, ""), (code, out))
                self.assertTrue(err)
        self.assertEqual(0, run("--check")[0])


if __name__ == "__main__":
    unittest.main()
