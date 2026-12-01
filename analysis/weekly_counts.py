#!/usr/bin/env python3
"""Figure 1: new core repositories per week, by creation date (before coding).

Counts core-layer repositories that were still available at collection time, by the week
(starting Monday) of their creation, 31 August to 23 November 2026. Writes data/weekly_core.csv
and paper/figure1.svg (plain SVG, no plotting library needed).

Run from the repository root:  python3 -I analysis/weekly_counts.py
"""
import collections
import csv
import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "collect"))  # works with python3 -I
from common import RAW, ROOT, read_jsonl

FIRST, N_WEEKS = dt.date(2026, 8, 31), 13
LABELLED = (dt.date(2026, 9, 28), dt.date(2026, 10, 26))  # peaks labelled in the figure


def monday(d):
    return d - dt.timedelta(days=d.weekday())


def counts():
    repos = [r for r in read_jsonl(RAW / "repos.jsonl") if "core" in r["layers"] and not r.get("missing")]
    created = [dt.date.fromisoformat(r["created_at"][:10]) for r in repos]
    weeks = [FIRST + dt.timedelta(weeks=i) for i in range(N_WEEKS)]
    cnt = collections.Counter(monday(d) for d in created)
    outside = sum(1 for d in created if monday(d) not in weeks)
    return weeks, [cnt.get(w, 0) for w in weeks], len(created), outside


def svg(weeks, vals):
    ink, ink2, blue, grid = "#0b0b0b", "#52514e", "#2a78d6", "#e4e3df"
    W, H, L, R, T, B = 640, 250, 52, 12, 16, 46
    pw, ph, ymax = W - L - R, H - T - B, 30
    slot = pw / len(weeks)
    bw = slot - 4  # 4px gap between bars

    def y(v):
        return T + ph - v / ymax * ph

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="Helvetica, Arial, sans-serif" font-size="11">',
           f'<rect width="{W}" height="{H}" fill="#ffffff"/>']
    for g in range(0, ymax + 1, 10):
        out.append(f'<line x1="{L}" x2="{W-R}" y1="{y(g):.1f}" y2="{y(g):.1f}" stroke="{grid}" stroke-width="1"/>')
        out.append(f'<text x="{L-8}" y="{y(g)+4:.1f}" text-anchor="end" fill="{ink2}">{g}</text>')
    for i, (w, v) in enumerate(zip(weeks, vals)):
        x0 = L + i * slot + 2
        if v:
            h = y(0) - y(v)
            r = min(3, h / 2)  # rounded top, square base
            out.append(f'<path d="M{x0:.1f},{y(0):.1f} V{y(v)+r:.1f} Q{x0:.1f},{y(v):.1f} {x0+r:.1f},{y(v):.1f} '
                       f'H{x0+bw-r:.1f} Q{x0+bw:.1f},{y(v):.1f} {x0+bw:.1f},{y(v)+r:.1f} V{y(0):.1f} Z" fill="{blue}">'
                       f'<title>{w:%d %b}: {v}</title></path>')
        if w in LABELLED:
            out.append(f'<text x="{x0+bw/2:.1f}" y="{y(v)-5:.1f}" text-anchor="middle" font-weight="bold" fill="{ink}">{v}</text>')
        out.append(f'<text x="{x0+bw/2:.1f}" y="{y(0)+16:.1f}" text-anchor="middle" fill="{ink2}" font-size="10">{w.day} {w:%b}</text>')
    out.append(f'<line x1="{L}" x2="{W-R}" y1="{y(0):.1f}" y2="{y(0):.1f}" stroke="{ink2}" stroke-width="1"/>')
    out.append(f'<text x="{L + pw/2:.1f}" y="{H-6}" text-anchor="middle" fill="{ink2}">Week starting (2026)</text>')
    out.append(f'<text transform="translate(14,{T + ph/2:.1f}) rotate(-90)" text-anchor="middle" fill="{ink2}">New repositories</text>')
    out.append('</svg>')
    return "\n".join(out)


def main():
    weeks, vals, n, outside = counts()
    print(f"core repositories available: {n}; created outside the window: {outside}")
    with open(ROOT / "data" / "weekly_core.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["week_start", "new_core_repositories"])
        w.writerows((wk.isoformat(), v) for wk, v in zip(weeks, vals))
    (ROOT / "paper" / "figure1.svg").write_text(svg(weeks, vals), encoding="utf-8")
    print(list(zip((wk.strftime("%d.%m") for wk in weeks), vals)))


if __name__ == "__main__":
    main()
