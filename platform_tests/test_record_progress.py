import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RECORDER = ROOT / "grading" / "record_progress.py"


class GradebookTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.work = Path(self.temp.name)
        (self.work / "docs" / "data").mkdir(parents=True)

    def tearDown(self):
        self.temp.cleanup()

    def run_recorder(self, artifact, run_id):
        artifact_path = self.work / "grade-result.json"
        artifact_path.write_text(json.dumps(artifact), encoding="utf-8")
        env = os.environ | {
            "PR_AUTHOR": "learner-test",
            "PR_NUMBER": "12",
            "PR_URL": "https://github.com/example/course/pull/12",
            "HEAD_SHA": "a" * 40,
            "GRADING_RUN_ID": run_id,
        }
        return subprocess.run(
            [sys.executable, str(RECORDER), str(artifact_path)],
            cwd=self.work, env=env, capture_output=True, text=True
        )

    @staticmethod
    def result(day1=25, day2=10):
        return {
            "schema_version": 1,
            "earned": day1 + day2,
            "available": 50,
            "days": {
                "1": {"earned": day1, "available": 25, "checks": [{"test": "test_a", "status": "PASS"}]},
                "2": {"earned": day2, "available": 25, "checks": [{"test": "test_b", "status": "FAIL"}]},
            },
        }

    def load_book(self):
        return json.loads((self.work / "docs" / "data" / "students.json").read_text())

    def test_first_submission_creates_profile_and_permanent_points(self):
        run = self.run_recorder(self.result(), "run-1")
        self.assertEqual(run.returncode, 0, run.stderr)
        student = self.load_book()["students"]["learner-test"]
        self.assertEqual(student["total_points"], 35)
        self.assertEqual(student["days_completed"], 1)
        self.assertEqual(student["total_submissions"], 1)
        self.assertEqual(student["days"]["1"]["attempts"], 1)

    def test_duplicate_run_does_not_double_count(self):
        self.assertEqual(self.run_recorder(self.result(), "run-1").returncode, 0)
        self.assertEqual(self.run_recorder(self.result(), "run-1").returncode, 0)
        student = self.load_book()["students"]["learner-test"]
        self.assertEqual(student["total_points"], 35)
        self.assertEqual(student["total_submissions"], 1)
        self.assertEqual(student["days"]["1"]["attempts"], 1)

    def test_retry_keeps_best_day_score_and_updates_activity(self):
        self.assertEqual(self.run_recorder(self.result(), "run-1").returncode, 0)
        self.assertEqual(self.run_recorder(self.result(20, 25), "run-2").returncode, 0)
        student = self.load_book()["students"]["learner-test"]
        self.assertEqual(student["total_points"], 50)
        self.assertEqual(student["days_completed"], 2)
        self.assertEqual(student["days"]["1"]["best_points"], 25)
        self.assertEqual(student["days"]["2"]["best_points"], 25)
        self.assertEqual(student["total_submissions"], 2)

    def test_out_of_range_score_is_rejected(self):
        bad = self.result()
        bad["days"]["1"]["earned"] = 26
        run = self.run_recorder(bad, "bad-run")
        self.assertNotEqual(run.returncode, 0)
        self.assertFalse((self.work / "docs" / "data" / "students.json").exists())


if __name__ == "__main__":
    unittest.main()
