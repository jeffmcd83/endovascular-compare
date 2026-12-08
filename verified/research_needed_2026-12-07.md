# Endovascular Grafts guide: research still needed (2026-12-07)

This list follows the v1.3 release (pass 07 data). It covers every blank cell that applies to a product's subcategory. There are **122 blank cells across 31 products**:

| Group | Products (items) | Blank cells |
|---|---|---|
| A. US-marketed, core attributes | 17 | 52 |
| B. US-marketed, identifier fields only (catalog prefixes, GUDID record) | 6 | 19 (incl. identifier cells on section A products) |
| C. CE / non-US | 8 | 51 |
| **Total** | **31** | **122** |

Rules for any value you send back: official sources only, and the source must name the **exact model**. Please don't use third-party document mirrors, and don't carry a value over from a sibling model. If the only source names a different generation (for example "Ovation" for "Ovation iX"), tell me and I'll record it as a note instead of a value.

## How to send values back

For each value, send one line (or one row) with:

1. **Product**: the exact model name as written below.
2. **Attribute**: for example "Neck length (min)", "Fixation", "Materials", "MRI status".
3. **Value**: exactly as the source states it, with units and symbols (≤, ≥).
4. **Source**: the document title plus its URL, or the file name if you attach it (for example "Endurant II/IIs IFU, M052195T001 Rev AB, 2025").
5. **Page / table / section**: for example "p. 4, Table 1" or "Indications for Use section".

Example: `Zenith Renu AAA Ancillary Graft | Neck angulation | <60° to aneurysm long axis | Cook Zenith portfolio D16458 (cookmedical.eu) | p. 52`

A photo or screenshot of the page is fine too, as long as the page number is visible. If a document is gated, tell me which one you requested and I'll note it as pending.

---

## A. US-marketed products: core attributes (priority 1)

| # | Product (exact model) | Blank core attributes | Why it's blank | Best official place to look | If gated, request |
|---|---|---|---|---|---|
| A1 | **Endurant II Aorto-Uni-Iliac (AUI) Stent Graft** (Medtronic; ETUF) | Fixation; Materials | The Medtronic US product page and sizing sheet give sizes and Fr, but not fixation or materials for the AUI component. | Medtronic Manual Library: https://manuals.medtronic.com/ (search "Endurant II"); product page: https://www.medtronic.com/en-us/healthcare-professionals/products/cardiovascular/aortic/aortic-stent-grafts/endurant-ii-stent-graft-system.html; FDA SSED for P100021 supplements (pdf10 folder on accessdata). | Endurant II/IIs IFU **M052195T001 Rev AB (2025)**, device-description section. |
| A2 | **Endurant II/IIs Limbs** (Medtronic; ETLW) | Indication; Iliac / access anatomy; Materials | The component is listed in the sizing sheet with sizes and Fr, but the US indications text names only the bifurcated and AUI stent grafts, not the limbs. | Same as A1. | Same IFU; look for the limb component description and any "ancillary components" wording. |
| A3 | **Endurant II Iliac Extensions** (Medtronic; ETEW) | Indication; Iliac / access anatomy; Materials | Same as A2. | Same as A1. | Same IFU. |
| A4 | **Endurant II Aortic Extensions (cuffs)** (Medtronic; ETCF, ETTF) | Indication; Neck / landing-zone length; Neck / aortic diameter; Neck angulation; Fixation; Materials | Same as A2. The ETCF vs ETTF design difference is also not stated on the Medtronic page. | Same as A1. | Same IFU; ask whether ETCF and ETTF differ. |
| A5 | **Conformable GORE TAG Thoracic Endoprosthesis (CTAG), incl. ACTIVE CONTROL System** (Gore) | Fixation | The CTAG SSED (P040043/S051) describes tests of fixation effectiveness but no design statement of hooks, barbs or a bare stent. | Gore eIFU: https://eifu.goremedical.com/ ; SSED: https://www.accessdata.fda.gov/cdrh_docs/pdf4/P040043S051B.pdf | CTAG IFU (incl. ACTIVE CONTROL System), device-description section. |
| A6 | **GORE TAG Thoracic Branch Endoprosthesis (TBE)** (Gore) | Fixation | The TBE SSED (P210032) does not describe a fixation mechanism. | Gore eIFU: https://eifu.goremedical.com/ ; SSED: https://www.accessdata.fda.gov/cdrh_docs/pdf21/P210032B.pdf | TBE IFU, device-description section. |
| A7 | **Zenith AAA Iliac Leg / Leg Extension / Converter / Iliac Plug** (Cook; TFLE, ESLE, ESC, ZIP, TFB) | Indication; Iliac / access anatomy; Diameters; Lengths; Sheath / delivery profile (Fr); Materials | No Cook US page or IFU for this exact ancillary group has been reviewed. The specs appear only in Cook portfolio PDFs hosted by third parties, which I did not use. | Cook IFU portal: https://ifu.cookmedical.com/ (search "Zenith AAA Ancillary Components"); Cook US site: https://www.cookmedical.com/products/ | Cook "Zenith AAA Endovascular Graft Ancillary Components" IFU (the Zenith Flex IFU lists it as a separate IFU). |
| A8 | **Zenith Spiral-Z AAA Iliac Leg** (Cook; ZSLE) | Materials; FDA approval (PMA) | Sizes, lengths and Fr are filled from the Cook US product page. That page does not state materials. No PMA supplement record names "Spiral-Z" in the FDA/openFDA PMA data I checked. | Cook IFU portal: https://ifu.cookmedical.com/ ; Cook page: https://www.cookmedical.com/products/ai_zsle_webds ; FDA PMA database: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm (search P020018 supplements). | Zenith Spiral-Z AAA Iliac Leg Graft IFU (materials and MRI section). |
| A9 | **Zenith Renu AAA Ancillary Graft (main body extension / converter)** (Cook; RX, AX) | Neck / landing-zone length; Neck / aortic diameter; Neck angulation; Fixation; Materials; FDA approval (PMA) | Only the converter product page was used (indication and sizes). Neck, fixation and material data for Renu appear only in Cook portfolio PDFs on third-party sites. The Renu PMA approval (P020018/S008, 2006, per openFDA) is not yet entered. | Cook IFU portal: https://ifu.cookmedical.com/ ; converter page: https://www.cookmedical.com/products/ndo_renuconv_webds/ ; Cook EU portfolio PDF: https://www.cookmedical.eu/aortic-intervention/wp-content/uploads/sites/4/2015/05/D16458-EN_Int.pdf | Zenith Renu AAA Ancillary Graft IFU (main body extension and converter). |
| A10 | **Zenith Fenestrated AAA Endovascular Graft (ZFEN)** (Cook; ZFEN-P, ZFEN-D) | Lengths | The SSED P020018/S040 Table 1 lists body lengths, but the PDF text layer is garbled for the 34 and 36 mm rows (for example "11" and "114"). The lengths were left blank rather than guessed. | SSED: https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020018S040B.pdf (render Table 1 as an image); Cook IFU portal: https://ifu.cookmedical.com/ | ZFEN IFU sizing table. |
| A11 | **Zenith Iliac Branch (ZBIS)** (Cook; ZBIS) | Fixation | The ZBIS SSED (P020018/S064) describes the size matrix and sheath, but not a fixation mechanism (barbs or hooks). | SSED: https://www.accessdata.fda.gov/cdrh_docs/pdf2/P020018S064B.pdf ; Cook IFU portal: https://ifu.cookmedical.com/ | Zenith Iliac Branch / Zenith Branch Iliac IFU. |
| A12 | **Vela Proximal Endograft System (AFX platform)** (Endologix) | Indication; Neck / landing-zone length; Neck / aortic diameter; Neck angulation; Materials | The AFX2 quick reference guide and spec sheet list Vela as a component and give its sizes, but the indications text is titled for the AFX2 System. I did not apply it to Vela. | Endologix eIFU: https://eifu.endologix.com/hcp/endologix/all ; AFX2 spec sheet: https://endologix.com/wp-content/uploads/2024/05/AFX2-Specification-Sheet-MM1111-ALL-Rev-04.pdf | Vela Proximal Endograft IFU (US), indications and materials sections. |
| A13 | **Alto Abdominal Stent Graft System** (Endologix; TV-AB) | Lengths | The ALTO SSED (P120006/S031) and GUDID give diameters and Fr, but no component lengths. | Endologix eIFU: https://eifu.endologix.com/hcp/endologix/all (US key-code for ALTO: ELX10047); SSED: https://www.accessdata.fda.gov/cdrh_docs/pdf12/P120006S031B.pdf | ALTO IFU sizing table. |
| A14 | **Ovation iX Abdominal Stent Graft System** (Endologix / TriVascular) | Indication; Neck / landing-zone length; Neck / aortic diameter; Neck angulation; Iliac / access anatomy; Lengths; Fixation; Materials | The original Ovation SSED (2012) names "Ovation", not "Ovation iX", so its values were withheld. Ovation iX was discontinued in the US on 2020-10-31 (Endologix 2022 Annual Clinical Update). | Endologix eIFU: https://eifu.endologix.com/hcp/endologix/all ; clinical update: https://endologix.com/wp-content/uploads/2023/10/2022-Alto-Ovation-Annual-Clinical-Update.pdf | Ovation iX IFU (US), or confirm Jeff wants this discontinued row kept with blanks. |
| A15 | **Ovation iX Iliac Stent Graft (limbs/extensions)** (Endologix) | Indication; Iliac / access anatomy; Materials | Same exact-model issue as A14. GUDID gives diameters, lengths and catheter gauge. | Endologix eIFU: https://eifu.endologix.com/hcp/endologix/all | Ovation iX Iliac Stent Graft IFU. |
| A16 | **NEXUS Aortic Arch Stent Graft System** (Endospan / Artivion) | Diameters; Lengths | The NEXUS SSED (P250033) gives landing-zone anatomy and 20 Fr delivery, but no device diameter or length table. | SSED: https://www.accessdata.fda.gov/cdrh_docs/pdf25/P250033B.pdf ; Artivion products: https://www.artivion.com/products/ | NEXUS IFU or sizing chart (device diameters and lengths). |
| A17 | **Aorfix AAA Flexible Stent Graft System** (Lombard Medical) | Lengths | The Aorfix SSED (P110032) mentions body lengths only in figure captions (81, 96, 111, 128, 142 mm) and gives no size table. | SSED: https://www.accessdata.fda.gov/cdrh_docs/pdf11/P110032B.pdf ; FDA PMA record P110032 (openFDA). | Aorfix IFU sizing table. Company status also needs checking (GUDID still lists commercial distribution). |

## B. US-marketed products: identifier fields only (priority 2)

These are catalog prefixes and GUDID records, not clinical attributes. Several of them can probably be filled from GUDID without Jeff's help, so they are listed for completeness.

| # | Product (exact model) | Blank identifier fields | Why it's blank | Best official place to look |
|---|---|---|---|---|
| B1 | **TREO Abdominal Stent-Graft System** (Terumo Aortic) | Catalog prefixes | Not entered yet. GUDID catalog numbers begin 28-L2, 28-C2, 28-B2, 28-S2. | AccessGUDID: https://accessgudid.nlm.nih.gov/ (search "TREO Abdominal Stent-Graft System") |
| B2 | **RelayPro Thoracic Stent-Graft System (Bare Stent and NBS)** (Terumo Aortic) | Catalog prefixes | Not entered yet. GUDID catalog numbers begin 28-M4 and 28-N4. | AccessGUDID (search "RelayPro Thoracic Stent-Graft System") |
| B3 | **Relay Plus Thoracic Stent-Graft System** (Terumo Aortic) | Catalog prefixes | Not entered yet. GUDID catalog numbers begin 28-M3. | AccessGUDID (search "Relay Plus Thoracic Stent-Graft System") |
| B4 | **Thoraflex Hybrid (Plexus 4 / Ante-Flo)** (Terumo Aortic) | Catalog prefixes; GUDID record | Not entered yet. A live GUDID search finds brand "Thoraflex Hybrid" (catalog THA…/THP…, 120 records). | AccessGUDID (search "Thoraflex Hybrid") |
| B5 | **AMDS Hybrid Prosthesis** (Artivion) | Catalog prefixes; GUDID record | Not entered yet. A live GUDID search finds brand "AMDS Hybrid Prosthesis ("AMDS")" (catalog AMDS40, AMDS55, …; 6 records). | AccessGUDID (search "AMDS Hybrid Prosthesis") |
| B6 | **INCRAFT AAA Stent Graft System** (Cordis) | Catalog prefixes; GUDID record | No GUDID record found under "INCRAFT". | AccessGUDID (search "INCRAFT", or company "Cordis") |
| (on A rows) | Endurant II AUI, Limbs, Iliac Extensions, Aortic Extensions | GUDID record | GUDID lists these under brand "Endurant II", with the model number (ETUF…, ETLW…) in version/model, not catalog. Needs a decision on how to record them. | AccessGUDID (search "Endurant II") |
| (on A rows) | Zenith AAA Iliac Leg / Leg Extension / Converter / Iliac Plug | GUDID record | Not matched to a separate GUDID brand. | AccessGUDID (search "Zenith") |
| (on A rows) | Vela; Ovation iX; Ovation iX Iliac; Aorfix | Catalog prefixes | Vela and Aorfix have no catalog number in GUDID (Vela uses model numbers like A22-22/C75 V). Ovation iX and Ovation iX Iliac use TV-AB, TV-IL and TV-EX, not yet entered. | AccessGUDID (search the brand name) |

## C. CE / non-US products (priority 3, last)

| # | Product (exact model) | Blank attributes | Why it's blank | Best official place to look | If gated, request |
|---|---|---|---|---|---|
| C1 | **E-tegra Stent Graft System** (Artivion / JOTEC) | Indication; Neck length; Neck diameter; Neck angulation; Iliac / access; Diameters; Lengths; Sheath Fr; Materials; MRI status | Specs appear only on third-party mirrors. The Artivion product page gives no size table. | Artivion: https://www.artivion.com/product/e-tegra/ | E-tegra IFU or sizing sheet from Artivion. |
| C2 | **E-liac Stent Graft System** (Artivion / JOTEC) | Iliac / access; Diameters; Lengths; Sheath Fr; Fixation; Materials; MRI status | Same as C1. | Artivion: https://www.artivion.com/product/e-liac/ | E-liac IFU or sizing sheet. |
| C3 | **E-nside TAAA Multibranch Stent Graft System** (Artivion / JOTEC) | Neck / landing-zone length; Neck / aortic diameter; Diameters; Lengths; Sheath Fr; Fixation; Materials; MRI status | Same as C1. | Artivion: https://www.artivion.com/product/e-nside-taaa/ | E-nside IFU. |
| C4 | **E-xtra Design MultiBranch Stent Graft System** (Artivion / JOTEC) | Neck / landing-zone length; Neck / aortic diameter; Diameters; Lengths; Sheath Fr; Fixation; Materials; MRI status | Custom-made device; no official size table found. | Artivion products: https://www.artivion.com/products/ | E-xtra Design IFU / brochure from Artivion. |
| C5 | **E-vita Open Neo Hybrid Stent Graft System** (Artivion / JOTEC) | Diameters; Lengths; Materials; MRI status | Open-surgery device; no official spec table found. Scope decision for Jeff. | Artivion: https://www.artivion.com/product/e-vita-open-neo/ | E-vita Open Neo IFU. |
| C6 | **Zenith Alpha Abdominal Endovascular Graft** (Cook; ZIMB) | Neck length; Neck diameter; Neck angulation; Iliac / access; Lengths; Fixation; Materials; MRI status | Cook EU pages give diameters and introducer Fr only. The CE certificate has not been checked. | Cook EU product page: https://www.cookmedical.eu/products/977b51c2-4dbe-4563-a11a-d53bf34feef6/ ; Cook EU portfolio: https://www.cookmedical.eu/aortic-intervention/wp-content/uploads/sites/4/2015/05/D16458-EN_Int.pdf ; Cook IFU portal: https://ifu.cookmedical.com/ | Zenith Alpha Abdominal IFU. |
| C7 | **Zenith t-Branch Thoracoabdominal Endovascular Graft** (Cook) | Fixation; Materials; MRI status | Cook pages give the anatomy and sizes, but not fixation, materials or MRI. | Cook EU: https://www.cookmedical.eu/products/b50ed018-b896-4645-b24f-853a12dfff2c/ ; Cook IFU portal: https://ifu.cookmedical.com/ | Zenith t-Branch IFU. |
| C8 | **Anaconda Stent-Graft System (Custom Made, incl. fenestrated)** (Terumo Aortic / Vascutek) | Neck / landing-zone length; Lengths; MRI status | The Custom Made brochure gives neck diameter and angulation, but not neck length, device lengths or MRI status. | Terumo Aortic: https://terumoaortic.com/custom-solutions/anaconda-custom-made/ ; brochure: https://terumoaortic.com/wp-content/uploads/2026/05/Anaconda-Custom-Made-Brochure-A4-PM-10240.pdf | Anaconda Custom Made IFU. |

## Currency check (not a blank cell)

- **RelayPro Thoracic Stent-Graft System**: the indication reflects supplement S002 (2023-03-07). Later labeling supplements S012 (2024-07-18), S016 (2025-07-22) and S018 (2025-10-07) are recorded in openFDA as labeling changes, but FDA does not publish their documents on accessdata.fda.gov (the links return 404). Current RelayPro IFU needed to confirm nothing changed: Terumo Aortic labeling, or an FDA FOIA request.

## Reference links
- Gap report (before/after counts): `/workspace/endovascular-compare-data/gap_report_2026-12-07.md` and `.csv`
- No pricing or confidential information is included in this list.
