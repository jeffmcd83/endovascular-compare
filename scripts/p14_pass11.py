#!/usr/bin/env python3
"""Pass 11 data patch (Jeff, 2026-12-24: "2 yes", "3 yes if already confirmed").
- Zenith AAA iliac legs indication from Cook US IFU T_EAAAZ_REV2 p. 20 (section 2 Indications for Use).
- Ovation iX aortic body: discontinued in the US 31 Oct 2020 (Endologix Oct 2025 annual clinical update).
- Aorfix: not available for use in the USA (Lombard Medical Aorfix product page). FDA PMA P110032 kept.
Idempotent. Usage: p14_pass11.py [products.json]"""
import json, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'verified/products.json'
D = json.load(open(F)); P = {p['id']: p for p in D['products']}
def S(i, t, u=''): return {'id': i, 'title': t, 'url': u}
def add_src(p, field, s):
    L = p['sources'].setdefault(field, [])
    if s['id'] not in [x['id'] for x in L]: L.append(dict(s))

ANC = S('cook:ifu-eaaaz-rev2',
    'Cook Medical, Zenith AAA Ancillary Components with the Z-Trak Introduction System, Instructions for Use, T_EAAAZ_REV2 (US; IFU covers main body extension, iliac leg, iliac leg extension, converter and iliac plug), p. 20 section 2 Indications for Use',
    'https://ifu.cookmedical.com/data/IFU_PDF/T_EAAAZ_REV2.PDF')
p = P['cook-zenith-aaa-legs']
p['indication'] = ('The Zenith AAA Ancillary Components with the Z-Trak Introduction System are indicated for use with the Zenith AAA graft '
                   'during either a primary or a secondary procedure in patients who have adequate iliac/femoral access compatible with the required introduction systems.')
add_src(p, 'indication', ANC)

OV = S('endologix:ovation-acu-2025',
    'Endologix, Ovation Platform / Alto Abdominal Stent Graft System, 2025 Annual Clinical Update, P120006/R057 (October 3, 2025), footnote to Summary of Commercial Experience and section 4: "The Ovation iX Abdominal Stent Graft System was discontinued in the United States on 31 October, 2020"; "the CustomSeal Kit and Ovation iX iliac limb and extension were still sold during the reporting period"',
    'https://endologix.com/wp-content/uploads/2026/02/2025_Ovation_Annual_Clinical_Update_FDA-Response-1-8-2026-CLEAN.pdf')
p = P['elx-ovation-ix']
p['us_commercial_status'] = 'Discontinued in the US on October 31, 2020 (Endologix 2025 Annual Clinical Update); GUDID still lists 5 of 5 Ovation iX aortic body DIs in commercial distribution'
p['markets'] = ['US (discontinued 2020)']
add_src(p, 'us_commercial_status', OV); add_src(p, 'markets', OV)

AO = S('lombard:aorfix-page', 'Lombard Medical, Aorfix product page: "The Aorfix Endovascular Stent Graft is not available for use in the USA."',
    'https://www.lombardmedical.com/products/aorfix------evar')
p = P['lombard-aorfix']
p['us_commercial_status'] = 'Not available for use in the USA (Lombard Medical product page); FDA approved (P110032); GUDID still lists In Commercial Distribution (602 body DIs)'
p['markets'] = ['US (not available per manufacturer)']
add_src(p, 'us_commercial_status', AO); add_src(p, 'markets', AO)
json.dump(D, open(F, 'w'), ensure_ascii=False, indent=1)
print('patched')
