-- One GitHub repository per milestone, case-insensitive.
create unique index engineering365_repo on public.engineering365_releases(lower(project));
create index engineering365_runs_day on public.engineering365_runs(day);
create table public.engineering365_examples (
  day integer not null references public.engineering365_releases(day),
  name text not null check (length(name) between 1 and 100),
  inputs jsonb not null check (jsonb_typeof(inputs)='object'),
  outputs jsonb not null check (jsonb_typeof(outputs)='object'),
  primary key (day,name)
);
alter table public.engineering365_examples enable row level security;
revoke all on public.engineering365_examples from public,anon,authenticated;
grant select on public.engineering365_examples to anon,authenticated;
create policy published_examples on public.engineering365_examples for select to anon,authenticated
  using (exists (select 1 from public.engineering365_releases r
                 where r.day=engineering365_examples.day and r.published));
