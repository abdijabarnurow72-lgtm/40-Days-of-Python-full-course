"""Trusted Day 35 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-35" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_35_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day35Tests(unittest.TestCase):
    @points(5)
    def test_required_file_exists(self):
        self.assertTrue(SOLUTION.is_file(), f"Create {SOLUTION.relative_to(LEARNER)}")

    @points(5)
    def test_valid_python_syntax(self):
        self.assertTrue(SOLUTION.is_file(), "Required solution file is missing")
        ast.parse(SOLUTION.read_text(encoding="utf-8"))

    @points(5)
    def test_core_requirement_one(self):
        m = load_solution()
        self.assertEqual(m.simple_interest(10000,0.05,2),1000)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        self.assertEqual(m.find_email('Amina'),'amina@example.com'); self.assertIsNone(m.find_email('Unknown'))

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        import inspect; self.assertEqual(inspect.signature(m.simple_interest).return_annotation,float); self.assertTrue(inspect.getdoc(m.simple_interest))


if __name__ == "__main__":
    unittest.main()
