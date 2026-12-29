"""Cold visit: hold public enhancement downloads at three observable boundaries."""
import asyncio,json,os,sys
from playwright.async_api import async_playwright
async def one(b,n,port,mode):
 key='cold-'+str(port)+'-'+n+'-'+mode+'-'+b.browser_type.name
 base='http://127.0.0.1:'+str(port)
 c=await b.new_context(viewport=dict(width=390,height=844),is_mobile=True,has_touch=True,locale='en-US')
 p=await c.new_page();p.set_default_timeout(20500)
 log={'id':key,'js':[]}
 p.on('pageerror',lambda e:log['js'].append(str(e)[:100]))
 js=asyncio.Event();imgs=asyncio.Event()
 async def safe(route):
  r=route.request
  if not r.url.startswith(base+'/') or r.method!='GET':
   await route.abort();return
  if '/reveal/' in r.url:
   if 'scene.js' in r.url:await js.wait()
   if '.webp' in r.url:
    await imgs.wait()
    if mode=='fail':
     await route.abort();return
  await route.continue_()
 await c.route('**/*',safe)
 def visible():return p.evaluate("""()=>{let g=document.querySelector('#gate'),r=document.querySelector('.flat');return [getComputedStyle(g).backgroundColor, r&&getComputedStyle(r).visibility, g.dataset.zr||'plain',g.classList.contains('go'),document.querySelector('.zr-art')?.offsetWidth||0]}""")
 async def snap(stage):
  log[stage]=await visible()
  await p.screenshot(path=key+'-'+stage+'.jpg',timeout=15000)
 try:
  await p.goto(base+'/numune/'+n+'/#ad=Leyla&dil=ru',wait_until='commit')
  await p.wait_for_selector('#gate .gate-btn')
  await p.wait_for_timeout(460)
  await snap('beforeJS')
  js.set()
  await p.wait_for_timeout(500);await snap('beforeImages')
  if mode=='early':
   await p.locator('.gate-btn').tap();await p.wait_for_timeout(440)
  imgs.set()
  if mode=='load':await p.locator('.zr-art').wait_for()
  await p.wait_for_timeout(1540);await snap('settled')
  if mode!='early':await p.locator('.gate-btn').tap()
  await p.wait_for_timeout(1850);await snap('action')
  if port=='4061':
   for stage in ['beforeJS','beforeImages']:
    assert log[stage][0] not in ('rgba(0, 0, 0, 0)','transparent')
    assert log[stage][1] in ('hidden',None)
  assert log['action'][3]
  assert not log['js']
  if mode=='early':assert log['settled'][3] and not log['action'][4]
  if mode=='fail':assert not log['action'][4]
  log['ok']=True
 except Exception as e:log['failure']=str(e)[:235]
 finally:
  js.set();imgs.set();await c.close()
 print(json.dumps(log),flush=True)
async def main():
 async with async_playwright() as a:
  b=await a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer']) if sys.argv[1]=='c' else await a.webkit.launch(executable_path=os.environ['WEBKIT_PATH'])
  for case in sys.argv[2:]:
   port,mode=case.split('-')
   for n in ('ad-gunu','buket'):
    await one(b,n,port,mode)
  await b.close()
asyncio.run(main())
