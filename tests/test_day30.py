"""Trusted Day 30 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-30" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_30_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day30Tests(unittest.TestCase):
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
        e=[]; m.add_expense(e,'Bus','Transport',120); self.assertEqual(len(e),1)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        e=[{'description':'Bus','category':'Transport','amount':120},{'description':'Lunch','category':'Food','amount':80}]; self.assertEqual(m.total_expenses(e),200)

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        e=[{'description':'Bus','category':'Transport','amount':120},{'description':'Taxi','category':'Transport','amount':80}]; self.assertEqual(m.category_totals(e),{'Transport':200})
        with self.assertRaises(ValueError): m.add_expense([], 'Bad','Other',0)


if __name__ == "__main__":
    unittest.main()
