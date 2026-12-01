import json
pm=lambda i:f"https://pubmed.ncbi.nlm.nih.gov/{i}/"
ssed=lambda p,n:f"https://www.accessdata.fda.gov/cdrh_docs/pdf{n}/{p}B.pdf"
studies=[
 {"study":"VALOR (Talent Thoracic pivotal)","device":"Medtronic Talent Thoracic","setting":"TEVAR, descending thoracic aneurysm","n_patients":195,
  "metric":"mean stent-graft components per patient (initial procedure)","value":"2.7 ± 1.3","pmid":"18572352","url":pm(18572352)},
 {"study":"VALOR II (Valiant Thoracic pivotal)","device":"Medtronic Valiant Thoracic (Xcelerant)","setting":"TEVAR, descending thoracic aneurysm","n_patients":160,
  "metric":"devices implanted per patient","value":"1.8 ± 0.8 (vs VALOR 2.7 ± 1.3; p<.0001)","pmid":"22832267",
  "url":pm(22832267),"journal_url":"https://www.jvascsurg.org/article/S0741-5214(12)01110-X/fulltext"},
 {"study":"Relay thoracic stent graft US pivotal trial","device":"Bolton/Terumo Aortic Relay (Transport and Plus delivery systems)","setting":"TEVAR, descending thoracic aneurysm/PAU","n_patients":133,
  "metric":"mean device components implanted per patient","value":"1.6","pmid":"28527926","url":pm(28527926),"note":"Value from journal full text (jvascsurg.org)."},
 {"study":"RESTORE (Relay European registry)","device":"Bolton Relay","setting":"TEVAR, mixed thoracic pathology","metric":"average graft components per patient","value":"1.26","pmid":"21111560","url":pm(21111560)},
 {"study":"Varu et al., routine EVAR in hybrid room vs OR/C-arm","device":"Mixed: Zenith Flex, Endurant, Excluder/C3, AFX","setting":"EVAR, infrarenal AAA (single surgeon)","n_patients":109,
  "metric":"total EVAR components per case","value":"3.0 (OR/C-arm, n=58) vs 2.6 (hybrid room, n=51), p=.003; additional components/patient 0.38 vs 0.31 (NS)","pmid":"24161724","url":pm(24161724),
  "note":"Device-mixed cohort; not attributable to a single model."},
]
regulatory=[
 {"source":"FDA SSED P200030 (GORE EXCLUDER Conformable AAA Endoprosthesis)","device":"Gore EXCLUDER Conformable","metric":"devices per subject","value":"mean 2.5 (SD 0.6), median 2.0, range 2–4","url":ssed("P200030",20)},
 {"source":"FDA SSED P200030/S014 (GORE EXCLUDER Conformable AAA Endoprosthesis)","device":"Gore EXCLUDER Conformable","metric":"components per subject (n=95)","value":"mean 3.4 (SD 0.9), median 3.0, range 2–8","url":ssed("P200030S014",20)},
 {"source":"FDA SSED P100040/S036 (Valiant Navion Thoracic Stent Graft System)","device":"Medtronic Valiant Navion","metric":"devices per subject at index procedure (n=87)","value":"mean 1.5; 56.3% (49/87) had 1 device","url":ssed("P100040S036",10)},
 {"source":"FDA SSED P110038 (Relay Thoracic Stent-Graft)","device":"Bolton Relay","metric":"devices per subject at initial procedure","value":"192 devices; average 1.7 per subject","url":ssed("P110038",11)},
]
json.dump({"_note":"Only values reported by the study itself. Published studies cite PubMed. FDA SSED pivotal-trial figures are listed separately (official, but not journal publications); whether to show them is Jeff's call. TX2 pivotal (PMID 21679072) reports counts (64 with 1 component, 94 with 2) rather than a mean, so it is omitted.",
 "studies":studies,"regulatory_summaries":regulatory},open("pieces_per_case.json","w"),indent=1)
