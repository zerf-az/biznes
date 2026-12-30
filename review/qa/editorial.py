from common import *
import traceback
port,eng=sys.argv[1:3]
def run(b,l,w):
 p,log,url=page(b,port,l,w)
 key=f'copy-{port}-{eng}-{l}-{w}';log['id']=key
 try:
  p.goto(url,wait_until='domcontentloaded');p.locator('.z-quote').first.wait_for()
  p.evaluate("document.fonts.ready");p.wait_for_timeout(500)
  home=p.locator('.welcome')
  assert p.locator('html').get_attribute('lang')==l
  sections=['#top','#numuneler','#xatire','#nece','#qiymet','#sifaris','#sifaris + section','#pulsuz']
  def stat(sel):
   return p.locator(sel).first.evaluate("""e=>[e.innerText.trim().split(/\\s+/).length,Math.round(e.getBoundingClientRect().height)]""")
  log['blocks']={s:stat(s) for s in sections}
  log['words']=sum(v[0] for v in log['blocks'].values());log['height']=p.evaluate("document.body.scrollHeight")
  if w==390:Path(key+'.txt').write_text(p.locator('body').inner_text())
  log['headline']=home.locator('h1').inner_text()
  snap(p,key+'-home')
  if port!='4270':
   assert log['headline'].startswith({'ru':'Подари','az':'Sözlərini','en':'A gift in'}[l])
   log['intro']=[]
   for i in [1,2,0]:
    btn=home.locator('.letter-tabs button').nth(i)
    btn.focus();p.keyboard.press('Enter')
    expect(home).to_have_attribute('data-gift',['buket','ad-gunu','hekaye'][i])
    p.wait_for_timeout(290)
    log['intro'].append(home.locator('.intro-copy').inner_text())
    if i==2 and w==390:snap(p,key+'-story')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert len(set(log['intro']))==3 and all(len(x)<55 for x in log['intro'])
   assert p.locator('.price-switch strong').all_text_contents()==['5 ₼','10 ₼','17 ₼']
   assert p.locator('.shelf-item:visible').count()==3
  for sec in ['#numuneler','#nece','#qiymet']:
   go(p,sec);snap(p,key+'-'+sec[1:])
  if port!='4270':
   log['overlap']=p.evaluate("""()=>[...document.querySelectorAll('.z-quote,.z-purpose,.shelf-item h3')].filter(e=>!!e.offsetWidth).filter(e=>{let a=e.closest('article'),b=e.getBoundingClientRect();return e.scrollWidth>e.clientWidth+1||[...a.querySelectorAll('button,.bouquet-link')].some(d=>{let r=d.getBoundingClientRect();return Math.min(r.bottom,b.bottom)>Math.max(r.top,b.top)+2&&Math.min(r.right,b.right)>Math.max(r.left,b.left)+2})}).map(e=>e.innerText)""")
   assert log['overlap']==[],log['overlap']
   if p.locator('.price-switch').is_visible():
    for i in [2,1,0]:
     p.locator('.price-switch button').nth(i).click()
     expect(p.locator('.price-grid>[data-selected=true]')).to_have_attribute('data-pack',['sade','sekilli','hekaye'][i])
   p.locator('.shelf-end button').first.click();expect(p.locator('.shelf-item:visible')).to_have_count(26)
   assert len(set(p.locator('.shelf-item').evaluate_all('es=>es.map(e=>e.href)')))==26
  assert not log['http'] and not log['js'];log['ok']=True
 except Exception:
  log['failure']=traceback.format_exc(limit=2)[-475:]
  try:snap(p,key+'-failure')
  except:pass
 finally:print(json.dumps(log,ensure_ascii=False),flush=True);p.context.close()
with sync_playwright() as a:
 b=browser(a,eng)
 for s in sys.argv[3:]:
  l,w=s.split(',');run(b,l,int(w))
 b.close()
