import json,re,os,collections
exec(open('scripts/p0_sources.py').read().split('\ndef add')[0])
d=json.load(open('products.json'))
txt=json.dumps(d['products'])
urls=collections.Counter(re.findall(r'https?://[^"\s]+',txt))
L=["# Sources — Endovascular Grafts dataset (Phase 1)","",f"Built {d.get('built')}. Every non-null product field carries its own source URL in products.json. Only official sources were used: FDA PMA database / SSEDs (accessdata.fda.gov), FDA GUDID via openFDA (api.fda.gov/device/udi), openFDA PMA API, and manufacturer pages/IFUs. No third-party mirrors, pricing or contract terms.","",
"## Source registry (products.json)","","| id | title | url | fields citing |","|---|---|---|---|"]
for k,v in SRC.items():
    L.append(f"| `{k}` | {v['title']} | {v['url']} | {urls.get(v['url'],0)} |")
extra=[u for u in urls if u not in {v['url'] for v in SRC.values()}]
if extra:
    L+=["","Other URLs cited directly:",""]+[f"- {u} ({urls[u]})" for u in sorted(extra)]
ss=sorted(f[:-4] for f in os.listdir('raw/ssed') if f.endswith('.pdf'))
L+=["","## SSEDs downloaded (raw/ssed/)","",", ".join(ss),"",
"## Method notes","",
"- GUDID: openFDA `device/udi.json` queried by exact brand_name; fields used: mri_safety, device_sizes, catalog_number, commercial_distribution_status. Raw responses in raw/udi/.",
"- PMA numbers/decision dates: openFDA `device/pma.json` by product code (MIH, PFV, QZK, SDZ), raw/pma_*.json, cross-checked against the PMA database page.",
"- Symbol check: the PDF text layer dropped the ≥/≤ symbols in the ZFEN (P020018S040) and TAMBE (P230023) SSED indications. Those pages were rendered to images and read visually: ZFEN neck ≥4 mm, diameter ≥19 and ≤31 mm, angles <45°; TAMBE neck angle ≤60°, branch seal ≥15 mm, visceral aorta ≥20 mm.",
"- Exact-model rule: Zenith Flex was not given Zenith AAA (P020018) SSED facts, and Ovation iX was not given original Ovation facts, because those SSEDs name a different model.",
"- Cook catalog numbers encode sizes; they were not decoded (that would be inference).","",
"## Blocked / failed sources","",
"- medtronic.com via curl returned a stub page; WebFetch was used instead.",
"- The Medtronic Valiant Captivia product URL first returned 404; the current URL was found by search.",
"- No GUDID records for Cordis INCRAFT (the search URL is recorded as the source for its status).",
"- C3 and AFX2 approval supplements not identified (first records are 30-day notices).",
"- CE-mark data not researched; CE fields are null.","",
"## pieces_per_case.json","","PubMed: 18572352 (VALOR), 22832267 (VALOR II), 28527926 (Relay US pivotal), 21111560 (RESTORE), 24161724 (Varu hybrid-room EVAR). FDA SSED pivotal figures listed separately: P200030, P200030S014, P100040S036, P110038.","",
"## codes.json (CMS official files)","",
"- ICD-10-CM FY2027: https://www.cms.gov/files/zip/2027-code-descriptions-tabular-order.zip",
"- ICD-10-PCS FY2027: https://www.cms.gov/files/zip/2027-icd-10-pcs-order-file-long-abbreviated-titles.zip",
"- MS-DRG v44 definitions manual (FY2027 final rule): https://www.cms.gov/files/zip/fy2027-fr-icd10-ms-drg-definitions-manual-files-v44.zip",
"- CPT codes and short descriptors: CMS PFS RVU27A https://www.cms.gov/files/zip/rvu27a-updated-11-24-2026.zip (CY2026 RVU26D was used for comparison)."]
open('sources.md','w').write("\n".join(L)+"\n")
print(len(SRC),sum(urls.values()),len(extra))
