# Sources — Endovascular Grafts dataset (Phase 1)

Built 2026-12-01. Every non-null product field carries its own source URL in products.json. Only official sources were used: FDA PMA database / SSEDs (accessdata.fda.gov), FDA GUDID via openFDA (api.fda.gov/device/udi), openFDA PMA API, and manufacturer pages/IFUs. No third-party mirrors, pricing or contract terms.

## Source registry (products.json)

| id | title | url | fields citing |
|---|---|---|---|
| `pma:P100021` | FDA PMA database record P100021 (Endurant) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P100021 | 5 |
| `pma:P100021S011` | FDA PMA database record P100021S011 (Endurant II) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P100021S011 | 1 |
| `pma:P100021S039` | FDA PMA database record P100021S039 (Endurant IIs) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P100021S039 | 1 |
| `pma:P100040` | FDA PMA database record P100040 (Valiant Thoracic) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P100040 | 0 |
| `pma:P100040S012` | FDA PMA database record P100040S012 (Valiant Captivia) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P100040S012 | 1 |
| `pma:P100040S036` | FDA PMA database record P100040S036 (Valiant Navion) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P100040S036 | 1 |
| `pma:P020004` | FDA PMA database record P020004 (GORE EXCLUDER AAA) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P020004 | 1 |
| `pma:P020004S123` | FDA PMA database record P020004S123 (GORE EXCLUDER IBE) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P020004S123 | 1 |
| `pma:P200030` | FDA PMA database record P200030 (GORE EXCLUDER Conformable) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P200030 | 1 |
| `pma:P200030S014` | FDA PMA database record P200030S014 (EXCLUDER Conformable expanded indication) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P200030S014 | 1 |
| `pma:P040043` | FDA PMA database record P040043 (GORE TAG) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P040043 | 0 |
| `pma:P040043S051` | FDA PMA database record P040043S051 (Conformable GORE TAG all-lesions) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P040043S051 | 1 |
| `pma:P040043S106` | FDA PMA database record P040043S106 (GORE TAG with ACTIVE CONTROL) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P040043S106 | 1 |
| `pma:P210032` | FDA PMA database record P210032 (GORE TAG TBE) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P210032 | 1 |
| `pma:P210032S015` | FDA PMA database record P210032S015 (TBE arch indication) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P210032S015 | 1 |
| `pma:P230023` | FDA PMA database record P230023 (GORE TAMBE) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P230023 | 1 |
| `pma:P020018` | FDA PMA database record P020018 (Zenith AAA) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P020018 | 1 |
| `pma:P020018S003` | FDA PMA database record P020018S003 (Zenith Flex AAA) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P020018S003 | 1 |
| `pma:P020018S040` | FDA PMA database record P020018S040 (Zenith Fenestrated AAA) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P020018S040 | 1 |
| `pma:P020018S064` | FDA PMA database record P020018S064 (Zenith Iliac Branch) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P020018S064 | 1 |
| `pma:P070016` | FDA PMA database record P070016 (Zenith TX2 TAA) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P070016 | 1 |
| `pma:P140016` | FDA PMA database record P140016 (Zenith Alpha Thoracic) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P140016 | 1 |
| `pma:P180001` | FDA PMA database record P180001 (Zenith Dissection) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P180001 | 1 |
| `pma:P040002` | FDA PMA database record P040002 (Endologix Powerlink/AFX) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P040002 | 2 |
| `pma:P120006` | FDA PMA database record P120006 (Ovation) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P120006 | 2 |
| `pma:P120006S031` | FDA PMA database record P120006S031 (Alto) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P120006S031 | 1 |
| `pma:P190015` | FDA PMA database record P190015 (TREO) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P190015 | 1 |
| `pma:P200045` | FDA PMA database record P200045 (RelayPro) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P200045 | 1 |
| `pma:P110038` | FDA PMA database record P110038 (Relay Plus) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P110038 | 1 |
| `pma:P150002` | FDA PMA database record P150002 (INCRAFT) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P150002 | 1 |
| `pma:P250033` | FDA PMA database record P250033 (NEXUS Aortic Arch) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250033 | 1 |
| `pma:P110032` | FDA PMA database record P110032 (Aorfix) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P110032 | 1 |
| `pma:P210006` | FDA PMA database record P210006 (Thoraflex Hybrid) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P210006 | 1 |
| `pma:P250055` | FDA PMA database record P250055 (AMDS Hybrid) | https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P250055 | 1 |
| `ssed:P100021S063` | FDA SSED P100021S063 (Endurant II/IIs with Heli-FX) | https://www.accessdata.fda.gov/cdrh_docs/pdf10/P100021S063B.pdf | 7 |
| `ssed:P100040S012` | FDA SSED P100040S012 (Valiant Captivia) | https://www.accessdata.fda.gov/cdrh_docs/pdf10/P100040S012B.pdf | 4 |
| `ssed:P100040S036` | FDA SSED P100040S036 (Valiant Navion) | https://www.accessdata.fda.gov/cdrh_docs/pdf10/P100040S036B.pdf | 6 |
| `ssed:P020004S123` | FDA SSED P020004S123 (GORE EXCLUDER IBE) | https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020004S123B.pdf | 8 |
| `ssed:P200030` | FDA SSED P200030 (EXCLUDER Conformable) | https://www.accessdata.fda.gov/cdrh_docs/pdf20/P200030B.pdf | 4 |
| `ssed:P200030S014` | FDA SSED P200030S014 (EXCLUDER Conformable S014) | https://www.accessdata.fda.gov/cdrh_docs/pdf20/P200030S014B.pdf | 3 |
| `ssed:P040043S051` | FDA SSED P040043S051 (CTAG) | https://www.accessdata.fda.gov/cdrh_docs/pdf4/P040043S051B.pdf | 4 |
| `ssed:P210032` | FDA SSED P210032 (TBE) | https://www.accessdata.fda.gov/cdrh_docs/pdf21/P210032B.pdf | 2 |
| `ssed:P210032S015` | FDA SSED P210032S015 (TBE arch) | https://www.accessdata.fda.gov/cdrh_docs/pdf21/P210032S015B.pdf | 4 |
| `ssed:P230023` | FDA SSED P230023 (TAMBE) | https://www.accessdata.fda.gov/cdrh_docs/pdf23/P230023B.pdf | 6 |
| `ssed:P020018` | FDA SSED P020018 (Zenith AAA) | https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020018B.pdf | 0 |
| `ssed:P020018S040` | FDA SSED P020018S040 (Zenith Fenestrated) | https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020018S040B.pdf | 5 |
| `ssed:P020018S064` | FDA SSED P020018S064 (Zenith Iliac Branch) | https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020018S064B.pdf | 4 |
| `ssed:P070016` | FDA SSED P070016 (Zenith TX2) | https://www.accessdata.fda.gov/cdrh_docs/pdf7/P070016B.pdf | 6 |
| `ssed:P140016` | FDA SSED P140016 (Zenith Alpha Thoracic) | https://www.accessdata.fda.gov/cdrh_docs/pdf14/P140016B.pdf | 5 |
| `ssed:P180001` | FDA SSED P180001 (Zenith Dissection) | https://www.accessdata.fda.gov/cdrh_docs/pdf18/P180001B.pdf | 3 |
| `ssed:P120006` | FDA SSED P120006 (Ovation) | https://www.accessdata.fda.gov/cdrh_docs/pdf12/P120006B.pdf | 0 |
| `ssed:P120006S031` | FDA SSED P120006S031 (Alto) | https://www.accessdata.fda.gov/cdrh_docs/pdf12/P120006S031B.pdf | 5 |
| `ssed:P190015` | FDA SSED P190015 (TREO) | https://www.accessdata.fda.gov/cdrh_docs/pdf19/P190015B.pdf | 6 |
| `ssed:P200045` | FDA SSED P200045 (RelayPro) | https://www.accessdata.fda.gov/cdrh_docs/pdf20/P200045B.pdf | 5 |
| `ssed:P110038` | FDA SSED P110038 (Relay Plus) | https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110038B.pdf | 5 |
| `ssed:P150002` | FDA SSED P150002 (INCRAFT) | https://www.accessdata.fda.gov/cdrh_docs/pdf15/P150002B.pdf | 6 |
| `ssed:P250033` | FDA SSED P250033 (NEXUS) | https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250033B.pdf | 4 |
| `ssed:P110032` | FDA SSED P110032 (Aorfix) | https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110032B.pdf | 6 |
| `ssed:P210006` | FDA SSED P210006 (Thoraflex Hybrid) | https://www.accessdata.fda.gov/cdrh_docs/pdf21/P210006B.pdf | 2 |
| `ssed:P250055` | FDA SSED P250055 (AMDS) | https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250055B.pdf | 2 |
| `udi:Endurant® II` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Endurant® II" (device_sizes, mri_safety, distribution status, catalog numbers) | https://accessgudid.nlm.nih.gov/devices/search?query=Endurant+II | 5 |
| `udi:Endurant® IIs` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Endurant® IIs" (device_sizes, mri_safety, distribution status, catalog numbers) | https://accessgudid.nlm.nih.gov/devices/search?query=Endurant+IIs | 4 |
| `udi:VALIANT® Captivia` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "VALIANT® Captivia" (device_sizes, mri_safety, distribution status, catalog numbers) | https://accessgudid.nlm.nih.gov/devices/search?query=VALIANT+Captivia | 4 |
| `udi:Valiant Navion™` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Valiant Navion™" (device_sizes, mri_safety, distribution status, catalog numbers) | https://accessgudid.nlm.nih.gov/devices/search?query=Valiant+Navion | 4 |
| `udi:GORE EXCLUDER AAA Endoprosthesis` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE EXCLUDER AAA Endoprosthesis" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20EXCLUDER%20AAA%20Endoprosthesis%22&limit=100 | 5 |
| `udi:GORE EXCLUDER AAA Endoprosthesis with C3 Delivery` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE EXCLUDER AAA Endoprosthesis with C3 Delivery" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20EXCLUDER%20AAA%20Endoprosthesis%20with%20C3%20Delivery%22&limit=100 | 3 |
| `udi:GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE EXCLUDER Conf AAA Endo - Trunk-Ipsilateral" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20EXCLUDER%20Conf%20AAA%20Endo%20-%20Trunk-Ipsilateral%22&limit=100 | 5 |
| `udi:GORE EXCLUDER Conf AAA Endo - Aortic Extender` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE EXCLUDER Conf AAA Endo - Aortic Extender" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20EXCLUDER%20Conf%20AAA%20Endo%20-%20Aortic%20Extender%22&limit=100 | 2 |
| `udi:GORE EXCLUDER Iliac Branch Endoprosthesis` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE EXCLUDER Iliac Branch Endoprosthesis" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20EXCLUDER%20Iliac%20Branch%20Endoprosthesis%22&limit=100 | 5 |
| `udi:GORE TAG Conformable Thoracic Stent Graft` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE TAG Conformable Thoracic Stent Graft" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20TAG%20Conformable%20Thoracic%20Stent%20Graft%22&limit=100 | 5 |
| `udi:GORE TAG Conformable Thoracic Endoprosthesis` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE TAG Conformable Thoracic Endoprosthesis" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20TAG%20Conformable%20Thoracic%20Endoprosthesis%22&limit=100 | 2 |
| `udi:GORE TAG Thoracic Branch Endoprosthesis` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE TAG Thoracic Branch Endoprosthesis" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22GORE%20TAG%20Thoracic%20Branch%20Endoprosthesis%22&limit=100 | 5 |
| `udi:GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "GORE® EXCLUDER® Thoracoabdominal Branch Endoprosthesis" (device_sizes, mri_safety, distribution status, catalog numbers) | https://accessgudid.nlm.nih.gov/devices/search?query=GORE+EXCLUDER+Thoracoabdominal+Branch+Endoprosthesis | 5 |
| `udi:Zenith` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Zenith" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Zenith%22&limit=100 | 7 |
| `udi:COOK` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "COOK" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22COOK%22&limit=100 | 8 |
| `udi:Zenith Alpha` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Zenith Alpha" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Zenith%20Alpha%22&limit=100 | 4 |
| `udi:Zenith Flex` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Zenith Flex" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Zenith%20Flex%22&limit=100 | 4 |
| `udi:Zenith Spiral-Z` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Zenith Spiral-Z" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Zenith%20Spiral-Z%22&limit=100 | 4 |
| `udi:Zenith Renu` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Zenith Renu" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Zenith%20Renu%22&limit=100 | 4 |
| `udi:Zenith TX2 Pro-Form` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Zenith TX2 Pro-Form" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Zenith%20TX2%20Pro-Form%22&limit=100 | 3 |
| `udi:AFX2 Bifurcated Endograft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "AFX2 Bifurcated Endograft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22AFX2%20Bifurcated%20Endograft%20System%22&limit=100 | 4 |
| `udi:Alto™ Abdominal Stent Graft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Alto™ Abdominal Stent Graft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://accessgudid.nlm.nih.gov/devices/search?query=Alto+Abdominal+Stent+Graft+System | 5 |
| `udi:Ovation iX Abdominal Stent Graft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Ovation iX Abdominal Stent Graft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Ovation%20iX%20Abdominal%20Stent%20Graft%20System%22&limit=100 | 4 |
| `udi:Ovation iX Iliac Stent Graft` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Ovation iX Iliac Stent Graft" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Ovation%20iX%20Iliac%20Stent%20Graft%22&limit=100 | 4 |
| `udi:TREO Abdominal Stent-Graft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "TREO Abdominal Stent-Graft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22TREO%20Abdominal%20Stent-Graft%20System%22&limit=100 | 4 |
| `udi:RelayPro Thoracic Stent-Graft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "RelayPro Thoracic Stent-Graft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22RelayPro%20Thoracic%20Stent-Graft%20System%22&limit=100 | 4 |
| `udi:RelayPro NBS Thoracic Stent-Graft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "RelayPro NBS Thoracic Stent-Graft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22RelayPro%20NBS%20Thoracic%20Stent-Graft%20System%22&limit=100 | 1 |
| `udi:Relay Plus Thoracic Stent-Graft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Relay Plus Thoracic Stent-Graft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Relay%20Plus%20Thoracic%20Stent-Graft%20System%22&limit=100 | 4 |
| `udi:NEXUS Aortic Arch Stent Graft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "NEXUS Aortic Arch Stent Graft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22NEXUS%20Aortic%20Arch%20Stent%20Graft%20System%22&limit=100 | 3 |
| `udi:Aorfix AAA Stent Graft Body with Aorflex Delivery System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Aorfix AAA Stent Graft Body with Aorflex Delivery System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Aorfix%20AAA%20Stent%20Graft%20Body%20with%20Aorflex%20Delivery%20System%22&limit=100 | 3 |
| `udi:Vela Proximal Endograft System` | FDA AccessGUDID (openFDA UDI / AccessGUDID search), brand "Vela Proximal Endograft System" (device_sizes, mri_safety, distribution status, catalog numbers) | https://api.fda.gov/device/udi.json?search=brand_name.exact:%22Vela%20Proximal%20Endograft%20System%22&limit=100 | 3 |
| `mdt:endurant` | Medtronic US HCP page: Endurant II/IIs (indications, ordering tables, MRI) | https://www.medtronic.com/en-us/healthcare-professionals/products/cardiovascular/aortic/aortic-stent-grafts/endurant-ii-stent-graft-system.html | 24 |
| `mdt:captivia` | Medtronic US HCP page: Valiant with Captivia (indications, ordering tables) | https://www.medtronic.com/en-us/healthcare-professionals/products/cardiovascular/aortic/aortic-stent-grafts/valiant-thoracic-stent-graft-with-captivia-delivery-system.html | 4 |
| `mdt:navion` | Medtronic US page: Valiant Navion recall information (global voluntary recall Feb 2021) | https://www.medtronic.com/en-us/healthcare-professionals/products/cardiovascular/aortic/aortic-stent-grafts/valiant-navion-thoracic-stent-graft-system.html | 1 |
| `gore:excluder` | Gore Medical page: GORE EXCLUDER AAA Endoprosthesis (US indications) | https://www.goremedical.com/products/excluder | 2 |
| `gore:cexc` | Gore Medical page: GORE EXCLUDER Conformable AAA with ACTIVE CONTROL (US indications, materials) | https://www.goremedical.com/products/excluder-conformable | 4 |
| `cook:zalpha_aaa` | Cook Medical EU product page: Zenith Alpha Abdominal Bifurcated Main Body (specifications) | https://www.cookmedical.eu/products/977b51c2-4dbe-4563-a11a-d53bf34feef6/ | 3 |
| `cook:zalpha_portfolio` | Cook Medical EU Physician's portfolio D16458 (Zenith Alpha Abdominal introducer diameters) | https://www.cookmedical.eu/aortic-intervention/wp-content/uploads/sites/4/2015/05/D16458-EN_Int.pdf | 1 |
| `cook:tbranch` | Cook Medical EU product page: Zenith t-Branch (specifications) | https://www.cookmedical.eu/products/b50ed018-b896-4645-b24f-853a12dfff2c/ | 3 |
| `cook:tbranch_guide` | Cook Medical 'Guidelines for Planning and Sizing a Zenith t-Branch' handbook | https://mobileportfolio.cookmedical.com/portfolio/view/16261 | 3 |
| `terumo:anaconda_cm` | Terumo Aortic brochure: Anaconda Stent-Graft System (Custom Made) PM-10240 | https://terumoaortic.com/wp-content/uploads/2026/05/Anaconda-Custom-Made-Brochure-A4-PM-10240.pdf | 5 |
| `terumo:anaconda_cm_page` | Terumo Aortic page: Anaconda Custom Made (not available in USA) | https://terumoaortic.com/custom-solutions/anaconda-custom-made/ | 1 |
| `art:products` | Artivion products page (aortic portfolio; NEXUS distributed by Artivion, made by Endospan) | https://www.artivion.com/products/ | 3 |
| `art:etegra` | Artivion product page: E-tegra | https://www.artivion.com/product/e-tegra/ | 1 |
| `art:eliac` | Artivion product page: E-liac | https://www.artivion.com/product/e-liac/ | 1 |
| `art:enside` | Artivion product page: E-nside TAAA | https://www.artivion.com/product/e-nside-taaa/ | 2 |
| `art:evita` | Artivion product page: E-vita Open Neo | https://www.artivion.com/product/e-vita-open-neo/ | 1 |

Other URLs cited directly:

- https://api.fda.gov/device/udi.json?search=brand_name:incraft (1)

## SSEDs downloaded (raw/ssed/)

P020004S123B, P020018B, P020018S040B, P020018S064B, P040002B, P040043B, P040043S040B, P040043S051B, P070016B, P100021B, P100021S063B, P100040B, P100040S012B, P100040S036B, P110032B, P110038B, P120006B, P120006S031B, P140016B, P150002B, P180001B, P190015B, P200030B, P200030S014B, P200045B, P210006B, P210032B, P210032S015B, P230023B, P250033B, P250055B

## Method notes

- GUDID: openFDA `device/udi.json` queried by exact brand_name; fields used: mri_safety, device_sizes, catalog_number, commercial_distribution_status. Raw responses in raw/udi/.
- PMA numbers/decision dates: openFDA `device/pma.json` by product code (MIH, PFV, QZK, SDZ), raw/pma_*.json, cross-checked against the PMA database page.
- Symbol check: the PDF text layer dropped the ≥/≤ symbols in the ZFEN (P020018S040) and TAMBE (P230023) SSED indications. Those pages were rendered to images and read visually: ZFEN neck ≥4 mm, diameter ≥19 and ≤31 mm, angles <45°; TAMBE neck angle ≤60°, branch seal ≥15 mm, visceral aorta ≥20 mm.
- Exact-model rule: Zenith Flex was not given Zenith AAA (P020018) SSED facts, and Ovation iX was not given original Ovation facts, because those SSEDs name a different model.
- Cook catalog numbers encode sizes; they were not decoded (that would be inference).

## Blocked / failed sources

- medtronic.com via curl returned a stub page; WebFetch was used instead.
- The Medtronic Valiant Captivia product URL first returned 404; the current URL was found by search.
- No GUDID records for Cordis INCRAFT (the search URL is recorded as the source for its status).
- C3 and AFX2 approval supplements not identified (first records are 30-day notices).
- CE-mark data not researched; CE fields are null.

## pieces_per_case.json

PubMed: 18572352 (VALOR), 22832267 (VALOR II), 28527926 (Relay US pivotal), 21111560 (RESTORE), 24161724 (Varu hybrid-room EVAR). FDA SSED pivotal figures listed separately: P200030, P200030S014, P100040S036, P110038.

## codes.json (CMS official files)

- ICD-10-CM FY2027: https://www.cms.gov/files/zip/2027-code-descriptions-tabular-order.zip
- ICD-10-PCS FY2027: https://www.cms.gov/files/zip/2027-icd-10-pcs-order-file-long-abbreviated-titles.zip
- MS-DRG v44 definitions manual (FY2027 final rule): https://www.cms.gov/files/zip/fy2027-fr-icd10-ms-drg-definitions-manual-files-v44.zip
- CPT codes and short descriptors: CMS PFS RVU27A https://www.cms.gov/files/zip/rvu27a-updated-11-24-2026.zip (CY2026 RVU26D was used for comparison).
