"""Trusted Day 12 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-12" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_12_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day12Tests(unittest.TestCase):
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
        r=m.compare_sets({1,2,3},{2,3,4}); self.assertEqual(r['union'],{1,2,3,4})

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        self.assertIsNotNone(m)
        r=m.compare_sets({1,2,3},{2,3,4}); self.assertEqual(r['intersection'],{2,3}); self.assertEqual(r['first_only'],{1})

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        self.assertIsNotNone(m)
        self.assertEqual(m.compare_sets({1,2},{2,3})['symmetric_difference'],{1,3})
        self.assertEqual(m.unpack_student(('Amina',21,'Statistics')),('Amina',21,'Statistics'))


if __name__ == "__main__":
    unittest.main()
