#!/usr/bin/env python3
"""View gate for the comparison page (CRM Compare table model).
Usage: view_gate.py SITE_DIR [subpath]   (default subpath "preview/")
For Table / Compact / Stacked view at 390px and 1280px: no JS errors, no sideways page scroll,
sticky Attribute column, columns >= 165px (table/compact), the right view class, and the view kept in the hash.
Also checks: the default view by width, Expand all / Collapse all, Family drawer, Clear x, every category
and every vendor/product reachable from the column headers, search, the Catalog # decoder, and the compact floating bar."""
import sys, os, socket, subprocess, time, json
site=os.path.abspath(sys.argv[1]); sub=sys.argv[2] if len(sys.argv)>2 else 'preview/'
s=socket.socket(); s.bind(('127.0.0.1',0)); port=s.getsockname()[1]; s.close()
srv=subprocess.Popen([sys.executable,'-m','http.server',str(port),'--bind','127.0.0.1'],cwd=site,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
bad=[]
def ck(c,msg):
    if not c: bad.append(msg)
try:
    import urllib.request
    for _ in range(30):
        try: urllib.request.urlopen(f'http://127.0.0.1:{port}/',timeout=2); break
        except Exception: time.sleep(.5)
    from playwright.sync_api import sync_playwright
    url=f'http://127.0.0.1:{port}/{sub}'
    core=json.load(open(os.path.join(site,sub,'data','core.json')))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for w,h in [(390,844),(1280,900)]:
            ctx=b.new_context(viewport={'width':w,'height':h}); pg=ctx.new_page(); errs=[]
            pg.on('pageerror',lambda e: errs.append(str(e)))
            pg.goto(url); pg.wait_for_selector('#hd th[data-i]')
            dv=pg.evaluate("document.querySelector('#view').value")
            # FEATURES.altViews:false (2026-12-07, Jeff): one full-width Table view; View dropdown hidden; Compact/Stacked code kept.
            alt=pg.evaluate("typeof FEATURES==='undefined'||!!FEATURES.altViews")
            VIEWS=['table','compact','stacked'] if alt else ['table']
            if not alt: ck(pg.evaluate("document.querySelector('#view').hidden"),f'{w}px #view not hidden with altViews off')
            ck(dv==('compact' if (w<600 and alt) else 'table'),f'{w}px default view {dv}')
            ck(pg.locator('#pk').count()==0,'#pk still present')
            labels=pg.evaluate("[...document.querySelectorAll('#view option')].map(o=>o.textContent)")
            ck(labels==['Table view','Compact view','Stacked view'],f'view labels {labels}')
            for v in VIEWS:
                if alt: pg.select_option('#view',v); pg.wait_for_timeout(300)
                r=pg.evaluate("""()=>{const a=document.querySelector('#hd th.attr'),c=document.querySelector('#hd th[data-i]');
                 return {cls:document.body.className,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,
                 pos:getComputedStyle(a).position,aw:a.offsetWidth,colw:c.offsetWidth,hash:location.hash,
                 rows:document.querySelectorAll('#bd tr:not(.sec)').length}}""")
                tag=f'{w}px {v}'
                ck(f'v{v}' in r['cls'],f'{tag} body class {r["cls"]}')
                ck(r['sw']<=r['cw'],f'{tag} sideways page scroll {r["sw"]}>{r["cw"]}')
                ck(r['rows']>5,f'{tag} rows {r["rows"]}')
                if alt: ck(f'v={v[0]}' in r['hash'],f'{tag} hash {r["hash"]}')
                if v!='stacked':
                    ck(r['pos']=='sticky',f'{tag} attr not sticky')
                    ck(r['colw']>=(165 if alt else 240),f'{tag} column {r["colw"]}px')
                    if w<600: ck(105<=r['aw']<=130,f'{tag} attr width {r["aw"]}')
                print(tag,r)
            # hash persistence across reload
            if alt:
                pg.select_option('#view','stacked'); pg.reload(); pg.wait_for_selector('#hd th[data-i]')
                ck(pg.evaluate("document.querySelector('#view').value")=='stacked','view not restored from hash')
                pg.goto(url+'#v=dsk'); pg.reload(); pg.wait_for_selector('#hd th[data-i]')
                ck(pg.evaluate("document.querySelector('#view').value")=='table','legacy v=dsk not mapped to table')
                pg.select_option('#view','table')
            else:
                pg.goto(url+'#v=s'); pg.reload(); pg.wait_for_selector('#hd th[data-i]')
                ck(pg.evaluate("document.body.classList.contains('vtable')&&!document.body.classList.contains('vstacked')"),'old #v=s link did not fall back to table')
            # expand/collapse
            pg.click('#call'); ck(pg.evaluate("[...document.querySelectorAll('#bd tr[data-sec]')].every(t=>t.hidden)"),f'{w}px collapse all')
            pg.click('#xall'); ck(pg.evaluate("[...document.querySelectorAll('#bd tr[data-sec]')].every(t=>!t.hidden)"),f'{w}px expand all')
            # family drawer
            pg.click('#hd .fam >> nth=0'); pg.wait_for_timeout(300)
            ck(pg.evaluate("document.querySelector('#fd').classList.contains('open')"),f'{w}px family drawer')
            pg.click('#fdx'); pg.wait_for_timeout(250)
            # clear
            n0=pg.evaluate("document.querySelectorAll('#hd .clr').length"); pg.click('#hd .clr >> nth=0')
            ck(pg.evaluate("document.querySelectorAll('#hd .clr').length")==n0-1,f'{w}px clear')
            # every category + vendor + product reachable
            missing=pg.evaluate("""()=>{const out=[];for(const c of [...document.querySelectorAll('#cat option')].map(o=>o.value)){const s=document.querySelector('#cat');s.value=c;s.dispatchEvent(new Event('change'));
              const ids=new Set([...document.querySelectorAll('#hd .psel option')].map(o=>o.value).filter(Boolean));
              D.rows.filter(r=>r.category===c).forEach(r=>{if(!ids.has(r.id))out.push(r.id)})}return out}""")
            ck(not missing,f'{w}px products unreachable {missing}')
            ck(pg.evaluate("document.querySelectorAll('#cat option').length")==len({r['category'] for r in core['rows']}),'category count')
            # search
            pg.fill('#q','P100021'); pg.wait_for_timeout(200); ck(pg.locator('#qr button').count()>0,f'{w}px search')
            pg.locator('#qr button').first.click(); pg.wait_for_timeout(300)
            # decoder
            pg.click('#xb'); ck(pg.is_visible('#xin'),f'{w}px decoder'); pg.fill('#xin','ETBF'); pg.wait_for_timeout(200)
            ck(pg.locator('#xo .xc').count()>0,f'{w}px decoder result'); pg.click('#xb')
            # compact floating bar
            pg.select_option('#cat','AAA main body')
            if alt:
                pg.select_option('#view','compact'); pg.wait_for_timeout(200)
                pg.evaluate("scrollTo(0,document.querySelector('#bd').getBoundingClientRect().top+scrollY+300)"); pg.wait_for_timeout(300)
                ck(pg.evaluate("document.querySelector('#mini').classList.contains('on')"),f'{w}px mini bar not shown in compact')
                pg.select_option('#view','table'); pg.wait_for_timeout(200)
            else:
                pg.evaluate("scrollTo(0,document.querySelector('#bd').getBoundingClientRect().top+scrollY+300)"); pg.wait_for_timeout(300)
            ck(not pg.evaluate("document.querySelector('#mini').classList.contains('on')"),f'{w}px mini bar shown in table view')
            ck(not errs,f'{w}px JS errors {errs[:3]}')
            ctx.close()
        b.close()
except Exception as e:
    import traceback; traceback.print_exc(); bad.append('view gate crashed')
finally: srv.kill()
if bad: print('VIEW GATE FAILED:'); [print(' -',x) for x in bad]; sys.exit(1)
print('VIEW GATE PASSED')
