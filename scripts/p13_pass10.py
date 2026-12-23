#!/usr/bin/env python3
"""Pass 10 fill patch (feature branch preview-pass10 only): US commercially available devices only.
Sources: shared library jeffmcd83/cardio-sources (endovascular/), Cook Medical official IFU portal
(ifu.cookmedical.com), FDA labeling (accessdata.fda.gov/cdrh_docs), openFDA GUDID (api.fda.gov/device/udi).
Every value comes from a US official source naming the exact model. Idempotent.
Usage: p13_pass10.py [products.json]"""
import json, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'verified/products.json'
D = json.load(open(F)); P = {p['id']: p for p in D['products']}

def S(i, t, u=''): return {'id': i, 'title': t, 'url': u}
def add_src(p, field, s):
    L = p['sources'].setdefault(field, [])
    if s['id'] not in [x['id'] for x in L]: L.append(dict(s))
def put(i, group, vals, srcs):
    p = P[i]
    if group in ('anatomy', 'sizes', 'approvals'):
        p[group].update(vals)
        for s in srcs: add_src(p, group, s)
    else:
        for k, v in vals.items(): p[k] = v
        for k in vals:
            for s in srcs: add_src(p, k, s)

# ---------- sources ----------
COOK_FLEX_IFU = S('cook:ifu-zaaaf-rev5',
    'Cook Medical, Zenith Flex AAA Endovascular Graft with the Z-Trak Introduction System, Suggested Instructions for Use, T_ZAAAF_REV5 (US; IFU covers "main body and iliac legs"), p. 31 Table 10.5.2 Iliac Leg Graft Sizing Guide and Anatomical Requirements',
    'https://ifu.cookmedical.com/data/IFU_PDF/T_ZAAAF_REV5.PDF')
COOK_RENU_IFU = S('cook:ifu-renu-T_RAAAZ_REV3',
    'Cook Medical, Zenith Renu AAA Ancillary Graft with the Z-Trak Introduction System, Instructions for Use, T_RAAAZ_REV3 (US; Federal (U.S.A.) caution), p. 18 sections 1.1 and 2',
    'https://ifu.cookmedical.com/data/IFU_PDF/T_RAAAZ_REV3.PDF')
ELX_AFX2_QRG = S('endologix:afx2-qrg',
    'Endologix, AFX2 System Quick Reference Guide with ActiveSeal, MM2612-ALL Rev 02 (2024, US indications), p. 17 AFX2 System Graft Selection Step 1 "Choose VELA Proximal Endograft"')
ELX_AFX2_SPEC = S('endologix:afx2-spec',
    'Endologix, AFX2 Stent Graft with ActiveSeal Selection Guide / Stent Graft Specifications, MM1111-ALL Rev 04 (2024), p. 1 VELA Suprarenal / Infrarenal Endograft selection tables')
NEXUS_IFU = S('fda:P250033D-ifu',
    'FDA labeling P250033D: Endospan, NEXUS Aortic Arch Stent Graft System Instructions for Use (FDA approval 2026-04-02), pp. 7-8 Tables 3-5 (section 2.2 Device size)',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250033D.pdf')
AORFIX_SSED = S('ssed:P110032',
    'FDA SSED P110032 (Aorfix AAA Flexible Stent Graft System), p. 5 section C Contralateral Socket ("Body lengths: 96mm, 111mm, 128mm, 142mm"; "Body length: 81mm"; "81mm long main body implant")',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110032B.pdf')

def udi(brand, q, extra=''):
    return S('udi:' + brand, f'FDA AccessGUDID (openFDA UDI), brand "{brand}"{extra} (catalog numbers, device descriptions, commercial distribution status), queried 2026-12-23',
             'https://api.fda.gov/device/udi.json?search=' + q)

UDI_ENDURANT = udi('Endurant\u00ae II', 'brand_name.exact:%22Endurant%C2%AE%20II%22&limit=1000',
                   '; records whose version/model number and device description name the component')
UDI_ZENITH = udi('Zenith', 'brand_name.exact:%22Zenith%22&limit=1000',
                 '; records whose device description names AAA Iliac Leg Graft / Iliac Leg Extension / Converter / Iliac Plug')
UDI_OVIX = udi('Ovation iX Abdominal Stent Graft System', 'brand_name.exact:%22Ovation%20iX%20Abdominal%20Stent%20Graft%20System%22&limit=100')
UDI_TREO = udi('TREO Abdominal Stent-Graft System', 'brand_name.exact:%22TREO%20Abdominal%20Stent-Graft%20System%22&limit=1000')
UDI_RPRO = udi('RelayPro Thoracic Stent-Graft System', 'brand_name.exact:%22RelayPro%20Thoracic%20Stent-Graft%20System%22&limit=1000')
UDI_RNBS = udi('RelayPro NBS Thoracic Stent-Graft System', 'brand_name.exact:%22RelayPro%20NBS%20Thoracic%20Stent-Graft%20System%22&limit=1000')
UDI_RPLUS = udi('Relay Plus Thoracic Stent-Graft System', 'brand_name.exact:%22Relay%20Plus%20Thoracic%20Stent-Graft%20System%22&limit=1000')
UDI_THORA = udi('Thoraflex\u2122 Hybrid', 'brand_name:Thoraflex&limit=200')
UDI_AMDS = udi('AMDS Hybrid Prosthesis ("AMDS")', 'brand_name:AMDS&limit=100')

# ---------- Cook Medical ----------
put('cook-zenith-aaa-legs', 'anatomy', {
    'iliac_diameter_mm': '7.5-20 (iliac artery distal fixation site, outer wall to outer wall; length >10 mm) (Zenith Flex AAA Endovascular Graft, main body and iliac legs)'
}, [COOK_FLEX_IFU])
put('cook-zenith-aaa-legs', 'sizes', {
    'iliac_leg_diameter_mm': '8, 10, 12, 14, 16, 18, 20, 22, 24 (Zenith Flex Iliac Leg Graft)',
    'iliac_leg_length_mm': '37, 54, 71, 88, 105, 122 (8-10 mm legs); 39, 56, 73, 90, 107, 124 (12-14 mm legs); 39, 56, 73, 90 (16-24 mm legs) (working length; overall leg length = working length + 22 mm docking stent)',
    'delivery_profile_fr': {'iliac legs 8-10 mm': '14 Fr introducer sheath', 'iliac legs 12-24 mm': '16 Fr introducer sheath'}
}, [COOK_FLEX_IFU])
put('cook-zenith-aaa-legs', 'scalar', {
    'gudid': {'brand': 'Zenith', 'n_di': 70, 'in_commercial_distribution': 70,
              'scope': 'GUDID brand "Zenith" records whose device description names Zenith AAA Iliac Leg Graft (TFLE), Iliac Leg Extension (ESLE), Converter (ESC) or Iliac Plug (ZIP)'}
}, [UDI_ZENITH])

put('cook-zenith-renu', 'anatomy', {
    'neck_length_min_mm': 'Short proximal aortic sealing length (<15 mm) listed among key anatomical elements that may affect success',
    'neck_angulation_max_deg': '<60 relative to the long axis of the aneurysm; <45 relative to the axis of the suprarenal aorta (adequate proximal fixation site)'
}, [COOK_RENU_IFU])
put('cook-zenith-renu', 'scalar', {
    'fixation': 'Suprarenal: bare suprarenal stent at the proximal end with barbs placed at 3 mm increments; Cook-Z stents provide attachment and seal to the landing zones',
    'materials': 'Full-thickness woven polyester fabric sewn to self-expanding stainless steel Cook-Z stents with braided polyester and monofilament polypropylene suture; gold radiopaque markers'
}, [COOK_RENU_IFU])

# ---------- Medtronic (GUDID component records under brand "Endurant II") ----------
for pid, pre, desc, n in [
    ('mdt-endurant-ii-aui', 'ETUF', 'ENDUR II AUI', 10),
    ('mdt-endurant-ii-limb', 'ETLW', 'ENDUR II LIMB', 102),
    ('mdt-endurant-ii-iliac-ext', 'ETEW', 'ENDUR II ILEXT', 10),
    ('mdt-endurant-ii-aortic-ext', 'ETCF/ETTF', 'ENDUR II AOEXT', 20)]:
    put(pid, 'scalar', {'gudid': {'brand': 'Endurant\u00ae II', 'n_di': n,
                                  'in_commercial_distribution': 74 if pre == 'ETLW' else n,
                                  'scope': f'records with version/model {pre} and device description "{desc}"'}}, [UDI_ENDURANT])

# ---------- Endologix ----------
put('elx-vela', 'anatomy', {
    'aortic_diameter_mm': '18-32 (aortic vessel diameter for VELA proximal endograft selection: 18-23 -> 25 mm, 20-26 -> 28 mm, 23-32 -> 34 mm device)'
}, [ELX_AFX2_QRG, ELX_AFX2_SPEC])
put('elx-ovation-ix', 'scalar', {'catalog_prefixes': ['TV-AB']}, [UDI_OVIX])

# ---------- NEXUS / Aorfix ----------
put('endospan-nexus', 'sizes', {
    'diameter_mm': 'Arch Stent Graft: branch 14, 17, 20; descending aorta 32, 36, 40, 44. Ascending Curved Stent Graft: 36, 40, 43. Descending Extension: straight 31, 36, 40, 43; tapered 36x31, 40x36, 43x40',
    'length_mm': 'Arch Stent Graft: branch 20, 30, 40; descending aorta 180. Ascending Curved Stent Graft: 40, 55, 70. Descending Extension: straight 125, 157, 189 (31/36/40 mm) or 132, 166, 200 (43 mm); tapered 125, 157, 189 (36x31, 40x36) or 130, 162, 194 (43x40)'
}, [NEXUS_IFU])
put('lombard-aorfix', 'sizes', {'main_body_length_mm': '81, 96, 111, 128, 142 (main body lengths)'}, [AORFIX_SSED])

# ---------- Terumo Aortic / Artivion identifiers (GUDID) ----------
put('ta-treo', 'scalar', {'catalog_prefixes': ['28-B2', '28-C2', '28-L2', '28-S2']}, [UDI_TREO])
put('ta-relaypro', 'scalar', {'catalog_prefixes': ['28-M4', '28-N4']}, [UDI_RPRO, UDI_RNBS])
put('ta-relayplus', 'scalar', {'catalog_prefixes': ['28-M32', '28-M33', '28-M34']}, [UDI_RPLUS])
put('ta-thoraflex', 'scalar', {
    'catalog_prefixes': ['THA', 'THP'],
    'gudid': {'brand': 'Thoraflex\u2122 Hybrid', 'n_di': 120, 'in_commercial_distribution': 120}
}, [UDI_THORA])
put('art-amds', 'scalar', {
    'catalog_prefixes': ['AMDS'],
    'gudid': {'brand': 'AMDS Hybrid Prosthesis ("AMDS")', 'n_di': 6, 'in_commercial_distribution': 6}
}, [UDI_AMDS])

open(F, 'w').write(json.dumps(D, indent=1, ensure_ascii=False))
print('pass 10 patch applied to', F)
