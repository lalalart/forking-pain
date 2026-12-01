# Forking Pain

Code and aggregate data for the short paper *Forking Pain: Vernacular Creativity and the "AI Torture Chamber" Controversy on GitHub* by Mikhail Deev (ITMO University), submitted to DH2027 (ADHO, Galway, 28 June – 3 July 2027). Work in progress.

In September 2026 a preprint identified a "pain" direction in open-weight language models (Tagliabue, Dung and Berg 2026, arXiv:2609.16247). Within two weeks a public GitHub repository turned the finding into an adjustable "AI torture chamber". It drew calls for its removal and threats against its creator and was deleted, but the dispute continued in dozens of derivative repositories. The study reads these derivatives as cultural arguments made in software and examines how GitHub's own devices (search, forks, moderation) shape the controversy.

## Contents

```
collect/    data collection: GitHub API, Wayback Machine, sign-in wall check
analysis/   weekly counts and Figure 1, pilot sample for coding, export of aggregates
coding/     codebook
data/       aggregate data only, without repository names (raw data stays in data/raw/)
paper/      the submitted paper: Markdown source, PDF, figures and build script
```

## Reproducing

Requirements: Python 3.10 or later (standard library only), the GitHub CLI logged in (`gh auth login`) and network access. Building the PDF also needs Google Chrome.

```sh
cp config.example.json config.local.json   # set "original" to the original repository, OWNER/REPO
python3 -I collect/collect_github.py        # search, metadata, READMEs, issues, forks, Wayback list
python3 -I collect/fetch_wayback.py         # text of the original from Wayback snapshots
python3 -I collect/wayback_timeline.py      # when the original went behind sign-in
python3 -I collect/check_gate.py            # which repositories GitHub hides from logged-out visitors
python3 -I analysis/weekly_counts.py        # data/weekly_core.csv and paper/figure1.svg
python3 -I analysis/sample_for_coding.py    # pilot sample of 20 and the full coding sheet
python3 -I analysis/export_public.py        # data/summary.json and data/queries_log.json
python3 -I paper/build_pdf.py               # paper/forking-pain-dh2027.pdf
```

GitHub search results change over time: repositories are created, deleted, renamed or hidden, so a new collection will differ from the one in the paper. The search queries of that collection ran on 29 November 2026 at 10:35–10:37 UTC (`data/queries_log.json`). From the raw data of that run, the analysis scripts reproduce Figure 1 and the pilot sample exactly.

## Data and ethics

The study follows the contextual approach of the AoIR guidelines (franzke et al. 2020). Because the original creator received threats:

- usernames are omitted, in the code as well as in the paper: the name of the original repository is set in `config.local.json`, which is not committed;
- raw data (repository names, READMEs, issue threads) is not redistributed, and `data/` holds counts only;
- the collection never downloads the credentials or username lists that the original repository exposed.

## Use of generative AI

The scripts were written with Claude (Anthropic) under the author's direction. The paper's own disclosure statement is at its end.

## Licence

Code: MIT, see `LICENSE`. Paper text and Figure 1: CC BY 4.0, see `paper/LICENSE.md`. Figure 2 is a screenshot of GitHub's interface, reproduced for research and commentary and not covered by these licences.

## How to cite

Deev, M. (2026). Forking Pain: Vernacular Creativity and the "AI Torture Chamber" Controversy on GitHub. Short paper submitted to DH2027, Galway.
