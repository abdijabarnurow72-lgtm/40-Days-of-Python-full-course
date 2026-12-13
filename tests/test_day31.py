"""Trusted Day 31 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-31" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_31_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day31Tests(unittest.TestCase):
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
        p=Path(tempfile.mkdtemp())/'x.json'; m.save_json({'name':'Amina','mark':90},p); self.assertEqual(m.load_json(p),{'name':'Amina','mark':90})

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        p=Path(tempfile.mkdtemp())/'x.csv'; rows=[{'name':'Ali','mark':'80'},{'name':'Amina','mark':'90'}]; m.write_csv(rows,p); self.assertEqual(m.read_csv(p),rows)

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        p=Path(tempfile.mkdtemp())/'empty.json'; m.save_json([],p); self.assertEqual(m.load_json(p),[])


if __name__ == "__main__":
    unittest.main()
