# Supabase setup — 40 Days of Python

This project uses Supabase Auth + PostgreSQL + a private Storage bucket. The GitHub repository stays public for code and assignments; protected lesson files must be moved into the private `course-lessons` bucket.

## 1. Create the project
1. Open https://supabase.com/dashboard and create a new project.
2. Choose a strong database password and save it privately.
3. Wait for the project to finish provisioning.

## 2. Create the database
1. Open **SQL Editor** in the Supabase project.
2. Open `supabase/schema.sql` from this repository.
3. Paste the full SQL into the SQL Editor and run it.
4. Confirm that profiles, student_progress, submission_activity, certificates, leaderboard, and the private course-lessons bucket exist.

## 3. Configure email verification
1. Open **Authentication → URL Configuration**.
2. Set the Site URL to `https://abdijabarnurow72-lgtm.github.io/40-Days-of-Python-full-course/`.
3. Add that same URL and the login page URL to the allowed redirect URLs.
4. Under **Authentication → Providers → Email**, enable email/password and email confirmation.

## 4. Copy the browser-safe project settings
Open **Project Settings → API** (or API Keys, depending on the dashboard version). Copy:
- Project URL
- Publishable/anon key (safe for browser use when RLS is enabled)

Never put the secret/service-role key in HTML, JavaScript, Git commits, or public messages.

## 5. Protect the lesson files
The current Day-01 through Day-40 Markdown files are in the public GitHub repository. A login screen alone cannot protect those public files.
1. Upload the lesson files to **Storage → course-lessons**. The bucket is private.
2. Verify that a signed-out browser cannot download an object and a verified, signed-in learner can.
3. Only after verifying the private copies, remove the original protected lesson files from the public repository. Keep public assignment starter files only if you intend them to be public.

## 6. GitHub Actions secrets (later integration step)
After the database and authentication have been tested, add these under **Repository → Settings → Secrets and variables → Actions**:
- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY` (server-side secret only)

The grading workflow will use these secrets to record verified scores. Never use the service-role key in the website.

## Current status
This file and the SQL schema prepare the database. The live website is not yet connected to Supabase. Do not invite learners until the Supabase project is configured, protected lesson files are migrated, and login/registration and grading integrations have been tested.
