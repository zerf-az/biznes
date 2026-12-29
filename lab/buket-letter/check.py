"""Run from this folder. Serve repository root on 3671. Test with fixtures only."""
import os,sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
from urllib.parse import urlsplit,parse_qs
out=Path(os.getenv('QA','/tmp/buket-qa'))
out.mkdir(exist_ok=True,parents=True)
base='http://127.0.0.1:'+os.getenv('PORT','3671')
home=base+os.getenv('ROUTE','/lab/buket-letter/')
def page(b,w,l,reduce=True,offline=False):
 p=b.new_page(viewport={'width':w,'height':{320:640,390:844,768:1024,1440:900}[w]},has_touch=w<900,is_mobile=w<900,reduced_motion='reduce' if reduce else 'no-preference',locale=l)
 p.set_default_timeout(12000)
 diag=[]
 p.on('pageerror',lambda e:diag.append(str(e)))
 p.on('response',lambda r:diag.append((urlsplit(r.url).path,r.status)) if r.status>=400 else None)
 p.on('requestfailed',lambda r:diag.append([urlsplit(r.url).path,r.failure]))
 p.context.route('**/*',lambda r:r.continue_() if r.request.method=='GET' and r.request.url.startswith(('file:' if offline else base+'/','blob:')) else r.abort())
 return p,diag
def snap(p,name):p.screenshot(path=out/(name+'.png'),animations='disabled')
def matrix(b,engine):
 for l in ['az','ru','en']:
  for w in [390,320,768,1440]:
   p,diag=page(b,w,l,w!=1440)
   do=lambda e: e.tap() if w<900 else e.click()
   p.goto(home+'?s=tea&l='+l)
   p.evaluate('document.fonts.ready')
   row={'lang':l,'width':w,'engine':engine,'diagnostics':diag,'overflow':[]}
   assert p.locator('html').get_attribute('lang')==l
   assert p.locator('.address strong').inner_text()=='Nərgiz'
   def measure(state):
    row['overflow'].append(p.evaluate('document.documentElement.scrollWidth-innerWidth'))
    row[state+'Height']=p.evaluate('document.documentElement.scrollHeight-innerHeight')
    if engine=='chromium' and w==390 and os.getenv('AXE'):
     p.evaluate(Path(os.environ['AXE']).read_text())
     row[state+'Axe']=p.evaluate("async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].target,v.nodes[0].failureSummary])")
    if engine=='chromium' and (l=='az' or w==390):snap(p,f'{state}-{l}-{w}')
   measure('cover')
   if w!=1440:assert p.evaluate('document.getAnimations().length')==0
   do(p.locator('#unseal'))
   p.wait_for_function('document.querySelector("#memory").naturalWidth>0')
   assert p.evaluate("document.activeElement.matches('article h1')")
   assert p.locator('#letter').inner_text().count('\n')==2
   measure('open')
   do(p.locator('#replay'))
   do(p.locator('#edit'))
   expect(p.locator('dialog')).to_be_visible()
   vals=['Əli','Şəfəq','Bakı','Çay soyudu.','Привет, ёж |','<b>🌹</b>']
   for i,v in enumerate(vals):p.locator('input').nth(i).fill(v)
   if w==390:measure('edit')
   do(p.locator('form .cta'));do(p.locator('#unseal'))
   assert p.locator('#letter').inner_text()=='\n'.join(vals[3:]) and p.locator('#letter b').count()==0
   assert 'Bakı' not in p.url and p.evaluate('localStorage.length+sessionStorage.length')==0
   p.reload()
   assert p.locator('.address strong').inner_text()=='Nərgiz'
   for k in ['Leyla','Aylin']:
    do(p.locator('#next'));assert p.locator('.address strong').inner_text()==k
    do(p.locator('#unseal'));p.wait_for_function('document.querySelector("#memory").naturalWidth>0')
    assert p.evaluate('document.documentElement.scrollWidth==innerWidth')
    if w==390 and l=='az':snap(p,engine+'-'+k)
   p.context.close()
   print(engine,l,w,row['overflow'],diag,flush=True)
   with open(out/(engine+'.jsonl'),'a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')
def keyboard(b):
 p,d=page(b,1440,'az')
 p.goto(home)
 for _ in range(4):p.keyboard.press('Tab')
 assert p.evaluate('document.activeElement.id')=='unseal'
 p.keyboard.press('Enter')
 assert p.evaluate("document.activeElement.matches('article h1')")
 (out/'accessibility.txt').write_text(p.locator('body').aria_snapshot())
 p.keyboard.press('Tab');assert p.evaluate('document.activeElement.id')=='replay'
 p.keyboard.press('Enter')
 p.locator('#edit').focus()
 p.keyboard.press('Enter');p.keyboard.press('Escape')
 assert p.evaluate('document.activeElement.id')=='edit'
 p.goto(home+'?s=missing')
 assert not p.locator('#unseal').count()
 p.context.close()
 if (out/'doc/Zerf-Buket.html').exists():
  p,d=page(b,390,'az',offline=True)
  p.context.set_offline(True);p.set_content((out/'doc/Zerf-Buket.html').read_text())
  p.locator('#unseal').tap()
  p.wait_for_function('document.querySelector("#memory").naturalWidth>0')
  assert not d
  p.context.close()
 print('Keyboard, unknown sample and offline checks complete')
if __name__=='__main__':
 with sync_playwright() as a:
  for which in sys.argv[1:]:
   if which=='webkit':b=a.webkit.launch(executable_path=os.getenv('WK'))
   else:b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
   if which=='keys':keyboard(b)
   else:matrix(b,which)
   b.close()
