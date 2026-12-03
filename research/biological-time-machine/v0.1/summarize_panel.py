"""Summarize reference-panel distance results; no demographic inference."""
import csv, json, statistics
from pathlib import Path
m={x["accession"]:x for x in json.loads(Path("manifest.json").read_text())}
rows=list(csv.DictReader(open("distances.csv",newline="")))
groups={}
for r in rows:
    a,b=(r[k].removeprefix("_R_") for k in ("sample_a","sample_b"))
    if a not in m or b not in m: raise ValueError("Unrecognized aligned identifier")
    key=" / ".join(sorted([m[a]["taxon"],m[b]["taxon"]]))
    if r["status"]=="ok": groups.setdefault(key,[]).append(float(r["fraction"]))
out={"scope":"Reference-panel descriptive comparison only; not the 2026 population study or a bottleneck test.", "records":len(m),"pairs_total":len(rows),"pairs_excluded":sum(r["status"]!="ok" for r in rows),"group_distances":{k:dict(pairs=len(v),mean=statistics.mean(v),minimum=min(v),maximum=max(v)) for k,v in groups.items()},"limitations":"Pairwise callable sites may differ; pairs share individuals and are not independent observations. No age bins, molecular-clock estimate or population-size inference."}
Path("panel-summary.json").write_text(json.dumps(out,indent=2)+"\n")
print(json.dumps(out,indent=2))
