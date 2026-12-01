#!/usr/bin/env python3
"""Reconstruct the deleted original repository from Wayback Machine snapshots.

Reads the snapshot list in data/raw/wayback.json (written by collect_github.py), downloads the
earliest and the latest snapshot of the repository's main page, issue list, individual issues,
pull requests and forks pages, and saves their cleaned text to data/raw/wayback/.

Files with credentials or lists of usernames that the original repository exposed are never
downloaded.

Run from the repository root:  python3 -I collect/fetch_wayback.py
"""
import gzip
import html
import json
import re
import time
import urllib.request

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works with python3 -I
from common import RAW, config

SKIP = ("admin_credentials", "x_handles", "_sidebar", "branch-and-tag-count", "latest-commit",
        "recently-touched-branches", "tree-commit-info", "graphs/participation", "/actions")


def text_of(raw):
    raw = re.sub(r"(?is)<(script|style|svg|noscript)[^>]*>.*?</\1>", " ", raw)
    m = re.search(r'(?is)<article[^>]*class="[^"]*markdown-body[^"]*"[^>]*>(.*?)</article>', raw)
    body = m.group(1) if m else raw
    body = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>|</tr>|</div>", "\n", body)
    body = re.sub(r"<[^>]+>", " ", body)
    body = html.unescape(body)
    body = re.sub(r"[ \t]+", " ", body)
    return re.sub(r"\n\s*\n+", "\n\n", body).strip()


def main():
    original = config()["original"]
    repo_name = original.split("/")[1]
    want = re.compile(r"github\.com/" + re.escape(original) + r"/?(issues(/\d+)?|pulls|forks)?/?$")
    out = RAW / "wayback"
    out.mkdir(parents=True, exist_ok=True)

    by_url = {}
    for s in json.load(open(RAW / "wayback.json"))["snapshots"]:
        u = s["original"].split("?")[0].rstrip("/")
        if any(x in u for x in SKIP) or not want.search(u + "/"):
            continue
        by_url.setdefault(u, []).append(s["timestamp"])

    index = []
    for u, tss in sorted(by_url.items()):
        tss = sorted(set(tss))
        for ts in sorted({tss[0], tss[-1]}):
            wb = f"https://web.archive.org/web/{ts}id_/{u}"
            try:
                with urllib.request.urlopen(wb, timeout=60) as r:
                    data = r.read()
                if data[:2] == b"\x1f\x8b":  # the archive may return the original gzip body
                    data = gzip.decompress(data)
                raw = data.decode("utf-8", errors="replace")
            except Exception as e:  # keep going; failures are recorded in the index
                index.append({"url": u, "timestamp": ts, "error": repr(e)})
                continue
            name = re.sub(r"[^\w.-]+", "_", u.split(repo_name)[-1].strip("/") or "main")
            fn = out / f"{name}__{ts}.txt"
            txt = text_of(raw)
            fn.write_text(f"SOURCE: {wb}\n\n{txt}")
            index.append({"url": u, "timestamp": ts, "file": fn.name, "chars": len(txt)})
            time.sleep(1.5)
    (out / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
    print(f"Saved {sum('file' in x for x in index)} pages, {sum('error' in x for x in index)} errors.")


if __name__ == "__main__":
    main()
