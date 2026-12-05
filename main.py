#!/usr/bin/env python3
"""Create printable HTML label sheets from CSV data."""
import argparse,csv,html,sys
from pathlib import Path
def render(rows,cols,title,page):
 if not rows: raise ValueError("CSV has no data rows")
 heads=list(rows[0])
 if not heads: raise ValueError("CSV needs headers")
 cards=[]
 for row in rows:
  parts=[]
  for i,h in enumerate(heads):
   value=html.escape(str(row.get(h,"")))
   parts.append(f"<strong>{value}</strong>" if i==0 else f"<span>{value}</span>")
  cards.append('<article class="label">'+"".join(parts)+"</article>")
 return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{html.escape(title)}</title><style>
@page{{size:{page};margin:10mm}}*{{box-sizing:border-box}}body{{font:12pt/1.35 Arial,sans-serif;color:#172033}}.sheet{{display:grid;grid-template-columns:repeat({cols},1fr);gap:4mm}}.label{{min-height:28mm;border:1px dashed #98a4b5;border-radius:2mm;padding:4mm;overflow-wrap:anywhere;break-inside:avoid}}strong,span{{display:block}}strong{{font-size:14pt;margin-bottom:2mm}}span{{font-size:10pt;color:#465268}}@media screen{{body{{background:#e9edf3;padding:18px}}.sheet{{max-width:900px;margin:auto}}.label{{background:white}}}}@media print{{.label{{border:1px solid #c5cad2}}}}</style><body><main class="sheet">{''.join(cards)}</main></body></html>'''
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("csv_file",nargs="?"); p.add_argument("-o","--output",default="labels.html"); p.add_argument("--columns",type=int,default=3); p.add_argument("--page",choices=["A4","Letter"],default="A4"); p.add_argument("--title",default="Labels"); p.add_argument("--self-test",action="store_true"); a=p.parse_args()
 if a.self_test:
  z=render([{"Name":"<script>","Code":"A1"}],2,"Test","A4"); assert "&lt;script&gt;" in z and "<script>" not in z; print("Self-test passed"); return 0
 if not a.csv_file or not 1<=a.columns<=8: print("Provide CSV and columns 1..8",file=sys.stderr); return 2
 try:
  with open(a.csv_file,newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
  Path(a.output).write_text(render(rows,a.columns,a.title,a.page),encoding="utf-8")
 except (OSError,csv.Error,ValueError) as e: print(e,file=sys.stderr); return 2
 print(f"Wrote {len(rows)} labels to {a.output}; open it and print at 100% scale."); return 0
if __name__=="__main__": raise SystemExit(main())
