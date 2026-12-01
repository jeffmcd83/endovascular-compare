import json,re,csv
R='raw/codes/'
CM_URL="https://www.cms.gov/files/zip/2027-code-descriptions-tabular-order.zip"
PCS_URL="https://www.cms.gov/files/zip/2027-icd-10-pcs-order-file-long-abbreviated-titles.zip"
DRG_URL="https://www.cms.gov/files/zip/fy2027-fr-icd10-ms-drg-definitions-manual-files-v44.zip"
PFS_URL="https://www.cms.gov/files/zip/rvu27a-updated-11-24-2026.zip"
cm=[]
for l in open(R+'2027-code-descriptions-tabular-order/Code Descriptions/icd10cm_codes_2027.txt'):
    c,d=l[:7].strip(),l[8:].strip()
    if re.match(r'^(I71|I723$|I7772$|S250[0-9]XA$|T823[1239]0A$)',c):
        cm.append({"code":c[:3]+"."+c[3:] if len(c)>3 else c,"description":d})
pcs=[]
for l in open(R+'2027-icd-10-pcs-order-file-long-abbreviated-titles/icd10pcs_order_2027.txt'):
    if l[14]!='1': continue
    c=l[6:13].strip(); d=l[77:].strip()
    if re.match(r'^(04V0[034][DEF]Z|02V[WX][034][DEF]Z|04V[CD][034][DE]Z)$',c):
        pcs.append({"code":c,"description":d})
titles={}
for l in open(R+'drg44/appendix_A.txt'):
    m=re.match(r'^\s*(\d{3}) 05\s+P\s+(.*)$',l)
    if m: titles[m.group(1)]=m.group(2).strip()
drg=[{"drg":k,"title":titles[k]} for k in ["209","213","219","220","221","268","269","270","271","272"] if k in titles]
drg_notes=[
 "v44 (FY2027) assignment from Appendix D: 04V03DZ/04V03EZ/04V03FZ (percutaneous EVAR incl. branched/fenestrated) -> MDC 05 DRG 268-269, or DRG 213 when combined with a common iliac restriction (04VC3DZ/04VC3EZ/04VD3DZ/04VD3EZ).",
 "02VW3DZ (percutaneous TEVAR, descending) -> DRG 219-221 (and 216-218 with cardiac cath; 212 with concomitant valve). Note: it is not in DRG 268-269 in v44.",
 "DRG 209 Complex Aortic Arch Procedures: 02VX3EZ with 02VW3DZ; also open frozen-elephant-trunk New Technology codes X2RX0N7 + X2VW0N7, and X2VJ3HC.",
 "04V03ZZ / 02VW0ZZ (no device) -> 270-272. Final DRG also depends on principal diagnosis, MCC/CC and MDC 21/24 trauma logic."]
cpt=[]
keep=re.compile(r'^(3388[0-9]|3480[89]|347(0[1-9]|1[0-8])|3481[23]|34820|3483[34]|3483[9]|3484[1-8])$')
for row in csv.reader(open(R+'rvu27a/PPRRVU2027_Jan.csv',encoding='latin-1')):
    if row and keep.match(row[0]) and row[1]=='':
        cpt.append({"code":row[0],"cms_short_descriptor":row[2],"pfs_status":row[3]})
out={"_note":"Built from CMS official files only. CPT long descriptors are AMA-copyrighted and not reproduced; the CMS PFS short descriptor is shown. PFS status: A=active, B=bundled, C=carrier priced. No payment amounts included.",
 "icd10cm":{"version":"FY2027 (effective 2026-10-01)","source":CM_URL,"codes":cm},
 "icd10pcs":{"version":"FY2027 (effective 2026-10-01)","source":PCS_URL,"codes":pcs},
 "ms_drg":{"version":"v44 FY2027 final rule definitions manual","source":DRG_URL,"source_page":"https://www.cms.gov/medicare/payment/prospective-payment-systems/acute-inpatient-pps/ms-drg-classifications-and-software","drgs":drg,"assignment_notes":drg_notes},
 "cpt":{"version":"CMS PFS RVU27A (CY2027, Jan release, updated 2026-11-24)","source":PFS_URL,"source_page":"https://www.cms.gov/medicare/payment/fee-schedules/physician/pfs-relative-value-files/rvu27a","codes":cpt,
   "notes":["33884, 33889 and 33891 do not appear in the CY2026 (RVU26D) or CY2027 (RVU27A) PPRRVU files; 33882 is present. Confirm the current TEVAR code family against the AMA CPT 2027 code set (licensed) before publishing descriptors.",
            "Category III 0254T not present in the PFS file; not verified.","33894/33895 (coarctation stent repair) excluded as non-graft."]}}
json.dump(out,open('codes.json','w'),indent=1)
print(len(cm),len(pcs),len(drg),len(cpt))
