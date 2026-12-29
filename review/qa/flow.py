from path import *
port,engine=sys.argv[1:3]
def case(b,i,w,l):
 g=['buket','ad-gunu','hekaye'][i]
 p,log,url=page(b,port,l,w,motion=False);key=f'flow-{port}-{engine}-{w}-{l}-{g}'
 def hit(e):e.tap() if w<900 else e.click()
 try:
  f,name,note=gift(p,url,g,i,l)
  assert f.locator('html').get_attribute('lang')==l
  p.wait_for_timeout(460)
  if i!=2:
   expect(f.locator('.zr-name')).to_contain_text(name)
   if engine=='c':f.locator('[data-zr-stage]').wait_for(state='attached')
   hit(f.locator('.gate-btn'))
   if i==0:
    hit(f.locator('.next-flower'));expect(f.locator('.bq-word')).to_contain_text(note)
   else:
    act=f.locator('.cue.on:not(.wish) .blow-all');act.wait_for();hit(act);f.get_by_text(note,exact=False).first.wait_for(timeout=17000)
  else:
   assert name in f.locator('body').inner_text()
   assert 'Bakı 2024' in f.locator('body').inner_text()
   hit(f.locator('.btn-seal'));p.wait_for_timeout(2140)
   log['photo']=f.evaluate("""()=>[...document.querySelectorAll('.pol img')].some(e=>e.naturalWidth>0&&/^(blob|data):/.test(e.src))""")
  snap(p,key+'-preview')
  order=p.locator('button:visible').last
  assert order.inner_text().strip().startswith(('Заказать','Order','Sifariş'))
  hit(order)
  form=p.locator('#sifaris')
  expect(form.locator('input').first).to_have_value(name)
  assert parse_qs(urlsplit(p.url).query)['card']==[g]
  log['package']=form.locator('select').nth(1).input_value()
  if i==2:assert log['package']=='hekaye'
  assert note not in form.locator('textarea').first.input_value()
  hit(form.locator('.copy-details'));p.wait_for_timeout(450)
  assert note in form.locator('textarea').first.input_value()
  hit(form.locator('summary'));p.wait_for_timeout(280)
  assert note in form.locator('details').inner_text()
  snap(p,key+'-review')
  assert not log['js'] and not log['http']
  log['ok']=True
 except Exception:
  import traceback
  log['failure']=traceback.format_exc(limit=1)[-465:]
  try:snap(p,key+'-failure')
  except:pass
 finally:print(json.dumps(dict(log,id=key),ensure_ascii=False),flush=True);p.context.close()
with sync_playwright() as a:
 b=browser(a,engine)
 for spec in sys.argv[3:]:
  i,w,l=spec.split(',');case(b,int(i),int(w),l)
 b.close()
