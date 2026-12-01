import json, urllib.parse, datetime
PMA = lambda n: f"https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id={n}"
def SSED(n):
    yy = n[1:3]; d = 'pdf'+(yy[1] if yy[0]=='0' else yy)
    return f"https://www.accessdata.fda.gov/cdrh_docs/{d}/{n}B.pdf"
def UDI(b):
    # openFDA rejects exact-match searches containing (R)/(TM) symbols (HTTP 400); link those brands to the AccessGUDID search page instead
    if any(ord(c)>127 for c in b): return "https://accessgudid.nlm.nih.gov/devices/search?query="+urllib.parse.quote_plus(''.join(c for c in b if ord(c)<128).strip())
    return "https://api.fda.gov/device/udi.json?search=brand_name.exact:%22"+urllib.parse.quote(b)+"%22&limit=100"
SRC = {}
def s(id_, title, url): SRC[id_] = {"title": title, "url": url}
for n,t in [("P100021","Endurant"),("P100021S011","Endurant II"),("P100021S039","Endurant IIs"),("P100040","Valiant Thoracic"),("P100040S012","Valiant Captivia"),("P100040S036","Valiant Navion"),
            ("P020004","GORE EXCLUDER AAA"),("P020004S123","GORE EXCLUDER IBE"),("P200030","GORE EXCLUDER Conformable"),("P200030S014","EXCLUDER Conformable expanded indication"),
            ("P040043","GORE TAG"),("P040043S051","Conformable GORE TAG all-lesions"),("P040043S106","GORE TAG with ACTIVE CONTROL"),("P210032","GORE TAG TBE"),("P210032S015","TBE arch indication"),("P230023","GORE TAMBE"),
            ("P020018","Zenith AAA"),("P020018S003","Zenith Flex AAA"),("P020018S040","Zenith Fenestrated AAA"),("P020018S064","Zenith Iliac Branch"),("P070016","Zenith TX2 TAA"),("P140016","Zenith Alpha Thoracic"),("P180001","Zenith Dissection"),
            ("P040002","Endologix Powerlink/AFX"),("P120006","Ovation"),("P120006S031","Alto"),("P190015","TREO"),("P200045","RelayPro"),("P110038","Relay Plus"),("P150002","INCRAFT"),("P250033","NEXUS Aortic Arch"),("P110032","Aorfix"),("P210006","Thoraflex Hybrid"),("P250055","AMDS Hybrid")]:
    s("pma:"+n, f"FDA PMA database record {n} ({t})", PMA(n))
for n,t in [("P100021S063","Endurant II/IIs with Heli-FX"),("P100040S012","Valiant Captivia"),("P100040S036","Valiant Navion"),("P020004S123","GORE EXCLUDER IBE"),("P200030","EXCLUDER Conformable"),("P200030S014","EXCLUDER Conformable S014"),
            ("P040043S051","CTAG"),("P210032","TBE"),("P210032S015","TBE arch"),("P230023","TAMBE"),("P020018","Zenith AAA"),("P020018S040","Zenith Fenestrated"),("P020018S064","Zenith Iliac Branch"),("P070016","Zenith TX2"),("P140016","Zenith Alpha Thoracic"),("P180001","Zenith Dissection"),
            ("P120006","Ovation"),("P120006S031","Alto"),("P190015","TREO"),("P200045","RelayPro"),("P110038","Relay Plus"),("P150002","INCRAFT"),("P250033","NEXUS"),("P110032","Aorfix"),("P210006","Thoraflex Hybrid"),("P250055","AMDS")]:
    s("ssed:"+n, f"FDA SSED {n} ({t})", SSED(n))
for b in ["Endurant® II","Endurant® IIs","VALIANT® Captivia","Valiant Navion™","GORE EXCLUDER AAA Endoprosthesis","GORE EXCLUDER AAA Endoprosthesis with C3 Delivery","GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral","GORE EXCLUDER Conf AAA Endo - Aortic Extender","GORE EXCLUDER Iliac Branch Endoprosthesis",
          "GORE TAG Conformable Thoracic Stent Graft","GORE TAG Conformable Thoracic Endoprosthesis","GORE TAG Thoracic Branch Endoprosthesis","GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis","Zenith","COOK","Zenith Alpha","Zenith Flex","Zenith Spiral-Z","Zenith Renu","Zenith TX2 Pro-Form",
          "AFX2 Bifurcated Endograft System","Alto™ Abdominal Stent Graft System","Ovation iX Abdominal Stent Graft System","Ovation iX Iliac Stent Graft","TREO Abdominal Stent-Graft System","RelayPro Thoracic Stent-Graft System","RelayPro NBS Thoracic Stent-Graft System","Relay Plus Thoracic Stent-Graft System",
          "NEXUS Aortic Arch Stent Graft System","Aorfix AAA Stent Graft Body with Aorflex Delivery System","Vela Proximal Endograft System"]:
    s("udi:"+b, f"FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand \"{b}\" (device_sizes, mri_safety, distribution status, catalog numbers)", UDI(b))
s("mdt:endurant","Medtronic US HCP page: Endurant II/IIs (indications, ordering tables, MRI)","https://www.medtronic.com/en-us/healthcare-professionals/products/cardiovascular/aortic/aortic-stent-grafts/endurant-ii-stent-graft-system.html")
s("mdt:captivia","Medtronic US HCP page: Valiant with Captivia (indications, ordering tables)","https://www.medtronic.com/en-us/healthcare-professionals/products/cardiovascular/aortic/aortic-stent-grafts/valiant-thoracic-stent-graft-with-captivia-delivery-system.html")
s("mdt:navion","Medtronic US page: Valiant Navion recall information (global voluntary recall Feb 2021)","https://www.medtronic.com/en-us/healthcare-professionals/products/cardiovascular/aortic/aortic-stent-grafts/valiant-navion-thoracic-stent-graft-system.html")
s("gore:excluder","Gore Medical page: GORE EXCLUDER AAA Endoprosthesis (US indications)","https://www.goremedical.com/products/excluder")
s("gore:cexc","Gore Medical page: GORE EXCLUDER Conformable AAA with ACTIVE CONTROL (US indications, materials)","https://www.goremedical.com/products/excluder-conformable")
s("cook:zalpha_aaa","Cook Medical EU product page: Zenith Alpha Abdominal Bifurcated Main Body (specifications)","https://www.cookmedical.eu/products/977b51c2-4dbe-4563-a11a-d53bf34feef6/")
s("cook:zalpha_portfolio","Cook Medical EU Physician's portfolio D16458 (Zenith Alpha Abdominal introducer diameters)","https://www.cookmedical.eu/aortic-intervention/wp-content/uploads/sites/4/2015/05/D16458-EN_Int.pdf")
s("cook:tbranch","Cook Medical EU product page: Zenith t-Branch (specifications)","https://www.cookmedical.eu/products/b50ed018-b896-4645-b24f-853a12dfff2c/")
s("cook:tbranch_guide","Cook Medical 'Guidelines for Planning and Sizing a Zenith t-Branch' handbook","https://mobileportfolio.cookmedical.com/portfolio/view/16261")
s("terumo:anaconda_cm","Terumo Aortic brochure: Anaconda Stent-Graft System (Custom Made) PM-10240","https://terumoaortic.com/wp-content/uploads/2026/05/Anaconda-Custom-Made-Brochure-A4-PM-10240.pdf")
s("terumo:anaconda_cm_page","Terumo Aortic page: Anaconda Custom Made (not available in USA)","https://terumoaortic.com/custom-solutions/anaconda-custom-made/")
s("art:products","Artivion products page (aortic portfolio; NEXUS distributed by Artivion, made by Endospan)","https://www.artivion.com/products/")
s("art:etegra","Artivion product page: E-tegra","https://www.artivion.com/product/e-tegra/")
s("art:eliac","Artivion product page: E-liac","https://www.artivion.com/product/e-liac/")
s("art:enside","Artivion product page: E-nside TAAA","https://www.artivion.com/product/e-nside-taaa/")
s("art:evita","Artivion product page: E-vita Open Neo","https://www.artivion.com/product/e-vita-open-neo/")
P = []
def add(**k):
    base = dict(id=None, vendor=None, manufacturer_legal=None, product=None, category=None, subcategory=None, configuration=None, markets=None, us_commercial_status=None,
                indication=None, anatomy={}, sizes={}, fixation=None, materials=None, mri_status=None, approvals={}, catalog_prefixes=None, gudid=None, notes=None, sources={})
    base.update(k); P.append(base)
MRI_MDT="MR Conditional (1.5T and 3.0T)"
add(id="mdt-endurant-ii", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Endurant II Stent Graft System (bifurcated)", category="EVAR", subcategory="AAA main body",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID: 176 of 204 Endurant II DIs)",
    indication="Infrarenal abdominal aortic or aortoiliac aneurysms; may be used with Heli-FX EndoAnchor system for short (>=4 to <10 mm) necks.",
    anatomy=dict(neck_length_min_mm="10 (or >=4 and <10 with Heli-FX EndoAnchor, bifurcated only)", neck_diameter_mm="19-32", infrarenal_neck_angulation_max_deg=60, iliac_diameter_mm="8-25", distal_fixation_length_min_mm=15),
    sizes=dict(proximal_diameter_mm=[23,25,28,32,36], distal_diameter_mm=[13,16,20], covered_length_mm=[124,145,166], delivery_outer_diameter_fr=[18,20]),
    fixation="Suprarenal: laser-cut nitinol suprarenal stent with anchor pins", materials="Nitinol stents sewn to polyester graft fabric; platinum radiopaque markers", mri_status=MRI_MDT,
    approvals=dict(fda_pma="P100021", fda_supplement="S011", fda_supplement_date="2012-04-27", fda_short_neck_indication="P100021/S063 (2017-09-29)"),
    catalog_prefixes=["ETBF"], gudid={"brand":"Endurant® II","n_di":204,"in_commercial_distribution":176},
    sources=dict(indication=["mdt:endurant","ssed:P100021S063"], anatomy=["mdt:endurant","ssed:P100021S063"], sizes=["mdt:endurant"], fixation=["ssed:P100021S063"], materials=["ssed:P100021S063"], mri_status=["mdt:endurant","udi:Endurant® II"], approvals=["pma:P100021S011","pma:P100021"], catalog_prefixes=["mdt:endurant","udi:Endurant® II"], gudid=["udi:Endurant® II"], us_commercial_status=["udi:Endurant® II"]))
add(id="mdt-endurant-iis", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Endurant IIs Stent Graft System (short bifurcated, aortic)", category="EVAR", subcategory="AAA main body",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 10/10)",
    indication="Endurant II/IIs indication: infrarenal AAA / aortoiliac aneurysms; Heli-FX for short necks.",
    anatomy=dict(neck_length_min_mm="10 (or >=4 and <10 with Heli-FX EndoAnchor)", neck_diameter_mm="19-32", infrarenal_neck_angulation_max_deg=60, iliac_diameter_mm="8-25", distal_fixation_length_min_mm=15),
    sizes=dict(proximal_diameter_mm=[23,25,28,32,36], distal_diameter_mm=[14], covered_length_mm=[103], delivery_outer_diameter_fr=[18,20]),
    fixation="Suprarenal: nitinol suprarenal stent with anchor pins", materials="Nitinol stents sewn to polyester graft fabric; platinum markers", mri_status=MRI_MDT,
    approvals=dict(fda_pma="P100021", fda_supplement="S039", fda_supplement_date="2014-10-23"), catalog_prefixes=["ESBF"], gudid={"brand":"Endurant® IIs","n_di":10,"in_commercial_distribution":10},
    sources=dict(indication=["mdt:endurant"], anatomy=["mdt:endurant","ssed:P100021S063"], sizes=["mdt:endurant"], fixation=["ssed:P100021S063"], materials=["ssed:P100021S063"], mri_status=["mdt:endurant","udi:Endurant® IIs"], approvals=["pma:P100021S039"], catalog_prefixes=["mdt:endurant","udi:Endurant® IIs"], gudid=["udi:Endurant® IIs"], us_commercial_status=["udi:Endurant® IIs"]))
add(id="mdt-endurant-ii-aui", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Endurant II Aorto-Uni-Iliac (AUI) Stent Graft", category="EVAR", subcategory="AAA main body (AUI)",
    configuration="off-the-shelf", markets=["US"], indication="Infrarenal AAA / aortoiliac aneurysms when anatomy does not allow a bifurcated stent graft.",
    anatomy=dict(neck_length_min_mm="10", neck_diameter_mm="19-32", infrarenal_neck_angulation_max_deg=60, iliac_diameter_mm="8-25", distal_fixation_length_min_mm=15),
    sizes=dict(proximal_diameter_mm=[23,25,28,32,36], distal_diameter_mm=[14], covered_length_mm=[102], delivery_outer_diameter_fr=[18,20]),
    mri_status=MRI_MDT, catalog_prefixes=["ETUF"], approvals=dict(fda_pma="P100021"),
    sources=dict(indication=["mdt:endurant"], anatomy=["mdt:endurant"], sizes=["mdt:endurant"], mri_status=["mdt:endurant"], catalog_prefixes=["mdt:endurant"], approvals=["pma:P100021"]))
add(id="mdt-endurant-ii-limb", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Endurant II/IIs Limbs", category="EVAR", subcategory="Iliac limb",
    configuration="off-the-shelf", markets=["US"], sizes=dict(proximal_diameter_mm=[16], distal_diameter_mm=[10,13,16,20,24,28], covered_length_mm=[82,93,124,146,156,199], delivery_outer_diameter_fr=[14,16]),
    mri_status=MRI_MDT, catalog_prefixes=["ETLW"], approvals=dict(fda_pma="P100021"),
    sources=dict(sizes=["mdt:endurant"], mri_status=["mdt:endurant"], catalog_prefixes=["mdt:endurant","udi:Endurant® II"], approvals=["pma:P100021"]))
add(id="mdt-endurant-ii-iliac-ext", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Endurant II Iliac Extensions", category="EVAR", subcategory="Iliac extension",
    configuration="off-the-shelf", markets=["US"], sizes=dict(diameter_mm=[10,13,20,24,28], covered_length_mm=[82], delivery_outer_diameter_fr=[14,16,18]),
    mri_status=MRI_MDT, catalog_prefixes=["ETEW"], approvals=dict(fda_pma="P100021"),
    sources=dict(sizes=["mdt:endurant"], mri_status=["mdt:endurant"], catalog_prefixes=["mdt:endurant"], approvals=["pma:P100021"]))
add(id="mdt-endurant-ii-aortic-ext", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Endurant II Aortic Extensions (cuffs)", category="EVAR", subcategory="Aortic cuff/extension",
    configuration="off-the-shelf", markets=["US"], sizes=dict(diameter_mm=[23,25,28,32,36], covered_length_mm=[49,70], delivery_outer_diameter_fr=[18,20]),
    mri_status=MRI_MDT, catalog_prefixes=["ETCF","ETTF"], approvals=dict(fda_pma="P100021"), notes="ETCF vs ETTF design difference not stated on the page; not inferred.",
    sources=dict(sizes=["mdt:endurant"], mri_status=["mdt:endurant"], catalog_prefixes=["mdt:endurant"], approvals=["pma:P100021"]))
add(id="mdt-valiant-captivia", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Valiant Thoracic Stent Graft with Captivia Delivery System", category="TEVAR", subcategory="Thoracic",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID: 105 of 199 DIs)",
    indication="All lesions of the descending thoracic aorta (fusiform/saccular aneurysm, PAU, blunt traumatic aortic injury, dissection).",
    anatomy=dict(aortic_diameter_mm={"aneurysm_PAU":"18-42","BTAI":"18-44","dissection":"20-44"}, proximal_distal_neck_length_min_mm=20, notes="Landing zone >=20 mm proximal to primary entry tear (BTAI, dissection); proximal extent must not be dissected."),
    sizes=dict(diameter_mm="22-46 (straight); tapered 26/22 to 46/42", nominal_length_mm=[100,150,200], delivery_outer_diameter_fr=[22,24,25], configurations=["Proximal FreeFlo straight","Closed web straight","Proximal FreeFlo tapered","Closed web tapered"]),
    fixation="FreeFlo proximal bare spring (proximal-most position only) or Closed Web; tip-capture", materials="Nitinol wire springs sewn to polyester fabric (polyester sutures); Pt-Ir markers", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P100040", fda_supplement="S012", fda_supplement_date="2014-01-22"), catalog_prefixes=["VAMF","VAMC"], gudid={"brand":"VALIANT® Captivia","n_di":199,"in_commercial_distribution":105},
    sources=dict(indication=["mdt:captivia","ssed:P100040S012"], anatomy=["mdt:captivia","ssed:P100040S012"], sizes=["mdt:captivia"], fixation=["ssed:P100040S012"], materials=["ssed:P100040S012"], mri_status=["udi:VALIANT® Captivia"], approvals=["pma:P100040S012"], catalog_prefixes=["mdt:captivia","udi:VALIANT® Captivia"], gudid=["udi:VALIANT® Captivia"], us_commercial_status=["udi:VALIANT® Captivia"]))
add(id="mdt-valiant-navion", vendor="Medtronic", manufacturer_legal="Medtronic, Inc.", product="Valiant Navion Thoracic Stent Graft System", category="TEVAR", subcategory="Thoracic",
    configuration="off-the-shelf", markets=["US (recalled)"], us_commercial_status="Recalled (global voluntary recall Feb 2021); GUDID 0 of 152 DIs in distribution",
    indication="All lesions of the descending thoracic aorta.",
    anatomy=dict(aortic_diameter_mm={"aneurysm_PAU":"16-42","BTAI":"16-44","dissection":"19-45"}, proximal_landing_zone_min_mm={"FreeFlo":20,"CoveredSeal":25}, distal_neck_length_min_mm=20),
    sizes=dict(diameter_mm="20-46 (straight)", covered_length_mm_approx=[60,100,175,225], delivery_outer_diameter_fr=[18,20,22], working_length_cm=93),
    fixation="FreeFlo (proximal bare stent) or CoveredSeal", materials="Nitinol wire stents, polyester fabric, non-resorbable sutures; Pt-Ir markers", mri_status="MR Conditional (1.5T and 3T)",
    approvals=dict(fda_pma="P100040", fda_supplement="S036", fda_supplement_date="2018-10-19"), catalog_prefixes=["VNMF","VNMC"], gudid={"brand":"Valiant Navion™","n_di":152,"in_commercial_distribution":0},
    sources=dict(us_commercial_status=["mdt:navion","udi:Valiant Navion™"], indication=["ssed:P100040S036"], anatomy=["ssed:P100040S036"], sizes=["ssed:P100040S036"], fixation=["ssed:P100040S036"], materials=["ssed:P100040S036"], mri_status=["ssed:P100040S036","udi:Valiant Navion™"], approvals=["pma:P100040S036"], catalog_prefixes=["udi:Valiant Navion™"], gudid=["udi:Valiant Navion™"]))
# ---- GORE ----
add(id="gore-excluder", vendor="Gore", manufacturer_legal="W. L. Gore & Associates, Inc.", product="GORE EXCLUDER AAA Endoprosthesis (C3 Delivery System)", category="EVAR", subcategory="AAA main body (+ contralateral leg, aortic & iliac extenders)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID: 30/86 + C3 brand 29/55)",
    indication="Infrarenal AAA. Aortic and Iliac Extenders when additional length and/or sealing is desired.",
    anatomy=dict(neck_length_min_mm=15, neck_diameter_mm="19-32", neck_angulation_max_deg=60, iliac_diameter_mm="8-25", iliac_seal_length_min_mm=10),
    sizes=dict(gudid_outer_diameters_mm=[10,12,14.5,16,18,20,23,26,27,28.5,31,32,35,36], gudid_lengths_cm=[3.3,4.5,7,9.5,10,11.5,12,13,13.5,14,15,16,17,18]),
    fixation="Infrarenal: anchor row and sealing cuff on the trunk (per IBE SSED comparison with the 23 mm EXCLUDER trunk)", materials="ePTFE, FEP, nitinol, gold", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P020004", fda_original_date="2002-11-06"), catalog_prefixes=["PXT","PXC","PLC","PLA","PXA","PLL","PXL","RLT","RMT"],
    gudid={"brand":["GORE EXCLUDER AAA Endoprosthesis","GORE EXCLUDER AAA Endoprosthesis with C3 Delivery"],"n_di":141,"in_commercial_distribution":59},
    notes="GUDID size lists mix trunks, legs and extenders; per-component tables need the current IFU. C3 approval supplement not identified (first C3-named record is a 30-day notice).",
    sources=dict(indication=["gore:excluder"], anatomy=["gore:excluder"], sizes=["udi:GORE EXCLUDER AAA Endoprosthesis","udi:GORE EXCLUDER AAA Endoprosthesis with C3 Delivery"], fixation=["ssed:P020004S123"], materials=["ssed:P020004S123"], mri_status=["udi:GORE EXCLUDER AAA Endoprosthesis"], approvals=["pma:P020004"], catalog_prefixes=["udi:GORE EXCLUDER AAA Endoprosthesis","udi:GORE EXCLUDER AAA Endoprosthesis with C3 Delivery"], gudid=["udi:GORE EXCLUDER AAA Endoprosthesis","udi:GORE EXCLUDER AAA Endoprosthesis with C3 Delivery"], us_commercial_status=["udi:GORE EXCLUDER AAA Endoprosthesis"]))
add(id="gore-cexc", vendor="Gore", manufacturer_legal="W. L. Gore & Associates, Inc.", product="GORE EXCLUDER Conformable AAA Endoprosthesis with ACTIVE CONTROL System", category="EVAR", subcategory="AAA main body (hostile/angulated neck)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 16/16)",
    indication="Infrarenal AAA incl. short (>=10 mm) and angulated (<=90°) necks; Aortic/Iliac Extenders for added length/seal; may be used with EXCLUDER IBE.",
    anatomy=dict(neck_length_min_mm=10, neck_diameter_mm="16-32", neck_angulation_max_deg=90, iliac_diameter_mm="8-25", iliac_seal_length_min_mm=10, notes="Original 2020 label: neck >=15 mm, angulation <=60° (P200030 SSED); expanded by S014 (2024-04-05)."),
    sizes=dict(trunk_proximal_diameter_mm=[20,23,26,28.5,32,36], trunk_ipsilateral_leg_diameter_mm=[12,14.5], trunk_length_cm=[12,14], aortic_extender_diameter_mm=[20,23,26,28,32,36], aortic_extender_length_cm=[4.5], delivery_profile_fr=[15,16,18], catheter_working_length_cm=69),
    fixation="Infrarenal: reconstrainable nitinol anchors + ePTFE/FEP sealing cuff; angulation control", materials="ePTFE, FEP, nitinol, gold", mri_status="MR Conditional (1.5T and 3.0T)",
    approvals=dict(fda_pma="P200030", fda_original_date="2020-12-22", fda_expanded_indication="P200030/S014 (2024-04-05)"), catalog_prefixes=["CXT","CXA"],
    gudid={"brand":["GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral","GORE EXCLUDER Conf AAA Endo - Aortic Extender"],"n_di":16,"in_commercial_distribution":16},
    sources=dict(indication=["gore:cexc","ssed:P200030S014"], anatomy=["gore:cexc","ssed:P200030","ssed:P200030S014"], sizes=["udi:GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral","udi:GORE EXCLUDER Conf AAA Endo - Aortic Extender","ssed:P200030"], fixation=["ssed:P200030","gore:cexc"], materials=["gore:cexc","ssed:P200030S014"], mri_status=["ssed:P200030","udi:GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral"], approvals=["pma:P200030","pma:P200030S014"], catalog_prefixes=["udi:GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral","udi:GORE EXCLUDER Conf AAA Endo - Aortic Extender"], gudid=["udi:GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral"], us_commercial_status=["udi:GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral"]))
add(id="gore-ibe", vendor="Gore", manufacturer_legal="W. L. Gore & Associates, Inc.", product="GORE EXCLUDER Iliac Branch Endoprosthesis (IBE)", category="EVAR", subcategory="Iliac branch",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 6/6)",
    indication="With EXCLUDER AAA: isolate the common iliac and preserve external and internal iliac flow in common iliac or aortoiliac aneurysm.",
    anatomy=dict(common_iliac_min_diameter_mm=17, external_iliac_diameter_mm="6.5-25", external_iliac_seal_length_min_mm=10, internal_iliac_diameter_mm="6.5-13.5", internal_iliac_seal_length_min_mm=10),
    sizes=dict(iliac_branch_component_distal_diameter_mm=[10,12,14.5], internal_iliac_component_distal_diameter_mm=[10,12,14.5], sheath_compatibility_fr={"IBC":16,"IIC":12}, gudid_lengths_cm=[7,10]),
    fixation="No anchor row on the iliac branch component (native proximal fixation not intended)", materials="ePTFE, FEP, nitinol, gold", mri_status="MR Conditional (1.5T and 3.0T)",
    approvals=dict(fda_pma="P020004", fda_supplement="S123", fda_supplement_date="2016-02-29"), catalog_prefixes=["CEB","HGB"], gudid={"brand":"GORE EXCLUDER Iliac Branch Endoprosthesis","n_di":6,"in_commercial_distribution":6},
    sources=dict(indication=["ssed:P020004S123"], anatomy=["ssed:P020004S123"], sizes=["ssed:P020004S123","udi:GORE EXCLUDER Iliac Branch Endoprosthesis"], fixation=["ssed:P020004S123"], materials=["ssed:P020004S123"], mri_status=["ssed:P020004S123","udi:GORE EXCLUDER Iliac Branch Endoprosthesis"], approvals=["pma:P020004S123"], catalog_prefixes=["udi:GORE EXCLUDER Iliac Branch Endoprosthesis"], gudid=["udi:GORE EXCLUDER Iliac Branch Endoprosthesis"], us_commercial_status=["udi:GORE EXCLUDER Iliac Branch Endoprosthesis"]))
add(id="gore-ctag", vendor="Gore", manufacturer_legal="W. L. Gore & Associates, Inc.", product="Conformable GORE TAG Thoracic Endoprosthesis (CTAG), incl. ACTIVE CONTROL System", category="TEVAR", subcategory="Thoracic",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 45/45)",
    indication="All lesions of the descending thoracic aorta: isolated lesions and Type B dissection.",
    anatomy=dict(aortic_inner_diameter_mm="16-42", landing_zone_min_mm=20, notes="Dissection: >=20 mm landing zone proximal to primary entry tear; proximal extent not dissected; proximal diameter 16-42 mm."),
    sizes=dict(diameter_mm=[21,26,28,31,34,37,40,45], length_cm=[10,15,20], delivery_profile_fr="18-24 (S051 SSED); GUDID ACTIVE CONTROL catheter gauge 20/22/24"),
    materials="ePTFE/FEP graft, external nitinol wire frame, ePTFE sealing cuffs, gold", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P040043", fda_supplement="S051", fda_supplement_date="2013-09-10", active_control="P040043/S106 (2019-05-14)"), catalog_prefixes=["TGU","TGM","TGMR"],
    gudid={"brand":["GORE TAG Conformable Thoracic Endoprosthesis","GORE TAG Conformable Thoracic Stent Graft"],"n_di":45,"in_commercial_distribution":45},
    notes="Original GORE TAG (TGT) not in distribution (GUDID 0/17).",
    sources=dict(indication=["ssed:P040043S051"], anatomy=["ssed:P040043S051"], sizes=["ssed:P040043S051","udi:GORE TAG Conformable Thoracic Stent Graft","udi:GORE TAG Conformable Thoracic Endoprosthesis"], materials=["ssed:P040043S051"], mri_status=["udi:GORE TAG Conformable Thoracic Stent Graft"], approvals=["pma:P040043S051","pma:P040043S106"], catalog_prefixes=["udi:GORE TAG Conformable Thoracic Stent Graft","udi:GORE TAG Conformable Thoracic Endoprosthesis"], gudid=["udi:GORE TAG Conformable Thoracic Stent Graft"], us_commercial_status=["udi:GORE TAG Conformable Thoracic Stent Graft"]))
add(id="gore-tbe", vendor="Gore", manufacturer_legal="W. L. Gore & Associates, Inc.", product="GORE TAG Thoracic Branch Endoprosthesis (TBE)", category="TEVAR", subcategory="Branched (single arch branch)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 42/42)",
    indication="Lesions of the aortic arch and descending thoracic aorta while maintaining flow into a single arch branch vessel (LSA-only label expanded by S015, 2025).",
    anatomy=dict(aortic_inner_diameter_mm="16-42", proximal_segment_length_cm="2.0-4.0 depending on Aortic Component"),
    sizes=dict(aortic_component_diameter_mm_in_trial=[21,26,28,31,34,37,40,45], side_branch_portal_diameter_mm=[8,12], aortic_component_length_cm=[10,15,20], delivery_profile_fr="20-26", gudid_catheter_gauge_fr=[14,20,22,24,26]),
    materials="ePTFE/FEP graft on nitinol wire frame", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P210032", fda_original_date="2022-05-13", fda_arch_indication="P210032/S015 (2025-04-11)"), catalog_prefixes=["TAC","TSB","TE"], gudid={"brand":"GORE TAG Thoracic Branch Endoprosthesis","n_di":42,"in_commercial_distribution":42},
    notes="Aortic component diameters come from the SSED clinical device-size table (sizes implanted); confirm full matrix against IFU.",
    sources=dict(indication=["ssed:P210032S015"], anatomy=["ssed:P210032S015","ssed:P210032"], sizes=["ssed:P210032","ssed:P210032S015","udi:GORE TAG Thoracic Branch Endoprosthesis"], materials=["ssed:P210032S015"], mri_status=["udi:GORE TAG Thoracic Branch Endoprosthesis"], approvals=["pma:P210032","pma:P210032S015"], catalog_prefixes=["udi:GORE TAG Thoracic Branch Endoprosthesis"], gudid=["udi:GORE TAG Thoracic Branch Endoprosthesis"], us_commercial_status=["udi:GORE TAG Thoracic Branch Endoprosthesis"]))
add(id="gore-tambe", vendor="Gore", manufacturer_legal="W. L. Gore & Associates, Inc.", product="GORE EXCLUDER Thoracoabdominal Branch Endoprosthesis (TAMBE)", category="Complex EVAR", subcategory="Branched (TAAA/pararenal, 4 branches)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID)",
    indication="Thoracoabdominal aortic aneurysms and high-surgical-risk pararenal aneurysms.",
    anatomy=dict(proximal_neck_diameter_mm="22-34 (2 cm supraceliac seal zone)", neck_angulation_max_deg=60, iliac_diameter_mm="8-25", iliac_seal_length_min_mm=10, renal_seal_diameter_mm="4.0-10.0", celiac_sma_seal_diameter_mm="5.0-12.0", branch_seal_length_min_mm=15, visceral_aorta_min_diameter_mm=20, access="iliac/femoral + brachial/axillary"),
    sizes=dict(catheter_working_length_cm="66-70", gudid_catheter_gauge_fr=[22]),
    fixation="Aortic Component provides supraceliac sealing and anchoring; anchors constrainable during partial deployment", materials="ePTFE, FEP, nitinol, stainless steel, gold", mri_status="MR Conditional (<=3.0 T)",
    approvals=dict(fda_pma="P230023", fda_original_date="2024-01-12"), catalog_prefixes=["ATAA"], gudid={"brand":"GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis","n_di":2,"in_commercial_distribution":2},
    notes="Symbols (<=, >=) verified on rendered SSED page 1 image (text layer drops them).",
    sources=dict(indication=["ssed:P230023"], anatomy=["ssed:P230023"], sizes=["ssed:P230023","udi:GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis"], fixation=["ssed:P230023"], materials=["ssed:P230023"], mri_status=["udi:GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis","ssed:P230023"], approvals=["pma:P230023"], catalog_prefixes=["udi:GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis"], gudid=["udi:GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis"], us_commercial_status=["udi:GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis"]))
add(id="cook-zenith-flex", vendor="Cook", manufacturer_legal="Cook Incorporated", product="Zenith Flex AAA Endovascular Graft", category="EVAR", subcategory="AAA main body (+ main body extensions, iliac legs)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID: 82 of 140 DIs)", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P020018", fda_supplement="S003", fda_supplement_date="2004-04-15", note="S003: increased stent spacing on main body/extension (trade name Zenith Flex)"), catalog_prefixes=["TFFB","ESBE","TFLE"],
    gudid={"brand":"Zenith Flex","n_di":140,"in_commercial_distribution":82},
    notes="DECISION: original Zenith AAA SSED (P020018) states suprarenal barbed Z-stent, woven polyester + stainless steel Cook-Z stents, 18/20 Fr main body, 14 Fr legs — but names 'Zenith AAA', not 'Zenith Flex'; withheld per exact-model rule. Indications/sizes need current Zenith Flex IFU (ifu.cookmedical.com).",
    sources=dict(mri_status=["udi:Zenith Flex"], approvals=["pma:P020018S003"], catalog_prefixes=["udi:Zenith Flex"], gudid=["udi:Zenith Flex"], us_commercial_status=["udi:Zenith Flex"]))
add(id="cook-zenith-aaa-legs", vendor="Cook", manufacturer_legal="Cook Incorporated", product="Zenith AAA Iliac Leg / Leg Extension / Converter / Iliac Plug", category="EVAR", subcategory="Iliac limb / extension / converter",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID brand 'Zenith')", mri_status="MR Conditional (GUDID)", approvals=dict(fda_pma="P020018"),
    catalog_prefixes=["TFLE","ESLE","ESC","ZIP","TFB"], sources=dict(mri_status=["udi:Zenith"], approvals=["pma:P020018"], catalog_prefixes=["udi:Zenith"], us_commercial_status=["udi:Zenith"]))
add(id="cook-zenith-spiral-z", vendor="Cook", manufacturer_legal="Cook Incorporated", product="Zenith Spiral-Z AAA Iliac Leg", category="EVAR", subcategory="Iliac limb",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 30/30)", mri_status="MR Conditional (GUDID)", catalog_prefixes=["ZSLE"], gudid={"brand":"Zenith Spiral-Z","n_di":30,"in_commercial_distribution":30},
    sources=dict(mri_status=["udi:Zenith Spiral-Z"], catalog_prefixes=["udi:Zenith Spiral-Z"], gudid=["udi:Zenith Spiral-Z"], us_commercial_status=["udi:Zenith Spiral-Z"]))
add(id="cook-zenith-renu", vendor="Cook", manufacturer_legal="Cook Incorporated", product="Zenith Renu AAA Ancillary Graft (main body extension / converter)", category="EVAR", subcategory="Aortic cuff/extension",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 97/97)", mri_status="MR Conditional (GUDID)", catalog_prefixes=["RX","AX"], gudid={"brand":"Zenith Renu","n_di":97,"in_commercial_distribution":97},
    sources=dict(mri_status=["udi:Zenith Renu"], catalog_prefixes=["udi:Zenith Renu"], gudid=["udi:Zenith Renu"], us_commercial_status=["udi:Zenith Renu"]))
add(id="cook-zfen", vendor="Cook", manufacturer_legal="Cook Incorporated / William A. Cook Australia", product="Zenith Fenestrated AAA Endovascular Graft (ZFEN)", category="Complex EVAR", subcategory="Fenestrated",
    configuration="patient-specific fenestration/scallop placement on standard components", markets=["US"], us_commercial_status="In commercial distribution (GUDID)",
    indication="Abdominal aortic or aortoiliac aneurysms with a short infrarenal neck unsuitable for a non-fenestrated graft; Zenith Alignment Stent adjunct for branch vessels 3-8 mm.",
    anatomy=dict(neck_length_min_mm=4, neck_diameter_mm="19-31", neck_angulation_max_deg="<45 to aneurysm long axis and <45 to suprarenal aorta axis", ipsilateral_iliac="fixation site >30 mm long, 9-21 mm diameter", contralateral_iliac="fixation site >30 mm long, 7-21 mm diameter"),
    sizes=dict(delivery_system_fr=20), fixation="Suprarenal: bare barbed suprarenal stent on proximal body", materials="Woven polyester, stainless steel Cook-Z stents, polyester/polypropylene suture; nitinol fenestration rings; gold markers", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P020018", fda_supplement="S040", fda_supplement_date="2012-04-04"), catalog_prefixes=["ZFEN-P","ZFEN-D"], gudid={"brand":"Zenith","n_di_ZFEN":93},
    notes="Neck symbols verified on rendered SSED page K-2 image.",
    sources=dict(indication=["ssed:P020018S040"], anatomy=["ssed:P020018S040"], sizes=["ssed:P020018S040"], fixation=["ssed:P020018S040"], materials=["ssed:P020018S040"], mri_status=["udi:Zenith"], approvals=["pma:P020018S040"], catalog_prefixes=["udi:Zenith"], gudid=["udi:Zenith"], us_commercial_status=["udi:Zenith"]))
add(id="cook-zbis", vendor="Cook", manufacturer_legal="William A. Cook Australia", product="Zenith Iliac Branch (ZBIS)", category="EVAR", subcategory="Iliac branch",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 8/8)",
    indication="With Zenith AAA devices and a covered bridging stent: aortoiliac or iliac aneurysms, preserving internal iliac flow when the common iliac distal seal is insufficient.",
    anatomy=dict(common_iliac_diameter_at_internal_iliac_min_mm=16, external_iliac_fixation="length >=20 mm, diameter 8-11 mm (outer wall)", internal_iliac_segment="length >=10 mm (20-30 preferred), diameter 7-10 mm (outer wall)", access="20 Fr (7.7 mm OD)"),
    sizes=dict(delivery_system="20 Fr (6.7 mm ID / 7.7 mm OD)"), materials="Woven polyester, stainless steel and nitinol Cook Z-stents, nitinol reinforcement rings, polyester/polypropylene sutures", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P020018", fda_supplement="S064", fda_supplement_date="2025-05-30"), catalog_prefixes=["ZBIS"], gudid={"brand":"COOK","n_di_ZBIS":8},
    sources=dict(indication=["ssed:P020018S064"], anatomy=["ssed:P020018S064"], sizes=["ssed:P020018S064"], materials=["ssed:P020018S064"], mri_status=["udi:COOK"], approvals=["pma:P020018S064"], catalog_prefixes=["udi:COOK"], gudid=["udi:COOK"], us_commercial_status=["udi:COOK"]))
add(id="cook-zenith-alpha-thoracic", vendor="Cook", manufacturer_legal="William Cook Europe ApS", product="Zenith Alpha Thoracic Endovascular Graft", category="TEVAR", subcategory="Thoracic",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID: 190 of 204 DIs)",
    indication="Isolated lesions of the descending thoracic aorta (not including dissections).", anatomy=dict(fixation_site_length_min_mm=20, aortic_diameter_mm="15-42 (outer wall to outer wall)"),
    sizes=dict(delivery_system_fr=[16,18,20]), fixation="Proximal uncovered stent + internal sealing stent with barbs; distal uncovered stent with barbs", materials="Nitinol stents, polyester graft, polyester and polypropylene sutures", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P140016", fda_original_date="2015-09-15"), catalog_prefixes=["ZTA-P","ZTA-PT","ZTA-D","ZTA-DE","ZTA2-PT"], gudid={"brand":"Zenith Alpha","n_di":204,"in_commercial_distribution":190},
    notes="GUDID also lists 'Zenith Alpha 2' proximal tapered components (ZTA2-PT); not researched as a separate row yet.",
    sources=dict(indication=["ssed:P140016"], anatomy=["ssed:P140016"], sizes=["ssed:P140016"], fixation=["ssed:P140016"], materials=["ssed:P140016"], mri_status=["udi:Zenith Alpha"], approvals=["pma:P140016"], catalog_prefixes=["udi:Zenith Alpha"], gudid=["udi:Zenith Alpha"], us_commercial_status=["udi:Zenith Alpha"]))
add(id="cook-zenith-tx2", vendor="Cook", manufacturer_legal="William Cook Europe ApS", product="Zenith TX2 TAA Endovascular Graft (Pro-Form)", category="TEVAR", subcategory="Thoracic",
    configuration="off-the-shelf", markets=["US (not in distribution)"], us_commercial_status="Not in commercial distribution (GUDID 0/70)",
    indication="Aneurysms or ulcers of the descending thoracic aorta.", anatomy=dict(fixation_site_length_min_mm=25, aortic_diameter_mm="24-38 (outer wall)"),
    sizes=dict(diameter_mm="28-42", delivery_system_fr={"28-34 mm":20,"36-42 mm":22}), fixation="Barbs on proximal covered stent and distal bare stent", materials="Stainless steel, polyester, solder (tin, silver), polypropylene, nitinol, gold", mri_status="MR Conditional (1.5T and 3.0T)",
    approvals=dict(fda_pma="P070016", fda_original_date="2008-05-21"), catalog_prefixes=["ZTEG","TBE","ESBE"], gudid={"brand":"Zenith TX2 Pro-Form","n_di":70,"in_commercial_distribution":0},
    sources=dict(us_commercial_status=["udi:Zenith TX2 Pro-Form"], indication=["ssed:P070016"], anatomy=["ssed:P070016"], sizes=["ssed:P070016"], fixation=["ssed:P070016"], materials=["ssed:P070016"], mri_status=["ssed:P070016"], approvals=["pma:P070016"], catalog_prefixes=["udi:Zenith TX2 Pro-Form"], gudid=["udi:Zenith TX2 Pro-Form"]))
add(id="cook-zenith-dissection", vendor="Cook", manufacturer_legal="William Cook Europe ApS", product="Zenith Dissection Endovascular System (TX2 Dissection Graft with Pro-Form + Dissection Stent)", category="TEVAR", subcategory="Thoracic (dissection)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID)",
    indication="Type B aortic dissection: graft seals entry tears / excludes aneurysm in chronic dissection; bare Dissection Stent supports distal delaminated aorta.",
    sizes=dict(graft_delivery_fr=[20,22], dissection_stent_delivery_fr=16), materials="Graft: woven polyester, stainless steel Cook-Z stents; Dissection Stent: nitinol; polyester/polypropylene sutures; gold", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P180001", fda_original_date="2018-12-31"), catalog_prefixes=["ZDEG-P","ZDEG-PT","ZDES"], gudid={"brand":"COOK","n_di_P180001":60},
    sources=dict(indication=["ssed:P180001"], sizes=["ssed:P180001"], materials=["ssed:P180001"], mri_status=["udi:COOK"], approvals=["pma:P180001"], catalog_prefixes=["udi:COOK"], gudid=["udi:COOK"], us_commercial_status=["udi:COOK"]))
add(id="cook-zenith-alpha-aaa", vendor="Cook", manufacturer_legal="William Cook Europe ApS", product="Zenith Alpha Abdominal Endovascular Graft", category="EVAR", subcategory="AAA main body",
    configuration="off-the-shelf", markets=["EU/international (no US PMA found)"], indication="Abdominal aortic or aortoiliac aneurysms having morphology suitable for endovascular repair.",
    sizes=dict(main_body_diameter_mm="22-36", introducer_sheath="16 Fr (5.3 mm ID / 6.0 mm OD) for 22-32 mm; 17 Fr (5.6 mm ID / 6.5 mm OD) for 36 mm"), catalog_prefixes=["ZIMB"],
    notes="CE certificate not checked.", sources=dict(indication=["cook:zalpha_aaa"], sizes=["cook:zalpha_aaa","cook:zalpha_portfolio"], catalog_prefixes=["cook:zalpha_aaa"]))
add(id="cook-tbranch", vendor="Cook", manufacturer_legal="William A. Cook Australia", product="Zenith t-Branch Thoracoabdominal Endovascular Graft", category="Complex EVAR", subcategory="Branched (TAAA, 4 fixed branches)",
    configuration="off-the-shelf", markets=["EU/international (no US PMA found)"], indication="High-risk patients with thoracoabdominal aneurysms not amenable to open repair, with suitable morphology.",
    anatomy=dict(proximal_fixation="length >=25 mm, diameter 24-30 mm (outer wall), angle <90°", visceral_aorta_diameter_mm=">25", celiac_sma_diameter_mm="6-10", renal_diameter_mm="4-8", access="iliac/femoral 22 Fr (8.5 mm OD); brachial/axillary 10 or 12 Fr"),
    sizes=dict(proximal_diameter_mm=34, distal_diameter_mm=18, body_length_mm=202, branches="celiac 8 mm, SMA 8 mm, renals 6 mm", introducer="22 Fr (7.3 mm ID) / 8.5 mm OD"), catalog_prefixes=["TBRANCH"],
    sources=dict(indication=["cook:tbranch","cook:tbranch_guide"], anatomy=["cook:tbranch_guide"], sizes=["cook:tbranch","cook:tbranch_guide"], catalog_prefixes=["cook:tbranch"]))
# ---- ENDOLOGIX ----
add(id="elx-afx2", vendor="Endologix", manufacturer_legal="Endologix LLC", product="AFX2 Bifurcated Endograft System", category="EVAR", subcategory="AAA main body (unibody, anatomical fixation)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 81/81)", mri_status="MR Conditional (GUDID)", approvals=dict(fda_pma="P040002"), catalog_prefixes=["BEA"],
    gudid={"brand":"AFX2 Bifurcated Endograft System","n_di":81,"in_commercial_distribution":81},
    notes="AFX2 approval supplement not identified (first AFX2-named openFDA record is a 30-day notice). Indications/sizes need AFX2 IFU. Older AFX (BA prefix) mostly out of distribution (GUDID 11/127).",
    sources=dict(mri_status=["udi:AFX2 Bifurcated Endograft System"], approvals=["pma:P040002"], catalog_prefixes=["udi:AFX2 Bifurcated Endograft System"], gudid=["udi:AFX2 Bifurcated Endograft System"], us_commercial_status=["udi:AFX2 Bifurcated Endograft System"]))
add(id="elx-vela", vendor="Endologix", manufacturer_legal="Endologix LLC", product="Vela Proximal Endograft System (AFX platform)", category="EVAR", subcategory="Aortic cuff/extension",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 20/20)", mri_status="MR Conditional (GUDID)", approvals=dict(fda_pma="P040002"), gudid={"brand":"Vela Proximal Endograft System","n_di":20,"in_commercial_distribution":20},
    sources=dict(mri_status=["udi:Vela Proximal Endograft System"], approvals=["pma:P040002"], gudid=["udi:Vela Proximal Endograft System"], us_commercial_status=["udi:Vela Proximal Endograft System"]))
add(id="elx-alto", vendor="Endologix", manufacturer_legal="Endologix LLC", product="Alto Abdominal Stent Graft System", category="EVAR", subcategory="AAA main body (polymer sealing ring, short neck)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 5 of 10)",
    indication="Infrarenal AAA; polymer sealing ring placed 7 mm below the inferior renal artery.",
    anatomy=dict(seal_location="7 mm below inferior renal artery", neck_diameter_mm="16-30 (inner wall, at 7 mm below inferior renal)", neck_angulation_max_deg=60, conicity="<10%", thrombus="<=8 mm thick", iliac_diameter_mm="8-25 (inner wall)", iliac_seal_length_min_mm=10),
    sizes=dict(aortic_body_stent_diameter_mm=[20,23,26,29,34], delivery_od_fr_max=15.4), fixation="Suprarenal: bare proximal stent with 8 anchors", materials="Low-permeability PTFE graft, nitinol stent, PEG-based polymer fill, FEP", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P120006", fda_supplement="S031", fda_supplement_date="2020-03-13"), catalog_prefixes=["TV-AB"], gudid={"brand":"Alto™ Abdominal Stent Graft System","n_di":10,"in_commercial_distribution":5},
    sources=dict(indication=["ssed:P120006S031"], anatomy=["ssed:P120006S031"], sizes=["udi:Alto™ Abdominal Stent Graft System","ssed:P120006S031"], fixation=["ssed:P120006S031"], materials=["ssed:P120006S031"], mri_status=["udi:Alto™ Abdominal Stent Graft System"], approvals=["pma:P120006S031"], catalog_prefixes=["udi:Alto™ Abdominal Stent Graft System"], gudid=["udi:Alto™ Abdominal Stent Graft System"], us_commercial_status=["udi:Alto™ Abdominal Stent Graft System"]))
add(id="elx-ovation-ix", vendor="Endologix", manufacturer_legal="Endologix LLC / TriVascular", product="Ovation iX Abdominal Stent Graft System", category="EVAR", subcategory="AAA main body (polymer sealing ring)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 5/5)", sizes=dict(aortic_body_diameter_mm=[20,23,26,29,34], catheter_gauge_fr=[14,15]), mri_status="MR Conditional (GUDID)", approvals=dict(fda_pma="P120006"),
    gudid={"brand":"Ovation iX Abdominal Stent Graft System","n_di":5,"in_commercial_distribution":5},
    notes="Original Ovation SSED (2012) indications (neck >=7 mm, 16-30 mm, angle by neck length; iliac 8-20 mm) name 'Ovation', not 'Ovation iX' — not applied.",
    sources=dict(sizes=["udi:Ovation iX Abdominal Stent Graft System"], mri_status=["udi:Ovation iX Abdominal Stent Graft System"], approvals=["pma:P120006"], gudid=["udi:Ovation iX Abdominal Stent Graft System"], us_commercial_status=["udi:Ovation iX Abdominal Stent Graft System"]))
add(id="elx-ovation-ix-iliac", vendor="Endologix", manufacturer_legal="Endologix LLC", product="Ovation iX Iliac Stent Graft (limbs/extensions)", category="EVAR", subcategory="Iliac limb",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 42 of 84)", sizes=dict(stent_diameter_mm=[10,12,14,16,18,22,28], stent_length_mm=[45,80,100,120,140,160], catheter_gauge_fr=[12,13,14,15,16]),
    mri_status="MR Conditional (GUDID)", approvals=dict(fda_pma="P120006"), gudid={"brand":"Ovation iX Iliac Stent Graft","n_di":84,"in_commercial_distribution":42},
    sources=dict(sizes=["udi:Ovation iX Iliac Stent Graft"], mri_status=["udi:Ovation iX Iliac Stent Graft"], approvals=["pma:P120006"], gudid=["udi:Ovation iX Iliac Stent Graft"], us_commercial_status=["udi:Ovation iX Iliac Stent Graft"]))
s("udi:search:incraft","openFDA UDI query brand_name:incraft (returned no matches, 2026-12-01)","https://api.fda.gov/device/udi.json?search=brand_name:incraft")
add(id="ta-treo", vendor="Terumo Aortic", manufacturer_legal="Bolton Medical, Inc.", product="TREO Abdominal Stent-Graft System", category="EVAR", subcategory="AAA main body (+ leg extensions, proximal cuffs)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 86 of 172)", indication="Infrarenal abdominal aortic and aorto-iliac aneurysms.",
    anatomy=dict(neck_length_min_mm=15, neck_diameter_mm="17-32", suprarenal_angulation_max_deg=45, infrarenal_angulation_max_deg=60, iliac="ID 8-13 mm with >=10 mm length, or >13-20 mm with >=15 mm length", min_treatment_length_cm=13, min_renal_to_bifurcation_cm=9),
    sizes=dict(main_body_proximal_diameter_mm=[20,22,24,26,28,30,33,36], leg_extension_distal_diameter_mm=[9,11,13,15,17,20,24], leg_extension_length_mm="80-160", proximal_cuff_diameter_mm=[20,22,24,26,28,30,33,36], straight_extension_diameter_mm=[9,11,13], delivery_profile_fr={"main body / cuff":[18,19],"legs":[13,14]}),
    fixation="Suprarenal barbed bare stent + second row of infrarenal barbs; lock stents in leg gates", materials="Nitinol stents sutured to woven polyester; Pt-Ir (90/10) markers", mri_status="MR Conditional",
    approvals=dict(fda_pma="P190015", fda_original_date="2020-05-04"), gudid={"brand":"TREO Abdominal Stent-Graft System","n_di":172,"in_commercial_distribution":86},
    sources=dict(indication=["ssed:P190015"], anatomy=["ssed:P190015"], sizes=["ssed:P190015","udi:TREO Abdominal Stent-Graft System"], fixation=["ssed:P190015"], materials=["ssed:P190015"], mri_status=["ssed:P190015","udi:TREO Abdominal Stent-Graft System"], approvals=["pma:P190015"], gudid=["udi:TREO Abdominal Stent-Graft System"], us_commercial_status=["udi:TREO Abdominal Stent-Graft System"]))
add(id="ta-relaypro", vendor="Terumo Aortic", manufacturer_legal="Bolton Medical, Inc.", product="RelayPro Thoracic Stent-Graft System (Bare Stent and NBS)", category="TEVAR", subcategory="Thoracic",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID: 2,246/2,247 + 141/141 NBS)",
    indication="Fusiform and saccular aneurysms / penetrating atherosclerotic ulcers of the descending thoracic aorta (original US label, P200045).",
    anatomy=dict(neck_diameter_mm="20-42", proximal_neck_length_min_mm={"Bare Stent 24-28 mm":15,"Bare Stent 30-38 mm":20,"Bare Stent 40-46 mm":25,"NBS 24-38 mm":25,"NBS 40-46 mm":30}, distal_neck_length_min_mm={"24-38 mm":25,"40-46 mm":30}),
    sizes=dict(gudid_diameter_mm=[22,24,26,28,30,32,34,36,38,40,42,44,46], delivery_od_fr={"Bare Stent":"19-22","NBS":"19-23"}, working_length_cm=90),
    fixation="Proximal bare stent configuration or non-bare-stent (NBS); S-shaped nitinol longitudinal strut", materials="Nitinol stents, woven polyester, polyester suture, Pt-Ir markers", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P200045", fda_original_date="2021-08-05"), gudid={"brand":["RelayPro Thoracic Stent-Graft System","RelayPro NBS Thoracic Stent-Graft System"],"n_di":2388},
    notes="Later supplements may have added dissection/BTAI indications — not checked yet.",
    sources=dict(indication=["ssed:P200045"], anatomy=["ssed:P200045"], sizes=["udi:RelayPro Thoracic Stent-Graft System","ssed:P200045"], fixation=["ssed:P200045"], materials=["ssed:P200045"], mri_status=["udi:RelayPro Thoracic Stent-Graft System"], approvals=["pma:P200045"], gudid=["udi:RelayPro Thoracic Stent-Graft System","udi:RelayPro NBS Thoracic Stent-Graft System"], us_commercial_status=["udi:RelayPro Thoracic Stent-Graft System"]))
add(id="ta-relayplus", vendor="Terumo Aortic", manufacturer_legal="Bolton Medical, Inc.", product="Relay Plus Thoracic Stent-Graft System", category="TEVAR", subcategory="Thoracic",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="Partially in distribution (GUDID 82 of 164)", indication="Fusiform and saccular aneurysms / PAU of the descending thoracic aorta.",
    anatomy=dict(neck_diameter_mm="19-42", proximal_neck_length_mm="15-25 (by device diameter)", distal_neck_length_mm="25-30 (by device diameter)"),
    sizes=dict(gudid_diameter_mm=[22,24,26,28,30,32,34,36,38,40,42,44,46], delivery_od_fr="22-26", working_length_cm=90), fixation="Proximal bare stent with apex release mechanism", materials="Nitinol stents sutured to polyester; nitinol spiral support strut; Pt-Ir markers", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P110038", fda_original_date="2012-09-21"), gudid={"brand":"Relay Plus Thoracic Stent-Graft System","n_di":164,"in_commercial_distribution":82},
    sources=dict(indication=["ssed:P110038"], anatomy=["ssed:P110038"], sizes=["udi:Relay Plus Thoracic Stent-Graft System","ssed:P110038"], fixation=["ssed:P110038"], materials=["ssed:P110038"], mri_status=["udi:Relay Plus Thoracic Stent-Graft System"], approvals=["pma:P110038"], gudid=["udi:Relay Plus Thoracic Stent-Graft System"], us_commercial_status=["udi:Relay Plus Thoracic Stent-Graft System"]))
add(id="ta-thoraflex", vendor="Terumo Aortic", manufacturer_legal="Vascutek Ltd.", product="Thoraflex Hybrid (Plexus 4 / Ante-Flo)", category="Arch (open surgical hybrid)", subcategory="Frozen elephant trunk hybrid graft",
    configuration="off-the-shelf", markets=["US"], indication="Open surgical repair/replacement of aortic arch and descending aorta, with or without ascending aorta, for aneurysm and/or dissection.",
    materials="Polyester, nitinol, tantalum, bovine-origin material", approvals=dict(fda_pma="P210006", fda_original_date="2022-04-19", product_code="QSK"), notes="Open-surgery device; scope decision for Jeff.",
    sources=dict(indication=["ssed:P210006"], materials=["ssed:P210006"], approvals=["pma:P210006"]))
add(id="ta-anaconda-cm", vendor="Terumo Aortic", manufacturer_legal="Vascutek Ltd.", product="Anaconda Stent-Graft System (Custom Made, incl. fenestrated)", category="Complex EVAR", subcategory="Fenestrated (custom-made)",
    configuration="custom-made", markets=["Outside US only"], indication="Custom per prescribing clinician for FEVAR-suitable morphology; also isolated iliac repair.",
    anatomy=dict(neck_diameter_mm="16-32.5 (native)", neck_angulation_max_deg=90, iliac_min_diameter_mm=8.5, distal_fixation_length_min_mm=20),
    sizes=dict(proximal_ring_diameter_mm="19-36", peak_to_bifurcation_mm="25-100 (overall up to 125)", sheath_od_fr=[20,22]),
    fixation="Infrarenal: three or four hooks on the proximal ring", materials="Woven PET (polyester) body; nitinol ring stents; nitinol-reinforced fenestrations",
    notes="Off-the-shelf Anaconda (OLB catalog) not yet researched.",
    sources=dict(indication=["terumo:anaconda_cm"], markets=["terumo:anaconda_cm_page"], anatomy=["terumo:anaconda_cm"], sizes=["terumo:anaconda_cm"], fixation=["terumo:anaconda_cm"], materials=["terumo:anaconda_cm"]))
add(id="cordis-incraft", vendor="Cordis", manufacturer_legal="Cordis US Corp.", product="INCRAFT AAA Stent Graft System", category="EVAR", subcategory="AAA main body (ultra-low profile)",
    configuration="off-the-shelf", markets=["US (approved)"], us_commercial_status="No GUDID records found (US distribution unconfirmed)",
    indication="Infrarenal AAA with adequate but complex iliac/femoral morphology (tortuous, calcified, small).",
    anatomy=dict(neck_length_min_mm=10, neck_diameter_mm="17-31", infrarenal_and_suprarenal_angulation_max_deg=60, iliac_diameter_mm="7-22", iliac_fixation_length_min_mm=15, min_treatment_length_mm=128, other="neck suitable for suprarenal fixation"),
    sizes=dict(bifurcate_diameter_mm=[22,26,30,34], bifurcate_delivery_od_fr={"22/26/30 mm":14,"34 mm":16}, iliac_limb_diameter_mm="10-24", iliac_delivery_od_fr={"10-20 mm":12,"24 mm":13}),
    fixation="Suprarenal: flared bare transrenal stent with 8 or 10 laser-cut barbs", materials="Seamless woven polyester (PET), laser-cut nitinol stent rings, PTFE, tantalum and Pt-Ir markers", mri_status="MR Conditional",
    approvals=dict(fda_pma="P150002", fda_original_date="2018-11-27"),
    sources=dict(indication=["ssed:P150002"], anatomy=["ssed:P150002"], sizes=["ssed:P150002"], fixation=["ssed:P150002"], materials=["ssed:P150002"], mri_status=["ssed:P150002"], approvals=["pma:P150002"], us_commercial_status=["udi:search:incraft"]))
add(id="endospan-nexus", vendor="Artivion / Endospan", manufacturer_legal="Endospan Ltd. (distributed by Artivion)", product="NEXUS Aortic Arch Stent Graft System", category="TEVAR", subcategory="Branched (arch)",
    configuration="off-the-shelf", markets=["US"], us_commercial_status="In commercial distribution (GUDID 65/65)", indication="Chronic dissections involving the aortic arch in patients at high risk for open repair.",
    anatomy=dict(ascending_native_landing="30-39 mm diameter, >=30 mm length", ascending_surgical_graft_landing="26-39 mm diameter, >=30 mm length", brachiocephalic_landing="12.5-19.5 mm diameter, >=20 mm length", descending_landing="28-42 mm diameter, >=30 mm length"),
    sizes=dict(delivery_od_fr=20), materials="Nitinol stents sewn to polyester fabric; tantalum markers", mri_status="MR Conditional (GUDID)",
    approvals=dict(fda_pma="P250033", fda_original_date="2026-04-02", product_code="SDZ"), gudid={"brand":"NEXUS Aortic Arch Stent Graft System","n_di":65,"in_commercial_distribution":65},
    sources=dict(indication=["ssed:P250033"], anatomy=["ssed:P250033"], sizes=["ssed:P250033"], materials=["ssed:P250033"], mri_status=["udi:NEXUS Aortic Arch Stent Graft System"], approvals=["pma:P250033"], gudid=["udi:NEXUS Aortic Arch Stent Graft System"], us_commercial_status=["udi:NEXUS Aortic Arch Stent Graft System"], vendor=["art:products"]))
add(id="art-etegra", vendor="Artivion", manufacturer_legal="JOTEC GmbH (Artivion)", product="E-tegra Stent Graft System", category="EVAR", subcategory="AAA main body", configuration="off-the-shelf", markets=["Outside US (no FDA PMA found)"],
    fixation="Suprarenal: proximal laser-cut stent with hooks", notes="Specs need E-tegra IFU / sizing sheet.", sources=dict(fixation=["art:etegra"]))
add(id="art-eliac", vendor="Artivion", manufacturer_legal="JOTEC GmbH (Artivion)", product="E-liac Stent Graft System", category="EVAR", subcategory="Iliac branch", configuration="off-the-shelf", markets=["Outside US (no FDA PMA found)"],
    indication="Unilateral or bilateral aorto-iliac or isolated iliac aneurysms (hypogastric preservation).", sources=dict(indication=["art:eliac","art:products"]))
add(id="art-enside", vendor="Artivion", manufacturer_legal="JOTEC GmbH (Artivion)", product="E-nside TAAA Multibranch Stent Graft System", category="Complex EVAR", subcategory="Branched (inner branch, TAAA)", configuration="off-the-shelf", markets=["Outside US (no FDA PMA found)"],
    indication="Thoracoabdominal aneurysms (pre-cannulated inner-branch off-the-shelf).", sizes=dict(precannulation="four 0.018 in (ID) tubes to the inner branches"), sources=dict(indication=["art:enside"], sizes=["art:enside"]))
add(id="art-extra-design", vendor="Artivion", manufacturer_legal="JOTEC GmbH (Artivion)", product="E-xtra Design MultiBranch Stent Graft System", category="Complex EVAR", subcategory="Branched/fenestrated (custom-made)", configuration="custom-made", markets=["Outside US"],
    indication="Individual patient-tailored configurations in the thoracoabdominal aorta.", sources=dict(indication=["art:products"]))
add(id="art-evita-open-neo", vendor="Artivion", manufacturer_legal="JOTEC GmbH (Artivion)", product="E-vita Open Neo Hybrid Stent Graft System", category="Arch (open surgical hybrid)", subcategory="Frozen elephant trunk hybrid graft", configuration="off-the-shelf", markets=["Outside US (no FDA PMA found)"],
    indication="Aortic arch and descending thoracic aorta repair with the frozen elephant trunk technique (straight, branched, trifurcated).", notes="Open-surgery device; scope decision for Jeff.", sources=dict(indication=["art:evita"]))
add(id="art-amds", vendor="Artivion", manufacturer_legal="Artivion, Inc.", product="AMDS Hybrid Prosthesis", category="Arch (open surgical hybrid)", subcategory="Uncovered dissection stent (open-repair adjunct)", configuration="off-the-shelf", markets=["US"],
    indication="Acute DeBakey Type I dissection with malperfusion, primary entry tear in ascending aorta, open repair within 0-14 days.", materials="Braided nitinol uncovered stent, PTFE felt cuff, PET sutures",
    approvals=dict(fda_pma="P250055", fda_original_date="2026-06-26", product_code="QSK"), notes="Uncovered stent, not a stent graft; scope decision for Jeff.", sources=dict(indication=["ssed:P250055"], materials=["ssed:P250055"], approvals=["pma:P250055"]))
add(id="lombard-aorfix", vendor="Lombard Medical", manufacturer_legal="Lombard Medical Limited", product="Aorfix AAA Flexible Stent Graft System", category="EVAR", subcategory="AAA main body (high neck angulation)",
    configuration="off-the-shelf", markets=["US (status uncertain)"], us_commercial_status="GUDID still lists In Commercial Distribution (602 body DIs) — company status needs checking",
    indication="Abdominal aortic and aorto-iliac aneurysms incl. neck angulation up to and including 90°.",
    anatomy=dict(neck_diameter_mm="19-29", neck_length_min_mm=15, neck_angulation_max_deg=90, common_iliac_diameter_mm="9-19", distal_fixation_length_min_mm=15),
    sizes=dict(main_body_proximal_diameter_mm="24-31", distal_diameter_mm="10-20 (2 mm steps)", delivery_fr={"main body":22,"contralateral leg":20}),
    fixation="Infrarenal: four pairs of hooks at proximal end", materials="Nitinol stent rings and hooks, polyester graft and sutures, tantalum markers", mri_status="MR Conditional",
    approvals=dict(fda_pma="P110032", fda_original_date="2013-02-14"), gudid={"brand":"Aorfix AAA Stent Graft Body with Aorflex Delivery System","n_di":602},
    sources=dict(indication=["ssed:P110032"], anatomy=["ssed:P110032"], sizes=["ssed:P110032"], fixation=["ssed:P110032"], materials=["ssed:P110032"], mri_status=["ssed:P110032","udi:Aorfix AAA Stent Graft Body with Aorflex Delivery System"], approvals=["pma:P110032"], gudid=["udi:Aorfix AAA Stent Graft Body with Aorflex Delivery System"], us_commercial_status=["udi:Aorfix AAA Stent Graft Body with Aorflex Delivery System"]))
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
