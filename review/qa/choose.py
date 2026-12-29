from common import *
def inspect(p):
 return p.evaluate("""()=>[document.querySelector('.welcome').dataset.gift,document.querySelector('.price-switch [aria-pressed=true]').innerText, [...document.querySelectorAll('#sifaris select')].map(e=>e.value),document.querySelectorAll('.z-amount').length,document.querySelectorAll('.z-extra').length,document.querySelectorAll('.shelf-grid .shelf-item').length,document.querySelectorAll('.shelf-grid .z-quote').length]""")
with sync_playwright() as a:
 b=browser(a)
 for pt in sys.argv[1:]:
  p,log,url=page(b,pt,'ru',390);p.goto(url,wait_until='domcontentloaded');p.wait_for_timeout(715)
  print(pt,inspect(p),p.locator('.shelf-photo > span').first.evaluate('e=>e.outerHTML.slice(0,155)'))
  for i in [2,0]:
   p.locator('.letter-tabs button').nth(i).tap()
   p.locator('.letter-terms a').tap();p.wait_for_timeout(390)
   print('compare',i,inspect(p))
  for i in [1,0]:
   p.locator('.shelf-filters button').nth(i).tap();p.wait_for_timeout(310)
   print('shelf',i,inspect(p),p.locator('.shelf-grid .shelf-item:visible').count())
  p.locator('.shelf-end button').first.tap();p.wait_for_timeout(300);print('all',inspect(p))
  print(log);p.context.close()
 b.close()
