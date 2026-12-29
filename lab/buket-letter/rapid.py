"""Trace local UI activation without allowing any outbound request or real navigation."""
from check import *
with sync_playwright() as a:
 b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
 for ms in [0,250,1300]:
  p,d=page(b,390,'az')
  p.add_init_script("""window.trace=[];
    document.addEventListener('click',e=>{
      const node=e.target.closest('a,button,summary');
      if(node) window.trace.push([node.tagName,node.className?.slice(0,25),node.innerText?.slice(0,40)]);
      if(e.target.closest('a')) {e.preventDefault(); e.stopImmediatePropagation();}
    },true)""")
  p.goto(base+'/')
  p.locator('.letter-field input').fill('Nərgiz')
  p.locator('.ink-link').tap()
  p.locator('.ink-panel input').nth(1).fill('QA 30')
  p.locator('.ink-submit').tap()
  f=p.locator('iframe[src*="buket"]').element_handle().content_frame()
  expect(f.locator('.gate-btn')).to_be_visible()
  order=p.locator('button:visible').last
  assert order.inner_text().strip().startswith('Sifariş')
  order.tap()
  form=p.locator('#sifaris')
  expect(form.locator('input').first).to_have_value('Nərgiz')
  p.wait_for_timeout(ms)
  control=form.locator('.copy-details')
  control.tap()
  p.wait_for_timeout(650)
  result={'ms':ms,'events':p.evaluate('window.trace.slice(-2)'),'copied':'QA 30' in form.locator('textarea').first.input_value(),'diagnostics':d}
  print(result,flush=True)
  with open(out/'rapid.jsonl','a') as t:t.write(json.dumps(result,ensure_ascii=False)+'\n')
  p.context.close()
 b.close()
