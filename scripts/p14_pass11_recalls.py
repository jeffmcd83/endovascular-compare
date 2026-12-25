#!/usr/bin/env python3
"""Pass 11: build verified/recalls.json (FDA device recalls matched to guide rows) from openFDA device/recall
(+ device/enforcement for the recall class). Mapping is explicit per Z-number / component, by the model name or
catalog prefix the FDA record itself names. Usage: p14_pass11_recalls.py RAW_RECALL.json RAW_ENFORCEMENT.json OUT.json"""
import json, sys, re, collections
RAW, ENF, OUT = sys.argv[1:4]
R = json.load(open(RAW)); E = json.load(open(ENF))

def ev(n):
    return sorted([x for x in R.values() if x['res_event_number'] == n], key=lambda x: zkey(x['product_res_number']))
def zkey(z):
    m = re.match(r'Z-(\d+)-(\d+)', z); return (int(m.group(2)), int(m.group(1)))
def refs(x):
    d = ' '.join(x['product_description'].split())
    m = re.search(r'(?:Reorder no\.|Reorder number|Catalog no\.|REF)\s*([A-Z]{2,5}-[\w\-]+)', d)
    return m.group(1) if m else ''

M = collections.defaultdict(list)   # product id -> [(z, catalogs)]
def add(pid, z, cat):
    M[pid].append((z, cat))

# --- Cook 2004 Zenith AAA event 29300: component named in each record ---
for x in ev('29300'):
    d = x['product_description']
    if re.search(r'Zenith AAA Converter|Zenith AAA Endovascular Graft Iliac Leg Extensions|Zenith AAA Iliac leg graft', d):
        add('cook-zenith-aaa-legs', x['product_res_number'], refs(x))
# --- Cook 2004 Zenith Flex event 30721 (TFBB main bodies) ---
for x in ev('30721'):
    if 'Zenith Flex AAA' in x['product_description']:
        add('cook-zenith-flex', x['product_res_number'], refs(x))
# --- Cook 2011 Zenith Flex event 58613: main body / main body extension / iliac leg, all named "Zenith Flex AAA" ---
for x in ev('58613'):
    if 'Zenith Flex AAA' in x['product_description']:
        add('cook-zenith-flex', x['product_res_number'], refs(x))

SINGLE = {
 # Medtronic
 'Z-1543-2017': (['mdt-endurant-ii'], 'ETBF bifurcated models (23/25 mm)'),
 'Z-1976-2021': (['mdt-endurant-ii'], 'ETBF3216C145E'),
 'Z-2135-2021': (['mdt-endurant-ii', 'mdt-endurant-ii-aui', 'mdt-endurant-ii-aortic-ext'], 'ETBF3216C166EE; ETUF3214C102EE; ETUF3614C102E; ETCF3636C49EE'),
 'Z-2136-2021': (['mdt-endurant-iis'], 'ESBF3614C103EE; ESBF3214C103E'),
 'Z-0291-2022': (['mdt-endurant-ii', 'mdt-endurant-ii-aui', 'mdt-endurant-ii-aortic-ext'], 'Endurant II ETBF (bifurcated), ETUF (AUI), ETCF/ETTF (cuff) models'),
 'Z-0292-2022': (['mdt-endurant-iis'], 'Endurant IIs ESBF models'),
 'Z-0657-2022': (['mdt-endurant-ii', 'mdt-endurant-iis', 'mdt-endurant-ii-aui', 'mdt-endurant-ii-aortic-ext'], 'Endurant II/IIs ETBF, ESBF, ETUF, ETCF/ETTF models (also original Endurant ENBF/ENCF/ENTF)'),
 'Z-0083-2014': (['mdt-valiant-captivia'], 'VAMF/VAMC models (also Talent Captivia)'),
 'Z-1201-2021': (['mdt-valiant-navion'], 'VNMF/VNMC models'),
 # Gore
 'Z-0995-2020': (['gore-excluder'], 'PXT, PXC, PLC, PLA, PXA, PLL, PXL, RLT, RMT catalog families'),
 'Z-0996-2020': (['gore-ibe'], 'HGB, CEB catalog families'),
 'Z-0048-2018': (['gore-ctag'], 'TGU/TGE serial-numbered devices'),
 'Z-2052-2020': (['gore-ctag'], 'TGM343420J'),
 'Z-0290-2021': (['gore-ctag'], 'TGM/TGMR catalog numbers'),
 'Z-0291-2021': (['gore-ctag'], 'TGM/TGMR catalog numbers'),
 'Z-2672-2026': (['gore-tbe'], 'TSB side branch component catalog numbers'),
 # Cook
 'Z-2099-2017': (['cook-zenith-alpha-thoracic'], 'ZTA-D catalog numbers'),
 'Z-0043-2026': (['cook-zenith-alpha-thoracic'], 'ZTA2-P / ZTA2-PT reference part numbers (Zenith Alpha 2 Thoracic)'),
 'Z-1844-2019': (['cook-zenith-alpha-aaa'], 'ZIMB reference part numbers'),
 'Z-2546-2020': (['cook-zenith-alpha-aaa'], 'Catalog prefix ZIMB'),
 'Z-2964-2020': (['cook-zenith-alpha-aaa'], 'ZIMB reference part numbers (distributed OUS only)'),
 # Endologix
 'Z-1049-2017': (['elx-afx2'], 'BEA models'),
 'Z-0007-2019': (['elx-afx2'], 'BEA models'),
 'Z-2263-2020': (['elx-ovation-ix'], 'TV-AB2080-I/J, TV-AB2380-I/J, TV-AB2680-I/J, TV-AB2980-I/J, TV-AB3480-I/J'),
 # Terumo Aortic / Bolton
 'Z-1689-2023': (['ta-treo'], 'TREO catalog numbers (e.g. 28-S2, 28-L2)'),
 'Z-0611-2027': (['ta-treo'], 'TREO catalog numbers (e.g. 28-B2, 28-L2)'),
 'Z-0612-2027': (['ta-relaypro'], 'RelayPro Thoracic Stent-Graft System'),
 'Z-0613-2027': (['ta-relayplus'], 'Relay Thoracic Stent-Graft with Plus Delivery System'),
 'Z-0997-2023': (['ta-relaypro'], 'REF 28-M4-XX-XXX-XXX'),
 'Z-0998-2023': (['ta-relaypro'], 'REF 28-N4-XX-XXX-XXX'),
 'Z-1383-2024': (['ta-relaypro'], '28-M4 / 28-N4 part numbers'),
 'Z-2160-2026': (['ta-relaypro'], '28-N4 reference numbers'),
 # Endospan
 'Z-0685-2027': (['endospan-nexus'], 'NEXUS Aortic Arch Stent Graft A-B REF numbers'),
 'Z-0686-2027': (['endospan-nexus'], 'NEXUS Aortic Ascending Curved Stent Graft AC- REF numbers'),
 'Z-0687-2027': (['endospan-nexus'], 'NEXUS Aortic Descending Extension DE- REF numbers'),
}
for z, (pids, cat) in SINGLE.items():
    assert z in R, z
    for pid in pids: add(pid, z, cat)

P = {p['id']: p for p in json.load(open('/workspace/endovascular-specs/verified/products.json'))['products']}
out = {}; rows = []
for pid, p in P.items():
    L = []
    for z, cat in sorted(set(M.get(pid, [])), key=lambda t: (R[t[0]]['event_date_initiated'], zkey(t[0])), reverse=True):
        x = R[z]; e = E.get(z, {})
        cls = e.get('classification') or ''
        st = x['recall_status']
        status = f'{cls} · {st}' if cls else st
        L.append([z, x['event_date_initiated'], status, ' '.join(x['reason_for_recall'].split()), cat,
                  f'https://api.fda.gov/device/recall.json?search=product_res_number:"{z}"'])
        rows.append((pid, z, x['event_date_initiated'], status))
    out[p['product']] = L
json.dump(out, open(OUT, 'w'), ensure_ascii=False, indent=1)
zs = {z for _, z, _, _ in rows}
print('entries', len(rows), 'unique Z', len(zs), 'products with recalls', sum(1 for v in out.values() if v))
for pid in P:
    n = len(M.get(pid, []))
    if n: print(f'  {pid}: {n}')
