"""Trusted Day 38 grader. Do not edit in learner submissions."""
import ast
import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from grading.grade import points

LEARNER = Path(os.environ.get("LEARNER_DIR", "."))
SOLUTION = LEARNER / "submissions" / "day-38" / "solution.py"


def load_solution():
    if not SOLUTION.is_file():
        raise FileNotFoundError(f"Missing required submission: {SOLUTION}")
    spec = importlib.util.spec_from_file_location("day_38_solution", SOLUTION)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Day38Tests(unittest.TestCase):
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
        import pandas as pd; df=pd.DataFrame({'name':['Ali','Amina','Amina'],'mark':['70','90','90']}); out=m.clean_students(df); self.assertEqual(len(out),2)

    @points(5)
    def test_core_requirement_two(self):
        m = load_solution()
        import pandas as pd; df=pd.DataFrame({'name':['Ali','Amina','Hassan'],'mark':['70',None,'90']}); out=m.clean_students(df); self.assertEqual(out['mark'].tolist(),[70.0,80.0,90.0])

    @points(5)
    def test_edge_cases_and_validation(self):
        m = load_solution()
        import pandas as pd; df=pd.DataFrame({'name':['Ali','Ali'],'mark':['70','70']}); out=m.clean_students(df); self.assertEqual(len(df),2); self.assertEqual(len(out),1)


if __name__ == "__main__":
    unittest.main()
