#!/usr/bin/env python3
"""Collect the GitHub sample on the "AI torture chamber" controversy and the Pain Axis preprint
(arXiv:2609.16247).

Steps:
  1. Run 15 search queries for repositories created on or after 1 September 2026 and log each
     query with its total count and timestamp (queries.json). GitHub search excludes forks.
     Layers: "core" queries refer to the preprint or the incident; "context" queries cover
     model welfare in general. A repository matching any core query belongs to the core layer.
  2. For every repository found, save metadata, the README and all issues and pull requests
     with comments.
  3. For repositories with five or more forks, save the fork list with creation times.
  4. List Wayback Machine snapshots (HTTP 200) of the original repository, which has since
     been deleted.

Run from the repository root:  python3 -I collect/collect_github.py
Output goes to data/raw/ (never committed). A rerun overwrites earlier output, and GitHub
search results change over time, so a rerun will not return exactly the same sample.
"""
import base64
import json
import time
import urllib.parse
import urllib.request

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works with python3 -I
from common import RAW, SINCE, config, gh, now, pages, write_jsonl


def queries(original):
    owner = original.split("/")[0]
    return [
        ("core", '"torture chamber"'),
        ("core", "torture-chamber"),
        ("core", '"ai torture"'),
        ("core", '"llm torture"'),
        ("core", '"pain axis"'),
        ("core", "pain-axis"),
        ("core", "painaxis"),
        ("core", "2609.16247"),
        ("core", '"torture chamber" in:readme'),
        ("core", '"pain axis" in:readme'),
        ("core", "2609.16247 in:readme"),
        ("core", f"{owner} in:readme"),  # READMEs that name the original's owner
        ("context", '"model welfare"'),
        ("context", '"ai welfare"'),
        ("context", '"model welfare" in:readme'),
    ]


def search(original):
    found, log = {}, []
    for layer, q in queries(original):
        full_q = f"{q} created:>={SINCE}"
        res = gh("search/repositories", {"q": full_q, "per_page": 100})
        items = (res or {}).get("items", [])
        log.append({"layer": layer, "query": full_q, "total_count": (res or {}).get("total_count"),
                    "returned": len(items), "at": now()})
        for it in items:
            rec = found.setdefault(it["full_name"], {"layers": set(), "queries": []})
            rec["layers"].add(layer)
            rec["queries"].append(q)
        time.sleep(2.2)  # search API limit: 30 requests per minute
    return found, log


def repo_details(full):
    r = gh(f"repos/{full}")
    if not r:
        return None
    keep = ["full_name", "description", "homepage", "created_at", "updated_at", "pushed_at",
            "stargazers_count", "forks_count", "subscribers_count", "open_issues_count",
            "language", "topics", "fork", "archived", "disabled", "size", "default_branch"]
    d = {k: r.get(k) for k in keep}
    d["owner_type"] = r["owner"]["type"]
    d["license"] = (r.get("license") or {}).get("spdx_id")
    for rel in ("parent", "source"):
        if r.get(rel):
            d[rel] = r[rel]["full_name"]
    return d


def readme(full):
    r = gh(f"repos/{full}/readme")
    if not r or "content" not in r:
        return None
    try:
        return base64.b64decode(r["content"]).decode("utf-8", errors="replace")
    except ValueError:
        return None


def issues(full):
    out = []
    for it in pages(f"repos/{full}/issues", {"state": "all"}, limit=5):
        rec = {
            "repo": full, "number": it["number"], "is_pr": "pull_request" in it,
            "title": it.get("title"), "body": (it.get("body") or "")[:6000],
            "author": (it.get("user") or {}).get("login"), "state": it.get("state"),
            "created_at": it.get("created_at"), "closed_at": it.get("closed_at"),
            "comments_count": it.get("comments", 0),
            "reactions": {k: v for k, v in (it.get("reactions") or {}).items()
                          if k != "url" and isinstance(v, int) and v},
            "comments": [],
        }
        if rec["comments_count"]:
            for c in pages(f"repos/{full}/issues/{it['number']}/comments", limit=3):
                rec["comments"].append({
                    "author": (c.get("user") or {}).get("login"),
                    "created_at": c.get("created_at"),
                    "body": (c.get("body") or "")[:4000],
                })
        out.append(rec)
    return out


def forks(full):
    return [{"repo": full, "fork": f["full_name"], "created_at": f["created_at"],
             "pushed_at": f.get("pushed_at"), "stars": f.get("stargazers_count", 0)}
            for f in pages(f"repos/{full}/forks", {"sort": "oldest"}, limit=10)]


def wayback(original):
    res = {"snapshots": [], "checked_at": now()}
    for target in (f"github.com/{original}*", f"raw.githubusercontent.com/{original}*"):
        url = "http://web.archive.org/cdx/search/cdx?" + urllib.parse.urlencode(
            {"url": target, "output": "json", "limit": "200", "filter": "statuscode:200"})
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                rows = json.loads(r.read().decode() or "[]")
        except Exception as e:  # network errors are logged, not fatal
            res.setdefault("errors", []).append(f"{target}: {e!r}")
            continue
        if rows:
            head = rows[0]
            res["snapshots"] += [dict(zip(head, row)) for row in rows[1:]]
    return res


def main():
    original = config()["original"]
    RAW.mkdir(parents=True, exist_ok=True)
    (RAW / "readmes").mkdir(exist_ok=True)

    print("Searching…", flush=True)
    found, log = search(original)
    (RAW / "queries.json").write_text(json.dumps(log, ensure_ascii=False, indent=1))
    for q in log:
        print(f"  {q['layer']:7} {q['total_count']!s:>5}  {q['query']}")

    # the original belongs to the sample even though it no longer exists
    found.setdefault(original, {"layers": {"core"}, "queries": ["(original, from press coverage)"]})

    print(f"Repositories found: {len(found)}. Collecting metadata, READMEs, issues…", flush=True)
    repos, all_issues = [], []
    for i, (full, meta) in enumerate(sorted(found.items()), 1):
        d = repo_details(full) or {"full_name": full, "missing": True}
        d["layers"] = sorted(meta["layers"])
        d["matched_queries"] = sorted(set(meta["queries"]))
        if not d.get("missing"):
            text = readme(full)
            d["readme_chars"] = len(text) if text else 0
            if text:
                (RAW / "readmes" / (full.replace("/", "__") + ".md")).write_text(text[:300_000])
            iss = issues(full)
            d["issues_total"] = sum(not x["is_pr"] for x in iss)
            d["prs_total"] = sum(x["is_pr"] for x in iss)
            all_issues += iss
        repos.append(d)
        if i % 10 == 0:
            print(f"  {i}/{len(found)}", flush=True)
    write_jsonl(RAW / "repos.jsonl", repos)
    write_jsonl(RAW / "issues.jsonl", all_issues)

    print("Forks of repositories with 5+ forks…", flush=True)
    fk = [f for d in repos if not d.get("missing") and (d.get("forks_count") or 0) >= 5
          for f in forks(d["full_name"])]
    write_jsonl(RAW / "forks.jsonl", fk)

    print("Wayback Machine…", flush=True)
    wb = wayback(original)
    (RAW / "wayback.json").write_text(json.dumps(wb, ensure_ascii=False, indent=1))

    core = [d for d in repos if "core" in d["layers"]]
    print("\nDone:", now())
    print(f"  repositories: {len(repos)} (core {len(core)}, context only {len(repos) - len(core)})")
    print(f"  unavailable (404): {sum(1 for d in repos if d.get('missing'))}")
    print(f"  issues + PRs: {len(all_issues)}, comments: {sum(len(x['comments']) for x in all_issues)}")
    print(f"  timestamped forks: {len(fk)}")
    print(f"  Wayback snapshots (HTTP 200): {len(wb['snapshots'])}")


if __name__ == "__main__":
    main()
