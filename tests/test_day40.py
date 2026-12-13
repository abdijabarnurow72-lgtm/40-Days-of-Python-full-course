"""Trusted Day 40 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-40" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_40_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day40Tests(unittest.TestCase):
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
        r=m.analyze_records([{'name':'Ali','mark':70},{'name':'Amina','mark':90}]); self.assertEqual(r['count'],2)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        r=m.analyze_records([{'name':'Ali','mark':70},{'name':'Amina','mark':90}]); self.assertEqual((r['average'],r['highest'],r['lowest'],r['passing_count']),(80,90,70,2))

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        self.assertTrue((SOLUTION.parent / 'README.md').is_file(), 'Add README.md with project documentation')
        with self.assertRaises(ValueError): m.analyze_records([])
        with self.assertRaises(ValueError): m.analyze_records([{'name':'Bad','mark':120}])


if __name__ == "__main__":
    unittest.main()
