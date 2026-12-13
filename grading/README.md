# Grading engine

This folder contains trusted course-owner grading code. The workflow checks it out from the pull request's base commit, separately from learner code.

Run from the repository root:

```bash
python grading/grade.py
```

The grader discovers `tests/test_*.py`. Each test method must use `@points(n)`; passing earns its weight, failing earns zero, and skipped work is not included in the available points.

Never import learner modules into the trusted grader. Run learner scripts as subprocesses with short timeouts. Do not provide secrets or network access to learner code.
