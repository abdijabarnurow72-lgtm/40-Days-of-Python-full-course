# Learner submissions

Work in your own fork of this repository. Create one folder for each challenge day and use the exact filename required by that day's assignment.

## Required file paths

- **Day 1:** `submissions/day-01/hello.py`
- **Days 2–40:** `submissions/day-XX/solution.py` (replace `XX` with the two-digit day number).

Example:

```text
submissions/
├── day-01/
│   └── hello.py
├── day-02/
│   └── solution.py
├── day-03/
│   └── solution.py
└── ...
```

Follow the exact requirements in `assignments/day-XX.md`. Some later days may also require a `README.md` or additional project files; check that day's assignment.

## Submit your work

1. Fork this repository to your GitHub account.
2. Clone your fork or edit it on GitHub.
3. Create the required file path for the day you are completing.
4. Commit and push your changes to your fork.
5. Open a pull request from your fork to this course repository.
6. Keep the same pull request open as you complete more days. Add each day's files to that pull request.

GitHub Actions will run the trusted automatic tests when a pull request changes files under `submissions/`. The pull request shows the score for that grading run. Permanent points are added to the public gradebook only after the pull request is merged and the progress-recording workflow succeeds.

**Important:** Do not edit files in `tests/` or `grading/` as part of your learner submission. Those are maintained by the course owner.
