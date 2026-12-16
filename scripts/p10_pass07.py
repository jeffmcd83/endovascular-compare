#!/usr/bin/env python3
"""Pass 07 gap-fill patch. Every value below comes from an official document that
names the exact model (IFU / FDA SSED / manufacturer spec sheet / GUDID).
Idempotent: re-running overwrites the same keys. Usage: p10_pass07.py [products.json]"""
import json, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'verified/products.json'
D = json.load(open(F)); P = {p['id']: p for p in D['products']}

def S(i, t, u): return {'id': i, 'title': t, 'url': u}
PMA = lambda n: f"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id={n}"
def SSED(n, yr, t): return S('ssed:' + n, f"FDA SSED {n} ({t})", f"https://www.accessdata.fda.gov/cdrh_docs/pdf{yr}/{n}B.pdf")

def add_src(p, field, s):
    L = p['sources'].setdefault(field, [])
    if s['id'] not in [x['id'] for x in L]: L.append(s)
def put(i, group, vals, srcs, srcfield=None, fields=None):
    p = P[i]
    if group in ('anatomy', 'sizes'):
        p[group].update(vals)
        for s in srcs: add_src(p, group, s)
    else:  # scalar field
        for k, v in vals.items(): p[k] = v
        for k in vals:
            for s in srcs: add_src(p, k, s)

# ---- source objects
AFX_QRG = S('endologix:afx2-qrg', 'Endologix AFX2 Quick Reference Guide MM2612 (US indications for use, procedure sheaths)', 'https://endologix.com/wp-content/uploads/2023/06/AFX2-QuickRefGuide-MM2612.pdf')
AFX_SPEC = S('endologix:afx2-spec', 'Endologix AFX2 Specification Sheet MM1111 Rev 04 (stent graft selection guide, model numbers, US indications)', 'https://endologix.com/wp-content/uploads/2024/05/AFX2-Specification-Sheet-MM1111-ALL-Rev-04.pdf')
AFX_ACU = S('endologix:afx2-acu2024', 'Endologix AFX2 Endovascular AAA System Annual Clinical Update 2024 (device construction)', 'https://endologix.com/wp-content/uploads/2024/11/2024-AFX2-Annual-Clinical-Update.pdf')
AFX_PAGE = S('endologix:aaa', 'Endologix AAA page (AFX2 unibody anatomical fixation; ALTO shortest neck indication 7 mm)', 'https://endologix.com/aaa/')
AFX_OPENFDA = S('pma:P040002-afx2', 'openFDA PMA supplement records for P040002 (S070 AFX2 labeling 2022-12-06; S072 AFX2 design/components 2024-08-22)', 'https://api.fda.gov/device/pma.json?search=pma_number:P040002&limit=100')
GORE_CFG = S('gore:aortic-configurations', 'Gore Endovascular Aortic Configurations (26VS4003-EN03, Oct 2026): EXCLUDER AAA C3 and TAMBE catalogue / sheath tables', 'https://aortic-sizing.goremedical.com/')
COOK_FLEX_IFU = S('cook:ifu-zaaaf-rev5', 'Cook Zenith Flex AAA Endovascular Graft with Z-Trak Introduction System, Instructions for Use (T_ZAAAF_REV5)', 'https://ifu.cookmedical.com/data/IFU_PDF/T_ZAAAF_REV5.PDF')
AMDS_IFU = S('fda:P250055D-ifu', 'AMDS Hybrid Prosthesis Instructions for Use (FDA PMA P250055 labeling)', 'https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250055D.pdf')
AMDS_PIL = S('art:amds-pil', 'Artivion AMDS Hybrid Prosthesis Patient Information Leaflet (L09431.000)', 'https://artivion.com/wp-content/uploads/2026/07/L09431.000-Patient-Information-Leaflet-AMDS.pdf')
S_RELAY2 = SSED('P200045S002', '20', 'RelayPro S002, 2023-03-07')
PMA_RELAY2 = S('pma:P200045S002', 'FDA PMA database record P200045S002 (RelayPro indication expansion)', PMA('P200045S002'))

# ================= Endologix AFX2 =================
put('elx-afx2', 'scalar', {'indication':
  "US: endovascular treatment of AAA using a surgical vascular access technique or a bilateral percutaneous technique, in patients with suitable aneurysm morphology for endovascular repair (see anatomy columns)."},
  [AFX_QRG, AFX_SPEC])
put('elx-afx2', 'anatomy', {
  'neck_length_min_mm': 15, 'neck_diameter_mm': '18-32', 'neck_angulation_max_deg': '60 (to the body of the aneurysm)',
  'iliac_diameter_mm': '10-23 (common iliac distal fixation site)', 'distal_fixation_length_min_mm': 15,
  'access': 'iliac/femoral diameter >=6.5 mm',
  'notes': 'US label: iliac angle <=90° to the aortic bifurcation; aortic length >=1.0 cm longer than the chosen body; preserve at least one hypogastric artery; extensions must overlap the bifurcated graft 30-40 mm proximally and 15-20 mm distally. EU label omits the bilateral percutaneous technique.'},
  [AFX_QRG, AFX_SPEC])
put('elx-afx2', 'sizes', {
  'main_body_diameter_mm': '22, 25, 28', 'body_length_mm': '40, 60, 70, 80, 90, 100, 110, 120',
  'iliac_limb_diameter_mm': '13, 16, 20', 'iliac_limb_length_mm': '30, 40, 55',
  'delivery_profile_fr': {'ipsilateral': '17 (AFX Introducer, S17-45)', 'contralateral sheath': 7}},
  [AFX_SPEC, AFX_QRG])
put('elx-afx2', 'scalar', {'fixation': 'Anatomical fixation: unibody bifurcated design seated on the native aortic bifurcation; graft fixation is separated from the sealing zone',
                          'materials': 'Duraply ePTFE graft (AFX2 bifurcated device and extensions)'}, [AFX_PAGE, AFX_ACU])
P['elx-afx2']['approvals'].update({'fda_afx2_supplements': 'S070 (AFX2 labeling, 2022-12-06); S072 (AFX2 design/components, 2024-08-22)'})
add_src(P['elx-afx2'], 'approvals', AFX_OPENFDA)
P['elx-afx2']['notes'] = ('US IFU wording from the Endologix quick reference guide and specification sheet (stent alloy not stated in the Endologix documents reviewed, so left blank). '
                          'FDA SSED PDFs for the AFX2 supplements (S070, S072) are not available on accessdata.fda.gov.')

# ================= Endologix Vela =================
put('elx-vela', 'sizes', {
  'proximal_diameter_mm': '22, 25, 28, 31, 34', 'distal_diameter_mm': '22, 25, 28, 31, 34',
  'covered_length_mm': '75, 80, 95, 100', 'uncovered_extension_length_mm': '0 (infrarenal), 20 (suprarenal)',
  'delivery_profile_fr': '17 (AFX Introducer sheath, S17-45)'},
  [P['elx-vela']['sources']['gudid'][0], AFX_QRG, AFX_SPEC])
put('elx-vela', 'scalar', {'fixation': 'Two configurations: suprarenal (20 mm uncovered open stent, catalog -O20) and infrarenal (no uncovered extension)'}, [AFX_QRG, AFX_SPEC])

# ================= Endologix ALTO =================
put('elx-alto', 'anatomy', {'neck_length_min_mm': '7 (sealing-ring landing zone 7 mm below the inferior renal artery)'},
    [AFX_PAGE])

# ================= Gore EXCLUDER (C3) =================
put('gore-excluder', 'sizes', {
  'trunk_proximal_diameter_mm': '23, 26, 28.5, 31, 35', 'trunk_ipsilateral_leg_diameter_mm': '14.5 (26VS4003-EN03 table; 12 mm variants appear in GUDID)',
  'trunk_length_cm': '12, 13, 14, 16, 18',
  'contralateral_leg_diameter_mm': '12, 14.5, 16, 18, 20, 23, 27', 'contralateral_leg_length_cm': '9.5, 10, 11.5, 12, 13.5, 14',
  'aortic_extender_diameter_mm': '23, 26, 28.5, 32, 36', 'aortic_extender_length_cm': '3.3, 4.5',
  'iliac_extender_diameter_mm': '10, 12, 14.5', 'iliac_extender_length_cm': 7,
  'delivery_profile_fr': {'trunk-ipsilateral 23-26 mm': 16, 'trunk-ipsilateral 28.5-35 mm': 18,
                          'contralateral leg 12-20 mm': 12, 'contralateral leg 23 mm': 14, 'contralateral leg 27 mm': 15,
                          'aortic extender 23-28.5 mm': 16, 'aortic extender 32 mm': 17, 'aortic extender 36 mm': 18, 'iliac extender 10-14.5 mm': 12}},
  [GORE_CFG])
P['gore-excluder']['notes'] = 'Component sizes and recommended sheath (Fr) from Gore\'s Endovascular Aortic Configurations table (C3 delivery system); GUDID lists remain in the gudid_* size cells.'

# ================= Gore TAMBE =================
put('gore-tambe', 'sizes', {
  'proximal_diameter_mm': '31, 37', 'distal_diameter_mm': 20, 'length_cm': '16 (aortic component overall device length)',
  'introducer_sheath': '22 Fr GORE DrySeal Flex Introducer Sheath'}, [GORE_CFG])
put('gore-tambe', 'anatomy', {'proximal_neck_length_min_mm': '20 (proximal seal zone, pivotal-study criterion)'}, [])
P['gore-tambe']['anatomy']['proximal_neck_length_min_mm'] = '20 (proximal seal zone, pivotal-study criterion)'

# ================= Cook Zenith Flex (IFU) =================
put('cook-zenith-flex', 'scalar', {'indication':
  'Endovascular treatment of patients with abdominal aortic or aortoiliac aneurysms having morphology suitable for endovascular repair (main body and iliac legs, with the Z-Trak Introduction System).',
  'materials': 'Full-thickness woven polyester fabric on self-expanding stainless steel Cook-Z stents; braided polyester and monofilament polypropylene suture; gold radiopaque markers',
  'fixation': 'Suprarenal: bare proximal stent with barbs placed at 3 mm increments; Cook-Z stents provide attachment and seal'},
  [COOK_FLEX_IFU])
put('cook-zenith-flex', 'anatomy', {
  'neck_length_min_mm': 15, 'neck_diameter_mm': '18-32 (outer wall to outer wall)',
  'neck_angulation_max_deg': '<60 to the long axis of the aneurysm; <45 to the suprarenal aorta axis',
  'iliac_diameter_mm': '7.5-20 (distal fixation site, outer wall to outer wall)', 'distal_fixation_length_min_mm': '>10',
  'access': '16-22 Fr introducer sheath compatible vessel (inner wall)'}, [COOK_FLEX_IFU])
put('cook-zenith-flex', 'sizes', {
  'main_body_diameter_mm': '22, 24, 26, 28, 30, 32, 36', 'body_length_mm': '82-149 (overall length to ipsilateral limb)',
  'iliac_limb_diameter_mm': '8, 10, 12, 14, 16, 18, 20, 22, 24', 'iliac_limb_length_mm': '37-124 (working length; leg = working length + 22 mm docking stent)',
  'delivery_profile_fr': {'main body 22-26 mm': 18, 'main body 28-32 mm': 20, 'main body 36 mm': 22, 'iliac legs 8-10 mm': 14, 'iliac legs 12-24 mm': 16}},
  [COOK_FLEX_IFU])
P['cook-zenith-flex']['notes'] = ('Values from the Cook Zenith Flex AAA IFU (T_ZAAAF_REV5), main body and iliac legs only. '
                                  'Ancillary components (extensions, converter, Renu) have their own IFUs and are not included here.')

# ================= Cook Zenith Dissection / ZBIS / Alpha Thoracic / TX2 / ZFEN =================
S180 = SSED('P180001', '18', 'Zenith Dissection')
put('cook-zenith-dissection', 'anatomy', {
  'fixation_site_length_min_mm': '20 (non-dissected segment distal to the left common carotid and proximal to the entry tear)',
  'aortic_diameter_mm': '20-38 (graft fixation sites, outer wall to outer wall)'}, [S180])
put('cook-zenith-dissection', 'sizes', {'diameter_mm': '22-42 (graft; straight and 4 mm / 8 mm tapered)', 'covered_length_mm': '79-218 (graft)'}, [S180])
put('cook-zenith-dissection', 'scalar', {'fixation': 'Cook-Z stents provide attachment and seal without barbs; internal sealing stent at proximal and distal graft ends; separate bare Zenith Dissection Endovascular Stent distally'}, [S180])

S64 = SSED('P020018S064', '20', 'Zenith Iliac Branch')
put('cook-zbis', 'sizes', {
  'proximal_diameter_mm': 12, 'distal_diameter_mm': '10, 12', 'side_branch_portal_diameter_mm': '8 (internal iliac segment; 6 mm nitinol z-stent expanded to at least 8 mm by the bridging stent)',
  'body_length_mm': '86-119 (total graft; common iliac segment 45 or 61, external iliac segment 41 or 58)'}, [S64])

S140 = SSED('P140016', '14', 'Zenith Alpha Thoracic')
put('cook-zenith-alpha-thoracic', 'sizes', {
  'diameter_mm': '18-46 (proximal component; distal component 28-46; tapered proximal components 4 mm smaller distally)',
  'covered_length_mm': '105-233 (proximal components); 142-229 (distal components)',
  }, [S140])
put('cook-zenith-tx2', 'sizes', {'main_body_extension_length_mm': '77-81 (proximal and distal main body extensions, by diameter)'}, [SSED('P070016', '07', 'Zenith TX2 TAA')])
put('cook-zfen', 'sizes', {'main_body_diameter_mm': '24-36 (proximal body graft)'}, [SSED('P020018S040', '12', 'Zenith Fenestrated')])

# ================= Cordis INCRAFT =================
S150 = SSED('P150002', '15', 'INCRAFT')
put('cordis-incraft', 'sizes', {'body_length_mm': '49 (bifurcate trunk; legs 45 ipsilateral / 37 contralateral)', 'iliac_limb_length_mm': '80, 100, 120, 140'}, [S150])

# ================= Terumo RelayPro =================
put('ta-relaypro', 'scalar', {'indication':
  'Endovascular repair of all lesions of the descending thoracic aorta (fusiform and saccular aneurysms/PAU, Type B dissection, traumatic injury) in patients with appropriate anatomy; the NBS configuration is also indicated for distal extension of the Thoraflex Hybrid device (S002, 2023-03-07).'},
  [S_RELAY2])
put('ta-relaypro', 'anatomy', {'neck_diameter_mm': '20-42 (fusiform, saccular/PAU, dissection); 19-42 (traumatic injury)',
  'distal_landing_zone_min_mm': '20 (traumatic injury, 22-46 mm devices; dissection, 24-46 mm devices)'}, [S_RELAY2])
P['ta-relaypro']['approvals']['fda_indication_expansion'] = 'S002 (2023-03-07): all descending thoracic aorta lesions incl. Type B dissection and traumatic injury; adds 22 mm device; NBS distal extension of Thoraflex Hybrid'
add_src(P['ta-relaypro'], 'approvals', PMA_RELAY2)
P['ta-relaypro']['notes'] = 'Indication, neck and landing criteria reflect S002 (2023-03-07). Later labeling supplements (S012, S016, S018) were not reviewed: FDA does not publish summaries on accessdata.fda.gov.'

# ================= Artivion / Terumo hybrid and arch devices =================
S210 = SSED('P210006', '21', 'Thoraflex Hybrid')
put('ta-thoraflex', 'sizes', {'diameter_mm': 'Proximal vascular graft 22-32; distal stented graft 24-40',
  'stent_length_mm': '100, 150 (distal stented section)', 'branches': 'Plexus 4 (3 great-vessel branches + ante-flo branch) or Ante-Flo (single ante-flo branch); branch diameters 8-12 mm'}, [S210])
put('ta-thoraflex', 'scalar', {'mri_status': 'MR Conditional (3.0 or 1.5 T; max spatial gradient 4,000 gauss/cm; whole-body SAR 2 W/kg, Normal Operating Mode)',
  'fixation': 'Collar anastomosed to the native vessel provides proximal fixation of the distal stented graft section'}, [S210])
S250 = SSED('P250055', '25', 'AMDS')
put('art-amds', 'sizes', {'stent_diameter_mm': '40, 55 (straight); tapered 40 to 30 and 55 to 40',
  'stent_length_mm': '153-215 (varies with expanded diameter)', 'proximal_cuff_diameter_mm': '24, 28, 32 (PTFE felt cuff)'}, [S250])
put('art-amds', 'scalar', {'mri_status': 'MR Conditional (1.5 T or 3 T; max spatial gradient 20 T/m (2,000 G/cm); whole-body SAR 2 W/kg, Normal Operating Mode; up to 60 min scan)',
  'materials': 'Nitinol braided stent, PTFE felt collar, ePTFE sutures'}, [AMDS_IFU, AMDS_PIL])

# ================= Endospan NEXUS =================
put('endospan-nexus', 'scalar', {'fixation': 'Thunderbolt-shaped Arch Stent Graft designed for stability and fixation; Ascending Curved Arch Stent secured by a Locking Stent (fixation system)'}, [SSED('P250033', '25', 'NEXUS')])


# ================= Cook Spiral-Z / Renu converter (Cook US product pages) =================
COOK_ZSLE = S('cook:ai_zsle_webds', 'Cook Medical US product page: Zenith Spiral-Z AAA Iliac Leg Graft (order table, indication)', 'https://www.cookmedical.com/products/ai_zsle_webds')
COOK_RENUC = S('cook:ndo_renuconv_webds', 'Cook Medical US product page: Zenith Renu AAA Ancillary Graft Converter (order table, indication)', 'https://www.cookmedical.com/products/ndo_renuconv_webds/')
put('cook-zenith-spiral-z', 'scalar', {'indication': 'For use with the Zenith AAA Endovascular Graft family (Zenith Flex, Renu, Fenestrated, Branch Iliac) during a primary or secondary procedure in patients with adequate iliac/femoral access compatible with the required introduction systems.'}, [COOK_ZSLE])
put('cook-zenith-spiral-z', 'anatomy', {'access': 'adequate iliac/femoral access compatible with the required introduction systems'}, [COOK_ZSLE])
put('cook-zenith-spiral-z', 'sizes', {'distal_diameter_mm': '9, 11, 13, 16, 20, 24', 'iliac_limb_length_mm': '39, 56, 74, 90, 107, 122 (working length; 107 and 122 mm offered for 9-13 mm diameters only)',
  'delivery_profile_fr': {'9-16 mm legs': 14, '20-24 mm legs': 16}}, [COOK_ZSLE])
put('cook-zenith-renu', 'scalar', {'indication': 'Secondary endovascular intervention in patients with prior endovascular repair of infrarenal abdominal aortic or aorto-iliac aneurysm in which there is inadequate proximal fixation or seal (Renu Ancillary Graft with Z-Trak; converter page).'}, [COOK_RENUC])
put('cook-zenith-renu', 'sizes', {'proximal_diameter_mm': '22, 24, 26, 28, 30, 32, 36 (converter)', 'distal_diameter_mm': '12 (converter)',
  'body_length_mm': '113 (converter 22-32 mm); 127 (converter 36 mm)', 'delivery_profile_fr': {'converter 22-26 mm': 18, 'converter 28-32 mm': 20, 'converter 36 mm': 22}}, [COOK_RENUC])
P['cook-zenith-renu']['notes'] = 'Indication and sizes from the Cook US converter product page only; main body extension (RX) specs not yet verified from a Cook page or IFU.'

json.dump(D, open(F, 'w'), indent=1, ensure_ascii=False)
print('patched', F)
