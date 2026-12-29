from playwright.sync_api import sync_playwright,expect
from urllib.parse import urlsplit
import os,json
host='https://zerf.store'
with sync_playwright() as a:
 b=a.webkit.launch(executable_path=os.getenv('WEBKIT_PATH')) if os.getenv('ENGINE')!='chromium' else a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
 for idx,n in enumerate(('buket','ad-gunu')):
  ctx=b.new_context(viewport={'width':390,'height':844},locale='ru-RU',has_touch=True,is_mobile=True,service_workers='block')
  p=ctx.new_page();p.set_default_timeout(42000)
  log={'gift':n,'entry':host+'/ru/','errors':[],'blocked':[]}
  p.on('pageerror',lambda e:log['errors'].append(str(e)[:75]))
  p.on('response',lambda r:log['errors'].append([urlsplit(r.url).path,r.status]) if r.status>=400 else None)
  def safe(r):
   u=r.request.url
   if r.request.method=='GET' and u.startswith((host+'/','blob:'+host+'/')) and '/musiqi/' not in u and r.request.resource_type!='media':r.continue_()
   else:
    log['blocked'].append(urlsplit(u).path);r.abort()
  ctx.route('**/*',safe)
  assert p.goto(log['entry'],wait_until='domcontentloaded').status==200
  p.locator('.letter-tabs button').nth(idx).tap()
  p.locator('.letter-field input').fill('Leyla')
  p.locator('.letter-field button').tap()
  f=p.locator('iframe[src*="/numune/'+n+'/"]').element_handle().content_frame()
  expect(f.locator('.zr-name')).to_contain_text('Leyla',timeout=40000)
  p.wait_for_timeout(1700)
  p.screenshot(path='live-home-'+n+'.jpg')
  if os.getenv("ENGINE")=="chromium":
   f.locator(".flat[data-zr-stage]").wait_for(state="attached")
   log["art"]=f.locator(".flat").get_attribute("data-zr-stage")
  log['cta']=f.locator('.gate-btn').inner_text()
  f.locator('.gate-btn').tap()
  if idx==0:
   f.locator('.bq-hint.on .next-flower').tap()
   expect(f.locator('.bq-cnt')).to_contain_text('1 / 7',timeout=16000)
   log['step']=f.locator('.bq-cnt').inner_text()
  else:
   f.locator('.cue.on:not(.wish) .blow-all').wait_for()
   log['step']=f.locator('.blow-all').inner_text()
  p.wait_for_timeout(1100)
  assert f.locator('.zr-art span').evaluate('e=>getComputedStyle(e).opacity')=='0'
  assert not log['errors']
  p.screenshot(path='live-action-'+n+'.jpg')
  print(json.dumps(log,ensure_ascii=False),flush=True)
  ctx.close()
 b.close()
