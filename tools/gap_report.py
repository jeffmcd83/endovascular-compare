#!/usr/bin/env python3
"""Attribute gap report for verified/products.json.
usage: gap_report.py BEFORE.json AFTER.json OUT_PREFIX
Counts blank cells per product / attribute / category over the attributes that APPLY to each subcategory.
Applicability is a fixed matrix (below); not-applicable slots are never counted as gaps. Non-US products (no FDA PMA / not marketed in the US)
are not counted as missing for FDA approval, catalog prefixes or GUDID (those can't exist); their remaining slots are tagged priority 'non-US'."""
import json,re,sys,csv,collections
B,A,OUT=sys.argv[1:4]
SLOTS=[ # key, label, matcher(kind,regex)
 ('ind','Indication',('top','indication')),
 ('neck_len','Neck / landing-zone length',('an',r'neck_length|landing_zone|landing$|proximal_distal_neck|proximal_fixation|fixation_site_length|proximal_segment_length|_landing')),
 ('neck_dia','Neck / aortic diameter',('an',r'neck_diameter|aortic_diameter|aortic_inner_diameter|proximal_neck_diameter|visceral_aorta|_landing$')),
 ('neck_ang','Neck angulation',('an',r'angulation')),
 ('iliac','Iliac / access anatomy',('an',r'iliac|access')),
 ('dia','Diameters (sizes)',('sz',r'diameter')),
 ('len','Lengths (sizes)',('sz',r'length')),
 ('fr','Sheath / delivery profile (Fr)',('sz',r'fr$|_fr_|delivery|introducer|sheath|catheter_gauge|fr\b')),
 ('fix','Fixation',('top','fixation')),
 ('mat','Materials',('top','materials')),
 ('mri','MRI status',('top','mri_status')),
 ('appr','FDA approval (PMA)',('top','approvals')),
 ('pfx','Catalog prefixes',('top','catalog_prefixes')),
 ('gudid','GUDID record',('top','gudid')),
]
CORE=['ind','neck_len','neck_dia','neck_ang','dia','len','fr','fix','mat','mri','appr']
# applicability by guide category (see ST.C in app/status.py)
ALL=['ind','dia','len','mat','mri','appr','pfx','gudid']
APP={
 'AAA main body':ALL+['neck_len','neck_dia','neck_ang','iliac','fr','fix'],
 'Iliac limbs & extensions':ALL+['iliac','fr'],
 'Aortic cuffs':ALL+['neck_len','neck_dia','neck_ang','fr','fix'],
 'Thoracic (TEVAR)':ALL+['neck_len','neck_dia','fr','fix'],
 'Iliac branch':ALL+['iliac','fr','fix'],
 'Branched (arch & TAAA)':ALL+['neck_len','neck_dia','fr','fix'],
 'Fenestrated':ALL+['neck_len','neck_dia','neck_ang','iliac','fr','fix'],
 'Open hybrid arch & AMDS':ALL,
}
NA_NOTE={'neck_len':'iliac limbs/extensions & open hybrid devices have no aortic neck','neck_ang':'angulation limits are not stated for thoracic, branched, iliac-branch, limb or hybrid devices','iliac':'iliac anatomy is not a limit for thoracic/branched/cuff/hybrid devices','fix':'limbs, extensions and open-surgery hybrids are not fixation-defined','fr':'open surgical hybrid devices have no endovascular delivery profile','neck_dia':'limbs, extensions and iliac branch devices have no aortic neck'}
sys.path.insert(0,'/workspace/endovascular-specs/app'); import status as ST
def filled(v): return v not in (None,'',[],{})
def slot_val(p,spec):
    kind,rx=spec
    if kind=='top': return filled(p.get(rx))
    d=p.get('anatomy' if kind=='an' else 'sizes') or {}
    return any(filled(v) and re.search(rx,k) for k,v in d.items())
def us(p):
    m=' '.join(p.get('markets') or []).lower(); st=(ST.S.get(p['id']) or '').lower()
    return bool((p.get('approvals') or {}).get('fda_pma')) or (m.startswith('us') and 'no us' not in m and 'outside' not in m)
def analyse(path):
    P=json.load(open(path))['products'];R=[]
    for p in P:
        cat=ST.CAT[p['id']];isus=us(p)
        for k,lab,spec in SLOTS:
            ap=k in APP[cat]
            if ap and not isus and k in('appr','pfx','gudid'): ap=False
            R.append(dict(id=p['id'],product=p['product'],vendor=p['vendor'],category=cat,us='US' if isus else 'non-US',slot=k,label=lab,applies=ap,filled=slot_val(p,spec)))
    return R
RB,RA=analyse(B),analyse(A)
def tot(R,f=lambda r:True):
    L=[r for r in R if r['applies'] and f(r)];return len(L),sum(not r['filled'] for r in L)
def pct(a,b): return f"{100*(a-b)/a:.1f}%" if a else '-'
o=[]
w=o.append
w('# Endovascular Grafts — attribute gap report\n')
w(f'Generated 2026-12-07 from `products.json` (before: pass 06 data; after: pass 07 preview). Released root v1.2 data = pass 06 data.\n')
w('**How to read this.** Each product is checked against the attribute slots that *apply to its subcategory* (matrix below). A slot is "filled" if any verified value exists for it (e.g. neck angulation counts any of `neck_angulation_max_deg`, `infrarenal_angulation…`). A blank means *not verified from an official source naming that exact model* — never an inferred value. Non-US products are not counted as gaps for FDA approval, catalog prefixes or GUDID (they cannot exist for them). Slots that do not apply (e.g. neck angulation on an iliac limb) are not counted.\n')
nb,gb=tot(RB);na,ga=tot(RA)
w('## 1. Overall\n');w('| | Applicable cells | Blank | Filled | Fill rate |');w('|---|---|---|---|---|')
w(f'| Before (pass 06) | {nb} | {gb} | {nb-gb} | {pct(nb,gb)} |');w(f'| After (pass 07) | {na} | {ga} | {na-ga} | {pct(na,ga)} |')
for lab,f in [('US-marketed',lambda r:r['us']=='US'),('non-US',lambda r:r['us']=='non-US')]:
    xb,yb=tot(RB,f);xa,ya=tot(RA,f);w(f'| {lab}: before → after blanks | {xb} → {xa} | {yb} → {ya} | | {pct(xb,yb)} → {pct(xa,ya)} |')
w('\n## 2. By category\n');w('| Category | Products | Applicable cells | Blank before | Blank after | Fill rate before → after |');w('|---|---|---|---|---|---|')
cats=list(APP)
for c in cats:
    xb,yb=tot(RB,lambda r:r['category']==c);xa,ya=tot(RA,lambda r:r['category']==c);n=len({r['id'] for r in RA if r['category']==c})
    w(f'| {c} | {n} | {xa} | {yb} | {ya} | {pct(xb,yb)} → {pct(xa,ya)} |')
w('\n## 3. By attribute (applicable products only)\n');w('| Attribute | Applicable products | Blank before | Blank after | Not applicable to |');w('|---|---|---|---|---|')
for k,lab,_ in SLOTS:
    xb,yb=tot(RB,lambda r:r['slot']==k);xa,ya=tot(RA,lambda r:r['slot']==k)
    na_c=[c for c in cats if k not in APP[c]]
    w(f'| {lab} | {xa} | {yb} | {ya} | {", ".join(na_c) if na_c else "—"} |')
w('\n## 4. Attribute × category blanks (after → applicable products)\n')
w('| Attribute | '+' | '.join(cats)+' |');w('|---|'+'---|'*len(cats))
for k,lab,_ in SLOTS:
    row=[]
    for c in cats:
        if k not in APP[c]: row.append('n/a');continue
        x,y=tot(RA,lambda r:r['slot']==k and r['category']==c);row.append(f'{y}/{x}' if x else '—')
    w(f'| {lab} | '+' | '.join(row)+' |')
w('\n(Cell = blank / applicable products. `n/a` = attribute does not apply to that subcategory. Non-US products are excluded from approval / prefix / GUDID counts.)\n')
w('## 5. By product (blank applicable slots, after)\n');w('| Product | Category | Market | Applicable | Blank before | Blank after | Still blank |');w('|---|---|---|---|---|---|---|')
ids=[]; [ids.append(r['id']) for r in RA if r['id'] not in ids]
rows=[]
for i in ids:
    a=[r for r in RA if r['id']==i and r['applies']];b=[r for r in RB if r['id']==i and r['applies']]
    rows.append((sum(not r['filled'] for r in a),i,a,b))
for nb_,i,a,b in sorted(rows,key=lambda t:(-t[0],t[1])):
    p=a[0];w(f"| {p['product']} | {p['category']} | {p['us']} | {len(a)} | {sum(not r['filled'] for r in b)} | {nb_} | {', '.join(r['label'] for r in a if not r['filled']) or '—'} |")
w('\n## 6. Applicability matrix used\n');w('| Attribute | '+' | '.join(cats)+' |');w('|---|'+'---|'*len(cats))
for k,lab,_ in SLOTS: w(f'| {lab} | '+' | '.join('✓' if k in APP[c] else '—' for c in cats)+' |')
w('\nWhy "—": '+'; '.join(f'**{dict((s[0],s[1]) for s in SLOTS)[k]}**: {v}' for k,v in NA_NOTE.items())+'.\n')
open(OUT+'.md','w').write('\n'.join(o))
with open(OUT+'.csv','w',newline='') as f:
    cw=csv.writer(f);cw.writerow(['product_id','product','vendor','category','market','attribute','applies','blank_before','blank_after'])
    bb={(r['id'],r['slot']):r for r in RB}
    for r in RA: cw.writerow([r['id'],r['product'],r['vendor'],r['category'],r['us'],r['label'],'yes' if r['applies'] else 'no',('' if not r['applies'] else ('blank' if not bb[(r['id'],r['slot'])]['filled'] else 'filled')),('' if not r['applies'] else ('blank' if not r['filled'] else 'filled'))])
print('before',nb,gb,'after',na,ga)
