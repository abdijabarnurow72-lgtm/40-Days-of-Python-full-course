# Writing trusted grading tests (course owner)

Tests in this folder are checked out from the official repository's base commit, not from the learner's fork.

For every new day:
1. Create `tests/test_dayXX.py`.
2. Match the requirements in `assignments/day-XX.md`.
3. Make the points add up to exactly 25.
4. Decorate every test method with `@points(5)` (or other weights totaling 25).
5. Read learner files only from `LEARNER_DIR`.
6. For simple scripts, execute them with `subprocess.run`, a short timeout, and no network or secrets.
7. Test correct and incorrect submissions locally before publishing.

Example pattern:

```python
import os
import subprocess
import sys
import unittest
from pathlib import Path
from grading.grade import points

LEARNER_DIR = Path(os.environ.get("LEARNER_DIR", "."))

class Day03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.solution = LEARNER_DIR / "submissions" / "day-03" / "solution.py"

    def setUp(self):
        if not self.solution.is_file():
            self.skipTest("Day 3 not submitted")

    def run_solution(self):
        return subprocess.run(
            [sys.executable, str(self.solution)],
            cwd=self.solution.parent,
            capture_output=True, text=True, timeout=5, check=False
        )

    @points(5)
    def test_requirement_one(self):
        result = self.run_solution()
        self.assertEqual(result.returncode, 0)
        self.assertIn("REPLACE WITH EXPECTED OUTPUT", result.stdout)
```

Do not copy the example unchanged and call it a complete grading suite. Learner code is untrusted: use GitHub-hosted ephemeral runners, no secrets, read-only permissions, no persisted checkout credentials, and strict timeouts.
