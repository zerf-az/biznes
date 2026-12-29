from common import *
with sync_playwright() as a:
 b=browser(a)
 for port in sys.argv[1:]:
  for l,w in [('ru',390),('en',320),('az',1440)]:
   p,log,url=page(b,port,l,w);p.goto(url,wait_until='domcontentloaded');p.locator('.shelf-grid').wait_for();p.wait_for_timeout(670)
   p.add_script_tag(path='/tmp/axe.js')
   for s in ['.letter-tabs','#numuneler','#qiymet']:
    go(p,s)
    v=p.evaluate("""async s=>(await axe.run(document.querySelector(s),{runOnly:['wcag2a','wcag2aa','wcag21aa','wcag22aa']})).violations.map(v=>[v.id,v.nodes.length,v.nodes[0].target[0],v.nodes[0].failureSummary?.slice(0,136)])""",s)
    print(port,l,w,s,v,flush=True)
   p.context.close()
 b.close()
