"""Use public pages, in a fresh isolated context, without sending or opening third-party links."""
from common import *
port,engine=sys.argv[1:3]
test=port!='4180'
def case(b,l,w,mode):
 key=f'{port}-{engine}-{l}-{w}-{mode}'
 p,log,url=page(b,port,l,w,motion=mode in ['motion','slow'],dpr=2 if mode=='motion' else 1)
 log['id']=key
 p.set_default_timeout(11000 if port!='live' else 34000)
 def touch(e):
  if mode=='key': e.focus();p.keyboard.press('Enter')
  elif w<900:e.tap()
  else:e.click()
 def clean():
  assert not log['js'] and not log['http'],log
  assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"),'overflow'
 try:
  if mode=='slow':
   cd=p.context.new_cdp_session(p);cd.send('Emulation.setCPUThrottlingRate',{'rate':4});cd.send('Network.enable')
   cd.send('Network.emulateNetworkConditions',{'offline':False,'downloadThroughput':230000,'uploadThroughput':89000,'latency':110})
  if mode=='fail':p.context.route('**/salon/*',lambda r:r.abort())
  p.add_init_script("""window.testShift=0;if(PerformanceObserver.supportedEntryTypes.includes('layout-shift'))new PerformanceObserver(list=>{for(let e of list.getEntries())if(!e.hadRecentInput)window.testShift+=e.value}).observe({type:'layout-shift',buffered:true});""")
  assert p.goto(url,wait_until='domcontentloaded',timeout=42000).status==200
  enhanced=test and mode!='fail'
  p.locator('.letter-tabs button').first.wait_for()
  if enhanced: p.locator('.z-amount').first.wait_for(timeout=22000)
  p.wait_for_timeout(530 if mode!='motion' else 1100)
  log['paint']=p.evaluate("""()=>[Math.round(performance.getEntriesByType('paint')[1]?.startTime||0),Math.round(performance.now()),testShift,document.documentElement.lang]""")
  assert log['paint'][-1]==l
  if w in (390,320,1440,360):snap(p,key+'-hero')
  if enhanced:
   assert p.locator('.z-amount').count()==3
   assert p.locator('.z-extra').count()==3
   assert p.evaluate("""()=>[...document.querySelectorAll('.letter-tabs button,.price-switch button')].every(e=>!e.offsetWidth||e.offsetWidth+1>=e.scrollWidth&&e.offsetHeight>=44)"""),'tab overflow'
  clean()
  sel=p.locator('#sifaris select').nth(1);old=sel.input_value()
  for i in (2,1,0):
   touch(p.locator('.letter-tabs button').nth(i))
   expected=['buket','ad-gunu','hekaye'][i]
   expect(p.locator('.welcome')).to_have_attribute('data-gift',expected)
   if enhanced:assert p.locator('.z-amount').count()==3
   if i!=1:
    touch(p.locator('.letter-terms a'))
    p.wait_for_timeout(610 if mode in ('motion','slow') else 140)
    if p.locator('.price-switch').is_visible():
     pack=p.locator('.price-grid>[data-selected=true]').first.get_attribute('data-pack')
     log.setdefault('compare',[]).append(pack)
     if enhanced:assert pack==('hekaye' if i==2 else 'sade')
    assert sel.input_value()==old
   clean()
  go(p,'#numuneler')
  n=p.locator('.shelf-item:visible').count();log['featured']=n
  if w in [320,390,768,1440]:snap(p,key+'-shelf')
  if enhanced:
   assert n==3 and p.locator('.z-quote:visible').count()==3
   bad=p.evaluate("""()=>[...document.querySelectorAll('.z-quote,.z-purpose,.shelf-item h3,.shelf-item p')].filter(e=>e.offsetWidth).filter(e=>{let r=e.getBoundingClientRect(),a=e.closest('article').getBoundingClientRect();return r.left<a.left-1||r.right>a.right+1||e.scrollWidth>e.offsetWidth+1|| [e.closest('article').querySelector('.bouquet-link'),e.closest('article').querySelector('.save-card')].some(b=>{if(!b)return false;let t=b.getBoundingClientRect();return Math.min(t.right,r.right)-Math.max(t.left,r.left)>3&&Math.min(t.bottom,r.bottom)-Math.max(t.top,r.top)>3})}).map(e=>[e.className,e.innerText])""")
   log['collisions']=bad; assert not bad, bad
  if mode in ['key','full']:
   star=p.locator('.shelf-grid .save-card').first
   touch(star);expect(star).to_have_attribute('aria-pressed','true')
   touch(p.locator('.finder button'));assert p.locator('.shelf-item:visible').count()==1
   touch(p.locator('.finder button'));touch(p.locator('.shelf-filters button').first)
   name=p.locator('.shelf-item h3').first.inner_text()
   p.locator('.finder input').fill(name);p.wait_for_timeout(320)
   assert p.locator('.shelf-item:visible').count()>=1
   p.locator('.finder input').fill('');touch(p.locator('.shelf-filters button').first)
   log['favourite-search']=True
  touch(p.locator('.shelf-end button').first)
  expect(p.locator('.shelf-item:visible')).to_have_count(26)
  links=p.locator('.shelf-item').evaluate_all("es=>es.map(e=>e.pathname+e.hash)")
  assert len(set(links))==26
  if port!='live':
   assert all((Path(os.environ['R'])/u.split('#')[0][1:]/'index.html').exists() for u in links)
  log['links']=len(links)
  go(p,'#qiymet')
  if w in [320,390,1440]:snap(p,key+'-price')
  if p.locator('.price-switch').is_visible():
   for i,pack in enumerate(['sade','sekilli','hekaye']):
    touch(p.locator('.price-switch button').nth(i))
    expect(p.locator('.price-grid>[data-selected=true]')).to_have_attribute('data-pack',pack)
    assert sel.input_value()==old
  if mode!='fail' and port!='live':
   target={'ru':'sade','az':'sekilli','en':'hekaye'}[l]
   if p.locator('.price-switch').is_visible():touch(p.locator('.price-switch button').nth(['sade','sekilli','hekaye'].index(target)))
   touch(p.locator('[data-pack='+target+'] a[href="#sifaris"]'))
   expect(sel).to_have_value(target);log['selection']=target
  clean();log['ok']=True
 except Exception:
  import traceback
  log['failure']=traceback.format_exc(limit=2)[-440:]
  try:snap(p,key+'-failure')
  except:pass
 finally:
  print(json.dumps(log,ensure_ascii=False),flush=True);p.context.close()
with sync_playwright() as app:
 b=browser(app,engine)
 for spec in sys.argv[3:]:
  l,w,mode=spec.split(',');case(b,l,int(w),mode)
 b.close()
