#!/usr/bin/env python3
"""Export the aggregate, publishable part of the data to data/.

Writes:
  data/queries_log.json  the 15 search queries with counts and timestamps; the query that
                         contains the original creator's username is redacted
  data/summary.json      sample sizes by layer, forks, Wayback snapshots and the latest
                         sign-in wall check, all as counts without repository names

Run from the repository root after the collection scripts:  python3 -I analysis/export_public.py
"""
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "collect"))  # works with python3 -I
from common import RAW, ROOT, config, read_jsonl


def main():
    owner = config()["original"].split("/")[0]
    log = json.load(open(RAW / "queries.json"))
    for q in log:
        q["query"] = q["query"].replace(owner, "<original owner>")
    (ROOT / "data" / "queries_log.json").write_text(json.dumps(log, indent=1) + "\n")

    repos = read_jsonl(RAW / "repos.jsonl")
    layer = lambda r: "core" if "core" in r["layers"] else "context"
    forks = read_jsonl(RAW / "forks.jsonl")
    wb = json.load(open(RAW / "wayback.json"))
    summary = {
        "collected_at": {"first_query": log[0]["at"], "last_query": log[-1]["at"]},
        "repositories": {
            "total": len(repos),
            "core": sum(layer(r) == "core" for r in repos),
            "context_only": sum(layer(r) == "context" for r in repos),
            "unavailable_at_collection": dict(collections.Counter(layer(r) for r in repos if r.get("missing"))),
        },
        "forks": {"timestamped": len(forks), "of_repositories": len({f["repo"] for f in forks}),
                  "rule": "repositories with 5 or more forks"},
        "wayback_snapshots_http_200": len(wb["snapshots"]),
    }
    tl = RAW / "wayback_timeline.json"
    if tl.exists():
        t = json.load(open(tl))
        summary["original_gating"] = {"last_open_snapshot": t["last_open"],
                                      "first_redirect_to_login": t["first_redirect_to_login"]}
    checks = sorted(RAW.glob("gate_check_*.jsonl"))
    if checks:
        rows = read_jsonl(checks[-1])
        c = collections.Counter((r["layer"], r["status"]) for r in rows)
        summary["sign_in_wall"] = {
            "checked_at": min(r["checked_at"] for r in rows),
            "by_layer": {lay: {s: n for (l, s), n in sorted(c.items()) if l == lay} for lay in ("core", "context")},
        }
    (ROOT / "data" / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
