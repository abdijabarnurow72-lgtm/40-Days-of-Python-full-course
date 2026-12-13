"""Trusted Day 17 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-17" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_17_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day17Tests(unittest.TestCase):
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
        p=Path(tempfile.mkdtemp())/'notes.txt'; m.write_entry(p,'First'); self.assertEqual(p.read_text(encoding='utf-8'),'First')

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        p=Path(tempfile.mkdtemp())/'notes.txt'; m.write_entry(p,'First'); m.append_entry(p,'Second'); self.assertEqual(p.read_text(encoding='utf-8'),'FirstSecond')

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        p=Path(tempfile.mkdtemp())/'notes.txt'; m.write_entry(p,'Study Python'); self.assertEqual(m.read_entries(p),'Study Python')


if __name__ == "__main__":
    unittest.main()
