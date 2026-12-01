#!/usr/bin/env python3
"""Audit BibTeX keys, required fields and cross-references."""
import argparse,json,re,sys
from pathlib import Path
REQUIRED={"article":{"author","title","journal","year"},"book":{"title","publisher","year"},"inproceedings":{"author","title","booktitle","year"},"misc":{"title"},"phdthesis":{"author","title","school","year"},"techreport":{"author","title","institution","year"}}
def entries(text):
 out=[];i=0
 while True:
  at=text.find("@",i)
  if at<0:break
  m=re.match(r"@([A-Za-z]+)\s*([({])",text[at:])
  if not m:i=at+1;continue
  kind=m.group(1).lower();op=m.group(2);cl="}" if op=="{" else ")";start=at+m.end();depth=1;quote=False;j=start
  while j<len(text) and depth:
   ch=text[j]
   if ch=='"' and (j==0 or text[j-1]!="\\"):quote=not quote
   if not quote:
    if ch==op:depth+=1
    elif ch==cl:depth-=1
   j+=1
  if depth:raise ValueError(f"Unclosed @{kind} at line {text.count(chr(10),0,at)+1}")
  body=text[start:j-1];comma=body.find(",")
  if comma<0:raise ValueError("Missing citation key")
  key=body[:comma].strip();fields={}
  for fm in re.finditer(r"([A-Za-z][A-Za-z0-9_-]*)\s*=\s*(\{[^}]*\}|\"[^\"]*\"|[^,]+)",body[comma+1:]):
   fields[fm.group(1).lower()]=fm.group(2).strip()
  out.append({"type":kind,"key":key,"fields":fields,"line":text.count("\n",0,at)+1})
  i=j
 return out
def audit(text):
 es=entries(text);issues=[];seen=set();keys={e["key"].casefold() for e in es}
 for e in es:
  k=e["key"].casefold()
  if k in seen:issues.append({"level":"error","code":"duplicate-key","key":e["key"],"line":e["line"]})
  seen.add(k)
  for f in sorted(REQUIRED.get(e["type"],set())-set(e["fields"])):
   issues.append({"level":"warning","code":"missing-field","key":e["key"],"field":f,"line":e["line"]})
  cr=e["fields"].get("crossref","").strip("{}\" ")
  if cr and cr.casefold() not in keys:issues.append({"level":"error","code":"broken-crossref","key":e["key"],"target":cr,"line":e["line"]})
 return {"entries":len(es),"issues":issues,"errors":sum(x["level"]=="error" for x in issues)}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("file");ap.add_argument("--json",action="store_true");a=ap.parse_args()
 try:r=audit(Path(a.file).read_text(encoding="utf-8"))
 except (OSError,UnicodeError,ValueError) as e:print(f"bibtex-audit: {e}",file=sys.stderr);return 2
 if a.json:print(json.dumps(r,indent=2))
 else:
  print("Entries:",r["entries"])
  for x in r["issues"]:print(f"{x['level'].upper()} {x['code']} line {x['line']}: {x.get('key','')} {x.get('field',x.get('target',''))}")
 return 1 if r["errors"] else 0
if __name__=="__main__":raise SystemExit(main())
