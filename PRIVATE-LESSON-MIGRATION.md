# Private lesson migration

The registration/login pages now read course content from the private Supabase Storage bucket named `course-lessons`. The public GitHub repository still contains the original lesson Markdown files until the private copies have been uploaded and verified.

## One-time administrator setup

1. In Supabase, open **Project Settings → API Keys** (or **Settings → API**, depending on the dashboard).
2. Copy the **Project URL** and a privileged Storage upload key. Prefer the newer **secret key** beginning with `sb_secret_`; a legacy `service_role` JWT also works. Never share the service-role key in a chat, commit, website file, or screenshot.
3. In GitHub, open this repository → **Settings → Secrets and variables → Actions**.
4. Add two **Actions secrets**:
   - `SUPABASE_URL` = your Supabase Project URL.
   - `SUPABASE_STORAGE_ADMIN_KEY` = the secret key (`sb_secret_...`) or legacy `service_role` JWT from Supabase.
5. Open **Actions → Upload private course lessons → Run workflow**.
6. Wait for the workflow to finish. It checks that there are exactly 40 lesson files, uploads them to the private bucket, downloads each uploaded object again, and compares its SHA-256 checksum with the source file.
7. Only treat the migration as complete when the workflow reports that all 40 lessons were uploaded and verified.

The workflow does **not** delete any files from GitHub. This is intentional: the source files stay available until the private copies have been verified and the administrator has decided how to handle the already-public Git history.

## Important public-history note

Deleting the Day Markdown files from the latest GitHub branch will not erase older commits containing the same lesson text. Because this repository has been public, previous versions may remain accessible through Git history, forks, or cached copies. Fully removing that historical content requires a carefully planned Git history rewrite and a force-push; this can disrupt existing forks and clones and should not be done without explicit approval.

## How learners access lessons

Learners register and confirm their email at `/auth.html`, then sign in. The protected lessons page downloads each Markdown file from the private `course-lessons` bucket using the learner's authenticated Supabase session. The browser uses only the public anon key; all privileged uploads use the GitHub Actions secret.
