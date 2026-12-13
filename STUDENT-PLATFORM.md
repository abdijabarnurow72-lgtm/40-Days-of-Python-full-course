# Student platform guide

Enable GitHub Pages once in **Settings → Pages → Deploy from a branch → main → /docs → Save**. The dashboard is in \`docs/index.html\`; its records are in \`docs/data/\`.

A student is identified by the GitHub username that authored a pull request. Permanent records are updated only after the PR is merged and a successful trusted grading run exists for the exact submitted commit. The record workflow uses the trusted base-branch workflow and never executes learner code with write permissions.

Each learner keeps their best score for each day (maximum 25), so retries create activity history but do not inflate total points. A day is complete at 25/25. The leaderboard ranks verified points, with username as the tie-breaker.

Learning insights are transparent: strong days currently mean at least 20/25; days needing practice are below 20/25. These are test-based indicators only. They do not measure time spent, attention, reasoning ability, or every aspect of code quality. Unsubmitted/skipped days are not classified as failures.

The public dashboard exposes usernames, scores, day-level checks, and recent activity. Do not store private personal information in the repository. A maintainer must verify the full record before issuing a certificate. A PDF is valid only when its unique ID is also in the official certificate register.

This is a lightweight public GitHub gradebook, not a private learning-management system. Scores are version-controlled JSON and auditable through Git history.
