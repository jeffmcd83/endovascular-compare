#!/usr/bin/env python3
"""Pass 12 data patch (Jeff t32u, 2026-12-25: answers to the 17 blank questions), independently verified.
Staged on preview-pass12 only. Idempotent. Usage: p15_pass12.py [products.json]"""
import json, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'verified/products.json'
D = json.load(open(F)); P = {p['id']: p for p in D['products']}
def S(i, t, u=''): return {'id': i, 'title': t, 'url': u}
def add_src(p, field, s):
    L = p['sources'].setdefault(field, [])
    if s['id'] not in [x['id'] for x in L]: L.append(dict(s))

# ---- Endologix Vela (items 1-3, 5). Item 4 materials held back. ----
QRG = S('endologix:afx2-qrg',
    'Endologix, AFX2 System Quick Reference Guide with ActiveSeal, MM2612-ALL Rev 02 (2024): p. 2 "Indications for Use - US" for the AFX2 Endovascular AAA System; p. 4 AFX2 System Components (VELA Suprarenal Endograft, VELA Infrarenal Endograft); p. 5 materials required (VELA suprarenal AXX-XX/CXX-O20-V, VELA infrarenal AXX-XX/CXX-V); p. 22 AFX2 System Model Numbers (VELA)',
    'https://endologix.com/wp-content/uploads/2024/05/MM2612-ALL-Rev-02.pdf')
SPEC = S('endologix:afx2-spec',
    'Endologix, AFX2 Stent Graft with ActiveSeal Selection Guide / Stent Graft Specifications, MM1111-ALL Rev 04 (2024), p. 2 VELA Suprarenal / Infrarenal Endograft model numbers; p. 3 US indications for use',
    'https://endologix.com/wp-content/uploads/2024/05/AFX2-Specification-Sheet-MM1111-ALL-Rev-04.pdf')
UDI_VELA = S('udi:Vela Proximal Endograft System',
    'FDA AccessGUDID (openFDA UDI), brand "Vela Proximal Endograft System": 20 version/model numbers A22-, A25-, A28-, A31-, A34- ... with trailing " V", all In Commercial Distribution (queried 2026-12-25)',
    'https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Vela%20Proximal%20Endograft%20System%22&limit=100')
p = P['elx-vela']
p['indication'] = ('No standalone Vela indication found. Covered under the parent AFX2 Endovascular AAA System US indications for use '
  '(Endologix AFX2 Quick Reference Guide MM2612-ALL Rev 02, p. 2 "Indications for Use - US"; VELA suprarenal and infrarenal endografts are listed as AFX2 System Components on p. 4): '
  '"The AFX2 Endovascular AAA System is indicated for endovascular treatment in patients with AAA using a surgical vascular access technique or a bilateral percutaneous technique. '
  'The devices are indicated for patients with suitable aneurysm morphology for endovascular repair", including a non-aneurysmal aortic neck between the renal arteries and the aneurysm '
  'with a length of >= 15 mm, a diameter of >= 18 mm and <= 32 mm, and a neck angle of <= 60 degrees to the body of the aneurysm; '
  '"Extension stent grafts must have the ability to overlap the bifurcated stent graft by at least 30 to 40mm proximally and at least 15 to 20mm distally".')
p['anatomy']['neck_length_min_mm'] = '>= 15 (parent AFX2 Endovascular AAA System US indications: non-aneurysmal aortic neck between the renal arteries and the aneurysm with a length of >= 15 mm; no standalone Vela value)'
p['anatomy']['neck_angulation_max_deg'] = '<= 60 to the body of the aneurysm (parent AFX2 Endovascular AAA System US indications; no standalone Vela value)'
p['catalog_prefixes'] = ['A22-... V', 'A25-... V', 'A28-... V', 'A31-... V', 'A34-... V']
for f in ('indication', 'anatomy'):
    add_src(p, f, QRG); add_src(p, f, SPEC)
add_src(p, 'catalog_prefixes', UDI_VELA); add_src(p, 'catalog_prefixes', QRG); add_src(p, 'catalog_prefixes', SPEC)

# ---- Endologix Ovation iX iliac limbs (item 6) ----
ALTO = S('fda:P120006S031C-ifu',
    'FDA PMA P120006/S031 labeling: Alto Abdominal Stent Graft System Instructions for Use, p. 4 section 1 Device Description (system includes Ovation iX Iliac Limb and Ovation iX Iliac Extension Stent Grafts); pp. 13-14 section 2 Indications for Use',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf12/P120006S031C.pdf')
OVACU = S('endologix:ovation-acu-2025',
    'Endologix, Ovation Platform / Alto Abdominal Stent Graft System, 2025 Annual Clinical Update (October 2025): "The Alto System represents the latest iteration of the Ovation platform and is the only iteration currently manufactured/commercialized by Endologix LLC"; Alto Abdominal Stent Graft System "(Alto Aortic Body Stent Graft, Ovation iX Iliac Limb/Extension Stent Grafts, CustomSeal Kit and Autoinjector 2)"',
    'https://endologix.com/wp-content/uploads/2026/02/2025_Ovation_Annual_Clinical_Update_FDA-Response-1-8-2026-CLEAN.pdf')
p = P['elx-ovation-ix-iliac']
p['indication'] = ('No standalone indication for the Ovation iX iliac limbs/extensions found. Covered under the Alto Abdominal Stent Graft System US IFU (FDA P120006/S031C): '
  'section 1 Device Description (p. 4) lists "Ovation iX Iliac Limb Stent Grafts and delivery catheters" and "Ovation iX Iliac Extension Stent Grafts and delivery catheters (as required)" as Alto system components. '
  'Section 2 Indications for Use (pp. 13-14): "The Alto Abdominal Stent Graft System is indicated for treatment of patients with infrarenal abdominal aortic aneurysms having the vascular morphology suitable for endovascular repair with the device", including '
  'a proximal aortic landing zone for the sealing ring 7 mm below the inferior renal artery; an aortic sealing zone comprised of healthy aorta (lack of significant thrombus > 8 mm in thickness; lack of significant calcification; conicity < 10%; inner wall diameter of no less than 16 mm and no greater than 30 mm; aortic angle <= 60 degrees); '
  'and a distal iliac landing zone with a length of at least 10 mm and an inner wall diameter of no less than 8 mm and no greater than 25 mm. '
  'Endologix October 2025 Annual Clinical Update: Alto is the only Ovation platform iteration currently manufactured/commercialized, and the Alto system includes the Ovation iX Iliac Limb/Extension Stent Grafts.')
add_src(p, 'indication', ALTO); add_src(p, 'indication', OVACU)

# ---- Medtronic Endurant II/IIs limbs and extensions (items 7-11) ----
MDT = S('mdt:ifu-M052195T001-AC',
    'Medtronic, Endurant II/Endurant IIs Stent Graft System Instructions for Use, M052195T001 Rev AC (US): p. 8 sections 1.1.3 Limb configuration, 1.1.4 Iliac extension configuration, 1.1.5 Aortic extension configuration; p. 10 section 2 Indications for use',
    '')
SYS = ('"The Endurant II/IIs stent graft system is indicated for use in patients with the following characteristics": adequate iliac or femoral access; proximal neck length >= 10 mm, '
  'or >= 4 mm and < 10 mm when used in conjunction with the Heli-FX EndoAnchor system (bifurcated stent graft only); infrarenal neck angulation <= 60 degrees; aortic neck diameters 19 to 32 mm; '
  'distal fixation length >= 15 mm; iliac diameters 8 to 25 mm; morphology suitable for aneurysm repair.')
p = P['mdt-endurant-ii-limb']
p['indication'] = ('No standalone indication for the limb configuration. Covered under the Endurant II/IIs stent graft system US IFU (M052195T001 Rev AC): section 1.1.3 Limb configuration (p. 8) describes the limb as a modular component '
  'whose proximal end deploys within the legs of the bifurcated configuration (or the distal end of the AUI configuration) and whose distal end deploys into the iliac artery. Section 2 Indications for use (p. 10) gives the indications for the bifurcated and AUI stent grafts, then states ' + SYS)
add_src(p, 'indication', MDT)
p = P['mdt-endurant-ii-iliac-ext']
p['indication'] = ('No standalone indication for the iliac extension configuration. Covered under the Endurant II/IIs stent graft system US IFU (M052195T001 Rev AC): section 1.1.4 Iliac extension configuration (p. 8): '
  '"An iliac extension configuration is available if additional distal stent graft length is needed." Section 2 Indications for use (p. 10) gives the indications for the bifurcated and AUI stent grafts, then states ' + SYS)
add_src(p, 'indication', MDT)
p = P['mdt-endurant-ii-aortic-ext']
p['indication'] = ('No standalone indication for the aortic extension configuration. Covered under the Endurant II/IIs stent graft system US IFU (M052195T001 Rev AC): section 1.1.5 Aortic extension configuration (p. 8): '
  '"An aortic extension configuration is available if additional proximal stent graft length is needed." Section 2 Indications for use (p. 10) gives the indications for the bifurcated and AUI stent grafts, then states ' + SYS)
p['anatomy']['neck_length_min_mm'] = 'No standalone value. Parent Endurant II/IIs system indication (IFU section 2, p. 10): proximal neck length >= 10 mm; or >= 4 mm and < 10 mm when used in conjunction with the Heli-FX EndoAnchor system (bifurcated stent graft only)'
p['anatomy']['neck_angulation_max_deg'] = 'No standalone value. Parent Endurant II/IIs system indication (IFU section 2, p. 10): infrarenal neck angulation <= 60 degrees'
for f in ('indication', 'anatomy'): add_src(p, f, MDT)

# ---- Gore CTAG (item 12), adjusted wording ----
CTAG_SSED = S('ssed:P040043S051',
    'FDA SSED P040043/S051 (Conformable GORE TAG Thoracic Endoprosthesis), p. 3 device description: self expanding endoprosthesis; ePTFE/FEP graft supported by a nitinol wire frame; "The proximal end of the endoprosthesis (stent graft) consists of exposed stent apices called partially uncovered stents, while the distal end of the stent is in line with the graft material."',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf4/P040043S051B.pdf')
CTAG_PAGE = S('gore:ctag-page',
    'Gore Medical product page, Conformable GORE TAG Thoracic Endoprosthesis: "Patient Fit: Engineered to perform in 6 - 33% oversizing conditions allowing physicians to choose radial force to fit patient anatomy"',
    'https://www.goremedical.com/products/conformable-tag-thoracic-endoprosthesis')
p = P['gore-ctag']
p['fixation'] = ('Self-expanding endoprosthesis; nitinol wire frame supporting an ePTFE/FEP graft. Proximal end consists of exposed stent apices called partially uncovered stents; distal end of the stent is in line with the graft material (FDA SSED P040043/S051, p. 3). '
  'Gore product page: "Engineered to perform in 6 - 33% oversizing conditions allowing physicians to choose radial force to fit patient anatomy."')
add_src(p, 'fixation', CTAG_SSED); add_src(p, 'fixation', CTAG_PAGE)

# ---- Gore TBE (item 13), adjusted wording ----
TBE = S('fda:P210032S015D-ifu',
    'FDA PMA P210032/S015 labeling: GORE TAG Thoracic Branch Endoprosthesis Instructions for Use (2025), p. 4 device description: internal portal "allowing for seal and fixation of the SB Component"; Aortic Component leading end partially uncovered stent apices, trailing end in line with graft material; Aortic Extender leading and trailing ends partially uncovered stent apices; SB Component three flared stent apices; "Appropriate oversizing is built into recommended sizes."',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf21/P210032S015D.pdf')
p = P['gore-tbe']
p['fixation'] = ('Aortic Component: incorporates an internal portal that opens to the outer device surface, "allowing for seal and fixation of the SB Component"; leading end consists of partially uncovered stent apices, trailing end of the stent is in line with the graft material. '
  'Aortic Extender: both the leading and trailing ends consist of partially uncovered stent apices. '
  'SB Component: three flared stent apices that protrude slightly from the underlying graft material. '
  '"Appropriate oversizing is built into recommended sizes." (GORE TAG TBE US IFU, FDA P210032/S015D, p. 4)')
add_src(p, 'fixation', TBE)

# ---- Cook ZBIS (item 16), adjusted wording ----
ZBIS = S('cook:ifu-ibu-v005',
    'Cook Medical, Zenith Iliac Branch Instructions for Use, IFU-IBU-V005 (US), p. 6 section 1.2.1 Graft: fully stented to provide stability and the expansile force necessary to open the lumen; Cook Z-stents provide the necessary seal; p. 7: "the fully deployed graft imparts an outward radial force upon the lumen of the vessel"',
    'https://ifu.cookmedical.com/data/IFU_PDF/IFU-IBU-V005.PDF')
ZBIS_FDA = S('fda:P020018S064D-ifu',
    'FDA PMA P020018/S064 labeling: Zenith Iliac Branch Instructions for Use IFU-IBU-V004, p. 7 section 1.2.1 Graft; p. 9 outward radial force',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020018S064D.pdf')
p = P['cook-zbis']
p['fixation'] = ('Woven polyester fabric sewn to self-expanding stainless steel and nitinol Cook Z-stents; "The graft is fully stented to provide stability and the expansile force necessary to open the lumen of the graft during deployment." '
  '"Additionally, the Cook Z-stents provide the necessary seal of the graft to the vessel wall." "Post deployment, the fully deployed graft imparts an outward radial force upon the lumen of the vessel, establishing patency in the stented region." '
  '(Cook US IFU IFU-IBU-V005, pp. 6-7)')
add_src(p, 'fixation', ZBIS); add_src(p, 'fixation', ZBIS_FDA)

# ---- Cordis INCRAFT (items 14-15): keep row ----
PMA_INC = S('pma:P150002-withdrawal',
    'FDA PMA database record P150002 (INCRAFT AAA Stent Graft System, Cordis US Corporation): Decision Date 11/27/2018; Withdrawal Date 10/16/2025',
    'https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P150002')
UDI_INC = S('udi:search:incraft',
    'openFDA UDI (GUDID) search "incraft": no matches found (queried 2026-12-25)',
    'https://api.fda.gov/device/udi.json?search=brand_name:incraft&limit=10')
INC_IFU = S('fda:P150002C-ifu',
    'FDA PMA P150002 labeling: INCRAFT AAA Stent Graft System Instructions for Use, Version 2, Nov. 27, 2018, p. 59 Table 24 (Aortic Bifurcate product codes AB2298US-AB3498US); p. 60 Table 25 (Iliac Limb and Limb Extension product codes IL1008US-IL2414US)',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf15/P150002C.pdf')
p = P['cordis-incraft']
p['us_commercial_status'] = 'FDA PMA P150002 withdrawn October 16, 2025 (FDA PMA database; original approval November 27, 2018); no GUDID records found'
p['markets'] = ['US (PMA withdrawn 2025-10-16)']
p['catalog_prefixes'] = ['AB (legacy, PMA withdrawn)', 'IL (legacy, PMA withdrawn)']
add_src(p, 'us_commercial_status', PMA_INC); add_src(p, 'us_commercial_status', UDI_INC)
add_src(p, 'markets', PMA_INC)
add_src(p, 'catalog_prefixes', INC_IFU)

# ---- NEXUS (item 17) ----
NX_RC = S('fda:recall-nexus-2026',
    'openFDA device recall records Z-0685-2027, Z-0686-2027, Z-0687-2027 (Endospan, PMA P250033; initiated 2026-11-10, posted 2026-12-15): REF Numbers A-B... (NEXUS Aortic Arch Stent Graft), AC-... (NEXUS Aortic Ascending Curved Stent Graft), DE-... (NEXUS Aortic Descending Extension)',
    'https://api.fda.gov/device/recall.json?search=product_res_number:%22Z-0685-2027%22')
NX_IFU = S('fda:P250033D-ifu',
    'FDA PMA P250033 labeling: NEXUS Aortic Arch Stent Graft System Instructions for Use, pp. 9-10 catalogue-number decoding tables (AC-4370; table example A-B1420-D32180, while the sentence above it reads M-B1420-D32180; descending example D-43-194-40)',
    'https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250033D.pdf')
NX_UDI = S('udi:NEXUS Aortic Arch Stent Graft System',
    'FDA AccessGUDID (openFDA UDI), brand "NEXUS Aortic Arch Stent Graft System": version/model numbers M-A-ES-1020, M-A-ES-1021, M-A-ES-1022 (65 DIs)',
    'https://api.fda.gov/device/udi.json?search=brand_name.exact:%22NEXUS%20Aortic%20Arch%20Stent%20Graft%20System%22&limit=100')
p = P['endospan-nexus']
p['catalog_prefixes'] = ['A- (Arch Stent Graft)', 'AC- (Ascending Curved Stent Graft)', 'DE- (Descending Extension)']
for s in (NX_RC, NX_IFU, NX_UDI): add_src(p, 'catalog_prefixes', s)

json.dump(D, open(F, 'w'), ensure_ascii=False, indent=1)
print('patched')
