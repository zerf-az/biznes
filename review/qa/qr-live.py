"""Fresh public sample visits. No external audio or form submissions."""
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit
import os,sys,json
host=sys.argv[1]
live=host.startswith('https://')
with sync_playwright() as a:
 b=a.webkit.launch(executable_path=os.getenv('WEBKIT_PATH')) if live and os.getenv('ENGINE')!='chromium' else a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
 for n,l,nm,param in [('buket','az','Nərgiz','dil=az'),('buket','ru','Leyla','ad=Leyla&dil=ru'),('buket','en','Aylin','ad=Aylin&dil=en'),('ad-gunu','az','Günel','dil=az')]:
  p=b.new_page(viewport={'width':390,'height':844},locale='en-US',has_touch=True,is_mobile=True,reduced_motion='reduce')
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)[:85]))
  p.on('response',lambda r:errors.append(r.status) if r.status>=400 else None)
  def only(r):
   path=urlsplit(r.request.url).path
   if r.request.method=='GET' and r.request.url.startswith((host+'/','blob:'+host+'/')) and '/musiqi/' not in path:r.continue_()
   else:r.abort()
  p.context.route('**/*',only)
  url=host+'/numune/'+n+'/#'+param
  assert p.goto(url,wait_until='domcontentloaded',timeout=40000).status==200
  p.locator('.zr-name').wait_for(timeout=40000)
  assert nm in p.locator('.zr-name').inner_text()
  assert l==p.locator('html').get_attribute('lang')
  assert p.locator('#zerf-imza').count()
  assert p.evaluate('document.documentElement.scrollWidth==innerWidth')
  cta=p.locator('.gate-btn').inner_text()
  p.screenshot(path=('live-' if live else 'fresh-')+n+l+'.jpg')
  print(json.dumps([url,nm,l,cta,errors],ensure_ascii=False),flush=True)
  assert not errors
  p.context.close()
 b.close()
