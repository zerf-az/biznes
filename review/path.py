"""Use fresh Chromium profiles. Do not click or navigate to messenger URLs."""
import base64, sys, time
from pathlib import Path
from urllib.parse import parse_qs,urlsplit
from playwright.sync_api import sync_playwright,expect
out=Path(__file__).parent
base=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:3461'
with sync_playwright() as a:
    browser=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu','--disable-software-rasterizer'])
    for lang in (sys.argv[2:] or ['ru','az','en']):
        ctx=browser.new_context(viewport=dict(width=390,height=844),is_mobile=True,has_touch=True,locale=lang,reduced_motion='reduce')
        p=ctx.new_page()
        p.set_default_timeout(30000)
        p.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base+'/') else r.abort())
        name='Лейла' if lang=='ru' else 'Leyla'
        if lang=='ru':
            c=ctx.new_cdp_session(p)
            frames=Path('/tmp/zerf-frames')
            frames.mkdir(exist_ok=True)
            def capture(e):
                c.send('Page.screencastFrameAck',{'sessionId':e['sessionId']})
                (frames/(str(time.time_ns())+'.jpg')).write_bytes(base64.b64decode(e['data']))
            c.on('Page.screencastFrame',capture)
            c.send('Page.startScreencast',{'format':'jpeg','quality':88,'maxWidth':390,'maxHeight':844,'everyNthFrame':2})
        def shot(label):
            if lang=='ru':
                p.screenshot(path=out/(label+'.png'))
        p.goto(base+('/' if lang=='az' else '/'+lang+'/'),wait_until='domcontentloaded')
        p.wait_for_selector('.ed .letter-field')
        p.wait_for_timeout(850)
        p.locator('.letter-field input').tap()
        p.keyboard.type(name,delay=125)
        expect(p.locator('.inscription strong')).to_have_text(name)
        p.wait_for_timeout(600)
        shot('name')
        p.locator('.letter-field button').tap()
        f=p.frame_locator('iframe[src*="/numune/buket/"]')
        expect(f.locator('body')).to_contain_text(name)
        f.locator('.gate-btn').tap()
        p.wait_for_timeout(1400)
        shot('bouquet')
        for n in range(2):
            f.locator('.next-flower').tap()
            p.wait_for_timeout(1250)
        read=f.locator('.bq-kart.on')
        read.wait_for()
        p.wait_for_timeout(800)
        a1=f.locator('.next-flower').bounding_box()
        a2=read.bounding_box()
        print(lang,'spacing',a2['y']-a1['y']-a1['height'],flush=True)
        assert a1['y']+a1['height']<a2['y']
        shot('read')
        read.tap()
        p.wait_for_timeout(1700)
        shot('inside')
        order=p.locator('button:visible').last
        assert order.inner_text().strip() in ['Заказать','Order','Sifariş ver','Sifariş']
        order.tap()
        p.wait_for_timeout(1250)
        expect(p.locator('#sifaris input').first).to_have_value(name)
        shot('order')
        p.locator('#sifaris textarea').first.fill('Test 27')
        p.locator('#sifaris summary').tap()
        p.wait_for_timeout(450)
        detail=p.locator('#sifaris details').inner_text()
        print(lang,detail[:300],flush=True)
        assert name in detail and 'Test 27' in detail
        links=p.locator('#sifaris a[href*="wa.me"]').evaluate_all('els=>els.map(e=>e.href)')
        assert any(name in msg and 'Test 27' in msg for u in links for msg in parse_qs(urlsplit(u).query).get('text',[]))
        shot('review')
        if lang=='ru': c.send('Page.stopScreencast')
        ctx.close()
