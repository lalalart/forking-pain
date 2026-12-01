# Data

Only aggregate data is published here. The raw data stays in `data/raw/`, which is not committed: it contains other people's usernames, READMEs and issue threads.

| File | Contents | Made by |
|---|---|---|
| `queries_log.json` | the 15 search queries with layer, total count, returned items and timestamp; the query naming the original's owner is redacted | `analysis/export_public.py` |
| `summary.json` | sample sizes by layer, forks, Wayback snapshots, when the original went behind sign-in, and the latest sign-in wall check, as counts | `analysis/export_public.py` |
| `weekly_core.csv` | new core repositories per week by creation date (Figure 1) | `analysis/weekly_counts.py` |

Raw files in `data/raw/`, written by the scripts in `collect/` and `analysis/`:

| File | Contents |
|---|---|
| `queries.json` | the unredacted query log |
| `repos.jsonl` | metadata of every repository found, with layers and matched queries |
| `readmes/` | README of every available repository |
| `issues.jsonl` | issues and pull requests with comments |
| `forks.jsonl` | forks of repositories with five or more forks, with creation times |
| `wayback.json`, `wayback/` | Wayback Machine snapshots of the original and their cleaned text |
| `wayback_timeline.json` | HTTP status of every snapshot of the original's main page |
| `gate_check_<date>.jsonl` | sign-in wall status of every repository on that date |
| `coding_pilot.csv`, `coding_all.csv` | coding sheets |
