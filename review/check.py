"""python review/check.py /tmp/axe.js — original on 3460, candidate on 3461."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright,expect
out=Path(__file__).parent
axe=Path(sys.argv[1]).read_text()
with sync_playwright() as a:
    b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu','--disable-software-rasterizer'])
    for lang in ('ru','en','az'):
        for w in (390,1440,320,768):
            for version,port in [('before',3460),('after',3461)]:
                if version=='before' and (lang!='ru' or w not in (390,1440)): continue
                p=b.new_page(viewport={'width':w,'height':844 if w<600 else 960},locale=lang,reduced_motion='reduce' if w!=1440 else 'no-preference')
                p.set_default_timeout(6000)
                logs=[]
                p.on('pageerror',lambda e:logs.append(str(e)))
                p.add_init_script("""window.lcp=0;new PerformanceObserver(l=>window.lcp=l.getEntries().at(-1).startTime).observe({type:'largest-contentful-paint',buffered:true})""")
                p.goto('http://127.0.0.1:'+str(port)+('/' if lang=='az' else '/'+lang+'/'),wait_until='domcontentloaded')
                p.wait_for_timeout(1300)
                print(lang,w,version,p.evaluate("()=>[Math.round(window.lcp),Math.round(performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd)]"),flush=True)
                if (w==390 or w==1440 and lang=='ru'):
                    p.screenshot(path=out/f'{version}-{lang}-{w}.png')
                if version=='before':
                    p.close()
                    continue
                assert p.locator('html').get_attribute('lang')==lang
                assert not p.locator('#numuneler').is_visible()
                if w==390: p.evaluate(axe)
                for i,key in enumerate(['buket','ad-gunu','hekaye']):
                    btn=p.locator('.letter-tabs button').nth(i)
                    btn.focus()
                    p.keyboard.press('Enter')
                    expect(p.locator('.ed')).to_have_attribute('data-gift',key)
                    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
                    assert p.locator('.ed-heading').is_visible()
                    if w==390:
                        issues=p.evaluate('async()=> (await axe.run(document.querySelector("#top"))).violations.map(v=>[v.id,v.nodes[0].target,v.nodes[0].failureSummary])')
                        print('axe',key,issues)
                    p.locator('.ink-link').click()
                    expect(p.locator('.ink-panel')).to_be_visible()
                    p.keyboard.press('Escape')
                assert not logs,logs
                p.locator('.ed-all').click()
                expect(p.locator('.shelf-item').first).to_be_visible()
                if w==390:
                    for i in range(3):
                        p.locator('.ed-prices a').nth(i).click()
                        p.wait_for_timeout(350)
                        print('tier',p.locator('#qiymet').inner_text().split('17 ₼')[-1][:72].replace('\n',' '))
                p.close()
