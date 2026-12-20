"""One canonical journal, atomic checkpoints and reproducible derived indexes."""
import argparse
import json
import os
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import fcntl
import secrets

ROOT = Path(__file__).resolve().parents[1]
IST = ZoneInfo("Asia/Kolkata")


def write(path, value):
    stage = path.with_suffix(".tmp")
    with stage.open("w") as handle:
        json.dump(value, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(stage, path)


def check_repository_names(names):
    keys = [name.casefold() for name in names]
    if len(set(keys)) != len(keys) or "advanced-engineering-365" in keys:
        raise ValueError("Each milestone requires a separate project repository")


def indexes(root, state):
    rows = state["milestones"]
    assert [r["day"] for r in rows] == list(range(1, len(rows)+1))
    assert len(set(r["date"] for r in rows)) == len(rows)
    check_repository_names([r["name"] for r in rows])
    flagships = sorted({r["flagship_id"] for r in rows if r.get("flagship_id")})
    return {"project-history.json": rows,
            "progress.json": {"target":365, "local_verified_milestones":len(rows),
                              "public_ci_verified":sum(r.get("ci")=="passed" and bool(r.get("commit_url")) for r in rows),
                              "flagships":flagships,"flagship_target":12,
                              "active":state["active"],"last_date":rows[-1]["date"] if rows else None}}


def run(root, action, now, token=None, data=None):
    journal = root / "logs/journal.json"
    with (root / "logs/.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = json.loads(journal.read_text()) if journal.exists() else {
            "milestones":[],"events":[],"active":None}
        today = now.astimezone(IST).date().isoformat()
        rows, claim = state["milestones"], state["active"]
        stamp = now.isoformat()
        if action == "check":
            for file, value in indexes(root,state).items():
                if json.loads((root/file).read_text()) != value:
                    raise ValueError("Index drift. Run repair after checking journal.")
            return "consistent"
        if action == "claim":
            if any(r["date"]==today for r in rows):
                return "already recorded"
            if len(rows)>=365 and len(indexes(root,state)["progress.json"]["flagships"])>=12:
                return "goal reached"
            if claim and datetime.fromisoformat(claim["expires"])>now:
                return "busy"
            if claim:
                state["events"].append({"at":stamp,"event":"expired","day":claim["day"]})
            state["active"]={"day":len(rows)+1,"date":today,"run":secrets.token_hex(12),
                             "expires":(now+timedelta(hours=6)).isoformat()}
        elif action in ("finish","fail","renew"):
            if not claim or token!=claim["run"] or now>=datetime.fromisoformat(claim["expires"]):
                raise ValueError("Missing, stale or conflicting lease")
            if action=="renew":
                claim["expires"]=(now+timedelta(hours=6)).isoformat()
            else:
                if action=="finish":
                    required=("name","milestone","evidence","tests","report","local_sha")
                    if not all(data.get(k) for k in required) or data.get("verified") is not True:
                        raise ValueError("Verified evidence required")
                    if any(r["milestone"]==data["milestone"] for r in rows):
                        raise ValueError("Duplicate milestone")
                    check_repository_names([r["name"] for r in rows] + [data["name"]])
                    if not (root/data["report"]).is_file():
                        raise ValueError("Missing daily report")
                    rows.append({**data,"day":claim["day"],"date":claim["date"]})
                state["active"]=None
        elif action=="publish":
            row=rows[data["day"]-1]
            if row["day"]!=data["day"] or not data["commit_url"].startswith(
                    "https://github.com/Vishnx18/"+row["name"]+"/commit/"):
                raise ValueError("Unexpected target")
            row.update(commit_url=data["commit_url"],ci=data["ci"])
        elif action!="repair":
            raise ValueError("Unknown action")
        if action!="repair":
            entry={"at":stamp,"event":action,"day":(state["active"] or claim or data)["day"]}
            if action=="fail":
                entry["reason"]=data["reason"]
            state["events"].append(entry)
            write(journal,state)
        for file,value in indexes(root,state).items():
            write(root/file,value)
        return state["active"] or "saved"


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("action", choices=["claim","renew","finish","fail","publish","repair","check"])
    parser.add_argument("--run")
    parser.add_argument("--data",type=Path)
    args=parser.parse_args()
    print(json.dumps(run(ROOT,args.action,datetime.now(IST),args.run,
                         json.loads(args.data.read_text()) if args.data else None)))
