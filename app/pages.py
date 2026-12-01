def _tbl(head,rows):
    return '<div class="tw"><table><thead><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td data-v="{h}">{c}</td>' for h,c in zip(head,r))+'</tr>' for r in rows)+'</tbody></table></div>'
def _src(E,u,t='Source file (CMS)'): return f'<p class="src-l">Source: <a href="{E(u)}" target="_blank" rel="noopener">{E(t)}</a></p>'
def codes(C,E):
    h=['<p class="lead">Reference codes commonly reported for endovascular aortic repair, taken directly from official CMS code files. This is a lookup aid, not coding advice. Final code and DRG assignment depends on the full record and payer rules. No payment amounts are shown.</p>',
       '<nav class="toc"><a href="#cpt">CPT</a> · <a href="#pcs">ICD-10-PCS</a> · <a href="#cm">ICD-10-CM</a> · <a href="#drg">MS-DRG</a></nav>']
    c=C['cpt'];st={'A':'Active','B':'Bundled','C':'Carrier priced'}
    h+=[f'<h2 id="cpt">CPT® procedure codes <small>{E(c["version"])}</small></h2>',
        '<p class="note">CPT® is a registered trademark of the American Medical Association (AMA). CPT codes and descriptions are copyright AMA; all rights reserved. Only the CMS Physician Fee Schedule <b>short descriptors</b> are shown. See the AMA CPT code set (licensed) for full descriptors.</p>',
        _tbl(['Code','CMS short descriptor','CMS PFS status'],[[E(x['code']),E(x['cms_short_descriptor']),E(st.get(x['pfs_status'],x['pfs_status']))] for x in c['codes']]),
        '<ul class="note">'+''.join(f'<li>{E(n)}</li>' for n in c['notes'])+'</ul>',_src(E,c['source'],'CMS PFS Relative Value File RVU27A')]
    c=C['icd10pcs'];h+=[f'<h2 id="pcs">ICD-10-PCS (inpatient procedure) <small>{E(c["version"])}</small></h2>',
        _tbl(['Code','Description'],[[E(x['code']),E(x['description'])] for x in c['codes']]),_src(E,c['source'],'CMS ICD-10-PCS order file FY2027')]
    c=C['icd10cm'];h+=[f'<h2 id="cm">ICD-10-CM (diagnosis) <small>{E(c["version"])}</small></h2>',
        _tbl(['Code','Description'],[[E(x['code']),E(x['description'])] for x in c['codes']]),_src(E,c['source'],'CMS ICD-10-CM code descriptions FY2027')]
    c=C['ms_drg'];h+=[f'<h2 id="drg">MS-DRG <small>{E(c["version"])}</small></h2>',
        _tbl(['MS-DRG','Title'],[[E(x['drg']),E(x['title'])] for x in c['drgs']]),
        '<ul class="note">'+''.join(f'<li>{E(n)}</li>' for n in c['assignment_notes'])+'</ul>',_src(E,c['source'],'CMS MS-DRG v44 Definitions Manual')]
    return ''.join(h)
def pieces(D,E):
    S=D['studies'];Rg=D['regulatory_summaries']
    h=['<p class="lead">Average number of stent-graft components (pieces) implanted per case, only as reported by the source itself. Values are not averaged or combined across studies. Study populations, devices and eras differ, so compare with care.</p>',
       '<h2>Peer-reviewed journal studies</h2>',
       _tbl(['Study','Device(s)','Setting','Patients','Measure','Reported value','Citation'],
        [[E(x['study']),E(x['device']),E(x['setting']),E(x.get('n_patients','—')),E(x['metric']),E(x['value'])+(f'<div class="note">{E(x["note"])}</div>' if x.get('note') else ''),
          f'<a href="{E(x["url"])}" target="_blank" rel="noopener">PubMed {E(x["pmid"])}</a>'+(f'<br><a href="{E(x["journal_url"])}" target="_blank" rel="noopener">Journal full text</a>' if x.get('journal_url') else '')] for x in S]),
       '<h2>FDA Summaries of Safety and Effectiveness Data (pivotal trials)</h2>',
       '<p class="note">These come from FDA SSED documents, which are official regulatory summaries rather than journal publications.</p>',
       _tbl(['Device','Measure','Reported value','Source'],[[E(x['device']),E(x['metric']),E(x['value']),f'<a href="{E(x["url"])}" target="_blank" rel="noopener">{E(x["source"])}</a>'] for x in Rg]),
       '<p class="note">Not included: the Zenith TX2 pivotal study (PMID 21679072) reports patient counts (64 with one component, 94 with two) rather than a mean, so no per-case figure is shown.</p>']
    return ''.join(h)
