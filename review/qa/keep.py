from common import *
with sync_playwright() as a:
 b=browser(a)
 for w,l,name in [(320,'ru','Александра'),(390,'az','Nərgiz'),(1440,'en','Eleanor')]:
  p,log,url=page(b,'4181',l,w)
  key=f"keep-{l}-{w}"
  try:
   p.goto('http://127.0.0.1:4181/numune/hekaye/#ad='+name+'&dil='+l,wait_until='domcontentloaded')
   p.locator('.zs-strip').wait_for(state='attached',timeout=15500);p.wait_for_timeout(380)
   p.add_script_tag(path='/tmp/axe.js')
   def check(scope):
    return p.evaluate("""async s=>(await axe.run(document.querySelector(s),{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']})).violations.map(v=>[v.id,v.nodes[0].target[0]])""",scope)
   log['entryAxe']=check('#cover')
   snap(p,key+'-seal');p.keyboard.press('Tab')
   expect(p.locator('#open')).to_be_focused();p.keyboard.press('Enter')
   p.locator('#cover').wait_for(state='detached')
   p.wait_for_timeout(440)
   log['bookmarkAxe']=check('.zs-strip')
   log['overflow']=p.evaluate("document.documentElement.scrollWidth-innerWidth")
   assert not log['overflow']
   snap(p,key+'-hello')
   p.keyboard.press('Tab')
   expect(p.locator('.zs-print')).to_be_focused()
   p.keyboard.press('Tab'); expect(p.locator('.zs-read')).to_be_focused();p.keyboard.press('Enter')
   p.wait_for_timeout(490)
   expect(p.locator('.c-mektub h2')).to_be_focused()
   p.locator('.candle').click();p.wait_for_timeout(1780)
   p.locator('.btn.ghost').click(timeout=16000)
   p.wait_for_timeout(1600)
   log['replay']=p.evaluate("()=>[!!document.querySelector('#cover'),document.querySelectorAll('.zs-strip').length,window.scrollY]")
   snap(p,key+'-again')
   log['ok']=True
  except Exception as e:log['failure']=str(e)[-144:];snap(p,key+'-error')
  print(json.dumps(log,ensure_ascii=False),flush=True);p.context.close()
 b.close()
