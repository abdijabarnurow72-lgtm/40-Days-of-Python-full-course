"""Trusted Day 15 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-15" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_15_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day15Tests(unittest.TestCase):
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
        self.assertEqual(m.calculate_discount(200,0.1),180)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        self.assertEqual(m.min_max([7,3,9,5]),(3,9))

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        with self.assertRaises(ValueError): m.calculate_discount(100,1.5)
        with self.assertRaises(ValueError): m.min_max([])


if __name__ == "__main__":
    unittest.main()
