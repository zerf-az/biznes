"""Read the generated message locally. Never navigate to a contact or dispatch a form."""
from path import *
import traceback
port,engine=sys.argv[1:3]
def case(b,spec):
 l,w,i,mode=spec.split(','); w=int(w);i=int(i)
 g=['buket','ad-gunu','hekaye'][i]
 p,log,url=page(b,port,l,w,motion=mode=='motion',dpr=2 if mode=='motion' else 1)
 log['id']=key=f"proof-{port}-{engine}-{l}-{w}-{g}-{mode}"
 upgrade=port!='4270' and mode!='off'
 def hit(e):
  if mode=='keys': e.focus();p.keyboard.press('Enter')
  elif w<900:e.tap()
  else:e.click()
 def check(el):
  return el.evaluate("""async el=>(await axe.run(el,{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']})).violations.map(v=>[v.id,v.nodes[0].target[0]])""")
 try:
  if mode=='off':p.context.route('**/salon/proof.*',lambda r:r.abort())
  if mode=='empty':
   p.goto(url,wait_until='domcontentloaded');p.locator('.letter-actions a[href="#sifaris"]').click()
   p.wait_for_timeout(670)
  else:
   f,name,note=gift(p,url,g,i,l)
   expect(f.locator('html')).to_have_attribute('lang',l);p.wait_for_timeout(620)
   if i==0:
    expect(f.locator('.zr-name')).to_contain_text(name)
    hit(f.locator('.gate-btn')); expect(f.locator('.bq-hint')).to_have_class(re.compile(r'\bon\b'),timeout=15000)
    p.wait_for_timeout(410)
    log['renderer']=f.evaluate("""()=>document.querySelector('[data-zr-stage]')?'flat':document.querySelector('canvas')?'canvas':'other'""")
    hit(f.locator('.next-flower'));expect(f.locator('.bq-word')).to_contain_text(note)
    p.wait_for_timeout(350);snap(p,key+'-flower')
   elif i==1:
    expect(f.locator('.zr-name')).to_contain_text(name)
    hit(f.locator('.gate-btn'));act=f.locator('.cue.on:not(.wish) .blow-all');act.wait_for();hit(act)
    f.get_by_text(note,exact=False).first.wait_for(timeout=18000)
   else:
    hit(f.locator('.btn-seal')); p.wait_for_timeout(1350)
    f.locator('.zs-print').wait_for()
   order=p.locator('button:visible').last
   assert order.inner_text().strip().startswith(('Заказать','Order','Sifariş'))
   hit(order)
  form=p.locator('#sifaris');proof=form.locator('details.order-proof');review=proof.locator('pre')
  send=form.locator('.order-proof + a')
  copy=form.locator('button.copy-details');msg=form.locator('textarea[name=soz]');title=proof.locator('summary')
  def intact():
   txt=review.text_content()
   dest=urlsplit(send.get_attribute('href'))
   assert dest.netloc=='wa.me' and parse_qs(dest.query)['text']==[txt]
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert not log['http'] and not log['js'],log
   assert not [x for x in log['blocked'] if 'zerfstore' in x]
   return txt
  if mode=='empty':
   assert not copy.count() and not title.locator('.z-draft').count()
   assert not proof.evaluate('e=>e.open');intact()
   log['no-draft']=True;log['ok']=True;return
  copy.wait_for();p.wait_for_timeout(780)
  expect(form.locator('input').first).to_have_value(name)
  assert parse_qs(urlsplit(p.url).query)['card']==[g]
  log['pack']=pack=form.locator('select').nth(1).input_value()
  assert pack==('hekaye' if i==2 else 'sade')
  assert note not in msg.input_value() and note not in intact() and not proof.evaluate('e=>e.open')
  log['floating']=form.locator('.fixed.bottom-0 a:visible').count()
  if upgrade:assert log['floating']==0
  snap(p,key+'-pending')
  if mode=='append':
   msg.fill('Əvvəl\nQalsın');p.wait_for_timeout(120)
   assert 'Qalsın' in intact()
  if engine=='c' and upgrade and port!='live':
   p.add_script_tag(path='/tmp/axe.js');log['buttonAxe']=check(copy)
   assert not log['buttonAxe']
  if mode=='keys':
   form.locator('input[type=checkbox]').first.focus();p.keyboard.press('Tab')
   expect(copy).to_be_focused();p.keyboard.press('Enter')
  else:hit(copy)
  copy.wait_for(state='detached');p.wait_for_timeout(440)
  log['open']=proof.evaluate('e=>e.open')
  log['focus']=p.evaluate('document.activeElement.localName')
  snap(p,key+'-review')
  assert log['open']==upgrade
  if upgrade:
   expect(title).to_be_focused()
   expect(title.locator('.z-draft')).to_have_text({'ru':'Черновик','az':'Qaralama','en':'Draft'}[l])
   box=title.bounding_box();assert box['y']>=-1 and box['y']+box['height']<=p.viewport_size['height']
   assert title.evaluate("e=>{let r=e.getBoundingClientRect();return e.contains(document.elementFromPoint(r.left+30,r.top+20))}")
   if engine=='c' and port!='live':
    log['reviewAxe']=check(proof);assert not log['reviewAxe']
  text=intact()
  assert text.count(note)==1 and name in text
  if mode=='append':assert 'Əvvəl\nQalsın' in text and msg.input_value().startswith('Əvvəl\nQalsın\n')
  if i==0:assert 'Səhər' in text and 'Bakı' in text
  assert form.locator('select').nth(1).input_value()==pack
  if upgrade:
   if mode=='keys':
    p.keyboard.press('Space'); assert not proof.evaluate('e=>e.open')
    p.keyboard.press('Enter'); assert proof.evaluate('e=>e.open');p.keyboard.press('Tab')
    expect(proof.locator('button')).to_be_focused()
   if mode=='append':
    msg.fill('Dəyişiklik\n'+msg.input_value())
    assert 'Dəyişiklik' in intact() and not copy.count()
  log['matched']=True;log['ok']=True
 except Exception as e:
  log['failure']=traceback.format_exc(limit=2)[-680:]
  try:snap(p,key+'-failure')
  except:pass
 finally:
  print(json.dumps(log,ensure_ascii=False),flush=True);p.context.close()
with sync_playwright() as a:
 b=browser(a,engine)
 for s in sys.argv[3:]:case(b,s)
 b.close()
