#!/usr/bin/env python3
"""Check which repositories in the sample GitHub hides from logged-out visitors.

For every repository in data/raw/repos.jsonl, requests https://github.com/OWNER/REPO without
cookies or a token and records where GitHub sends the visitor:
  ok       the repository page itself
  gated    a redirect to /login (signed-in users then see a "may contain violent content"
           warning; see Figure 2 in the paper)
  missing  HTTP 404
Writes data/raw/gate_check_<UTC date>.jsonl and prints counts by layer.

Run from the repository root:  python3 -I collect/check_gate.py
"""
import collections
import time
import urllib.error
import urllib.parse
import urllib.request

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works with python3 -I
from common import RAW, now, read_jsonl, write_jsonl

UA = "Mozilla/5.0 (compatible; forking-pain research script)"


def status(full, tries=3):
    req = urllib.request.Request(f"https://github.com/{full}", headers={"User-Agent": UA})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                final = r.geturl()
            path = urllib.parse.urlparse(final).path
            return ("gated" if path.startswith("/login") else "ok"), final
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return "missing", None
            if e.code == 429 and attempt + 1 < tries:  # rate limited: wait and retry
                time.sleep(30)
                continue
            return f"http_{e.code}", None
        except Exception as e:
            if attempt + 1 < tries:
                time.sleep(5)
                continue
            return "error", repr(e)


def main():
    repos = read_jsonl(RAW / "repos.jsonl")
    rows = []
    for i, d in enumerate(repos, 1):
        st, final = status(d["full_name"])
        rows.append({"repo": d["full_name"], "layer": "core" if "core" in d["layers"] else "context",
                     "status": st, "final_url": final, "checked_at": now()})
        if i % 25 == 0:
            print(f"  {i}/{len(repos)}", flush=True)
        time.sleep(0.5)
    out = RAW / f"gate_check_{now()[:10]}.jsonl"
    write_jsonl(out, rows)
    counts = collections.Counter((r["layer"], r["status"]) for r in rows)
    for layer in ("core", "context"):
        print(layer, {s: n for (l, s), n in sorted(counts.items()) if l == layer})
    print("saved", out)


if __name__ == "__main__":
    main()
