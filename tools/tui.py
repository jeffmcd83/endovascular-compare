# Functional test: categories/supplier columns, search, decoder, diff mode, views, source popups. Usage: tui.py URL [shotdir]
import sys,json;U=sys.argv[1];SH=sys.argv[2] if len(sys.argv)>2 else None
from playwright.sync_api import sync_playwright
NOSRC={'device_type','procedure','configuration','notes'}
bad=[];errs=[]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
  for vp,n in [({'width':1300,'height':900},'desk'),({'width':390,'height':844},'mob')]:
    pg=b.new_context(viewport=vp).new_page();pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
    pg.goto(U);pg.wait_for_timeout(2000);D=pg.evaluate("fetch('data/core.json').then(r=>r.json())")
    for r in D['rows']:
      for f,v in r['f'].items():
        if f not in NOSRC and f not in r['_p']: bad.append(('nosource',r['id'],f))
    for c in D['cats']:
      pg.select_option('#cat',c);pg.wait_for_timeout(300)
      exp=sorted({r['supplier'] for r in D['rows'] if r['category']==c})
      vs=pg.eval_on_selector_all('.pk','e=>e.map(x=>x.dataset.v)')
      if sorted(vs)!=exp: bad.append((n,c,'suppliers',vs,exp))
      if pg.locator('thead th').count()!=len(vs)+1: bad.append((n,c,'cols'))
      if SH: pg.screenshot(path=f'{SH}/{n}-{c[:12].replace(" ","_").replace("/","")}.png',full_page=False)
    pg.select_option('#cat','AAA main body');pg.wait_for_timeout(300)
    pg.fill('#q','ETBF');pg.wait_for_timeout(300);hits=pg.eval_on_selector_all('#qr button','e=>e.map(x=>x.textContent)')
    if not any('Endurant II' in h for h in hits): bad.append((n,'search ETBF',hits))
    pg.fill('#q','P230023');pg.wait_for_timeout(300);pg.keyboard.press('Enter');pg.wait_for_timeout(400)
    if pg.input_value('#cat')!='Branched (arch & TAAA)' or 'TAMBE' not in pg.locator('thead').inner_text(): bad.append((n,'search pick TAMBE',pg.input_value('#cat')))
    tot=pg.locator('tbody tr:not(.sh)').count();pg.check('#diff');pg.wait_for_timeout(200);vis=pg.locator('tbody tr:not(.sh):visible').count();pg.uncheck('#diff')
    if not vis<tot: bad.append((n,'diff',tot,vis))
    pg.locator('.src').first.click();pg.wait_for_timeout(200)
    if pg.locator('.pop a').count()<1: bad.append((n,'popup'))
    pg.mouse.click(5,5)
    pg.click('#xb');pg.fill('#xin','ETBF2316C124EE');pg.wait_for_timeout(300);xo=pg.inner_text('#xo')
    if 'Endurant' not in xo: bad.append((n,'decoder',xo[:200]))
    if SH: pg.screenshot(path=f'{SH}/{n}-decoder.png')
    pg.locator('#xo button').first.click();pg.wait_for_timeout(300)
    if pg.locator('#xr').is_visible(): bad.append((n,'decoder->compare'))
    for v in ['stk','dsk','cmp']: pg.select_option('#vw',v);pg.wait_for_timeout(200);
    if SH: pg.screenshot(path=f'{SH}/{n}-final.png',full_page=True)
    g=pg.eval_on_selector_all('#gd li','e=>e.map(x=>x.className+":"+x.textContent)')
    if not g or not g[-1].startswith('cur:Endovascular') or len(g)<5: bad.append((n,'guides',g))
    print(n,'cats',len(D['cats']),'guides',g)
  b.close()
print('mismatches',bad);print('errors',errs);sys.exit(1 if bad or errs else 0)
