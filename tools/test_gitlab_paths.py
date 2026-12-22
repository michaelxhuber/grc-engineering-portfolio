"""The GitLab pipeline must work from the repository root, where GitLab starts every job."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GATE = ROOT / "engineering" / "grc-labs" / "gitlab-ci-gate"
LABS = "engineering/grc-labs"


class GitLabPathTests(unittest.TestCase):
    def test_gitlab_runs_the_shared_fixture_gate_after_unit_tests(self):
        text = (GATE / ".gitlab-ci.yml").read_text(encoding="utf-8")
        report_job = text.split("\nwrite-reports:\n", 1)[1]
        self.assertIn("    - PYTHON=python gitlab-ci-gate/scripts/run-ci.sh --reports-only\n", report_job)
        self.assertTrue((GATE / "scripts/run-ci.sh").is_file())
        for job in ("iam-audit-tests", "compliance-reporter-tests"):
            self.assertIn(f"    - {job}\n", report_job)

    def test_documented_configuration_file_exists_from_the_root(self):
        readme = (GATE / "README.md").read_text(encoding="utf-8")
        documented = re.search(r"CI/CD configuration file\*\*: `([^`]+)`", readme)
        self.assertIsNotNone(documented)
        self.assertEqual(GATE / ".gitlab-ci.yml", ROOT / documented[1])

    def test_jobs_run_in_the_labs_folder_and_artifacts_are_found_from_the_root(self):
        text = (GATE / ".gitlab-ci.yml").read_text(encoding="utf-8")
        first_step = re.search(r"before_script:\n\s*- (.+)", text)
        self.assertEqual(f"cd {LABS}", first_step[1])
        for path in re.findall(r"\$CI_PROJECT_DIR/([\w./-]+)", text):
            with self.subTest(python_path=path):
                self.assertTrue((ROOT / path).is_dir())
        for path in re.findall(r"(?:-r|discover -s|python) ((?:iam-audit|compliance-reporter|gitlab-ci-gate)/\S+)", text):
            with self.subTest(script_path=path):
                self.assertTrue((ROOT / LABS / path).exists())
        artifacts = re.search(r"artifacts:.*?paths:\n((?:\s+- \S+\n)+)", text, flags=re.S)
        for path in re.findall(r"- (\S+)", artifacts[1]):
            self.assertTrue(path.startswith(f"{LABS}/gitlab-ci-gate/reports/"), path)


if __name__ == "__main__":
    unittest.main()
