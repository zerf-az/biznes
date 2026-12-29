from playwright.sync_api import sync_playwright
import sys,json,os
from pathlib import Path
port,mode,entry,width=sys.argv[1:5]
w=int(width);h=844 if w==390 else 568 if w==320 else 820
host='http://127.0.0.1:'+port
with sync_playwright() as a:
 b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
 for gift in sys.argv[5:]:
  key='end-'+port+'-'+gift+'-'+mode+'-'+entry+'-'+str(w)
  ctx=b.new_context(viewport={'width':w,'height':h},locale='ru-RU',is_mobile=w<800,has_touch=w<800,reduced_motion=mode)
  ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(host+'/') and r.request.method=='GET' else r.abort())
  p=ctx.new_page();p.set_default_timeout(18000)
  if entry=='home':
   p.goto(host+'/ru/')
   p.locator('.letter-tabs button').nth(0 if gift=='buket' else 1).click()
   p.locator('.letter-field input').fill('Leyla')
   p.locator('.ink-link').click()
   panel=p.locator('.ink-panel')
   if gift=='buket':
    for i,x in enumerate(['Тот чай в Баку','Bakı','Səhər']):panel.locator('input').nth(i+1).fill(x)
   else:
    panel.locator('input[type=number]').fill('27')
    panel.locator('input').nth(2).fill('Тот чай в Баку')
   panel.locator('.ink-submit').click()
   f=p.locator('iframe[src*="/numune/'+gift+'/"]').element_handle().content_frame()
  else:
   p.goto(host+'/numune/'+gift+'/#ad=Leyla&dil=ru')
   f=p
  f.locator('.zr-art').wait_for()
  f.locator('.gate-btn').click()
  if gift=='buket':
   f.locator('.bq-hint.on').wait_for()
   for j in range(3):
    f.locator('.next-flower').click()
    p.wait_for_timeout(660)
   f.locator('.bq-kart').click()
  else:
   f.locator('.cue.on:not(.wish) .blow-all').wait_for()
   p.wait_for_timeout(550)
   f.locator('.blow-all').click()
  start=f.evaluate('performance.now()')
  last=''
  for i in range(80):
   p.wait_for_timeout(420)
   dat=f.evaluate("""()=>[...document.body.querySelectorAll('*')].filter(e=>!e.closest('svg,#zerf-imza,#gate,script,style')&&e.textContent.trim()&&e.childElementCount===0&&e.checkVisibility({checkOpacity:true,checkVisibilityCSS:true})&&e.getBoundingClientRect().top<innerHeight).map(e=>[e.className,e.textContent.slice(0,28),e.parentNode.className])""")
   if str(dat)!=last:
    last=str(dat)
    sec=(f.evaluate('performance.now()')-start)/1000
    print(gift,round(sec,1),i,str(dat)[-420:],flush=True)
    p.screenshot(path=key+'-'+str(i)+'.jpg')
    Path(key+'-'+str(i)+'.json').write_text(json.dumps(f.evaluate("""()=>[...document.body.querySelectorAll('*')].filter(e=>!e.closest('svg,#zerf-imza,#gate,script,style,.flat')&&e.offsetWidth>0).map(e=>{let r=e.getBoundingClientRect();return [e.tagName,e.className,e.id,e.innerText?.slice(0,45),e.tabIndex,e.getAttribute('role'),getComputedStyle(e).opacity,getComputedStyle(e).pointerEvents,[r.x,r.y,r.width,r.height].map(Math.round)]})"""),ensure_ascii=False))
   if f.locator('.btn.ghost:visible').count() and f.locator('.btn.ghost:visible').first.evaluate("e=>e.checkVisibility({checkOpacity:true})"):
    p.wait_for_timeout(930)
    p.screenshot(path=key+'-final.jpg')
    print('REPLAY',f.locator('.btn.ghost:visible').first.evaluate("e=>[e.innerText,e.getBoundingClientRect().y]"))
    f.locator('.btn.ghost:visible').first.click()
    p.wait_for_timeout(1400)
    p.screenshot(path=key+'-repeat.jpg')
    print('AFTER',f.evaluate("()=>[document.querySelector('#gate')?.className,document.querySelector('.bq-head')?.className,document.querySelector('.hb')?.className,document.activeElement.className]"))
    break
   if i%3==0:
    if f.locator('.bk-pt:visible').count():f.locator('.bk-pt:visible').first.click()
    elif f.locator('.pd-next.on').count():f.locator('.pd-next.on').first.click()
    elif f.locator('.pd-bk').count() or f.locator('.ax.on').count():p.keyboard.press('Enter')
  ctx.close()
 b.close()
