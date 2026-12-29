from playwright.sync_api import sync_playwright
from pathlib import Path
import json,subprocess
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
def probe(n):
 u='https://zerf.store/numune/'+n+'/'
 return subprocess.check_output(['curl','-sSI','--max-time','20','--retry','1','-w','%{http_code}','-o','/dev/null',u]).decode()
Path('shots').mkdir(exist_ok=True)
with sync_playwright() as a:
 b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
 p=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce',locale='az-AZ')
 p.context.route('**/*',lambda r:r.continue_() if r.request.url.startswith(('http://127.0.0.1:3670/', 'blob:')) and r.request.method=='GET' else r.abort())
 p.goto('http://127.0.0.1:3670/#numuneler')
 p.locator('#numuneler button').filter(has_text='(26)').last.tap()
 p.wait_for_timeout(400)
 names=[urlsplit(x).path.split('/')[2] for x in p.locator('.shelf-item').evaluate_all('els=>els.map(e=>e.href)')]
 print(len(names),names,flush=True);assert len(set(names))==26
 pool=ThreadPoolExecutor(3);status={n:pool.submit(probe,n) for n in names}
 for i,n in enumerate(sorted(set(names))):
  p.goto('http://127.0.0.1:3670/numune/'+n+'/',wait_until='domcontentloaded');p.wait_for_timeout(740)
  p.evaluate('document.fonts.ready')
  p.screenshot(path=f'shots/{n}-a.jpg',quality=87)
  data=dict(n=n,cover=p.locator('body').inner_text()[:420],buttons=p.locator('button:visible').all_inner_texts()[:10],overflow=p.evaluate('document.documentElement.scrollWidth-innerWidth'))
  p.evaluate(Path('/tmp/axe.js').read_text())
  data['axe']=p.evaluate("""async()=> (await axe.run({runOnly:['color-contrast','button-name','html-has-lang']})).violations.map(v=>[v.id,v.nodes.length,v.nodes[0].target,v.nodes[0].failureSummary?.slice(0,180)])""")
  e=p.locator('.gate-btn:visible,.btn-seal:visible').first
  if e.count():
   try:e.tap(timeout=1600);p.wait_for_timeout(1130)
   except Exception as error:data['openingError']=str(error)[:150]
  p.screenshot(path=f'shots/{n}-b.jpg',quality=87)
  data['http']=status[n].result()
  print(n,data['http'],data['buttons'][:3],flush=True)
  with open('scan.jsonl','a') as f:f.write(json.dumps(data,ensure_ascii=False)+'\n')
 b.close()
