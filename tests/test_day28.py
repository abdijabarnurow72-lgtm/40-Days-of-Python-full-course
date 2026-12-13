"""Trusted Day 28 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-28" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_28_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day28Tests(unittest.TestCase):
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
        self.assertEqual(m.triple(5),15)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        self.assertEqual(len(m.apply_tax([100,200],0.16)),2)
        self.assertAlmostEqual(m.apply_tax([100,200],0.16)[0],116)
        self.assertAlmostEqual(m.apply_tax([100,200],0.16)[1],232)

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        self.assertEqual(m.passing_marks([45,50,80]),[50,80])
        self.assertEqual(m.sort_students([('Ali',70),('Amina',90)]),[('Amina',90),('Ali',70)])


if __name__ == "__main__":
    unittest.main()
