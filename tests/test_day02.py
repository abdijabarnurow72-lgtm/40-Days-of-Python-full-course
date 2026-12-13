import os
import subprocess
import sys
import unittest
from pathlib import Path

from grading.grade import points

LEARNER_DIR = Path(os.environ.get("LEARNER_DIR", "."))


class Day02Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.solution = LEARNER_DIR / "submissions" / "day-02" / "solution.py"

    def setUp(self):
        if not self.solution.is_file():
            self.skipTest("Day 2 submission has not been added yet")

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
    def test_first_line(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertGreaterEqual(len(lines), 1)
        self.assertEqual(lines[0], "Hello, Python!")

    @points(5)
    def test_second_line(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertGreaterEqual(len(lines), 2)
        self.assertEqual(lines[1], "Python is fun!")

    @points(5)
    def test_third_line(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertGreaterEqual(len(lines), 3)
        self.assertEqual(lines[2], "40 Days of Python starts now!")

    @points(5)
    def test_exactly_three_lines(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(result.stdout.splitlines()), 3)

    @points(5)
    def test_program_exits_successfully(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)



class Day01Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.solution = LEARNER_DIR / "submissions" / "day-01" / "hello.py"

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
    def test_day01_required_file_exists(self):
        self.assertTrue(self.solution.is_file(), "Create submissions/day-01/hello.py")

    @points(5)
    def test_day01_valid_python_syntax(self):
        self.assertTrue(self.solution.is_file())
        import ast
        ast.parse(self.solution.read_text(encoding="utf-8"))

    @points(5)
    def test_day01_first_three_lines(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[:3], [
            "Hello, Python!",
            "Welcome to my 40 Days of Python challenge.",
            "I am learning to become a Python programmer.",
        ])

    @points(5)
    def test_day01_personalized_labels(self):
        lines = self.run_solution().stdout.splitlines()
        self.assertEqual(len(lines), 7)
        for label in ("Name: ", "Course: ", "Reason: ", "Goal: "):
            matches = [line for line in lines[3:] if line.startswith(label)]
            self.assertEqual(len(matches), 1)
            self.assertTrue(matches[0][len(label):].strip())

    @points(5)
    def test_day01_exact_output_count(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(result.stdout.splitlines()), 7)
        self.assertEqual(result.stderr, "")
