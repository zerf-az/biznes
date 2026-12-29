from playwright.sync_api import sync_playwright
from pathlib import Path
import json,os,sys,asyncio
from urllib.parse import urlsplit
port,engine,language=sys.argv[1:4]
with sync_playwright() as a:
 b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer']) if engine=='c' else a.webkit.launch(executable_path=os.environ['WEBKIT_PATH'])
 for wh in sys.argv[4:]:
  w,h=map(int,wh.split('x')); small=w<900
  for n in ['buket','ad-gunu']:
   host='http://127.0.0.1:'+port
   key=n[:2]+port+engine+language+str(w)+'x'+str(h)
   ctx=b.new_context(viewport={'width':w,'height':h},locale='en-US',is_mobile=small,has_touch=small,reduced_motion='no-preference' if w in (390,360,1440) else 'reduce')
   p=ctx.new_page();p.set_default_timeout(29000)
   log={'test':key,'errors':[]}
   p.on('pageerror',lambda e:log['errors'].append(str(e)[:100]))
   ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(host+'/') and r.request.method=='GET' else r.abort())
   def snap(s):
    p.screenshot(path=key+'-'+s+'.jpg',quality=92)
   def tap(sel): (p.locator(sel).tap if small else p.locator(sel).click)()
   try:
    url=host+'/numune/'+n+'/#ad=Leyla&dil='+language
    p.goto(url);p.locator('.zr-art').wait_for()
    p.wait_for_timeout(850);snap('gate')
    tap('.gate-btn');p.wait_for_timeout(420);snap('lift')
    if n=='buket':
     p.locator('.bq-hint.on').wait_for();p.wait_for_timeout(1600);snap('ready')
     tap('.next-flower');p.wait_for_timeout(1400);snap('word')
     tap('.next-flower');p.wait_for_timeout(2900);snap('hold')
     log['hold']=p.locator('.bq-word').evaluate("e=>[e.innerText,getComputedStyle(e).opacity]")
     log['hit']=p.evaluate("""()=>[...document.querySelectorAll('.bq-kart,.next-flower,.f-fl')].map(e=>{const r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))})""")
    else:
     p.wait_for_timeout(2850);snap('wish')
     p.locator('.cue.on:not(.wish) .blow-all').wait_for()
     p.wait_for_timeout(730);snap('ready')
     log['flames']=p.locator('.f-c.lit').count()
    log['veil']=p.locator('.zr-art span').evaluate("e=>getComputedStyle(e).opacity")
    assert log['veil']=='0','entry still visible'
    if n=='buket':
     log['positions']=p.evaluate("()=>['.bq-kart','.next-flower'].map(s=>Math.round(document.querySelector(s).getBoundingClientRect().bottom))")
     if h>510:assert abs(log["positions"][1]-log["positions"][0])<3, 'uneven actions'
     assert all(log['hit'])
     assert log['hold'][1]=='1'
    log['stage']=p.evaluate("()=>[document.querySelector('.flat')?.dataset.zrStage,!!document.querySelector('.stage3d'),document.documentElement.scrollWidth-innerWidth]")
   except Exception as e: log['failure']=str(e)[:140]
   print(json.dumps(log,ensure_ascii=False),flush=True)
   ctx.close()
 b.close()
