"""Shared paths, configuration and GitHub API helpers.

Standard library only. GitHub API calls go through an authenticated GitHub CLI (`gh auth login`).
"""
import json
import os
import subprocess
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = Path(os.environ.get("FP_DATA", ROOT / "data" / "raw"))  # raw data: never committed
SINCE = "2026-09-01"  # repositories created on or after this date


def config():
    """Return the local configuration with the name of the original (deleted) repository.

    The paper omits usernames because the original creator received threats, so the repository
    name is kept out of version control. Copy config.example.json to config.local.json and set
    "original" to OWNER/REPO (the name was widely reported in the press).
    """
    p = ROOT / "config.local.json"
    if not p.exists():
        raise SystemExit("config.local.json not found: copy config.example.json and set 'original'.")
    cfg = json.loads(p.read_text())
    orig = cfg.get("original", "")
    if orig.count("/") != 1 or orig.startswith("OWNER/"):
        raise SystemExit("Set 'original' in config.local.json to OWNER/REPO of the original repository.")
    return cfg


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def gh(path, params=None, accept=None):
    """GET a GitHub REST API path via `gh api`; return parsed JSON or None on any error."""
    cmd = ["gh", "api", "-X", "GET", path]
    for k, v in (params or {}).items():
        cmd += ["-f", f"{k}={v}"]
    if accept:
        cmd += ["-H", f"Accept: {accept}"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return None
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return None


def pages(path, params=None, accept=None, limit=10):
    """Collect up to `limit` pages of 100 items from a paginated API path."""
    out = []
    for page in range(1, limit + 1):
        chunk = gh(path, dict(params or {}, per_page=100, page=page), accept)
        if not chunk:
            break
        out += chunk
        if len(chunk) < 100:
            break
    return out


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def write_jsonl(path, rows):
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
