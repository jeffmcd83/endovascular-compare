import collections
CORE=["indication","anatomy","sizes","fixation","materials","mri_status","approvals","catalog_prefixes","gudid","us_commercial_status"]
def filled(v): return v not in (None,{},[],"")
for p in P:
    for f in CORE:
        if filled(p.get(f)) and f not in p["sources"]: raise SystemExit(f"{p['id']}: {f} has value but no source")
    for f,ids in p["sources"].items():
        for i in ids: assert i in SRC,(p["id"],i)
    p["sources"]={f:[{"id":i,**SRC[i]} for i in ids] for f,ids in p["sources"].items()}
KEY=["indication","anatomy","sizes","fixation","materials","mri_status","approvals"]
fill={f:sum(filled(p.get(f)) for p in P) for f in KEY}
out={"built":datetime.date.today().isoformat(),"scope":"EVAR/TEVAR stent grafts + complex aortic (iliac branch, branched, fenestrated, arch) — US and major markets",
     "rules":"Official sources naming the exact model only (FDA PMA DB/SSED on accessdata.fda.gov, AccessGUDID via openFDA, manufacturer site/IFU). Absent/null = not verified. No pricing/contract terms.",
     "key_fields":KEY,"fill_rate":{f:f"{fill[f]}/{len(P)}" for f in KEY},"fill_rate_overall_pct":round(100*sum(fill.values())/(len(KEY)*len(P)),1),"products":P}
json.dump(out,open("/workspace/endovascular-compare-data/products.json","w"),indent=1,ensure_ascii=False)
print(len(P),"products; fill",out["fill_rate"],out["fill_rate_overall_pct"],"%")
print(collections.Counter(p["vendor"] for p in P))
print(collections.Counter(p["subcategory"].split(" (")[0] for p in P))
print(collections.Counter(p["category"] for p in P))
