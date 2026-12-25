"""Tests for tools/check_threat_model.py."""
from __future__ import annotations

import shutil
import tempfile
import unittest
from pathlib import Path

import check_threat_model as ctm

ROOT = Path(__file__).resolve().parents[1]


def _make_minimal_repo(base: Path) -> Path:
    for rel in (
        ".agents/skills",
        ".github/workflows",
        "evidence-collector",
        "isms-templates",
        "portfolio",
        "scripts",
        "tools",
        "engineering/compliance-pipeline",
        "engineering/grc-labs/export-checks",
    ):
        (base / rel).mkdir(parents=True, exist_ok=True)
    (base / "THREAT-MODEL.md").write_text(
        "# Threat Model\n\n"
        "- **Scope paths:** `evidence-collector`, `engineering/compliance-pipeline`, `engineering/grc-labs/export-checks`\n"
        "- **Scope paths:** `.github/workflows`, `.agents/skills`, `isms-templates`, `portfolio`, `scripts`, `tools`\n",
        encoding="utf-8",
    )
    (base / "AGENTS.md").write_text(
        "# Agents\n\n## Code Review Rules\n\nReview against THREAT-MODEL.md.\n",
        encoding="utf-8",
    )
    (base / ".github/pull_request_template.md").write_text(
        "<!-- Updated THREAT-MODEL.md if boundaries changed. -->\n",
        encoding="utf-8",
    )
    return base


class ThreatModelTests(unittest.TestCase):
    def test_real_repository_passes(self):
        self.assertEqual([], ctm.check_all(ROOT))

    def test_uncovered_directory_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            self.assertEqual([], ctm.check_all(repo))
            for new_dir in ("engineering/new-tool", "engineering/grc-labs/new-lab"):
                target = repo / new_dir
                target.mkdir(parents=True)
                try:
                    self.assertTrue(any(new_dir in p for p in ctm.check_all(repo)))
                finally:
                    shutil.rmtree(target)
            top = repo / "new-scanner"
            top.mkdir()
            (top / "scan.py").write_text("print('ok')\n", encoding="utf-8")
            self.assertTrue(any("new-scanner" in p for p in ctm.check_all(repo)))

    def test_missing_or_invalid_scope_path_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            tm = repo / "THREAT-MODEL.md"
            base = tm.read_text(encoding="utf-8")
            for bad in ("engineering/missing", "../escape", "/etc/passwd", "engineering/*"):
                tm.write_text(base.replace("`tools`", f"`tools`, `{bad}`"), encoding="utf-8")
                self.assertTrue(ctm.check_all(repo), bad)

    def test_missing_review_wiring_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_minimal_repo(Path(tmp))
            (repo / "AGENTS.md").write_text("# Agents\n\n## Code Review Rules\n\nNo link.\n", encoding="utf-8")
            self.assertTrue(any("AGENTS.md" in p for p in ctm.check_all(repo)))
            (repo / ".github/pull_request_template.md").write_text("## Verification\n", encoding="utf-8")
            self.assertTrue(any("pull_request_template.md" in p for p in ctm.check_all(repo)))


if __name__ == "__main__":
    unittest.main()
