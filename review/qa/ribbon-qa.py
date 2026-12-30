"""Use only public samples and fictional notes. Unknown hosts and every non-GET request are blocked by common.page."""
from common import *
import traceback
from urllib.parse import urlparse
port,engine=sys.argv[1:3]
def case(b,spec):
 l,w,mode=spec.split(',');w=int(w);mobile=w<900;key=f"ribbon-{port}-{engine}-{l}-{w}-{mode}"
 # QR visitors are explicitly tested with an English browser, including AZ.
 p,log,start=page(b,port,l if mode in ['home','keys','through'] else 'en',w,motion=mode in ['through','home','sample'],dpr=2 if mode in ['home','through'] else 1)
 log['id']=key
 host=start.split('/en/')[0].split('/ru/')[0].rstrip('/')
 frag,fixture={'az':('#dil=az','Nərgiz'),'ru':('#ad=Leyla&dil=ru','Leyla'),'en':('#ad=Aylin&dil=en','Aylin')}[l]
 name={'az':'Ülkər','ru':'Алина','en':'Sophia'}[l]
 notes={'az':['Yağışdan sonrakı Bakı','Pəncərə önündə çay','Yenə gedək?'],'ru':['Наш первый дождь в Баку','Чай у окна','Повторим в субботу?'],'en':['That first rain in Baku','Tea by the window','Saturday, same place?']}[l]
 expected=host+'/numune/buket/'+frag
 target=host+'/buket/?ref=florist&l='+l
 seen=[]
 p.on('request',lambda r:seen.append(unquote(r.url.split('#')[0])))
 def hit(e):
  if mode=='keys':e.focus();p.keyboard.press('Enter')
  elif mobile:e.tap()
  else:e.click()
 def capture(state):
  p.wait_for_timeout(265);snap(p,key+'-'+state)
 def audit(scope):
  if engine!='c' or port=='live':return
  if not p.evaluate("typeof axe!=='undefined'"): p.add_script_tag(path='/tmp/axe.js')
  log[scope]=p.evaluate("""async s=>(await axe.run(document.querySelector(s),{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']})).violations.map(v=>[v.id,v.nodes[0].target[0],v.nodes[0].failureSummary.slice(0,140)])""",scope)
 def clean():
  assert not log['js'] and not log['http'],log
  assert not [x for x in log['blocked'] if 'zerfstore' in x]
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert not [r for r in seen if name in r or any(v in r for v in notes)],'Unexpected network data'
  log['noPersonalRequest']=True
 try:
  if mode=='off': p.context.route('**/buket/ribbon.js*',lambda r:r.abort())
  if mode in ['home','keys','through']:
   p.goto(start,wait_until='domcontentloaded')
   p.locator('.z-quote').first.wait_for();p.locator('.letter-field input').fill(name)
   expect(p.locator('.inscription strong')).to_have_text(name)
   shelf=p.locator('.bouquet-link').first
   go(p,'.bouquet-link');hit(shelf);p.wait_for_url('**/buket/?ref=home*')
  else:p.goto(target+('#qr' if mode=='direct' else ''),wait_until='domcontentloaded')
  expect(p.locator('html')).to_have_attribute('lang',l)
  expect(p.locator('#price')).to_contain_text('5')
  assert p.locator('main a.order').get_attribute('href').startswith('https://wa.me/')
  if mode in ['home','keys','through']:expect(p.locator('#name')).to_have_value(name)
  if mode!='direct':
   p.locator('#name').fill(name)
   expect(p.locator('#recipient')).to_have_text(name)
  p.evaluate('document.fonts.ready');p.wait_for_timeout(330)
  if port=='4270':
   capture('entry');clean();log['ok']=True;return
  if mode=='off':
   assert not p.locator('#show-tag').is_visible()
   hit(p.locator('.row button'))
   f=p.locator('#stage iframe').element_handle().content_frame()
   expect(f.locator('.zr-name')).to_have_text(name,timeout=15000)
   clean();log['ok']=True;return
  if mode!='direct':
   p.locator('#show-tag').wait_for();capture('entry')
   assert p.locator('.ribbon-tools button').evaluate_all("es=>es.every(e=>e.offsetHeight>=44 && e.scrollWidth<=e.offsetWidth+1)")
   assert not any('/buket/tag/' in url for url in seen)
   if mode!='sample':audit('main')
   hit(p.locator('#show-tag'))
  tag=p.locator('#tag')
  tag.wait_for();p.wait_for_function("document.querySelector('#tag img').naturalWidth>0")
  p.wait_for_timeout(530)
  log['target']=tag.locator('.tag-target').get_attribute('href')
  assert log['target']=='/numune/buket/'+frag
  assert fixture in tag.locator('img').get_attribute('alt')
  assert tag.locator('.tag-file').get_attribute('href')=='/buket/tag/'+l+'.pdf'
  assert tag.evaluate('e=> e.scrollWidth<=e.clientWidth+1')
  if mode in ['keys','direct','home','tag']:audit('#tag')
  capture('tag')
  tag.locator('img').screenshot(path=key+'-code.png')
  if mode in ['direct','tag']:
   if mode=='direct':hit(tag.locator('.tag-target span'))
   else:hit(tag.locator('img'))
   p.wait_for_url(expected,wait_until='domcontentloaded')
   expect(p.locator('.zr-name')).to_have_text(fixture,timeout=21000)
   expect(p.locator('html')).to_have_attribute('lang',l)
   assert p.locator('#zerf-imza').count()
   log['demo']=fixture;capture('opened')
   hit(p.locator('.gate-btn'));p.locator('.bq-hint.on .next-flower').wait_for(timeout=16000)
   hit(p.locator('.next-flower'));p.wait_for_timeout(500);assert p.locator('.bq-word').inner_text().strip()
   clean();log['ok']=True;return
  if mode=='keys':
   expect(p.locator('#tag-close')).to_be_focused()
   p.keyboard.press('Tab');expect(tag.locator('.tag-target')).to_be_focused()
   p.keyboard.press('Tab');expect(tag.locator('.tag-file')).to_be_focused()
   p.keyboard.press('Escape');expect(p.locator('#show-tag')).to_be_focused()
  else:hit(p.locator('#tag-close'))
  expect(p.locator('#name')).to_have_value(name)
  if mode in ['sample','through']:
   hit(p.locator('.row button'))
   fr=p.locator('#stage iframe').element_handle().content_frame()
   expect(fr.locator('.zr-name')).to_have_text(name,timeout=20000);capture('demo')
   hit(p.locator('.bar [data-write]'))
  else:hit(p.locator('.ribbon-tools [data-write]'))
  p.wait_for_url(lambda u:'/buket/' not in u,wait_until='domcontentloaded')
  panel=p.locator('.ink-panel[open]');panel.wait_for(timeout=22000)
  expect(panel.locator('input').first).to_have_value(name)
  expect(p.locator('html')).to_have_attribute('lang',l);p.wait_for_timeout(230)
  log['cleanFragment']=p.evaluate('location.hash===""');assert log['cleanFragment']
  for j,x in enumerate(notes):panel.locator('input').nth(j+1).fill(x)
  capture('compose');hit(panel.locator('.ink-submit'))
  f=p.locator('iframe[src*="/numune/buket/"]').element_handle().content_frame()
  expect(f.locator('.zr-name')).to_have_text(name,timeout=20000)
  assert not any(t in unquote(f.url) for t in notes)
  expect(f.locator('html')).to_have_attribute('lang',l);capture('entrance')
  hit(f.locator('.gate-btn'));nextb=f.locator('.bq-hint.on .next-flower')
  nextb.wait_for(timeout=18000)
  log['renderer']=f.evaluate("""()=>{if(document.querySelector('.flat[data-zr-stage=rose]'))return 'flat';const c=document.querySelector('canvas');return c?.dataset.engine||c?.getAttribute('data-engine')||'unknown'}""")
  for j,n in enumerate(notes):
   hit(nextb);expect(f.locator('.bq-word')).to_contain_text(n)
   if j in (0,2):capture('flower'+str(j))
  log['shown']=len(notes)
  action=p.locator('button:visible').last
  assert action.inner_text().strip().startswith(('Заказать','Order','Sifariş'))
  hit(action);form=p.locator('#sifaris')
  add=form.locator('.copy-details');add.wait_for();p.wait_for_timeout(950)
  proof=form.locator('details.order-proof')
  assert all(t not in proof.locator('pre').text_content() for t in notes)
  hit(add);p.locator('.order-proof[open] .z-draft').wait_for(timeout=9000)
  expect(proof.locator('summary')).to_be_focused()
  text=proof.locator('pre').text_content()
  assert name in text and all(text.count(t)==1 for t in notes)
  assert parse_qs(urlsplit(form.locator('.order-proof + a').get_attribute('href')).query)['text']==[text]
  assert form.locator('select').nth(1).input_value()=='sade'
  assert '5' in text and '₼' in text
  capture('review');log['review']=True
  clean();log['ok']=True
 except Exception:
  log['failure']=traceback.format_exc(limit=2)[-610:]
  try:snap(p,key+'-failure')
  except:pass
 finally:
  print(json.dumps(log,ensure_ascii=False),flush=True);p.context.close()
with sync_playwright() as a:
 b=browser(a,engine)
 for s in sys.argv[3:]:case(b,s)
 b.close()
