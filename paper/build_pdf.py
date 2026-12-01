#!/usr/bin/env python3
"""Build the paper PDF: paper/forking-pain.md + figure1.svg -> HTML -> PDF via headless Chrome.

No LaTeX or pandoc needed: a minimal Markdown converter for this one document (headings, bold
and italics, one table, two figures, references with hanging indents), English typographic
quotes, and Chrome's print-to-PDF. Set CHROME to the browser binary if it is not in the default
macOS location.

Run from the repository root:  python3 -I paper/build_pdf.py [file.md]
"""
import html
import os
import re
import subprocess
import sys
from pathlib import Path

D = Path(__file__).resolve().parent
md = (D / (sys.argv[1] if len(sys.argv) > 1 else "forking-pain.md")).read_text(encoding="utf-8")


def smart_quotes(t):
    """Straight quotes -> English typographic quotes."""
    t = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", t)                              # apostrophe inside a word
    t = re.sub(r'(^|[\s(\[/\u2014\u2013*])"', "\\1\u201c", t, flags=re.M)        # opening double
    t = t.replace('"', "\u201d")                                                  # closing double
    t = re.sub(r"(^|[\s(\[/\u2014\u2013*\u201c])'", "\\1\u2018", t, flags=re.M)  # opening single
    return t.replace("'", "\u2019")                                               # closing single


md = smart_quotes(md)
svg = (D / "figure1.svg").read_text(encoding="utf-8")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"(https?://\S+)", r'<a href="\1">\1</a>', s)
    return s

out, blocks, in_refs = [], md.strip().split("\n\n"), False
for b in blocks:
    lines = b.strip().split("\n")
    if b.startswith("# "):
        out.append(f"<h1>{inline(b[2:])}</h1>")
    elif b.startswith("## "):
        t = b[3:].strip(); in_refs = t == "References"
        out.append(f"<h2>{inline(t)}</h2>")
    elif all(l.startswith("|") for l in lines):
        rows = [[c.strip() for c in l.strip("|").split("|")] for l in lines if not re.match(r"^\|[-| ]+\|$", l)]
        th = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
        td = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:])
        out.append(f"<table><thead><tr>{th}</tr></thead><tbody>{td}</tbody></table>")
    elif b.startswith("Figure 1."):
        out.append(f'<figure>{svg}<figcaption>{inline(b)}</figcaption></figure>')
    elif b.startswith("Figure 2."):
        out.append(f'<figure class="shot"><img src="figure2-github-warning.png" alt="GitHub content warning"><figcaption>{inline(b)}</figcaption></figure>')
    elif b.startswith("Table 1."):
        out.append(f'<p class="caption">{inline(b)}</p>')
    elif b.startswith("Mikhail Deev,"):
        out.append(f'<p class="byline">{inline(b)}</p>')
    else:
        out.append(f'<p class="{"ref" if in_refs else ""}">{inline(" ".join(lines))}</p>')

CSS = """
@page { size: A4; margin: 22mm 22mm 20mm 22mm; }
body { font-family: "Times New Roman", Times, serif; font-size: 11pt; line-height: 1.38; color: #111; }
h1 { font-size: 16pt; line-height: 1.2; margin: 0 0 4pt; }
.byline { margin: 0 0 14pt; color: #333; }
h2 { font-size: 12pt; margin: 14pt 0 4pt; }
p { margin: 0 0 6pt; text-align: justify; hyphens: auto; }
p.ref { padding-left: 1.6em; text-indent: -1.6em; text-align: left; font-size: 10pt; margin-bottom: 3pt; }
table { border-collapse: collapse; width: 100%; font-size: 10pt; margin: 2pt 0 8pt; }
th, td { border-top: 0.6pt solid #999; border-bottom: 0.6pt solid #999; padding: 3pt 6pt; text-align: left; vertical-align: top; }
th { font-weight: bold; }
.caption, figcaption { font-size: 10pt; color: #222; margin: 6pt 0 2pt; text-align: left; }
figure { margin: 6pt 0 10pt; break-inside: avoid; }
figure svg { width: 100%; height: auto; }
figure.shot img { width: 52%; display: block; border: 0.6pt solid #999; }
a { color: inherit; text-decoration: none; }
"""
doc = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Forking Pain</title><style>{CSS}</style></head><body>{"".join(out)}</body></html>'
h = D / "forking-pain.html"; h.write_text(doc, encoding="utf-8")
pdf = D / "forking-pain-dh2027.pdf"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                f"--print-to-pdf={pdf}", h.as_uri()], check=True, capture_output=True, timeout=120)
print("saved", pdf)
