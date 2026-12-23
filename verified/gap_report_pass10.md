# Endovascular Grafts — attribute gap report

Generated 2026-12-23 from `products.json` (before: pass 09 data = released v1.7; after: pass 10 preview).

**How to read this.** Each product is checked against the attribute slots that *apply to its subcategory* (matrix below). A slot is "filled" if any verified value exists for it (e.g. neck angulation counts any of `neck_angulation_max_deg`, `infrarenal_angulation…`). A blank means *not verified from an official source naming that exact model* — never an inferred value. Non-US products are not counted as gaps for FDA approval, catalog prefixes or GUDID (they cannot exist for them). Slots that do not apply (e.g. neck angulation on an iliac limb) are not counted.

## 1. Overall

| | Applicable cells | Blank | Filled | Fill rate |
|---|---|---|---|---|
| Before (pass 06) | 514 | 81 | 433 | 84.2% |
| After (pass 07) | 514 | 56 | 458 | 89.1% |
| US-marketed: before → after blanks | 441 → 441 | 45 → 20 | | 89.8% → 95.5% |
| non-US: before → after blanks | 73 → 73 | 36 → 36 | | 50.7% → 50.7% |

## 2. By category

| Category | Products | Applicable cells | Blank before | Blank after | Fill rate before → after |
|---|---|---|---|---|---|
| AAA main body | 14 | 190 | 23 | 19 | 87.9% → 90.0% |
| Iliac limbs & extensions | 5 | 50 | 11 | 4 | 78.0% → 92.0% |
| Aortic cuffs | 3 | 39 | 14 | 8 | 64.1% → 79.5% |
| Thoracic (TEVAR) | 8 | 96 | 3 | 1 | 96.9% → 99.0% |
| Iliac branch | 3 | 30 | 5 | 5 | 83.3% → 83.3% |
| Branched (arch & TAAA) | 6 | 63 | 16 | 14 | 74.6% → 77.8% |
| Fenestrated | 2 | 25 | 3 | 3 | 88.0% → 88.0% |
| Open hybrid arch & AMDS | 3 | 21 | 6 | 2 | 71.4% → 90.5% |

## 3. By attribute (applicable products only)

| Attribute | Applicable products | Blank before | Blank after | Not applicable to |
|---|---|---|---|---|
| Indication | 44 | 7 | 7 | — |
| Neck / landing-zone length | 33 | 8 | 7 | Iliac limbs & extensions, Iliac branch, Open hybrid arch & AMDS |
| Neck / aortic diameter | 33 | 4 | 3 | Iliac limbs & extensions, Iliac branch, Open hybrid arch & AMDS |
| Neck angulation | 19 | 5 | 4 | Iliac limbs & extensions, Thoracic (TEVAR), Iliac branch, Branched (arch & TAAA), Open hybrid arch & AMDS |
| Iliac / access anatomy | 24 | 4 | 3 | Aortic cuffs, Thoracic (TEVAR), Branched (arch & TAAA), Open hybrid arch & AMDS |
| Diameters (sizes) | 44 | 2 | 0 | — |
| Lengths (sizes) | 44 | 5 | 2 | — |
| Sheath / delivery profile (Fr) | 41 | 2 | 1 | Open hybrid arch & AMDS |
| Fixation | 36 | 9 | 8 | Iliac limbs & extensions, Open hybrid arch & AMDS |
| Materials | 44 | 9 | 8 | — |
| MRI status | 44 | 8 | 8 | — |
| FDA approval (PMA) | 36 | 0 | 0 | — |
| Catalog prefixes | 36 | 10 | 4 | — |
| GUDID record | 36 | 8 | 1 | — |

## 4. Attribute × category blanks (after → applicable products)

| Attribute | AAA main body | Iliac limbs & extensions | Aortic cuffs | Thoracic (TEVAR) | Iliac branch | Branched (arch & TAAA) | Fenestrated | Open hybrid arch & AMDS |
|---|---|---|---|---|---|---|---|---|
| Indication | 1/14 | 4/5 | 2/3 | 0/8 | 0/3 | 0/6 | 0/2 | 0/3 |
| Neck / landing-zone length | 3/14 | n/a | 2/3 | 0/8 | n/a | 1/6 | 1/2 | n/a |
| Neck / aortic diameter | 2/14 | n/a | 0/3 | 0/8 | n/a | 1/6 | 0/2 | n/a |
| Neck angulation | 2/14 | n/a | 2/3 | n/a | n/a | n/a | 0/2 | n/a |
| Iliac / access anatomy | 2/14 | 0/5 | n/a | n/a | 1/3 | n/a | 0/2 | n/a |
| Diameters (sizes) | 0/14 | 0/5 | 0/3 | 0/8 | 0/3 | 0/6 | 0/2 | 0/3 |
| Lengths (sizes) | 1/14 | 0/5 | 0/3 | 0/8 | 0/3 | 0/6 | 1/2 | 0/3 |
| Sheath / delivery profile (Fr) | 0/14 | 0/5 | 0/3 | 0/8 | 0/3 | 1/6 | 0/2 | n/a |
| Fixation | 1/14 | n/a | 0/3 | 1/8 | 2/3 | 4/6 | 0/2 | n/a |
| Materials | 2/14 | 0/5 | 1/3 | 0/8 | 1/3 | 3/6 | 0/2 | 1/3 |
| MRI status | 2/14 | 0/5 | 0/3 | 0/8 | 1/3 | 3/6 | 1/2 | 1/3 |
| FDA approval (PMA) | 0/12 | 0/5 | 0/3 | 0/8 | 0/2 | 0/3 | 0/1 | 0/2 |
| Catalog prefixes | 2/12 | 0/5 | 1/3 | 0/8 | 0/2 | 1/3 | 0/1 | 0/2 |
| GUDID record | 1/12 | 0/5 | 0/3 | 0/8 | 0/2 | 0/3 | 0/1 | 0/2 |

(Cell = blank / applicable products. `n/a` = attribute does not apply to that subcategory. Non-US products are excluded from approval / prefix / GUDID counts.)

## 5. By product (blank applicable slots, after)

| Product | Category | Market | Applicable | Blank before | Blank after | Still blank |
|---|---|---|---|---|---|---|
| Zenith Alpha Abdominal Endovascular Graft | AAA main body | non-US | 11 | 8 | 8 | Neck / landing-zone length, Neck / aortic diameter, Neck angulation, Iliac / access anatomy, Lengths (sizes), Fixation, Materials, MRI status |
| E-tegra Stent Graft System | AAA main body | non-US | 11 | 7 | 7 | Indication, Neck / landing-zone length, Neck / aortic diameter, Neck angulation, Iliac / access anatomy, Materials, MRI status |
| E-xtra Design MultiBranch Stent Graft System | Branched (arch & TAAA) | non-US | 9 | 6 | 6 | Neck / landing-zone length, Neck / aortic diameter, Sheath / delivery profile (Fr), Fixation, Materials, MRI status |
| Vela Proximal Endograft System (AFX platform) | Aortic cuffs | US | 13 | 6 | 5 | Indication, Neck / landing-zone length, Neck angulation, Materials, Catalog prefixes |
| E-liac Stent Graft System | Iliac branch | non-US | 8 | 4 | 4 | Iliac / access anatomy, Fixation, Materials, MRI status |
| E-nside TAAA Multibranch Stent Graft System | Branched (arch & TAAA) | non-US | 9 | 3 | 3 | Fixation, Materials, MRI status |
| Zenith t-Branch Thoracoabdominal Endovascular Graft | Branched (arch & TAAA) | non-US | 9 | 3 | 3 | Fixation, Materials, MRI status |
| Endurant II Aortic Extensions (cuffs) | Aortic cuffs | US | 13 | 4 | 3 | Indication, Neck / landing-zone length, Neck angulation |
| Anaconda Stent-Graft System (Custom Made, incl. fenestrated) | Fenestrated | non-US | 11 | 3 | 3 | Neck / landing-zone length, Lengths (sizes), MRI status |
| E-vita Open Neo Hybrid Stent Graft System | Open hybrid arch & AMDS | non-US | 5 | 2 | 2 | Materials, MRI status |
| INCRAFT AAA Stent Graft System | AAA main body | US | 14 | 2 | 2 | Catalog prefixes, GUDID record |
| Zenith Iliac Branch (ZBIS) | Iliac branch | US | 11 | 1 | 1 | Fixation |
| Zenith AAA Iliac Leg / Leg Extension / Converter / Iliac Plug | Iliac limbs & extensions | US | 10 | 6 | 1 | Indication |
| Ovation iX Abdominal Stent Graft System | AAA main body | US | 14 | 2 | 1 | Neck / landing-zone length |
| Ovation iX Iliac Stent Graft (limbs/extensions) | Iliac limbs & extensions | US | 10 | 1 | 1 | Indication |
| NEXUS Aortic Arch Stent Graft System | Branched (arch & TAAA) | US | 12 | 3 | 1 | Catalog prefixes |
| Conformable GORE TAG Thoracic Endoprosthesis (CTAG), incl. ACTIVE CONTROL System | Thoracic (TEVAR) | US | 12 | 1 | 1 | Fixation |
| GORE TAG Thoracic Branch Endoprosthesis (TBE) | Branched (arch & TAAA) | US | 12 | 1 | 1 | Fixation |
| Aorfix AAA Flexible Stent Graft System | AAA main body | US | 14 | 2 | 1 | Catalog prefixes |
| Endurant II Iliac Extensions | Iliac limbs & extensions | US | 10 | 2 | 1 | Indication |
| Endurant II/IIs Limbs | Iliac limbs & extensions | US | 10 | 2 | 1 | Indication |
| AMDS Hybrid Prosthesis | Open hybrid arch & AMDS | US | 8 | 2 | 0 | — |
| Zenith Alpha Thoracic Endovascular Graft | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Zenith Dissection Endovascular System (TX2 Dissection Graft with Pro-Form + Dissection Stent) | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Zenith Flex AAA Endovascular Graft | AAA main body | US | 14 | 0 | 0 | — |
| Zenith Renu AAA Ancillary Graft (main body extension / converter) | Aortic cuffs | US | 13 | 4 | 0 | — |
| Zenith Spiral-Z AAA Iliac Leg | Iliac limbs & extensions | US | 10 | 0 | 0 | — |
| Zenith TX2 TAA Endovascular Graft (Pro-Form) | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Zenith Fenestrated AAA Endovascular Graft (ZFEN) | Fenestrated | US | 14 | 0 | 0 | — |
| AFX2 Bifurcated Endograft System | AAA main body | US | 14 | 0 | 0 | — |
| Alto Abdominal Stent Graft System | AAA main body | US | 14 | 0 | 0 | — |
| GORE EXCLUDER Conformable AAA Endoprosthesis with ACTIVE CONTROL System | AAA main body | US | 14 | 0 | 0 | — |
| GORE EXCLUDER AAA Endoprosthesis (C3 Delivery System) | AAA main body | US | 14 | 0 | 0 | — |
| GORE EXCLUDER Iliac Branch Endoprosthesis (IBE) | Iliac branch | US | 11 | 0 | 0 | — |
| GORE EXCLUDER Thoracoabdominal Branch Endoprosthesis (TAMBE) | Branched (arch & TAAA) | US | 12 | 0 | 0 | — |
| Endurant II Stent Graft System (bifurcated) | AAA main body | US | 14 | 0 | 0 | — |
| Endurant II Aorto-Uni-Iliac (AUI) Stent Graft | AAA main body | US | 14 | 1 | 0 | — |
| Endurant IIs Stent Graft System (short bifurcated, aortic) | AAA main body | US | 14 | 0 | 0 | — |
| Valiant Thoracic Stent Graft with Captivia Delivery System | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Valiant Navion Thoracic Stent Graft System | Thoracic (TEVAR) | US | 12 | 0 | 0 | — |
| Relay Plus Thoracic Stent-Graft System | Thoracic (TEVAR) | US | 12 | 1 | 0 | — |
| RelayPro Thoracic Stent-Graft System (Bare Stent and NBS) | Thoracic (TEVAR) | US | 12 | 1 | 0 | — |
| Thoraflex Hybrid (Plexus 4 / Ante-Flo) | Open hybrid arch & AMDS | US | 8 | 2 | 0 | — |
| TREO Abdominal Stent-Graft System | AAA main body | US | 14 | 1 | 0 | — |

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
