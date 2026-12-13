"""Trusted Day 37 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-37" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_37_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day37Tests(unittest.TestCase):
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
        r=m.analyze_scores([70,80,90,60]); self.assertAlmostEqual(float(r['mean']),75)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        r=m.analyze_scores([70,80,90,60]); self.assertEqual((float(r['median']),int(r['minimum']),int(r['maximum'])),(75.0,60,90))

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        r=m.analyze_scores([40,50,90]); self.assertEqual(r['passing'].tolist(),[50,90]); self.assertEqual(tuple(r['shape']),(3,))
        with self.assertRaises(ValueError): m.analyze_scores([])


if __name__ == "__main__":
    unittest.main()
