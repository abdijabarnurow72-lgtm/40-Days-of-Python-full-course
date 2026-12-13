# 40 Days of Python — GitHub Challenge Setup

This starter kit adds automatic grading to your existing repository. Merge these files into your repository; do not replace your existing `README.md` or `Days/` notes.

## What works in this starter version
- Learners fork your repository.
- They submit code under `submissions/day-XX/solution.py`.
- They open one pull request to your original repository and keep updating that same branch/PR.
- GitHub Actions runs trusted tests from your repository's base branch against their submitted files.
- The Actions summary displays points earned and available for the submitted work.

**Important:** Day 2 is the working demonstration. Add and test a trusted test file for every other day before advertising all 40 days as automatically graded.

## Add these files to your existing repository

```text
.github/workflows/grade.yml
.github/pull_request_template.md
assignments/day-02.md
grading/grade.py
grading/README.md
tests/test_day02.py
tests/README.md
submissions/README.md
INSTRUCTOR-CERTIFICATE-AND-RECORDS.md
```

## Enable Actions
1. Open repository **Settings → Actions → General**.
2. Allow GitHub Actions.
3. Keep workflow token permissions read-only.
4. Do not enable write tokens for fork pull requests.

## Learner instructions
1. Click **Fork** on your course repository.
2. Clone their fork.
3. Create a branch:

```bash
git switch -c challenge/my-python-progress
```

4. Complete Day 2 in `submissions/day-02/solution.py`.
5. Commit and push:

```bash
git add submissions/
git commit -m "Submit Day 2 Python challenge"
git push -u origin challenge/my-python-progress
```

6. Open a pull request from their fork to your original repository's default branch.
7. Keep the same branch and pull request open. Add each day's work and push again. Actions reruns against the full set of submissions.
8. Read the result in the PR's **Checks** tab.

Do not merge learner submissions into your official `main` branch. Review and close the PR when the challenge is finished.

## Points
- Day 1 setup: 25 points, checked manually.
- Days 2–39: 25 points each, automatically graded after the corresponding trusted tests are added.
- Day 40 final project: 25 points, tested and reviewed.
- Maximum: 1,000 points.

The current workflow calculates points for tests applicable to files submitted in that PR. Missing days are skipped. This is a PR snapshot, not a permanent learner transcript.

## Add tests for the remaining days
For each day, create `tests/test_day03.py`, `tests/test_day04.py`, and so on, based on the exact task in your lesson. Each day's tests must total 25 points. Follow `tests/README.md`.

## Security
- Use GitHub-hosted runners only; never run learner code on your own computer or a self-hosted runner.
- Use `pull_request`, not `pull_request_target`.
- Keep `permissions: contents: read`.
- Keep `persist-credentials: false`.
- Do not add secrets, API keys, or tokens.
- Keep strict timeouts.
- GitHub may require a maintainer to approve the first workflow run from a new contributor.

## Not automated yet
This starter provides automated tests and PR score summaries. It does not yet maintain a permanent cross-PR gradebook, public leaderboard, identity verification, or automatic certificate issuance. Track final scores privately and issue certificates after checking the complete learner record.

Official references:
- https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
- https://docs.github.com/en/actions/reference/security/securely-using-pull_request_target
