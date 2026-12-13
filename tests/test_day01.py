"""Trusted Day 1 grader."""
import ast
import os
import subprocess
import sys
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-01" / "hello.py"
EXPECTED = [
    "Hello, Python!",
    "Welcome to my 40 Days of Python challenge.",
    "I am learning to become a Python programmer.",
]


class Day01Tests(unittest.TestCase):
    def run_solution(self):
        return subprocess.run([sys.executable, str(SOLUTION)], cwd=SOLUTION.parent,
                              capture_output=True, text=True, timeout=5, check=False)

    @points(5)
    def test_required_file_exists(self):
        self.assertTrue(SOLUTION.is_file(), "Create submissions/day-01/hello.py")

    @points(5)
    def test_valid_python_syntax(self):
        self.assertTrue(SOLUTION.is_file())
        ast.parse(SOLUTION.read_text(encoding="utf-8"))

    @points(5)
    def test_first_three_lines(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[:3], EXPECTED)

    @points(5)
    def test_personalized_labels_are_nonempty(self):
        result = self.run_solution()
        lines = result.stdout.splitlines()
        self.assertEqual(len(lines), 7)
        for label in ("Name: ", "Course: ", "Reason: ", "Goal: "):
            matches = [line for line in lines[3:] if line.startswith(label)]
            self.assertEqual(len(matches), 1, f"Print exactly one {label.strip()} line")
            self.assertTrue(matches[0][len(label):].strip(), f"{label.strip()} value cannot be empty")

    @points(5)
    def test_exact_line_count_and_success(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(result.stdout.splitlines()), 7)
        self.assertEqual(result.stderr, "")


if __name__ == "__main__":
    unittest.main()
