#!/usr/bin/env python3
"""Turn a CSV file into a self-contained, printable HTML label sheet."""
import argparse, csv, html, sys
from pathlib import Path

def build(rows, columns, title, page):
    if not rows: raise ValueError("CSV contains no data rows")
    headers=list(rows[0])
    if not headers: raise ValueError("CSV needs a header row")
    cards=[]
    for row in rows:
        bits=[f'<strong>{html.escape(str(row.get(h,"")))}</strong>' if i==0 else f'<span>{html.escape(str(row.get(h,"")))}</span>' for i,h in enumerate(headers)]
        cards.append('<article class="label">'+"".join(bits)+"</article>")
    return f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{html.escape(title)}</title>
<style>
@page {{ size: {page}; margin: 10mm; }}
* {{ box-sizing:border-box }} body {{ margin:0; color:#172033; font:12pt/1.35 Arial,sans-serif }}
.sheet {{ display:grid; grid-template-columns:repeat({columns},1fr); gap:4mm }}
.label {{ min-height:28mm; border:1px dashed #9aa5b5; border-radius:2mm; padding:4mm; overflow-wrap:anywhere; break-inside:avoid }}
.label strong {{ display:block; font-size:14pt; margin-bottom:2mm }} .label span {{ display:block; font-size:10pt; color:#465268 }}
@media screen {{ body {{ background:#e9edf3; padding:18px }} .sheet {{ max-width:900px; margin:auto }} .label {{ background:white }} }}
@media print {{ .label {{ border:1px solid #c5cad2 }} }}
</style><body><main class="sheet">{''.join(cards)}</main></body></html>'''

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file"); p.add_argument("-o","--output",default="labels.html")
    p.add_argument("--columns",type=int,default=3); p.add_argument("--title",default="Labels")
    p.add_argument("--page",choices=["A4","Letter"],default="A4")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        sample=build([{"Name":"<script>","Code":"A-1"}],2,"Test","A4")
        assert "&lt;script&gt;" in sample and "<script>" not in sample
        print("Self-test passed."); return 0
    if not 1<=a.columns<=8: print("columns must be between 1 and 8",file=sys.stderr); return 2
    try:
        with open(a.csv_file,newline="",encoding="utf-8-sig") as f:
            rows=list(csv.DictReader(f))
        if not rows: raise ValueError("CSV has no data rows")
        doc=build(rows,a.columns,a.title,a.page)
        Path(a.output).write_text(doc,encoding="utf-8")
    except (OSError,csv.Error,ValueError) as e:
        print(f"labelpress: {e}",file=sys.stderr); return 2
    print(f"Wrote {len(rows)} labels to {a.output}. Open it and print at 100% scale.")
    return 0

if __name__=="__main__": raise SystemExit(main())
