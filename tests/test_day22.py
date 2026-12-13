"""Trusted Day 22 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-22" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_22_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day22Tests(unittest.TestCase):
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
        a=m.BankAccount('Abdi',500); self.assertEqual(a.owner,'Abdi'); self.assertEqual(a.balance,500)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        a=m.BankAccount('Abdi',500); a.deposit(200); self.assertEqual(a.balance,700)

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        a=m.BankAccount('Amina',25); self.assertEqual(a.show_balance(),'Amina: 25.00')
        with self.assertRaises(ValueError): a.deposit(0)


if __name__ == "__main__":
    unittest.main()
