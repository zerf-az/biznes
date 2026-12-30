from common import *
with sync_playwright() as a:
 b=browser(a,'w')
 for l,heading in [('az','Sözlərini'),('ru','Подари'),('en','A gift in')]:
  p,log,url=page(b,'live',l,390)
  try:
   p.goto(url,wait_until='domcontentloaded',timeout=38000)
   p.locator('.z-quote').first.wait_for()
   expect(p.locator('.welcome h1')).to_contain_text(heading,timeout=8000)
   log['title']=p.locator('.welcome h1').inner_text()
   log['price']=p.locator('.price-switch button strong').all_text_contents()
   log['count']=p.locator('.shelf-item:visible').count()
   assert log['price']==['5 ₼','10 ₼','17 ₼'] and log['count']==3
   assert not log['js'] and not log['http']
   p.wait_for_timeout(450);snap(p,'live-cover-'+l)
   log['ok']=True
  except Exception as e:log['fail']=str(e)[-190:]
  print(json.dumps(log,ensure_ascii=False),flush=True)
  p.context.close()
 b.close()
