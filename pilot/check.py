from playwright.sync_api import sync_playwright
from pathlib import Path
import sys
base='http://127.0.0.1:3000/'
axe=Path(sys.argv[1]).read_text()
with sync_playwright() as a:
    b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    p=b.new_page()
    errors=[]
    p.on('pageerror', lambda e:errors.append(str(e)))
    def check(label):
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        if w==390:
            p.evaluate(axe)
            issues=p.evaluate('async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes[0].failureSummary])')
            assert not issues,(label,issues)
        if w==390 or (w==1440 and lang=='ru' and label=='home'):
            p.screenshot(path=f'proof/{label}-{lang}-{w}.png',full_page=True)
    for w in (320,390,768,1440):
        p.set_viewport_size({'width':w,'height':844})
        for lang in ('az','ru','en'):
            p.goto(base)
            p.locator('nav a[lang='+lang+']').click()
            assert p.locator('html').get_attribute('lang')==lang
            assert p.locator('.tile').count()==3
            if w==390:
                assert p.locator('.tile').last.evaluate('e=>e.getBoundingClientRect().bottom')<800
            check('home')
            p.locator('.tile').first.focus()
            p.keyboard.press('Enter')
            p.wait_for_selector('#letter button')
            check('cover')
            p.locator('#letter button').click()
            check('letter')
            p.locator('summary').click()
            p.locator('textarea').fill('TEST | 123')
            check('reply')
            p.locator('details button').click()
            assert not p.locator('textarea').input_value()
            p.go_back()
            p.locator('.end a').first.click()
            check('print')
            p.locator('.qr').first.click()
            p.wait_for_selector('#letter button')
            assert p.url==base+'?lang=az&view=buket'
            print(w,lang,'ok')
    assert not errors,errors
