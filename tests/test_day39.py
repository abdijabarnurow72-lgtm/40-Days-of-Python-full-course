"""Trusted Day 39 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-39" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_39_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day39Tests(unittest.TestCase):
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
        import pandas as pd; df=pd.DataFrame({'subject':['Math','SQL'],'average_mark':[70,90]}); r=m.analyze_subjects(df); self.assertEqual(r['count'],2)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        import pandas as pd; df=pd.DataFrame({'subject':['Math','SQL'],'average_mark':[70,90]}); r=m.analyze_subjects(df); self.assertEqual(r['average'],80); self.assertEqual(r['highest_subject'],'SQL')

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        import pandas as pd; p=Path(tempfile.mkdtemp())/'chart.png'; df=pd.DataFrame({'subject':['Math','SQL'],'average_mark':[70,90]}); m.save_chart(df,p); self.assertTrue(p.is_file()); self.assertGreater(p.stat().st_size,0)


if __name__ == "__main__":
    unittest.main()
