#!/usr/bin/env python3
"""Coding sheets for the core layer: the pilot sample of 20 and the full list.

Takes core-layer repositories that were available at collection time. The pilot sample is the
eight most visible (stars + forks) plus twelve drawn at random from the rest with a fixed seed,
so the same sample can be drawn again from the same data.

Writes data/raw/coding_pilot.csv (20 rows) and data/raw/coding_all.csv (all core repositories,
pilot first). Both contain repository names and README excerpts, so they stay in data/raw/.
Coding columns are left empty; the categories are in coding/codebook.md.

Run from the repository root:  python3 -I analysis/sample_for_coding.py
"""
import csv
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "collect"))  # works with python3 -I
from common import RAW, read_jsonl

SEED, TOP, RANDOM = 2027, 8, 12
CODE_COLS = ["genre (1-9)", "stance (A-D)", "figure of the model", "made by AI (yes/no/?)", "notes"]


def readme_head(full, n=600):
    p = RAW / "readmes" / (full.replace("/", "__") + ".md")
    if not p.exists():
        return ""
    t = re.sub(r"<[^>]+>|!\[[^\]]*\]\([^)]*\)", " ", p.read_text(errors="replace"))  # HTML, images
    t = re.sub(r"\s+", " ", t).strip()
    return t[:n] + ("…" if len(t) > n else "")


def row(i, r):
    return {
        "n": i,
        "repository": r["full_name"],
        "url": f"https://github.com/{r['full_name']}",
        "created": (r.get("created_at") or "")[:10],
        "stars": r.get("stargazers_count"),
        "forks": r.get("forks_count"),
        "issues": r.get("issues_total"),
        "description": r.get("description") or "",
        "readme_start": readme_head(r["full_name"]),
        "matched_queries": "; ".join(r.get("matched_queries", [])),
        **{c: "" for c in CODE_COLS},
    }


def main():
    core = [r for r in read_jsonl(RAW / "repos.jsonl") if "core" in r["layers"] and not r.get("missing")]
    core.sort(key=lambda r: (r.get("stargazers_count") or 0) + (r.get("forks_count") or 0), reverse=True)
    top, rest = core[:TOP], core[TOP:]
    pilot = top + random.Random(SEED).sample(rest, RANDOM)
    names = {r["full_name"] for r in pilot}
    rows_pilot = [row(i, r) for i, r in enumerate(pilot, 1)]
    rows_all = rows_pilot + [row(i, r) for i, r in
                             enumerate((r for r in core if r["full_name"] not in names), len(pilot) + 1)]
    for name, rows in (("coding_pilot.csv", rows_pilot), ("coding_all.csv", rows_all)):
        with open(RAW / name, "w", newline="", encoding="utf-8-sig") as f:  # BOM: opens in Excel
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    print(f"core repositories available: {len(core)}; pilot: {len(rows_pilot)}; all rows: {len(rows_all)}")


if __name__ == "__main__":
    main()
