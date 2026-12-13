# Writing trusted grading tests (course owner)

Tests in this folder are checked out from the official repository's base commit, not from the learner's fork.

For every new day:
1. Create `tests/test_dayXX.py`.
2. Match the requirements in `assignments/day-XX.md`.
3. Make the points add up to exactly 25.
4. Decorate every test method with `@points(5)` (or weights totaling 25).
5. Read learner files only from `LEARNER_DIR`.
6. For scripts, use `subprocess.run` with a short timeout.
7. Test correct and incorrect submissions locally before publishing.

Example test files should never be copied unchanged and treated as a complete grading suite. Learner code is untrusted: use GitHub-hosted ephemeral runners, no secrets, read-only permissions, no persisted checkout credentials, and strict timeouts.
