"""Trusted Day 25 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-25" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_25_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day25Tests(unittest.TestCase):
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
        self.assertEqual(m.build_roster(['Ali','Amina'],[70,90]),[(1,'Ali',70),(2,'Amina',90)])

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        self.assertEqual(m.build_roster(['Ali'],[70,80]),[(1,'Ali',70)])

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        self.assertEqual(m.build_roster([],[]),[])


if __name__ == "__main__":
    unittest.main()
