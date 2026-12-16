# Endovascular Grafts — attribute gap report

Generated 2026-12-16 from `products.json` (before: pass 07 data = released root v1.5; after: pass 08 preview branch).

**How to read this.** Each product is checked against the attribute slots that *apply to its subcategory* (matrix below). A slot is "filled" if any verified value exists for it (e.g. neck angulation counts any of `neck_angulation_max_deg`, `infrarenal_angulation…`). A blank means *not verified from an official source naming that exact model* — never an inferred value. Non-US products are not counted as gaps for FDA approval, catalog prefixes or GUDID (they cannot exist for them). Slots that do not apply (e.g. neck angulation on an iliac limb) are not counted.

## 1. Overall

| | Applicable cells | Blank | Filled | Fill rate |
|---|---|---|---|---|
| Before (pass 06) | 514 | 122 | 392 | 76.3% |
| After (pass 07) | 514 | 101 | 413 | 80.4% |
| US-marketed: before → after blanks | 441 → 441 | 71 → 50 | | 83.9% → 88.7% |
| non-US: before → after blanks | 73 → 73 | 51 → 51 | | 30.1% → 30.1% |

## 2. By category

| Category | Products | Applicable cells | Blank before | Blank after | Fill rate before → after |
|---|---|---|---|---|---|
| AAA main body | 14 | 190 | 36 | 26 | 81.1% → 86.3% |
| Iliac limbs & extensions | 5 | 50 | 21 | 14 | 58.0% → 72.0% |
| Aortic cuffs | 3 | 39 | 19 | 16 | 51.3% → 59.0% |
| Thoracic (TEVAR) | 8 | 96 | 3 | 3 | 96.9% → 96.9% |
| Iliac branch | 3 | 30 | 8 | 8 | 73.3% → 73.3% |
| Branched (arch & TAAA) | 6 | 63 | 23 | 23 | 63.5% → 63.5% |
| Fenestrated | 2 | 25 | 4 | 3 | 84.0% → 88.0% |
| Open hybrid arch & AMDS | 3 | 21 | 8 | 8 | 61.9% → 61.9% |

## 3. By attribute (applicable products only)

| Attribute | Applicable products | Blank before | Blank after | Not applicable to |
|---|---|---|---|---|
| Indication | 44 | 8 | 7 | — |
| Neck / landing-zone length | 33 | 9 | 9 | Iliac limbs & extensions, Iliac branch, Open hybrid arch & AMDS |
| Neck / aortic diameter | 33 | 8 | 6 | Iliac limbs & extensions, Iliac branch, Open hybrid arch & AMDS |
| Neck angulation | 19 | 6 | 5 | Iliac limbs & extensions, Thoracic (TEVAR), Iliac branch, Branched (arch & TAAA), Open hybrid arch & AMDS |
| Iliac / access anatomy | 24 | 8 | 4 | Aortic cuffs, Thoracic (TEVAR), Branched (arch & TAAA), Open hybrid arch & AMDS |
| Diameters (sizes) | 44 | 7 | 7 | — |
| Lengths (sizes) | 44 | 13 | 10 | — |
| Sheath / delivery profile (Fr) | 41 | 5 | 5 | Open hybrid arch & AMDS |
| Fixation | 36 | 12 | 9 | Iliac limbs & extensions, Open hybrid arch & AMDS |
| Materials | 44 | 17 | 11 | — |
| MRI status | 44 | 8 | 8 | — |
| FDA approval (PMA) | 36 | 2 | 2 | — |
| Catalog prefixes | 36 | 11 | 10 | — |
| GUDID record | 36 | 8 | 8 | — |

## 4. Attribute × category blanks (after → applicable products)

| Attribute | AAA main body | Iliac limbs & extensions | Aortic cuffs | Thoracic (TEVAR) | Iliac branch | Branched (arch & TAAA) | Fenestrated | Open hybrid arch & AMDS |
|---|---|---|---|---|---|---|---|---|
| Indication | 1/14 | 4/5 | 2/3 | 0/8 | 0/3 | 0/6 | 0/2 | 0/3 |
| Neck / landing-zone length | 3/14 | n/a | 3/3 | 0/8 | n/a | 2/6 | 1/2 | n/a |
| Neck / aortic diameter | 2/14 | n/a | 2/3 | 0/8 | n/a | 2/6 | 0/2 | n/a |
| Neck angulation | 2/14 | n/a | 3/3 | n/a | n/a | n/a | 0/2 | n/a |
| Iliac / access anatomy | 2/14 | 1/5 | n/a | n/a | 1/3 | n/a | 0/2 | n/a |
| Diameters (sizes) | 1/14 | 1/5 | 0/3 | 0/8 | 1/3 | 3/6 | 0/2 | 1/3 |
| Lengths (sizes) | 3/14 | 1/5 | 0/3 | 0/8 | 1/3 | 3/6 | 1/2 | 1/3 |
| Sheath / delivery profile (Fr) | 1/14 | 1/5 | 0/3 | 0/8 | 1/3 | 2/6 | 0/2 | n/a |
| Fixation | 1/14 | n/a | 1/3 | 1/8 | 2/3 | 4/6 | 0/2 | n/a |
| Materials | 2/14 | 2/5 | 2/3 | 0/8 | 1/3 | 3/6 | 0/2 | 1/3 |
| MRI status | 2/14 | 0/5 | 0/3 | 0/8 | 1/3 | 3/6 | 1/2 | 1/3 |
| FDA approval (PMA) | 0/12 | 1/5 | 1/3 | 0/8 | 0/2 | 0/3 | 0/1 | 0/2 |
| Catalog prefixes | 4/12 | 0/5 | 1/3 | 2/8 | 0/2 | 1/3 | 0/1 | 2/2 |
| GUDID record | 2/12 | 3/5 | 1/3 | 0/8 | 0/2 | 0/3 | 0/1 | 2/2 |

(Cell = blank / applicable products. `n/a` = attribute does not apply to that subcategory. Non-US products are excluded from approval / prefix / GUDID counts.)

## 5. By product (blank applicable slots, after)

| Product | Category | Market | Applicable | Blank before | Blank after | Still blank |
|---|---|---|---|---|---|---|
| E-tegra Stent Graft System | AAA main body | non-US | 11 | 10 | 10 | Indication, Neck / landing-zone length, Neck / aortic diameter, Neck angulation, Iliac / access anatomy, Diameters (sizes), Lengths (sizes), Sheath / delivery profile (Fr), Materials, MRI status |
| E-nside TAAA Multibranch Stent Graft System | Branched (arch & TAAA) | non-US | 9 | 8 | 8 | Neck / landing-zone length, Neck / aortic diameter, Diameters (sizes), Lengths (sizes), Sheath / delivery profile (Fr), Fixation, Materials, MRI status |
| E-xtra Design MultiBranch Stent Graft System | Branched (arch & TAAA) | non-US | 9 | 8 | 8 | Neck / landing-zone length, Neck / aortic diameter, Diameters (sizes), Lengths (sizes), Sheath / delivery profile (Fr), Fixation, Materials, MRI status |
| Zenith Alpha Abdominal Endovascular Graft | AAA main body | non-US | 11 | 8 | 8 | Neck / landing-zone length, Neck / aortic diameter, Neck angulation, Iliac / access anatomy, Lengths (sizes), Fixation, Materials, MRI status |
| E-liac Stent Graft System | Iliac branch | non-US | 8 | 7 | 7 | Iliac / access anatomy, Diameters (sizes), Lengths (sizes), Sheath / delivery profile (Fr), Fixation, Materials, MRI status |
| Zenith AAA Iliac Leg / Leg Extension / Converter / Iliac Plug | Iliac limbs & extensions | US | 10 | 7 | 7 | Indication, Iliac / access anatomy, Diameters (sizes), Lengths (sizes), Sheath / delivery profile (Fr), Materials, GUDID record |
| Zenith Renu AAA Ancillary Graft (main body extension / converter) | Aortic cuffs | US | 13 | 6 | 6 | Neck / landing-zone length, Neck / aortic diameter, Neck angulation, Fixation, Materials, FDA approval (PMA) |
| Vela Proximal Endograft System (AFX platform) | Aortic cuffs | US | 13 | 6 | 6 | Indication, Neck / landing-zone length, Neck / aortic diameter, Neck angulation, Materials, Catalog prefixes |
| E-vita Open Neo Hybrid Stent Graft System | Open hybrid arch & AMDS | non-US | 5 | 4 | 4 | Diameters (sizes), Lengths (sizes), Materials, MRI status |
| Endurant II Aortic Extensions (cuffs) | Aortic cuffs | US | 13 | 7 | 4 | Indication, Neck / landing-zone length, Neck angulation, GUDID record |
| Zenith t-Branch Thoracoabdominal Endovascular Graft | Branched (arch & TAAA) | non-US | 9 | 3 | 3 | Fixation, Materials, MRI status |
| NEXUS Aortic Arch Stent Graft System | Branched (arch & TAAA) | US | 12 | 3 | 3 | Diameters (sizes), Lengths (sizes), Catalog prefixes |
| Anaconda Stent-Graft System (Custom Made, incl. fenestrated) | Fenestrated | non-US | 11 | 3 | 3 | Neck / landing-zone length, Lengths (sizes), MRI status |
| AMDS Hybrid Prosthesis | Open hybrid arch & AMDS | US | 8 | 2 | 2 | Catalog prefixes, GUDID record |
| Zenith Spiral-Z AAA Iliac Leg | Iliac limbs & extensions | US | 10 | 2 | 2 | Materials, FDA approval (PMA) |
| INCRAFT AAA Stent Graft System | AAA main body | US | 14 | 2 | 2 | Catalog prefixes, GUDID record |
| Ovation iX Abdominal Stent Graft System | AAA main body | US | 14 | 9 | 2 | Neck / landing-zone length, Catalog prefixes |
| Aorfix AAA Flexible Stent Graft System | AAA main body | US | 14 | 2 | 2 | Lengths (sizes), Catalog prefixes |
| Endurant II Iliac Extensions | Iliac limbs & extensions | US | 10 | 4 | 2 | Indication, GUDID record |
| Endurant II/IIs Limbs | Iliac limbs & extensions | US | 10 | 4 | 2 | Indication, GUDID record |
| Thoraflex Hybrid (Plexus 4 / Ante-Flo) | Open hybrid arch & AMDS | US | 8 | 2 | 2 | Catalog prefixes, GUDID record |
| Zenith Iliac Branch (ZBIS) | Iliac branch | US | 11 | 1 | 1 | Fixation |
| Ovation iX Iliac Stent Graft (limbs/extensions) | Iliac limbs & extensions | US | 10 | 4 | 1 | Indication |
| Conformable GORE TAG Thoracic Endoprosthesis (CTAG), incl. ACTIVE CONTROL System | Thoracic (TEVAR) | US | 12 | 1 | 1 | Fixation |
| GORE TAG Thoracic Branch Endoprosthesis (TBE) | Branched (arch & TAAA) | US | 12 | 1 | 1 | Fixation |
| Endurant II Aorto-Uni-Iliac (AUI) Stent Graft | AAA main body | US | 14 | 3 | 1 | GUDID record |
| Relay Plus Thoracic Stent-Graft System | Thoracic (TEVAR) | US | 12 | 1 | 1 | Catalog prefixes |
| RelayPro Thoracic Stent-Graft System (Bare Stent and NBS) | Thoracic (TEVAR) | US | 12 | 1 | 1 | Catalog prefixes |
| TREO Abdominal Stent-Graft System | AAA main body | US | 14 | 1 | 1 | Catalog prefixes |
| Zenith Alpha Thoracic Endovascular Graft | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Zenith Dissection Endovascular System (TX2 Dissection Graft with Pro-Form + Dissection Stent) | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Zenith Flex AAA Endovascular Graft | AAA main body | US | 14 | 0 | 0 | — |
| Zenith TX2 TAA Endovascular Graft (Pro-Form) | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Zenith Fenestrated AAA Endovascular Graft (ZFEN) | Fenestrated | US | 14 | 1 | 0 | — |
| AFX2 Bifurcated Endograft System | AAA main body | US | 14 | 0 | 0 | — |
| Alto Abdominal Stent Graft System | AAA main body | US | 14 | 1 | 0 | — |
| GORE EXCLUDER Conformable AAA Endoprosthesis with ACTIVE CONTROL System | AAA main body | US | 14 | 0 | 0 | — |
| GORE EXCLUDER AAA Endoprosthesis (C3 Delivery System) | AAA main body | US | 14 | 0 | 0 | — |
| GORE EXCLUDER Iliac Branch Endoprosthesis (IBE) | Iliac branch | US | 11 | 0 | 0 | — |
| GORE EXCLUDER Thoracoabdominal Branch Endoprosthesis (TAMBE) | Branched (arch & TAAA) | US | 12 | 0 | 0 | — |
| Endurant II Stent Graft System (bifurcated) | AAA main body | US | 14 | 0 | 0 | — |
| Endurant IIs Stent Graft System (short bifurcated, aortic) | AAA main body | US | 14 | 0 | 0 | — |
| Valiant Thoracic Stent Graft with Captivia Delivery System | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Valiant Navion Thoracic Stent Graft System | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |

## 6. Applicability matrix used

| Attribute | AAA main body | Iliac limbs & extensions | Aortic cuffs | Thoracic (TEVAR) | Iliac branch | Branched (arch & TAAA) | Fenestrated | Open hybrid arch & AMDS |
|---|---|---|---|---|---|---|---|---|
| Indication | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Neck / landing-zone length | ✓ | — | ✓ | ✓ | — | ✓ | ✓ | — |
| Neck / aortic diameter | ✓ | — | ✓ | ✓ | — | ✓ | ✓ | — |
| Neck angulation | ✓ | — | ✓ | — | — | — | ✓ | — |
| Iliac / access anatomy | ✓ | ✓ | — | — | ✓ | — | ✓ | — |
| Diameters (sizes) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Lengths (sizes) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Sheath / delivery profile (Fr) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | — |
| Fixation | ✓ | — | ✓ | ✓ | ✓ | ✓ | ✓ | — |
| Materials | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| MRI status | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| FDA approval (PMA) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Catalog prefixes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| GUDID record | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

Why "—": **Neck / landing-zone length**: iliac limbs/extensions & open hybrid devices have no aortic neck; **Neck angulation**: angulation limits are not stated for thoracic, branched, iliac-branch, limb or hybrid devices; **Iliac / access anatomy**: iliac anatomy is not a limit for thoracic/branched/cuff/hybrid devices; **Fixation**: limbs, extensions and open-surgery hybrids are not fixation-defined; **Sheath / delivery profile (Fr)**: open surgical hybrid devices have no endovascular delivery profile; **Neck / aortic diameter**: limbs, extensions and iliac branch devices have no aortic neck.
