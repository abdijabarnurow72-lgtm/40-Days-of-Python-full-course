"""Trusted Day 21 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-21" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_21_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day21Tests(unittest.TestCase):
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
        s=m.Student('Amina','Statistics'); self.assertEqual(s.name,'Amina')

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        s=m.Student('Amina','Statistics'); self.assertEqual(s.introduce(),'My name is Amina and I study Statistics.')

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        a=m.Student('Ali','Math'); b=m.Student('Fatima','Python'); self.assertNotEqual(a.name,b.name); self.assertEqual(b.introduce(),'My name is Fatima and I study Python.')


if __name__ == "__main__":
    unittest.main()
