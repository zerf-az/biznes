from common import *
port,l=sys.argv[1:3]
with sync_playwright() as a:
 b=browser(a)
 for w in list(map(int,sys.argv[3:])):
  p,log,url=page(b,port,l,w)
  key=log['case'];p.goto(url,wait_until='domcontentloaded')
  p.locator('.letter-tabs').wait_for()
  p.wait_for_timeout(620);snap(p,key+'-first')
  for n,sel in [('hero','.welcome'),('prices','#qiymet'),('shelf','#numuneler'),('order','#sifaris')]:
   if not p.locator(sel).count():continue
   Path(key+'-'+n+'.json').write_text(json.dumps(dom(p,sel),ensure_ascii=False))
   if n!='hero':go(p,sel);snap(p,key+'-'+n)
  print(log,p.evaluate("[...document.querySelectorAll('section')].map(e=>e.id||e.className).slice(0,12)"))
  p.context.close()
 b.close()
