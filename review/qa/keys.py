from playwright.sync_api import sync_playwright
import json,sys
with sync_playwright() as a:
 b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
 for n,w,h,l in [('buket',360,599,'en'),('buket',320,568,'ru'),('buket',390,703,'az'),('ad-gunu',1440,900,'ru')]:
  p=b.new_page(viewport={'width':w,'height':h},reduced_motion='reduce',locale='en-US')
  p.on('pageerror',lambda e:print(e))
  p.goto(sys.argv[1]+'/numune/'+n+'/#dil='+l)
  p.locator('.zr-art').wait_for()
  p.wait_for_timeout(400)
  if w in [390,1440]:
   p.add_script_tag(path='/tmp/axe.js')
   print('axe',n,p.evaluate('''async()=> (await axe.run(document.querySelector("#gate"),{runOnly:["wcag2a","wcag2aa","wcag21aa"]})).violations.map(v=>[v.id,v.nodes.map(n=>n.target)])'''))
  p.keyboard.press('Tab')
  def active():return p.evaluate('document.activeElement.className')
  print(n,w,active(),flush=True)
  assert active()=='gate-btn'
  p.keyboard.press('Enter')
  p.wait_for_function("document.activeElement.matches('.next-flower,.blow-all')",timeout=14000)
  print('next',active(),flush=True)
  p.wait_for_timeout(650)
  p.screenshot(path='keys'+str(w)+'.jpg')
  p.keyboard.press('Enter')
  p.wait_for_timeout(850)
  if n=='buket':
   p.keyboard.press('Tab')
   print('tab',active(),flush=True)
   assert active().startswith('bq-kart')
   p.screenshot(path='read'+str(w)+'.jpg')
   p.keyboard.press('Enter')
   p.locator('.bq-head.away').wait_for(state='attached')
  p.close()
