#!/usr/bin/env python3
"""Pass 08 fill patch (preview branch preview-pass08 only). Sources: Jeff's 2026-12-15 Drive upload,
shared library /workspace/cardio-sources (commit f8b7a58). Every value comes from a US document that
names the exact model; page = PDF page (equals the printed page number in each cited document).
Idempotent. Usage: p11_pass08.py [products.json]"""
import json, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'verified/products.json'
D = json.load(open(F)); P = {p['id']: p for p in D['products']}

def S(i, t, u=''): return {'id': i, 'title': t, 'url': u}
def add_src(p, field, s):
    L = p['sources'].setdefault(field, [])
    if s['id'] not in [x['id'] for x in L]: L.append(dict(s))
def put(i, group, vals, srcs):
    p = P[i]
    if group in ('anatomy', 'sizes'):
        p[group].update(vals)
        for s in srcs: add_src(p, group, s)
    else:
        for k, v in vals.items(): p[k] = v
        for k in vals:
            for s in srcs: add_src(p, k, s)

LIB = 'Jeff Drive upload 2026-12-15, source library cardio-sources'
MDT_AC = S('mdt:ifu-M052195T001-AC', 'Medtronic Endurant II/IIs Stent Graft System, Instructions for Use, M052195T001 AC (2026-06-04), pp. 6-8 (device description, Table 1 materials) [' + LIB + ': endovascular/medtronic/medtronic_endurant-ii-iis_ifu_M052195T001_AC_US.pdf]')
MDT_CAT = S('mdt:catalog-us-2024', 'Medtronic U.S. Aortic product catalog 2024, p. 9 (Endurant II aortic extensions: ETCF 49 mm, ETTF 70 mm covered length) [' + LIB + ': endovascular/medtronic/medtronic_aortic-portfolio_catalog_US_Aortic_Product_Catalog_2024_US.pdf]')
OVX_IFU = S('elx:ifu-ovation-ix-2020', 'TriVascular/Endologix Ovation iX Abdominal Stent Graft System, Instructions for Use, 810-0017-01-01 Rev C (July 2020), pp. 3, 6-7, 24 [' + LIB + ': endovascular/endologix/endologix_ovation-ix_ifu_IFU_PMA_Ovation_iX_AB_SGS_2020_US.pdf]')
ALTO_QRG = S('elx:alto-qrg-MM2534', 'Endologix ALTO Abdominal Stent Graft System Quick Reference Guide MM2534-ALL Rev 01 (2022), pp. 24, 26-29 (US model numbers) [' + LIB + ': endovascular/endologix/endologix_alto_qrg_MM2534-ALL_Rev_01_US.pdf]')
ZFEN_V005 = S('cook:ifu-zfen-v005', 'Cook Zenith Fenestrated AAA Endovascular Graft, Instructions for Use, IFU-FU-V005 (2023-08), p. 33, Tables 10.6.1 and 10.6.2 [' + LIB + ': endovascular/cook/cook_zenith-fenestrated_ifu_IFU-FU-V005_US.pdf]')
ZFEN_V3 = S('cook:ifu-zfen-v3', 'Cook Zenith Fenestrated AAA Endovascular Graft, Instructions for Use, IFU-FU/3 (2012), p. 26, Tables 10.6.1 and 10.6.2 (same length tables) [' + LIB + ': endovascular/cook/cook_zenith-fenestrated_ifu_IFU-FU-3_US.pdf]')

MAT_MDT = 'Nitinol stents sewn to polyester graft fabric with polyester and polyethylene suture; platinum-iridium and platinum radiopaque markers (IFU: all Endurant II/IIs stent graft configurations)'

# ================= Medtronic Endurant II AUI =================
put('mdt-endurant-ii-aui', 'scalar', {
  'fixation': 'Suprarenal: suprarenal stent (not covered with fabric) with anchor pins',
  'materials': MAT_MDT}, [MDT_AC])

# ================= Medtronic Endurant II/IIs limbs =================
put('mdt-endurant-ii-limb', 'anatomy', {'iliac_diameter_mm': '8-25'}, [MDT_AC])
put('mdt-endurant-ii-limb', 'scalar', {'materials': MAT_MDT}, [MDT_AC])

# ================= Medtronic Endurant II iliac extensions =================
put('mdt-endurant-ii-iliac-ext', 'anatomy', {'iliac_diameter_mm': '8-25'}, [MDT_AC])
put('mdt-endurant-ii-iliac-ext', 'scalar', {'materials': MAT_MDT}, [MDT_AC])

# ================= Medtronic Endurant II aortic extensions (cuffs) =================
put('mdt-endurant-ii-aortic-ext', 'anatomy', {'neck_diameter_mm': '19-32 (aortic diameter)'}, [MDT_AC])
put('mdt-endurant-ii-aortic-ext', 'scalar', {
  'fixation': 'Suprarenal: bare proximal suprarenal stent with anchor pins',
  'materials': MAT_MDT}, [MDT_AC])
P['mdt-endurant-ii-aortic-ext']['notes'] = 'ETCF = 49 mm covered length and ETTF = 70 mm covered length (Medtronic U.S. Aortic product catalog 2024, p. 9); no other design difference is stated.'
add_src(P['mdt-endurant-ii-aortic-ext'], 'notes', MDT_CAT)

# ================= Endologix Ovation iX aortic body =================
put('elx-ovation-ix', 'scalar', {'indication':
  'Treatment of patients with abdominal aortic aneurysms having vascular morphology suitable for endovascular repair, including adequate iliac/femoral access, a proximal aortic landing zone with inner wall diameter 16-30 mm at 13 mm below the inferior renal artery and aortic angle <=60 degrees if proximal neck >=10 mm (<=45 degrees if proximal neck <10 mm), and a distal iliac landing zone >=10 mm long with inner wall diameter 8-25 mm.'}, [OVX_IFU])
put('elx-ovation-ix', 'anatomy', {
  'neck_diameter_mm': '16-30 (inner wall, at 13 mm below the inferior renal artery)',
  'neck_angulation_max_deg': '<=60 if proximal neck >=10 mm; <=45 if proximal neck <10 mm',
  'iliac_diameter_mm': '8-25 (inner wall, distal iliac landing zone)',
  'iliac_seal_length_min_mm': 10}, [OVX_IFU])
put('elx-ovation-ix', 'sizes', {'covered_graft_length_mm': '80 (aortic body, all diameters)'}, [OVX_IFU])
put('elx-ovation-ix', 'scalar', {
  'fixation': 'Suprarenal: proximal stent with integral anchors',
  'materials': 'Low-permeability PTFE graft; nitinol proximal stent; liquid polymer fill (sealing rings); device materials listed in contraindications: PTFE, PEG-based polymers, FEP, nitinol'}, [OVX_IFU])
P['elx-ovation-ix']['notes'] = ('Values from the Ovation iX US IFU (2020), which names "Ovation iX". The original Ovation SSED (2012) names "Ovation" and is still not applied. '
  'Minimum neck length is not stated in the Ovation iX IFU, so neck length stays blank.')

# ================= Endologix Ovation iX iliac limbs/extensions =================
put('elx-ovation-ix-iliac', 'anatomy', {
  'iliac_diameter_mm': '8-25 (inner wall, distal iliac landing zone)',
  'iliac_seal_length_min_mm': '10 (distal iliac landing zone)'}, [OVX_IFU])
put('elx-ovation-ix-iliac', 'scalar', {'materials': 'Nitinol stent encapsulated in low-permeability PTFE'}, [OVX_IFU])
put('elx-ovation-ix-iliac', 'scalar', {'catalog_prefixes': ['TV-IL', 'TV-EX']}, [ALTO_QRG])

# ================= Endologix ALTO =================
put('elx-alto', 'sizes', {'labeled_length_mm': '80 (aortic body, all diameters)'}, [ALTO_QRG])

# ================= Cook ZFEN =================
put('cook-zfen', 'sizes', {
  'proximal_body_length_mm': '24-32 mm diameter: 76, 91, 94, 106, 109, 121, 124; 34-36 mm diameter: 84, 99, 114, 129, 107, 122, 137',
  'distal_body_length_mm': '76, 91, 106, 121',
  'distal_body_ipsilateral_limb_length_mm': '28, 45, 62'}, [ZFEN_V005, ZFEN_V3])

# ================= Gore catalog citation fix (printed document number) =================
for p in D['products']:
    for k, v in list(p.items()):
        if isinstance(v, str) and '24VS4003' in v: p[k] = v.replace('24VS4003', '26VS4003-EN03')
    for grp in ('anatomy', 'sizes', 'approvals'):
        d = p.get(grp)
        if isinstance(d, dict):
            for k, v in d.items():
                if isinstance(v, str) and '24VS4003' in v: d[k] = v.replace('24VS4003', '26VS4003-EN03')
    for fld, L in p['sources'].items():
        for s in L:
            if '24VS4003-EN' in s.get('title', ''):
                s['title'] = s['title'].replace('24VS4003-EN', '26VS4003-EN03')

open(F, 'w').write(json.dumps(D, indent=1, ensure_ascii=False))
print('pass 08 patch applied to', F)
