"""Generate a reviewed, insert-only SQL transaction for public portfolio records."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def read(path: str) -> dict | list:
    return json.loads((ROOT / path).read_text())


def generate(day: int) -> str:
    rows = [r for r in read("project-history.json") if r["day"] == day]
    if len(rows) != 1 or day <= 0:
        raise ValueError("Expected one tracked milestone")
    r = rows[0]
    url = "https://github.com/Vishnx18/" + r["name"] + "/commit/"
    sha = r.get("commit_url", "").removeprefix(url)
    if (r.get("verified") is not True or r.get("ci") != "passed"
            or not r.get("commit_url", "").startswith(url)
            or not re.fullmatch("[0-9a-f]{40}", sha)):
        raise ValueError("Require passing CI and a pinned project commit")
    example = read(f"supabase/examples/{day:03}.json")
    if example.keys() != {"day", "name", "inputs", "outputs"} or example["day"] != day:
        raise ValueError("Example does not match the milestone")
    metrics = read(f"benchmark-results/{day:03}.json")
    reference = read(f"benchmark-results/{day:03}-reference.json")
    data = dict(day=day, project=r["name"], source_sha=sha,
                benchmarks=dict(measured=metrics, reference=reference, tests=r["tests"],
                                category=r["category"], date=r["date"], demo=r["live_url"]),
                example=example)
    literal = json.dumps(data, allow_nan=False, separators=(",", ":"))
    if "$payload$" in literal or "$data$" in literal or len(literal) > 100000:
        raise ValueError("Unsafe delimiter or oversized payload")
    return f"""begin;
do $payload$
declare
  d constant jsonb := $data${literal}$data$::jsonb;
  e constant jsonb := d->'example';
  k constant integer := (d->>'day')::integer;
begin
  insert into public.engineering365_releases(day,project,source_sha,benchmarks,published)
    values(k,d->>'project',d->>'source_sha',d->'benchmarks',true)
    on conflict (day) do nothing;
  if not exists (select from public.engineering365_releases where day=k and published
     and project=d->>'project' and source_sha=d->>'source_sha' and benchmarks=d->'benchmarks')
     then raise exception 'Release mismatch for day %',k; end if;
  insert into public.engineering365_examples(day,name,inputs,outputs)
    values(k,e->>'name',e->'inputs',e->'outputs')
    on conflict (day,name) do nothing;
  if not exists (select from public.engineering365_examples where day=k and name=e->>'name'
     and inputs=e->'inputs' and outputs=e->'outputs')
     then raise exception 'Sample mismatch for day %',k; end if;
end
$payload$;
commit;"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("day", type=int)
    print(generate(parser.parse_args().day))
