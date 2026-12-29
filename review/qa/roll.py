from common import *
with sync_playwright() as a:
 b=browser(a,'w')
 for port in sys.argv[1:]:
  p,log,url=page(b,port,'ru',360,740,motion=True);p.set_default_timeout(27000)
  try:
   f=p
   p.goto('http://127.0.0.1:'+port+'/numune/hekaye/#ad=Leyla&dil=ru',wait_until='domcontentloaded')
   p.locator('#open').wait_for()
   if port=='4181':p.locator('.zs-strip').wait_for(state='attached')
   p.wait_for_timeout(650);print(port,'visible',p.locator('#env').count(),flush=True)
   p.locator('#open').tap();p.locator('#cover').wait_for(state='detached');p.wait_for_timeout(1900)
   for sel,cta in [('.c-foto','.zs-print'),('.c-mektub','.zs-read')]:
    if port=='4181':p.locator(cta).tap()
    else:p.locator(sel).evaluate("e=>window.scrollTo({top:e.getBoundingClientRect().top+scrollY,behavior:'smooth'})")
    p.wait_for_timeout(2050);print(port,sel,p.locator(sel).bounding_box(),log,flush=True)
    snap(p,'scroll-'+port+sel)
    p.evaluate("window.scrollTo({top:0,behavior:'instant'})");p.wait_for_timeout(620)
  except Exception as e:print(port,'error',str(e)[-168:],flush=True)
  finally:p.context.close()
 b.close()
