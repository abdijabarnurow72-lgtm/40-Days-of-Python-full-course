"""Trusted automatic tests for Day 3: variables and naming rules."""
import ast
import os
import subprocess
import sys
import unittest
from pathlib import Path

from grading.grade import points

LEARNER_DIR = Path(os.environ.get("LEARNER_DIR", "."))
EXPECTED = [
    "Name: Amina",
    "Age: 20",
    "Course: Actuarial Science",
    "Learning goal: Learn Python",
    "Book price: 12.5",
    "Quantity: 2",
    "Total cost: 25.0",
    "Savings: 1500",
]


class Day03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.solution = LEARNER_DIR / "submissions" / "day-03" / "solution.py"

    def setUp(self):
        if not self.solution.is_file():
            self.skipTest("Day 3 submission has not been added yet")

    def source_tree(self):
        source = self.solution.read_text(encoding="utf-8")
        return ast.parse(source)

    def run_solution(self):
        return subprocess.run(
            [sys.executable, str(self.solution)],
            cwd=self.solution.parent,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )

    @points(5)
    def test_required_variables_and_values(self):
        tree = self.source_tree()
        assigned = {}
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                try:
                    value = ast.literal_eval(node.value)
                except (ValueError, TypeError):
                    continue
                for target in node.targets:
                    if isinstance(target, ast.Name):
                        assigned[target.id] = value

        required = {
            "student_name": "Amina",
            "age": 20,
            "course": "Actuarial Science",
            "learning_goal": "Learn Python",
            "book_price": 12.5,
            "quantity": 2,
        }
        for name, value in required.items():
            self.assertEqual(assigned.get(name), value, f"{name} must be assigned {value!r}")

    @points(5)
    def test_total_cost_uses_multiplication(self):
        tree = self.source_tree()
        valid_calculation = any(
            isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "total_cost"
                    for target in node.targets)
            and isinstance(node.value, ast.BinOp)
            and isinstance(node.value.op, ast.Mult)
            and {getattr(node.value.left, "id", None),
                 getattr(node.value.right, "id", None)}
                == {"book_price", "quantity"}
            for node in ast.walk(tree)
        )
        self.assertTrue(
            valid_calculation,
            "total_cost must be calculated as book_price * quantity",
        )

    @points(5)
    def test_savings_is_updated_from_1000_by_500(self):
        tree = self.source_tree()
        starts_at_1000 = any(
            isinstance(node, ast.Assign)
            and any(isinstance(target, ast.Name) and target.id == "savings"
                    for target in node.targets)
            and isinstance(node.value, ast.Constant)
            and node.value.value == 1000
            for node in ast.walk(tree)
        )
        adds_500 = any(
            (
                isinstance(node, ast.AugAssign)
                and isinstance(node.target, ast.Name)
                and node.target.id == "savings"
                and isinstance(node.op, ast.Add)
                and isinstance(node.value, ast.Constant)
                and node.value.value == 500
            )
            or (
                isinstance(node, ast.Assign)
                and any(isinstance(target, ast.Name) and target.id == "savings"
                        for target in node.targets)
                and isinstance(node.value, ast.BinOp)
                and isinstance(node.value.op, ast.Add)
                and isinstance(node.value.left, ast.Name)
                and node.value.left.id == "savings"
                and isinstance(node.value.right, ast.Constant)
                and node.value.right.value == 500
            )
            for node in ast.walk(tree)
        )
        self.assertTrue(starts_at_1000, "savings must start at 1000")
        self.assertTrue(adds_500, "savings must be increased by 500 using its current value")

    @points(5)
    def test_exact_labeled_output(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines(), EXPECTED)

    @points(5)
    def test_program_runs_without_errors_or_extra_output(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(len(result.stdout.splitlines()), 8)


if __name__ == "__main__":
    unittest.main()
