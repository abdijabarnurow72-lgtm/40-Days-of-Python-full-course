"""Run trusted unittest checks and publish a weighted score summary."""
import os
import sys
import unittest
from pathlib import Path


def points(value):
    if not isinstance(value, int) or value < 0:
        raise ValueError("Points must be a non-negative integer.")

    def decorate(function):
        function.points = value
        return function
    return decorate


class ScoringResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.earned = 0
        self.available = 0
        self.rows = []

    @staticmethod
    def weight(test):
        method = getattr(test, getattr(test, "_testMethodName", ""), None)
        return int(getattr(method, "points", 0))

    def addSuccess(self, test):
        super().addSuccess(test)
        value = self.weight(test)
        self.earned += value
        self.available += value
        self.rows.append((test.id(), "PASS", value, value))

    def addFailure(self, test, err):
        super().addFailure(test, err)
        value = self.weight(test)
        self.available += value
        self.rows.append((test.id(), "FAIL", 0, value))

    def addError(self, test, err):
        super().addError(test, err)
        value = self.weight(test)
        self.available += value
        self.rows.append((test.id(), "ERROR", 0, value))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.rows.append((test.id(), "SKIP", 0, 0))


class ScoringRunner(unittest.TextTestRunner):
    resultclass = ScoringResult


def flatten(suite):
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            yield from flatten(item)
        else:
            yield item


def write_summary(result):
    lines = [
        "## Python Challenge — Automatic grading",
        "",
        f"**Points earned: {result.earned}/{result.available}**",
        f"**Progress against the full course: {result.earned}/1000 ({(result.earned / 1000) * 100:.1f}%)**",
        "",
        "| Test | Result | Earned | Available |",
        "|---|---|---:|---:|",
    ]
    for name, status, earned, available in result.rows:
        lines.append(f"| `{name.rsplit('.', 1)[-1]}` | {status} | {earned} | {available} |")
    lines.extend([
        "",
        f"- Passed: {result.testsRun - len(result.failures) - len(result.errors) - len(result.skipped)}",
        f"- Failed/errors: {len(result.failures) + len(result.errors)}",
        f"- Skipped: {len(result.skipped)}",
        "",
        "> This pull-request score is not a final course transcript or certificate.",
    ])
    output = "\n".join(lines) + "\n"
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(output)
    else:
        print(output)


def main():
    project = Path(__file__).resolve().parents[1]
    os.chdir(project)
    suite = unittest.TestLoader().discover(
        str(project / "tests"), pattern="test_*.py", top_level_dir=str(project)
    )
    tests = list(flatten(suite))
    if not tests:
        print("No grading tests found.")
        return 2

    result = ScoringRunner(verbosity=2).run(unittest.TestSuite(tests))
    write_summary(result)

    if result.testsRun == len(result.skipped):
        print("No submitted assignments were tested yet.")
        return 1
    return 1 if result.failures or result.errors else 0


if __name__ == "__main__":
    sys.exit(main())
