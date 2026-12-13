# 40 Days of Python — Complete Learning Challenge

Welcome to this free, practical Python course. It is designed to guide learners from Python fundamentals toward programming, automation, and introductory data analysis.

## Course lessons and student registration

Use the [student access page](https://abdijabarnurow72-lgtm.github.io/40-Days-of-Python-full-course/auth.html) to create an account or log in. After confirming your email, open the protected [course lessons page](https://abdijabarnurow72-lgtm.github.io/40-Days-of-Python-full-course/lessons.html).

Lesson content is served from the private Supabase `course-lessons` storage bucket after the administrator completes and verifies the private lesson migration. See [Private lesson migration](PRIVATE-LESSON-MIGRATION.md) for the one-time administrator setup.

## Join the challenge

Read [GitHub Challenge Setup](README-CHALLENGE-SETUP.md) for instructions on forking the repository, submitting assignments, and receiving automated feedback.

## Automatic grading status

Days 1–40 each have a trusted five-test grading suite worth 25 points (1,000 points total). GitHub Actions checks learner submissions in pull requests. Scores shown by GitHub Actions are pull-request snapshots, not permanent transcripts. The test suites are verified with correct and deliberately incorrect sample submissions.

## Points and certificates

The course awards up to 25 points per day (1,000 points total). See [Points, achievements and certificates](POINTS-AND-CERTIFICATES.md) for the scoring rules and certificate process. The maintainer-approved [Issue course certificate workflow](.github/workflows/certificate.yml) creates a PDF artifact only after verified completion with 1,000/1,000 points. Certificates from this independent learning challenge are not academic accreditation or a professional qualification.

## Contributing

Learners should submit work through their own fork and pull request. Do not push learner submissions directly to the official `main` branch.

## Student dashboard

The public [40 Days of Python student dashboard](https://abdijabarnurow72-lgtm.github.io/40-Days-of-Python-full-course/) provides a verified learner leaderboard, individual profiles, daily score tracking, topic-level strengths and improvement areas, recent submission activity, and certificate-ID verification.

Verified points are recorded after a learner's graded pull request is merged. The gradebook keeps the best score for each day, so retries do not inflate totals. The dashboard is public: GitHub usernames, public submission links, scores, and activity dates are visible to visitors. Do not submit private or sensitive information.

The dashboard is deployed from the `docs/` folder by GitHub Actions. If the first deployment reports that Pages is not enabled, open **Settings → Pages** in this repository, set **Build and deployment → Source** to **GitHub Actions**, save, then rerun the **Deploy student dashboard to GitHub Pages** workflow.

## How student records work

- GitHub username is the learner account key.
- A verified merged submission records the grading run, score, day attempts, and timestamp.
- Cumulative points use each day's best verified score (maximum 25 per day).
- Topic strengths are days scoring at least 20/25; improvement areas are days below 20/25. Missing days are not treated as failures.
- Certificate IDs are added to `docs/data/certificates.json` when the maintainer issues a certificate. Use the dashboard's verification tab to check an ID.
- This is a public learning-progress record, not a private student-information system or formal academic assessment.
