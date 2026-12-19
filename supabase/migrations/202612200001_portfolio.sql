-- Apply only to a dedicated portfolio database. Deliberately fail on name collision.
begin;
create table public.engineering365_releases (
  day integer primary key check (day > 0),
  project text not null,
  source_sha text not null check (source_sha ~ '^[0-9a-f]{40}$'),
  benchmarks jsonb not null check (jsonb_typeof(benchmarks)='object'),
  published boolean not null default false
);
create table public.engineering365_runs (
  id uuid primary key default gen_random_uuid(),
  owner_id uuid not null default auth.uid() references auth.users(id),
  day integer not null references public.engineering365_releases(day),
  created_at timestamptz not null default now(),
  parameters jsonb not null check (jsonb_typeof(parameters)='object' and octet_length(parameters::text)<=16384)
);
create index engineering365_user_time on public.engineering365_runs(owner_id,created_at);
alter table public.engineering365_releases enable row level security;
alter table public.engineering365_runs enable row level security;
revoke all on public.engineering365_releases, public.engineering365_runs from public,anon,authenticated;
grant select on public.engineering365_releases to anon,authenticated;
grant select on public.engineering365_runs to authenticated;
grant insert(day,parameters) on public.engineering365_runs to authenticated;
create policy visible_releases on public.engineering365_releases for select to anon,authenticated using (published);
create policy own_reads on public.engineering365_runs for select to authenticated using (owner_id=(select auth.uid()));
create policy own_writes on public.engineering365_runs for insert to authenticated
  with check (owner_id=(select auth.uid()) and exists (
    select 1 from public.engineering365_releases r where r.day=engineering365_runs.day and r.published));
commit;
