from playwright.sync_api import sync_playwright
from pathlib import Path
import os, re
langs=['en','fr','es','ar','it','he']
out=Path(os.environ.get('OE_SCREEN_DIR','/tmp/oe-screens'));out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(args=['--no-sandbox'])
 for width in [390,320]:
  for lang in langs:
   page=b.new_page(viewport={'width':width,'height':844},reduced_motion='reduce',device_scale_factor=1)
   page.route('**/*',lambda route: route.continue_() if route.request.url.startswith('http://127.0.0.1:8765/') else route.abort())
   errors=[];page.on('pageerror',lambda err:errors.append(str(err)))
   page.goto(f'http://127.0.0.1:8765/{"" if lang=="en" else lang+"/"}Space.html?satmap-lesson=which-orbit-fits#satmap',wait_until='domcontentloaded')
   page.locator('[data-job=stormJob]').wait_for()
   pane=page.locator('.oe-guide-pane')
   assert not re.search('GOES-19|PACE',pane.inner_text()),(lang,'premature mission reveal')
   page.locator('[data-job=stormJob]').select_option('orbitA')
   page.locator('[data-job=oceanJob]').select_option('orbitB')
   page.locator('[data-guided=commit]').click()
   page.locator('[data-guided=orbitA]').wait_for()
   stats=page.locator('.oe-guide-cell .oe-pill').evaluate_all("""buttons=>buttons.map(b=>{let q=b.querySelector('bdi'), r=document.createRange();r.selectNodeContents(q);return {label:q.textContent,lines:r.getClientRects().length,sw:b.scrollWidth,cw:b.clientWidth,box:b.getBoundingClientRect().width,cell:b.closest('.oe-guide-cell').clientWidth,style:getComputedStyle(q).whiteSpace}})""")
   assert all(x['lines']==1 and x['sw']<=x['cw']+1 and x['box']<=x['cell'] for x in stats),(lang,width,stats)
   assert page.locator('.oe-guide-pane').evaluate('e=>e.scrollWidth<=e.clientWidth+1'),(lang,width,'pane overflow')
   if width==390: pane.screenshot(path=out/f'{lang}-compare.png')
   page.locator('[data-guided=orbitB]').click();assert page.locator('[data-guided=orbitB]').get_attribute('aria-pressed')=='true'
   if lang=='ar':assert 'دقيقة' in pane.inner_text()
   page.locator('[data-guided=next]').click()
   assert 'GOES-16' in pane.inner_text()
   if lang=='it':assert 'dell’11,71%' in pane.inner_text().replace('\xa0','').replace(' ','')
   # Evidence image comes from a third-party provider; offline test checks readable text.
   assert page.locator('.oe-guide-image img').get_attribute('src').startswith('https://scool.larc.nasa.gov/')
   page.locator('[data-guided=next]').click()
   page.locator('[value=choiceB]').check()
   page.locator('[data-guided=check]').click()
   assert page.locator('[data-guided-finish]').is_visible()
   page.locator('[data-guided=explore]').click()
   page.locator('#oe-q').fill('GOES-19')
   page.locator('#oe-sugg [data-sat=goes19]').wait_for()
   page.locator('#oe-q').press('Enter')
   assert 'CCOR-1' in page.locator('.oe-does').inner_text()
   # Guided pane also uses .oe-card-title; scope to the free-explore satellite card.
   assert 'CCOR-1' not in page.locator('aside.oe-card .oe-card-title').inner_text()
   assert not errors,(lang,errors)
   print(width,lang,'PASS',stats,flush=True)
   page.close()
 b.close()
