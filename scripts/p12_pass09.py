#!/usr/bin/env python3
"""Pass 09 fill patch (preview branch preview-pass09 only). Sources: Jeff's 2026-12-20 Drive upload
(staged at /workspace/drive-staging-2026-12-21/endovascular/). Every US device value comes from a US
official source naming the exact model; OUS/EMEA Artivion/JOTEC docs fill non-US Artivion devices only.
Idempotent. Usage: p12_pass09.py [products.json]"""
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

DRV = 'Jeff Drive upload 2026-12-20'

# Cook Medical US sources
COOK_FLEX_CU24 = S(
    'cook:clinical-update-flex-2024',
    f'Cook Medical, Zenith Flex AAA Endovascular Graft Annual Clinical Update - 2024 (2024), p. 1 [{DRV}: 2024_Clinical_Update_for_Zenith_Flex_AAA_1725479290425.pdf]'
)
COOK_RENU_WS = S(
    'cook:renu-planning-ws-2011',
    f'Cook Medical Incorporated (Bloomington, IN USA), Zenith Renu AAA Ancillary Graft Device Planning Worksheet, AI-BM-RSZPW-EN-201111 (2011), p. 1 [{DRV}: AI-BM-RSZPW-EN-201111_Int_M3.pdf]'
)

# Artivion / JOTEC GmbH non-US sources
ART_ETEGRA_RS = S(
    'art:etegra-ref-2024',
    f'Artivion / JOTEC GmbH, E-tegra Stent Graft System Reference Sheet, JT-RS-0930200-EN V02 (02/2024), p. 2 [{DRV}: Reference Sheet E-tegra.pdf]'
)
ART_ELIAC_RS = S(
    'art:eliac-ref-2024',
    f'Artivion / JOTEC GmbH, E-liac Stent Graft System Reference Sheet, JT-RS-0720200-EN V02 (02/2024), p. 2 [{DRV}: E-liac_Reference Sheet.pdf]'
)
ART_ETEGRA_BR = S(
    'art:etegra-brochure',
    f'JOTEC GmbH / CryoLife, E-tegra Stent Graft System Brochure (undated), p. 2 (E-liac 8 mm side branch diameter) [{DRV}: Brochure-E-tegra.pdf]'
)
ART_ENSIDE_SS = S(
    'art:enside-sizing-2025',
    f'Artivion / JOTEC GmbH, E-nside TAAA Multibranch Stent Graft System Sizing Sheet, JT-SI-0650200-EN V05 (11/2025), p. 3 [{DRV}: EMEA_E-nside_QRT_Sizing Sheet_2025.pdf]'
)
ART_ENSIDE_BR = S(
    'art:enside-brochure-2022',
    f'Artivion / JOTEC GmbH, E-nside TAAA Multibranch Stent Graft System Brochure, JT-BR-0650200-EN V03 (05/2022), p. 5/5 (compiled PDF p. 22) [{DRV}: artivion_jotec_brochure.pdf]'
)
ART_EVITA_RS = S(
    'art:evita-open-neo-ref-2024',
    f'Artivion / JOTEC GmbH, E-vita Open Neo Hybrid Stent Graft System Reference Sheet, JT-RS-0950200-EN V03 (06/2024), p. 2 [{DRV}: E-vita_Open_Neo_Reference-Sheet.pdf]'
)
ART_EXTRA_BR = S(
    'art:extra-design-brochure-2023',
    f'Artivion / JOTEC GmbH, E-xtra Design MultiBranch Stent Graft System Brochure, JT-MBR-1000200-EN V01 (12/2023), pp. 2/6, 6/6 (compiled PDF pp. 24, 26) [{DRV}: artivion_jotec_brochure.pdf]'
)

# ================= Cook Medical (US) =================
put('cook-zenith-renu', 'anatomy', {
    'aortic_diameter_mm': '18-32 (intended aortic vessel diameter, outer wall to outer wall; preexisting graft diameter <=34 mm)'
}, [COOK_RENU_WS])
put('cook-zenith-renu', 'approvals', {
    'fda_pma': 'P020018',
    'note': 'Zenith Renu AAA Ancillary Components added to P020018 product line in 2005; 36 mm added in 2007'
}, [COOK_FLEX_CU24])

put('cook-zenith-spiral-z', 'scalar', {
    'materials': 'Continuous nitinol spiral external stent (graft fabric not stated in 2024 Annual Clinical Update)'
}, [COOK_FLEX_CU24])
put('cook-zenith-spiral-z', 'approvals', {
    'fda_pma': 'P020018',
    'note': 'Zenith Spiral-Z Iliac Leg Graft added to P020018 product line in 2011'
}, [COOK_FLEX_CU24])

put('cook-zenith-aaa-legs', 'scalar', {
    'materials': 'Individual stainless steel external stents (Zenith Flex Iliac Leg Graft; graft fabric and other ancillary components not stated in 2024 Annual Clinical Update)'
}, [COOK_FLEX_CU24])

# ================= Artivion / JOTEC (non-US) =================
put('art-etegra', 'sizes', {
    'diameter_mm': 'Main body: proximal 23, 26, 29, 32, 36; distal 13, 16, 19. Contralateral leg: proximal 15; distal 10, 13, 16, 19, 22, 25. Iliac ext: proximal 13-27; distal 10-27. Aortic ext: 23-38. AUI: proximal 23-36; distal 13',
    'length_mm': 'Main body: trunk 85, 100; covered 100, 125, 135, 155, 160. Contralateral leg: usable 30-105; total 60-135. Iliac ext: usable 50; total 80. Aortic ext: covered 50. AUI: covered 105',
    'delivery_profile_fr': {
        'Main body / Aortic ext / AUI (23-29 mm)': '18 Fr (6.1 mm OD)',
        'Main body / Aortic ext / AUI (32-38 mm)': '20 Fr (6.8 mm OD)',
        'Contralateral leg': '16 Fr (5.7 mm OD)',
        'Iliac ext (13-22 mm)': '16 Fr (5.7 mm OD)',
        'Iliac ext (27 mm)': '18 Fr (6.4 mm OD)',
    }
}, [ART_ETEGRA_RS])

put('art-eliac', 'sizes', {
    'diameter_mm': 'Proximal: 14 (aorto-iliac), 14, 16, 18 (isolated iliac); Distal: 10, 12, 14; Side branch: 8',
    'length_mm': 'Total: 97, 109, 121 (proximal 53, 65; distal 44, 56)',
    'delivery_profile_fr': '18 Fr (6.25 mm OD, all sizes)'
}, [ART_ELIAC_RS, ART_ETEGRA_BR])

put('art-enside', 'anatomy', {
    'landing_zone_length_min_mm': '30 (proximal landing zone in distal thoracic stent graft and distal landing zone in infrarenal aorta)',
    'aortic_diameter_mm': 'Proximal (distal thoracic stent graft): 27-34; Distal (infrarenal aorta): 21-27'
}, [ART_ENSIDE_BR])
put('art-enside', 'sizes', {
    'diameter_mm': 'Proximal: 33, 38; Central: 24; Distal: 26, 30; Branches: CT/SMA 8, LRA/RRA 6',
    'length_mm': '222 (total length)',
    'delivery_system_od_mm': '8.2 mm OD (Fr not printed)'
}, [ART_ENSIDE_SS, ART_ENSIDE_BR])

put('art-evita-open-neo', 'sizes', {
    'diameter_mm': 'Stent graft: 22, 24, 26, 28, 30, 33, 36, 40; Vascular graft: 26, 28, 30; Perfusion branch: 10; Arch branches: BCT 12, LCCA 8, LSA 10',
    'length_mm': 'Stent graft: 120, 130, 175, 180 (Straight: 120, 130, 180; Branched: 120, 130, 175, 180; Trifurcated: 175, 180); Vascular graft: 100 (without tension); Perfusion & arch branches: min. 100'
}, [ART_EVITA_RS])

put('art-extra-design', 'sizes', {
    'diameter_mm': 'Proximal: 28-40; Median: 16-26; Distal: bifurcated 10, 13 / tube 16-40 (2-5 patient-specific features: outer/inner/semi/twin branches, scallops)',
    'length_mm': '105-235 (covered length)'
}, [ART_EXTRA_BR])

open(F, 'w').write(json.dumps(D, indent=1, ensure_ascii=False))
print('pass 09 patch applied to', F)
