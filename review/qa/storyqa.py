from path import *
port,engine=sys.argv[1:3]
def case(b,l,w,h,mode):
 touch=w<900
 p,log,url=page(b,port,l,w,h,motion=mode in ['home','motion','device','early'],dpr=2 if mode=='device' else 1)
 key='he-'+port+'-'+engine+'-'+l+str(w)+'-'+mode
 log['id']=key
 def hit(e):
  if mode=='key':e.focus();p.keyboard.press('Enter')
  elif touch:e.tap()
  else:e.click()
 def photo(frame):
  return frame.evaluate("""()=>{let x=document.querySelector('.zs-print img'),y=document.querySelector('.pol img');return [x?.complete&&x.naturalWidth>0,x?.currentSrc===y?.currentSrc,document.documentElement.scrollWidth-innerWidth,!!document.querySelector('canvas#env'),!!document.querySelector('.zs-fall')]}""")
 def verify(frame,sels):
  return frame.evaluate("""sels=>sels.map(s=>document.querySelector(s)).filter(Boolean).map(e=>{let r=e.getBoundingClientRect();let t=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return [e.className,...[r.x,r.y,r.width,r.bottom].map(Math.round),e.contains(t)]})""",sels)
 try:
  if mode=='fail':p.context.route('**/salon/memory.*',lambda r:r.abort())
  if mode=='slow':
   cd=p.context.new_cdp_session(p);cd.send('Emulation.setCPUThrottlingRate',{'rate':4});cd.send('Network.enable')
   cd.send('Network.emulateNetworkConditions',{'offline':False,'downloadThroughput':186000,'uploadThroughput':90000,'latency':160})
  if mode=='early':
   def hold(r):
    import time;time.sleep(1.6);r.continue_()
   p.context.route('**/salon/memory.js*',hold)
  if mode in ['home','edit']:
   f,name,note=gift(p,url,'hekaye',2,l)
   assert name in f.locator('body').inner_text()
  else:
   base='https://zerf.store' if port=='live' else 'http://127.0.0.1:'+port
   f=p
   p.goto(base+'/numune/hekaye/#ad=Leyla&dil='+l,wait_until='commit',timeout=45000)
   f.locator('#open').wait_for()
  assert f.locator('html').get_attribute('lang')==l
  intro=f.locator('#open')
  if mode=='early':hit(intro)
  elif mode!='fail':
   f.locator('.zs-strip').wait_for(state='attached',timeout=28000)
   p.wait_for_timeout(520)
   log['first']=photo(f)
   log['cover']=verify(f,['.cv-env','.btn-seal','.zs-folder','.cv-from','.cv-k'])
   assert log['first'][:3]==[True,True,0]
   assert log['first'][3] or log['first'][4]
   assert next(t for t in log['cover'] if t[0]=='btn-seal')[-1]
   snap(p,key+'-seal')
   if mode=='key':
    p.keyboard.press('Tab')
    log['firstTab']=f.evaluate('document.activeElement.id')
    assert log['firstTab']=='open'
   if mode=='device' and log['first'][4]:hit(f.locator('.zs-seal'))
   else:hit(intro)
  else:hit(intro)
  if mode in ('motion','home','device'):p.wait_for_timeout(390);snap(p,key+'-lift')
  f.locator('#cover').wait_for(state='detached',timeout=25000)
  if mode in ('early','fail'):
   assert f.locator('.name').is_visible()
  else:
   p.wait_for_timeout(1500 if mode in ('motion','home','device') else 410)
   snap(p,key+'-opening')
   log['after']=photo(f);assert log['after'][:3]==[True,True,0]
   log['actions']=verify(f,['.zs-print','.zs-read','.hint'])
   assert all(t[-1] for t in log['actions'][:2]),log['actions']
   if mode=='key':
    p.keyboard.press('Tab');log['secondTab']=f.evaluate('document.activeElement.className')
   hit(f.locator('.zs-print'))
   p.wait_for_timeout(1350 if mode in ('motion','home','device') else 360)
   log['album']=f.evaluate("()=>[Math.round(document.querySelector('.c-foto').getBoundingClientRect().top),document.activeElement.textContent.slice(0,23)]")
   assert abs(log['album'][0])<20
   if mode in ('home','device','key'):snap(p,key+'-photo')
   f.evaluate("window.scrollTo({top:0,behavior:'instant'})")
   p.wait_for_timeout(260)
   hit(f.locator('.zs-read'));p.wait_for_timeout(1680 if mode in ('motion','home','device') else 430)
   log['letter']=f.evaluate("()=>[Math.round(document.querySelector('.c-mektub').getBoundingClientRect().top),document.activeElement.textContent.slice(0,23)]")
   assert abs(log['letter'][0])<20
   if mode in ('home','edit'):
    log['text']=note in f.locator('.sheet').inner_text() and 'Bakı 2024' in f.locator('.sheet').inner_text();assert log['text']
   snap(p,key+'-letter')
   if mode in ('home','edit') and port!='live':
    order=p.locator('button:visible').last;assert order.inner_text().strip().startswith(('Заказать','Order','Sifariş'))
    hit(order);p.wait_for_timeout(1600);form=p.locator('#sifaris')
    expect(form.locator('input').first).to_have_value(name)
    expect(form.locator('select').nth(1)).to_have_value('hekaye')
    assert note not in form.locator('textarea').first.input_value()
    hit(form.locator('.copy-details'));p.wait_for_timeout(490)
    assert note in form.locator('textarea').first.input_value()
    hit(form.locator('summary'));p.wait_for_timeout(510)
    expect(form.locator('details')).to_contain_text(note)
    log['order']=True;snap(p,key+'-review')
   elif mode in ['key','device','smoke']:
    hit(f.locator('.candle'))
    p.wait_for_timeout(950)
    log['ending']=f.locator('.btn.ghost').count()
    snap(p,key+'-wish')
  assert not log['js'] and not log['http']
  log['ok']=True
 except Exception:
  import traceback
  log['failure']=traceback.format_exc(limit=1)[-396:]
  try:snap(p,key+'-failure')
  except:pass
 finally:print(json.dumps(log,ensure_ascii=False),flush=True);p.context.close()
with sync_playwright() as a:
 b=browser(a,engine)
 for spec in sys.argv[3:]:
  l,w,h,mode=spec.split(',');case(b,l,int(w),int(h),mode)
 b.close()
