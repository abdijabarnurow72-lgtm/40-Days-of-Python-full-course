"""Trusted Day 29 configuration grader."""
import os
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
PROJECT = LEARNER / "submissions" / "day-29"
REQUIREMENTS = PROJECT / "requirements.txt"
GITIGNORE = PROJECT / ".gitignore"
README = PROJECT / "README.md"


class Day29Tests(unittest.TestCase):
    @points(5)
    def test_required_files_exist(self):
        self.assertTrue(PROJECT.is_dir())
        self.assertTrue(REQUIREMENTS.is_file())
        self.assertTrue(GITIGNORE.is_file())
        self.assertTrue(README.is_file())

    @points(5)
    def test_requests_dependency_is_listed(self):
        self.assertIn("requests", REQUIREMENTS.read_text(encoding="utf-8").lower())

    @points(5)
    def test_virtual_environment_is_ignored(self):
        content = GITIGNORE.read_text(encoding="utf-8")
        self.assertRegex(content, r"(?m)^\.venv/?$|^\.venv/$")

    @points(5)
    def test_python_cache_is_ignored(self):
        content = GITIGNORE.read_text(encoding="utf-8")
        self.assertIn("__pycache__/", content)
        self.assertIn("*.py[cod]", content)

    @points(5)
    def test_readme_explains_environment_workflow(self):
        content = README.read_text(encoding="utf-8").lower()
        for term in ("virtual environment", "venv", "activate", "deactivate", "pip install"):
            self.assertIn(term, content)


if __name__ == "__main__":
    unittest.main()
