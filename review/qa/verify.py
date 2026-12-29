"""Run against a local git checkout only. python verify.py chromium http://127.0.0.1:3760"""
import json,sys,os,re
from pathlib import Path
from urllib.parse import urlsplit,parse_qs,unquote
from playwright.sync_api import sync_playwright,expect
engine,host=sys.argv[1:3]
base='before' if '4060' in host else 'after'
def run(gift,l,w,height,mode,reduced=False,dpr=1):
 key=f'{base}-{engine}-{gift}-{l}-{w}-{mode}'
 small=w<900
 ctx=b.new_context(viewport={'width':w,'height':height},is_mobile=small,has_touch=small,device_scale_factor=dpr,locale=({'az':'az-AZ','en':'en-US','ru':'ru-RU'}[l] if mode in ('home','key') else 'en-US'),reduced_motion='reduce' if reduced else 'no-preference',service_workers='block')
 p=ctx.new_page()
 log={'case':key,'motion':not reduced,'dpr':dpr,'mode':mode,'js':[],'http':[],'errors':[]}
 p.on('pageerror',lambda e:log['js'].append(str(e)[:140]))
 p.on('response',lambda r:log['http'].append([urlsplit(r.url).path,r.status]) if r.status>=400 else None)
 p.on('console',lambda m:log['errors'].append(m.text[:150]) if m.type=='error' else None)
 def safe(r):
  url=r.request.url
  if r.request.method=='GET' and url.startswith((host+'/', 'blob:'+host+'/')) and (not host.startswith('https') or '/musiqi/' not in url):r.continue_()
  else:r.abort()
 ctx.route('**/*',safe)
 p.set_default_timeout(25000)
 def snap(t):
  p.screenshot(path=key+'-'+t+'.jpg',quality=90,scale='css')
 def hit(e):
  if mode=='key':e.focus();p.keyboard.press('Enter')
  elif small:e.tap()
  else:e.click()
 try:
  if mode=='slow':
   c=ctx.new_cdp_session(p)
   c.send('Emulation.setCPUThrottlingRate',{'rate':4})
   c.send('Network.enable')
   c.send('Network.emulateNetworkConditions',{'offline':False,'downloadThroughput':200000,'uploadThroughput':87500,'latency':150})
  if mode=='failure':ctx.route('**/reveal/*webp',lambda r:r.abort())
  note={'ru':'Тот чай в Баку','az':'Bakıda içdiyimiz çay','en':'Tea in Baku'}[l]
  name='Leyla'
  home=mode in ['home','key']
  if home:
   p.goto(host+('/' if l=='az' else '/'+l+'/'),wait_until='domcontentloaded')
   hit(p.locator('.letter-tabs button').nth(0 if gift=='buket' else 1))
   p.locator('.letter-field input').fill(name)
   expect(p.locator('.inscription strong')).to_have_text(name)
   hit(p.locator('.ink-link'))
   panel=p.locator('.ink-panel')
   if gift=='buket':
    for i,x in enumerate([note,'Bakı','Səhər']):panel.locator('input').nth(i+1).fill(x)
   else:
    panel.locator('input[type=number]').fill('27')
    panel.locator('input').nth(2).fill(note)
   hit(panel.locator('.ink-submit'))
   f=p.locator('iframe[src*="/numune/'+gift+'/"]').element_handle().content_frame()
   assert note not in unquote(f.url)
  else:
   fragment={'az':'dil=az','en':'ad=Aylin&dil=en','ru':'ad=Leyla&dil=ru'}[l]
   assert p.goto(host+'/numune/'+gift+'/#'+fragment,wait_until='domcontentloaded').status==200
   f=p
  button=f.locator('.gate-btn')
  button.wait_for()
  art=base=='after' and mode!='failure'
  if art:
   f.locator('.zr-art').wait_for(timeout=20000)
   log['ms']=round(f.evaluate('performance.now()'))
  p.wait_for_timeout(950)
  log['lang']=f.locator('html').get_attribute('lang')
  log['name']=f.locator('.bq-name,.hb-name').inner_text()
  log['layout']=f.evaluate('''()=>{let r=s=>document.querySelector(s)?.getBoundingClientRect();let a=r('.zr-art'),b=r('.gate-btn'),h=r('.gate-ses');return [innerWidth,innerHeight,document.documentElement.scrollWidth-innerWidth,Math.round(a?.height||0),Math.round(innerHeight-h.bottom),b.width,b.height]}''')
  snap('arrival')
  if not reduced:p.wait_for_timeout(2660);snap('still')
  assert log['layout'][2]==0 and log['layout'][4]>=0 and log['lang']==l
  if art:
   assert f.locator('.zr-name').inner_text()==log['name']
   assert log['layout'][3]>85
  if home:assert name in log['name']
  if not home:
   p.keyboard.press('Tab')
   log['tab']=p.evaluate('document.activeElement.className')
   if art and engine=='chromium':assert log['tab']=='gate-btn'
  if mode=='check':log['ok']=True;return
  if mode=='touch' and art:hit(f.locator('.zr-art'))
  elif mode=='keyboard':p.keyboard.press('Enter')
  else:hit(button)
  p.wait_for_timeout(350);snap('opening')
  if gift=='buket':
   f.locator('.bq-hint.on').wait_for()
   p.wait_for_timeout(800)
   snap('gather')
   if mode=='keyboard':
    log['focusAfterStart']=p.evaluate('document.activeElement.className')
   for j in range(0 if mode in ['touch','slow','failure'] and art else (7 if mode=='keyboard' else 2)):
    hit(f.locator('.next-flower'))
    p.wait_for_timeout(970)
    log.setdefault('words',[]).append(f.locator('.bq-word').text_content())
    if j==1:snap('notes')
   if home:assert note in log['words']
   read=f.locator('.bq-kart')
   log['controls']=f.evaluate('''()=>['.next-flower','.bq-kart'].map(s=>{let e=document.querySelector(s),r=e.getBoundingClientRect();return [Math.round(r.y),Math.round(r.bottom),r.width===0||e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))]})''')
   if art:assert all(i[2] for i in log['controls'])
   if mode=='keyboard':read.focus();p.keyboard.press('Enter')
   else:hit(read)
   f.locator('.pd.on,.bq-head.away').first.wait_for(state='attached')
   p.wait_for_timeout(4250);snap('memory')
  else:
   f.locator('.cue.on:not(.wish) .blow-all').filter(has_text=re.compile('[0-9]')).wait_for(timeout=35000)
   p.wait_for_timeout(500);snap('candles')
   hit(f.locator('.blow-all'))
   if not home:
    p.wait_for_timeout(3800);snap('wish')
   else:
    # Catch the actual handwritten note before automatic slideshow advance.
    f.get_by_text(note,exact=False).first.wait_for(timeout=12000)
    p.wait_for_timeout(370)
    log['message']=True;snap('message')
  if home:
   order=p.locator('button:visible').last
   assert order.inner_text().strip().startswith(('Заказать','Order','Sifariş'))
   hit(order)
   expect(p.locator('#sifaris input').first).to_have_value(name)
   p.wait_for_timeout(1600)
   log['order']=parse_qs(urlsplit(p.url).query).get('card')
   assert gift in log['order']
   form=p.locator('#sifaris')
   assert note not in form.locator('textarea').first.input_value()
   hit(form.locator('.copy-details'))
   p.wait_for_timeout(280)
   assert note in form.locator('textarea').first.input_value()
   hit(form.locator('summary'))
   p.wait_for_timeout(450)
   assert note in form.locator('details').inner_text()
   snap('order')
   log['review']=True
  log['ok']=True
 except Exception as e:
  import traceback
  log['failure']=traceback.format_exc(limit=1)[-630:]
  try:snap('failure')
  except:pass
 finally:
  print(json.dumps(log,ensure_ascii=False),flush=True)
  ctx.close()
with sync_playwright() as a:
 b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer']) if engine=='chromium' else a.webkit.launch(executable_path=os.environ.get('WEBKIT_PATH'))
 for spec in sys.argv[3:]:
  n,l,w,h,m,r,d=spec.split(',')
  for gift in (['buket','ad-gunu'] if n=='both' else [n]):run(gift,l,int(w),int(h),m,r=='r',int(d))
 b.close()
