#!/usr/bin/env python3
"""Date when GitHub put the original repository behind sign-in, from Wayback Machine snapshots.

Lists every snapshot of the original repository's main page with its HTTP status (no status
filter). For redirects, reads the Location header of the archived response to see whether GitHub
sent visitors to /login. Prints the last openly available snapshot and the first redirect to
sign-in, and writes data/raw/wayback_timeline.json.

Run from the repository root:  python3 -I collect/wayback_timeline.py
"""
import json
import urllib.error
import urllib.parse
import urllib.request

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # works with python3 -I
from common import RAW, config, now


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def location(ts, url):
    """Location header of an archived redirect, or None."""
    opener = urllib.request.build_opener(NoRedirect)
    try:
        opener.open(f"https://web.archive.org/web/{ts}id_/{url}", timeout=60)
    except urllib.error.HTTPError as e:
        return e.headers.get("Location")
    except Exception:
        return None
    return None


def main():
    original = config()["original"]
    page = f"github.com/{original}"
    q = urllib.parse.urlencode({"url": page, "output": "json", "fl": "timestamp,statuscode,original"})
    with urllib.request.urlopen("http://web.archive.org/cdx/search/cdx?" + q, timeout=60) as r:
        rows = json.loads(r.read().decode() or "[]")
    snaps = [dict(zip(rows[0], row)) for row in rows[1:]] if rows else []
    for s in snaps:
        if s["statuscode"].startswith("3"):
            loc = location(s["timestamp"], s["original"]) or ""
            s["location"] = loc
            s["to_login"] = "/login" in urllib.parse.unquote(loc)

    open_ = [s for s in snaps if s["statuscode"] == "200"]
    gated = [s for s in snaps if s.get("to_login")]
    result = {
        "checked_at": now(),
        "snapshots": snaps,
        "last_open": open_[-1]["timestamp"] if open_ else None,
        "first_redirect_to_login": gated[0]["timestamp"] if gated else None,
    }
    (RAW / "wayback_timeline.json").write_text(json.dumps(result, ensure_ascii=False, indent=1))
    print(f"snapshots: {len(snaps)}; HTTP 200: {len(open_)}; redirects to sign-in: {len(gated)}")
    print(f"last open snapshot: {result['last_open']}; first redirect to sign-in: "
          f"{result['first_redirect_to_login']}")


if __name__ == "__main__":
    main()
