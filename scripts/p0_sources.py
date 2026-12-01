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
