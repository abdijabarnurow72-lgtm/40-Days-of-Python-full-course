# Supabase setup — 40 Days of Python

This project uses Supabase Authentication, PostgreSQL, and a private Storage bucket. The public GitHub Pages site contains the student registration/login screens; the protected lesson reader downloads lesson files from Supabase only after a learner signs in.

## 1. Database — completed

The SQL in `supabase/schema.sql` creates:
- `profiles`
- `student_progress`
- `submission_activity`
- `certificates`
- the private `course-lessons` Storage bucket
- the `get_leaderboard()` function

The database objects have been created and verified in the Supabase dashboard.

## 2. Configure email confirmation and redirect URLs

In the Supabase dashboard:

1. Open **Authentication → Sign In / Providers** (the menu wording may vary).
2. Open **Email** and make sure email/password sign-in is enabled.
3. Turn on **Confirm email** and save.
4. Open **Authentication → URL Configuration**.
5. Set **Site URL** to:
   `https://abdijabarnurow72-lgtm.github.io/40-Days-of-Python-full-course/`
6. Add these exact entries to **Redirect URLs**:
   - `https://abdijabarnurow72-lgtm.github.io/40-Days-of-Python-full-course/auth.html`
   - `https://abdijabarnurow72-lgtm.github.io/40-Days-of-Python-full-course/lessons.html`

The confirmation email redirects to the authentication page. A learner must confirm the email before signing in.

## 3. Browser configuration — added

The public browser settings are in `docs/supabase-config.js`. It contains the Supabase Project URL and anon/public key. These are designed for browser use when Row Level Security is enabled.

**Never add the Supabase service_role key or any secret key to `docs/`, HTML, JavaScript, a public commit, or a message.** The website must use only the public anon key.

## 4. Add the private upload secrets in GitHub

The 40 source lesson Markdown files are currently in the public repository. A login screen cannot protect files that are still publicly available on GitHub.

To place the lessons in private Supabase Storage:

1. In Supabase, open **Project Settings → API Keys** (or **Settings → API**, depending on the dashboard version).
2. Copy your **Project URL** and a privileged Storage upload key. Prefer the newer **secret key** beginning with `sb_secret_`; a legacy `service_role` JWT also works. **Do not use the anon/public key already stored in the website** for this upload secret.
3. In GitHub, open this repository → **Settings → Secrets and variables → Actions**.
4. Add these two **Actions secrets**:
   - `SUPABASE_URL` — your Supabase Project URL.
   - `SUPABASE_STORAGE_ADMIN_KEY` — the secret key (`sb_secret_...`) or legacy `service_role` JWT.
5. Do not paste the service-role key into this chat or commit it to the repository.

## 5. Upload and verify the lessons

1. Open the repository's **Actions** tab.
2. Select **Upload private course lessons**.
3. Click **Run workflow** and confirm.
4. Wait for the workflow to finish successfully.

The workflow checks for exactly 40 Day Markdown files, uploads them to the private `course-lessons` bucket, downloads each file again, and verifies its SHA-256 checksum. It does not delete the original GitHub files. Use [PRIVATE-LESSON-MIGRATION.md](PRIVATE-LESSON-MIGRATION.md) for the security and cleanup details.

## 6. Website pages

- Student registration and login: `docs/auth.html`
- Protected lesson reader: `docs/lessons.html`
- Browser-safe Supabase settings: `docs/supabase-config.js`
- Public student dashboard: `docs/index.html`

The protected lesson page checks for a confirmed signed-in user and requests files from the private bucket using the user's Supabase session. Storage access is also controlled by the bucket's RLS policy.

## Important: public Git history

Even after the current Day Markdown files are removed from the latest GitHub branch, older commits may still contain their content. Because the repository has been public, forks, clones, cached copies, and the old commit history may retain it. Fully removing that historical content requires a Git history rewrite and force-push, which changes commit IDs and can disrupt existing forks and clones. Do not do that without planning and explicit approval.

## Current status

- Database schema: created and confirmed in Supabase.
- Authentication and protected lesson pages: added to the GitHub Pages site.
- Public browser key configuration: present in `docs/supabase-config.js`.
- Email confirmation and redirect URLs: must be checked in Supabase dashboard.
- Private lesson upload: requires the two GitHub Actions secrets and a successful manual workflow run.
- Lesson migration and access: do not advertise as fully private until the private upload is verified and the current public lesson files have been dealt with.
- Permanent Supabase-backed grading/progress writes: not yet integrated; the existing GitHub gradebook remains a separate workflow.

Do not invite learners until you have tested a new registration, email confirmation, login, private lesson loading, and anonymous access denial.
