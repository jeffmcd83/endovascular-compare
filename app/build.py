import json,os,re,hashlib,datetime,sys,html
R='/workspace/endovascular-specs/';OUT=R+'site/preview';sys.path.insert(0,R+'app')
import status as ST
os.makedirs(OUT+'/data',exist_ok=True)
PASS='12'
P=json.load(open(R+'verified/products.json'))['products']
RC=json.load(open(R+'verified/recalls.json'))  # pass 11: FDA recalls, keyed by product name (same shape as Structural/Coronary)
CODES=json.load(open(R+'verified/codes.json'));PPC=json.load(open(R+'verified/pieces_per_case.json'))
SUPORDER=['Medtronic','Gore','Cook','Endologix','Terumo Aortic','Cordis','Artivion','Artivion / Endospan','Lombard Medical']
PMA_SEARCH=['openFDA PMA API: product-code searches (MIH, PFV, QZK, SDZ) returned no PMA naming this device','https://api.fda.gov/device/pma.json?search=product_code:MIH&limit=1000']
PS=[];PI={}
def ps(t,u):
    k=t+'|'+u
    if k not in PI: PI[k]=len(PS);PS.append([t,u])
    return PI[k]
def fmt(v):
    if v is None or v=='' or v==[] or v=={}: return None
    if isinstance(v,list): return ', '.join(fmt(x) or '' for x in v)
    if isinstance(v,dict): return '; '.join(f"{k.replace('_',' ')}: {fmt(x)}" for k,x in v.items() if fmt(x))
    if isinstance(v,float) and v.is_integer(): v=int(v)
    return str(v)
UNIT={'mm':'mm','cm':'cm','fr':'Fr','deg':'°'}
def lab(k):
    m=re.match(r'(.*?)(?:_(mm|cm|fr|deg))?$',k);b=m.group(1).replace('_',' ')
    b=re.sub(r'\bod\b','OD',re.sub(r'\bgudid\b','GUDID',re.sub(r'\bsma\b','SMA',b)));b=b[0].upper()+b[1:]
    return b+(f" ({UNIT[m.group(2)]})" if m.group(2) else '')
LBL={'supplier':'Supplier','manufacturer':'Manufacturer (legal)','device_type':'Device type','procedure':'Procedure','configuration':'Configuration','status':'Status',
 'markets':'Markets','approvals':'FDA approval (PMA / supplement)','catalog_prefixes':'Catalog number prefixes','gudid':'GUDID brand / device IDs','indication':'Indication',
 'fixation':'Fixation','materials':'Materials','mri_status':'MRI status','recalls':'Recalls','notes':'Notes'}
APL={'fda_pma':'PMA','fda_supplement':'Supplement','fda_supplement_date':'Supplement date','fda_original_date':'Original approval','product_code':'Product code'}
rows=[];AN=[];SZ=[]
for p in P:
    S=p['sources'];f={};pp={}
    def put(k,v,srckey=None,extra=None):
        v=fmt(v)
        if not v: return
        f[k]=v;keys=srckey if isinstance(srckey,list) else [srckey or k]
        src=next((S[x] for x in keys if S.get(x)),[]);L=[ps(s['title'],s['url']) for s in src]
        if extra: L.append(ps(*extra))
        if L: pp[k]=L
    put('supplier',p['vendor'],['vendor','gudid','approvals','markets','indication','fixation']);put('manufacturer',p['manufacturer_legal'],['vendor','gudid','approvals','markets','indication','fixation']);put('device_type',p['subcategory'],'x');put('procedure',p['category'],'x')
    put('configuration',p['configuration'],'x')
    st=ST.S[p['id']];sk=['us_commercial_status','approvals','markets','indication','fixation'];nous=st.startswith('Not FDA approved')
    put('status',st,sk,PMA_SEARCH if nous else None)
    put('markets',p['markets'],['markets']+sk,PMA_SEARCH if nous else None)
    a=p['approvals'] or {}
    put('approvals',' · '.join(f"{APL.get(k,k.replace('fda_','').replace('_',' ').capitalize())}: {v}" for k,v in a.items() if v),'approvals')
    put('catalog_prefixes',p['catalog_prefixes'],'catalog_prefixes')
    g=p['gudid']
    if g: put('gudid',f"{g.get('brand')}: {g.get('n_di')} device IDs, {g.get('in_commercial_distribution')} in commercial distribution" if 'n_di' in g else fmt(g),'gudid')
    put('indication',p['indication'])
    for k,v in (p['anatomy'] or {}).items():
        kk='an_'+k;put(kk,v,'anatomy');kk in AN or AN.append(kk);LBL.setdefault(kk,'Anatomy notes' if k=='notes' else lab(k))
    for k,v in (p['sizes'] or {}).items():
        kk='sz_'+k;put(kk,v,'sizes');kk in SZ or SZ.append(kk);LBL.setdefault(kk,lab(k))
    f['recalls']=str(len(RC[p['product']])) if RC.get(p['product']) else '0 matched'
    pp['recalls']=[ps('openFDA device recall API (device/recall), matched to this row by the model name or catalog prefix named in the FDA record; class from device/enforcement','https://open.fda.gov/apis/device/recall/')]
    put('fixation',p['fixation']);put('materials',p['materials']);put('mri_status',p['mri_status'])
    n=ST.NOTE.get(p['id'],p['notes'])
    if n and 'decision for Jeff' not in n and not n.startswith('DECISION'): f['notes']=n
    rows.append({'id':p['id'],'model':p['product'],'supplier':p['vendor'],'category':ST.CAT[p['id']],'f':f,'_p':pp,
      'pre':p['catalog_prefixes'] or [],'pma':[x for x in re.findall(r'P\d{6}',json.dumps(a))],'brand':(g or {}).get('brand','')})
# Product rows are only shown when a picked product has a value, so per-category field lists can share all keys
SECT=[['Identity & regulatory',['supplier','manufacturer','device_type','procedure','configuration','status','markets','approvals','catalog_prefixes','gudid']],
      ['Indication & anatomy',['indication']+AN],['Sizes & delivery profile (labeling / GUDID)',SZ],['Design & MRI',['fixation','materials','mri_status']],['Safety',['recalls']],['Notes',['notes']]]
CATS=list(ST.C)
core={'rows':rows,'sect':SECT,'cats':CATS,'labels':LBL,'ps':PS,'suporder':SUPORDER,'built':datetime.date.today().isoformat(),'pass':PASS}
# Guides menu (CRM-style static markup): shared registry + this guide as li.cur (registry itself is NOT edited)
me=json.load(open(R+'guides.self.json'));reg=[]
try: reg=json.load(open('/workspace/guides.json'))['guides']
except Exception as e: print('guides.json unreadable',e)
E=lambda s:html.escape(str(s),quote=True)
def guides_html():
    li=[]
    for g in [x for x in reg if x['id']!=me['id']]+[me]:
        if g['id']==me['id']: li.append(f'<li class="cur"><a href="{E(me["preview_url"])}" aria-current="page">{E(me["title"])}</a></li>')
        elif g.get('status')=='live' and g.get('url'): li.append(f'<li><a href="{E(g["url"])}">{E(g["title"])}</a></li>')
        else: li.append(f'<li class="soon" aria-disabled="true">{E(g["title"])}<small>coming soon</small></li>')
    return '<details id="gd" class="gh-guides"><summary aria-label="All comparison guides">Guides ▾</summary><ul role="list">'+''.join(li)+'</ul></details>'
G=guides_html()
def dump(n,o):
    s=json.dumps(o,ensure_ascii=False,separators=(',',':'));open(f'{OUT}/data/{n}','w').write(s);return s
a=dump('core.json',core);b=dump('codes.json',CODES);c=dump('pieces.json',PPC);d=dump('recalls.json',RC)
tpl=open(R+'app/template.html').read();sub=open(R+'app/subpage.html').read()
ver=hashlib.md5((a+b+c+d+tpl+sub+G+open(R+'app/base.css').read()).encode()).hexdigest()[:8]
CSS=open(R+'app/base.css').read()
def nav(cur): return ''.join(f'<a href="{h}"'+(' class="on" aria-current="page"' if h==cur else '')+f'>{t}</a>' for h,t in [('./','Compare'),('pieces.html','Pieces per case'),('codes.html','Codes')])
# Live site is https://evar.cardiocrossreference.com (domain root). Never use github.io or the long slugs (endovascular., coronary., structural.).
SITE=(me.get('url') or 'https://evar.cardiocrossreference.com/').rstrip('/')+'/'
def fill(t,title,body='',cur='./'):
    canon=SITE+'preview/' if cur=='./' else SITE+'preview/'+cur
    return t.replace('__CSS__',CSS).replace('__NAV__',nav(cur)).replace('__VER__',ver).replace('__BUILT__',core['built']).replace('__PASS__',PASS).replace('__GUIDES__',G).replace('__TITLE__',title).replace('__BODY__',body).replace('__CANONICAL__',canon)
open(OUT+'/index.html','w').write(fill(tpl,'Endovascular Grafts (EVAR/TEVAR)'))
import pages
open(OUT+'/codes.html','w').write(fill(sub,'Coding reference — EVAR/TEVAR',pages.codes(CODES,E),'codes.html'))
open(OUT+'/pieces.html','w').write(fill(sub,'Pieces per case — EVAR/TEVAR',pages.pieces(PPC,E),'pieces.html'))
open(OUT+'/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#111827"/><path d="M32 8v14M32 22l-10 34M32 22l10 34" fill="none" stroke="#ef4444" stroke-width="6" stroke-linecap="round"/></svg>')
open(OUT+'/manifest.webmanifest','w').write('{"name":"Endovascular Grafts (EVAR/TEVAR) Comparison Guide","short_name":"Endovascular","start_url":"/preview/","scope":"/preview/","display":"standalone","background_color":"#111827","theme_color":"#111827","icons":[{"src":"favicon.svg","sizes":"any","type":"image/svg+xml"}]}\n')
open(OUT+'/sw.js','w').write(f"const P='ev-preview-',C=P+'{ver}';self.addEventListener('install',e=>{{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','./codes.html','./pieces.html','./favicon.svg','./data/core.json?v={ver}','./data/recalls.json?v={ver}'])))}});self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith(P)&&x!==C).map(x=>caches.delete(x))))));self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;const u=new URL(e.request.url);if(u.origin!==location.origin)return;e.respondWith(caches.open(C).then(c=>fetch(e.request,{{cache:'no-cache'}}).then(r=>{{if(r.ok)c.put(e.request,r.clone());return r}}).catch(()=>c.match(e.request,{{ignoreSearch:true}}))))}});")
print('ver',ver,len(rows),'rows',len(PS),'sources',len(AN),'anatomy fields',len(SZ),'size fields')
