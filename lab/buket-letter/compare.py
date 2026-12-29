"""No external link is opened. Compare three native note fields to the same three demo lines."""
from check import *
import time
def compare(b,l):
 p,diag=page(b,390,l)
 p.set_default_timeout(60000)
 p.goto(home+'?s=tea&l='+l)
 lines=p.evaluate('moments.tea[lang].slice(1)')
 p.goto(base+('/' if l=='az' else '/'+l+'/'))
 p.locator('.letter-field input').fill('Nərgiz')
 p.locator('.ink-link').tap()
 pan=p.locator('.ink-panel')
 for i,text in enumerate(lines):pan.locator('input').nth(i+1).fill(text)
 snap(p,l+'-native-edit')
 pan.locator('.ink-submit').tap()
 f=p.locator('iframe[src*="/numune/buket/"]').element_handle().content_frame()
 expect(f.locator('body')).to_contain_text('Nərgiz')
 f.locator('.gate-btn').wait_for()
 p.wait_for_timeout(950)
 snap(p,l+'-native-cover')
 f.locator('.gate-btn').tap()
 p.wait_for_timeout(1800)
 snap(p,l+'-native-1')
 seen=[]
 for i in range(4):
  if i:f.locator('.next-flower').tap();p.wait_for_timeout(1470)
  seen.append([t in f.locator('body').inner_text() for t in lines])
  if i==1:snap(p,l+'-native-2')
 order=p.locator('button:visible').last
 assert order.inner_text().strip().startswith(('Заказать','Order','Sifariş'))
 order.tap();p.wait_for_timeout(1600)
 form=p.locator('#sifaris')
 expect(form.locator('input').first).to_have_value('Nərgiz')
 field=form.locator('textarea').first
 assert not any(t in field.input_value() for t in lines)
 control=form.locator('.copy-details');control.scroll_into_view_if_needed();p.wait_for_timeout(650);control.focus();p.keyboard.press('Enter')
 p.wait_for_timeout(600)
 copied=field.input_value()
 form.locator('summary').focus();p.keyboard.press('Enter')
 review=form.locator('details')
 review.scroll_into_view_if_needed()
 p.wait_for_timeout(400)
 assert all(t in copied for t in lines),copied
 snap(p,l+'-native-order')
 field.fill('QA 30')
 p.wait_for_timeout(500)
 links=form.locator('a[href*="wa.me"]').evaluate_all('els=>els.map(e=>e.href)')
 messages=[msg for u in links for msg in parse_qs(urlsplit(u).query).get('text',[]) if 'Nərgiz' in msg]
 result=dict(lang=l,originalVisible=seen,explicitTransfer=[t in copied for t in lines],reviewUpdated='QA 30' in review.inner_text(),linkUpdated=bool(messages) and all('QA 30' in x and lines[0] not in x for x in messages),diagnostics=diag)
 p.goto(home+'?s=tea&l='+l)
 p.evaluate('document.fonts.ready')
 snap(p,l+'-new-cover')
 p.locator('#unseal').tap()
 p.wait_for_function('document.querySelector("#memory").naturalWidth>0')
 p.wait_for_timeout(500)
 snap(p,l+'-new-1')
 result['newFirstTap']=[t in p.locator('#letter').inner_text() for t in lines]
 p.context.close()
 print(result,flush=True)
 with open(out/'matched-final.jsonl','a') as f:f.write(json.dumps(result,ensure_ascii=False)+'\n')
def slow(b):
 for i in range(3):
  for name,path,btn in [('original','/numune/buket/','.gate-btn'),('test','/lab/buket-letter/','#unseal')][::1 if i%2==0 else -1]:
   p,d=page(b,390,'az')
   p.add_init_script("window.lcp=0;new PerformanceObserver(es=>lcp=es.getEntries().at(-1).startTime).observe({type:'largest-contentful-paint',buffered:true})")
   c=p.context.new_cdp_session(p)
   c.send('Network.enable')
   c.send('Network.emulateNetworkConditions',dict(offline=False,downloadThroughput=200000,uploadThroughput=93750,latency=150,connectionType='cellular3g'))
   p.goto(base+path,wait_until='domcontentloaded',timeout=45000)
   p.locator(btn).wait_for()
   p.evaluate('document.fonts.ready')
   p.wait_for_timeout(1600)
   row=p.evaluate('''()=>({lcp,bytes:performance.getEntriesByType("navigation")[0].transferSize+performance.getEntriesByType("resource").reduce((s,x)=>s+x.transferSize,0)})''')
   if name=='test':
    t=time.monotonic()
    p.locator(btn).tap()
    expect(p.locator('#letter')).to_be_visible()
    row['tapToVisibleMsIncludingAutomation']=round(1000*(time.monotonic()-t))
    p.wait_for_function('document.querySelector("#memory").naturalWidth>0')
   row.update(state=name,trial=i,diagnostics=d)
   p.context.close()
   print(row,flush=True)
   with open(out/'slow.jsonl','a') as f:f.write(json.dumps(row)+'\n')
with sync_playwright() as a:
 b=a.webkit.launch(executable_path=os.getenv('WK')) if os.getenv('WK') else a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
 for x in sys.argv[1:]:
  if x=='slow':slow(b)
  else:compare(b,x)
 b.close()
