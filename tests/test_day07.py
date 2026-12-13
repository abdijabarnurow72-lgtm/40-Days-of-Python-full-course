"""Trusted Day 7 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-07" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_07_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day07Tests(unittest.TestCase):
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
        self.assertIsNotNone(m)
        r=m.collect_student(' Amina ',80,90,70); self.assertEqual(r['name'],'Amina')

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        self.assertIsNotNone(m)
        r=m.collect_student('Amina',80,90,70); self.assertEqual((r['total'],r['average']),(240,80.0))

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        self.assertIsNotNone(m)
        self.assertEqual(m.collect_student('Ali',70,80,90)['average_text'],'80.00')


if __name__ == "__main__":
    unittest.main()
