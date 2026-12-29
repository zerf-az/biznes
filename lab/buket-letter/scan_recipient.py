from playwright.sync_api import sync_playwright
from pathlib import Path
from urllib.parse import urlsplit
import json,os
Path('shots').mkdir(exist_ok=True)
rows=[]
with sync_playwright() as a:
 b=a.webkit.launch(executable_path=os.getenv('WK'))
 for r in json.load(open('doc/public.json')):
  l=r['lang']
  p=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce',locale='en-US')
  denied=[]
  def safe(route):
   u=route.request.url
   if route.request.method=='GET' and (u.startswith('blob:') or u.split('#')[0]=='https://zerf.store/numune/buket/'):
    return route.continue_()
   denied.append(urlsplit(u).path);route.abort()
  p.context.route('**/*',safe)
  p.set_default_timeout(38000)
  p.goto(r['target'],wait_until='domcontentloaded')
  p.locator('.gate-btn').tap()
  p.locator('.bq-hint.on').wait_for()
  p.wait_for_timeout(1600)
  p.screenshot(path='shots/gather-'+l+'.png')
  p.locator('.next-flower').tap()
  p.wait_for_timeout(1600)
  p.screenshot(path='shots/flower-'+l+'.png')
  row={'lang':l,'visibleName':p.get_by_text(r['recipient'],exact=True).first.is_visible(),'step':p.locator('.bq-hint').inner_text(),'preventedExternal':denied}
  print(row,flush=True);rows.append(row);p.context.close()
 b.close()
Path('scanned.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
