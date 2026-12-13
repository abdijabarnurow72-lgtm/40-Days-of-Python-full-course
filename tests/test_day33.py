"""Trusted Day 33 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-33" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_33_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day33Tests(unittest.TestCase):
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
        c=m.create_database(Path(tempfile.mkdtemp())/'school.db'); self.assertIsNotNone(c); c.close()

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        c=m.create_database(':memory:'); m.add_student(c,'Amina',87.5); self.assertEqual(len(m.list_students(c)),1); c.close()

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        c=m.create_database(':memory:'); m.add_student(c,'Ali',70); m.add_student(c,'Amina',90); rows=m.list_students(c); self.assertEqual([r[1] for r in rows],['Ali','Amina']); c.close()


if __name__ == "__main__":
    unittest.main()
