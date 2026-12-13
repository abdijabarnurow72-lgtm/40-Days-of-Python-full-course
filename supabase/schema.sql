-- Supabase setup for the 40 Days of Python learning platform.
-- Run this entire file in Supabase Dashboard > SQL Editor.
create extension if not exists pgcrypto;

create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  username text unique,
  display_name text not null default 'Learner',
  created_at timestamptz not null default now()
);

create table if not exists public.student_progress (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  day_number int not null check (day_number between 1 and 40),
  best_points int not null default 0 check (best_points between 0 and 25),
  last_points int not null default 0 check (last_points between 0 and 25),
  attempts int not null default 0 check (attempts >= 0),
  updated_at timestamptz not null default now(),
  unique(user_id, day_number)
);

create table if not exists public.submission_activity (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  github_run_id text not null unique,
  pull_request_number int,
  pull_request_url text,
  commit_sha text,
  earned int not null default 0 check (earned between 0 and 1000),
  available int not null default 0 check (available between 0 and 1000),
  created_at timestamptz not null default now()
);

create table if not exists public.certificates (
  certificate_id text primary key,
  user_id uuid not null references auth.users(id) on delete cascade,
  learner_name text not null,
  verified_score int not null check (verified_score = 1000),
  issued_at timestamptz not null default now()
);

create or replace function public.handle_new_user()
returns trigger language plpgsql security definer set search_path = '' as $$
begin
  insert into public.profiles (id, username, display_name)
  values (
    new.id,
    nullif(new.raw_user_meta_data ->> 'username', ''),
    coalesce(nullif(new.raw_user_meta_data ->> 'display_name', ''), split_part(new.email, '@', 1))
  );
  return new;
end;
$$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created
  after insert on auth.users
  for each row execute procedure public.handle_new_user();

alter table public.profiles enable row level security;
alter table public.student_progress enable row level security;
alter table public.submission_activity enable row level security;
alter table public.certificates enable row level security;

drop policy if exists "Authenticated users can view learner names" on public.profiles;
create policy "Authenticated users can view learner names"
on public.profiles for select to authenticated using (true);

drop policy if exists "Learners can update their own profile" on public.profiles;
create policy "Learners can update their own profile"
on public.profiles for update to authenticated using (auth.uid() = id) with check (auth.uid() = id);

drop policy if exists "Learners can view their own progress" on public.student_progress;
create policy "Learners can view their own progress"
on public.student_progress for select to authenticated using (auth.uid() = user_id);

drop policy if exists "Learners can view their own activity" on public.submission_activity;
create policy "Learners can view their own activity"
on public.submission_activity for select to authenticated using (auth.uid() = user_id);

drop policy if exists "Learners can verify certificates" on public.certificates;
create policy "Learners can verify certificates"
on public.certificates for select to authenticated using (true);

-- Safe leaderboard RPC: exposes only public learner labels and aggregate scores.
-- SECURITY DEFINER allows the aggregate to include all learners despite per-user
-- progress RLS. It returns no email addresses or private activity.
create or replace function public.get_leaderboard()
returns table (learner_id uuid, learner text, total_points int, completed_days int)
language sql
stable
security definer
set search_path = ''
as $lb$
select p.id,
         coalesce(p.username, p.display_name),
         coalesce(sum(sp.best_points), 0)::int,
         count(*) filter (where sp.best_points = 25)::int
  from public.profiles p
  left join public.student_progress sp on sp.user_id = p.id
  where auth.uid() is not null
  group by p.id, p.username, p.display_name
  order by coalesce(sum(sp.best_points), 0) desc, coalesce(p.username, p.display_name) asc
  limit 100;
$lb$;
revoke all on function public.get_leaderboard() from public;
grant execute on function public.get_leaderboard() to authenticated;

-- Private lesson bucket. Upload the lesson Markdown/PDF files here using the
-- Supabase Storage dashboard. Do not leave protected lesson copies in public GitHub.
insert into storage.buckets (id, name, public)
values ('course-lessons', 'course-lessons', false)
on conflict (id) do update set public = false;

drop policy if exists "Verified learners can read course lessons" on storage.objects;
create policy "Verified learners can read course lessons"
on storage.objects for select to authenticated
using (bucket_id = 'course-lessons');

-- Only the project owner/service role should write scores and issue certificates.
-- Do not create INSERT/UPDATE policies for authenticated learners on these tables.
