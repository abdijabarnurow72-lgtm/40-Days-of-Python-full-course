"""Trusted Day 26 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-26" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_26_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day26Tests(unittest.TestCase):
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
        self.assertEqual(list(m.even_numbers(10)),[0,2,4,6,8,10])

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        self.assertEqual(list(m.even_numbers(1)),[0])

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        g=m.even_numbers(4); self.assertEqual(next(g),0); self.assertEqual(next(g),2); self.assertEqual(list(g),[4])


if __name__ == "__main__":
    unittest.main()
