from PIL import Image
from playwright.sync_api import sync_playwright
import zxingcpp
url=zxingcpp.read_barcode(Image.open('public.png')).text
assert url=='https://zerf.store/numune/buket/'
with sync_playwright() as a:
    b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    p=b.new_page(viewport=dict(width=390,height=844),locale='az-AZ',is_mobile=True,has_touch=True,reduced_motion='reduce')
    p.set_default_timeout(60000)
    # Fetch with the system CA store because Chromium lacks the Cloud CA.
    import subprocess
    data=subprocess.check_output(["curl","-fsS",url])
    assert data==open("../numune/buket/index.html","rb").read()
    p.route(url,lambda route: route.fulfill(body=data,content_type="text/html; charset=utf-8"))
    response=p.goto(url,wait_until='domcontentloaded')
    assert response.status==200 and p.url==url
    p.locator('.gate-btn').tap()
    p.locator('.next-flower').tap()
    p.wait_for_timeout(1400)
    p.screenshot(path='proof/scan.png')
    print(p.locator('body').inner_text()[:400])
    assert '1 / 7' in p.locator('body').inner_text() and 'gülüşün üçün' in p.locator('body').inner_text()
