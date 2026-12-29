"""Issue an OWNER DEMO, never a customer tag. Only the built-in, fictional QA record is accepted."""
from pathlib import Path
import json,sys,hashlib
from urllib.parse import urlsplit
from check import page,home,sync_playwright
import qrcode,zxingcpp
from PIL import Image
# Name, sender and setting precede the three lines in the editor.
record=['Əsmər','Ayla','Birinci dərs günü','Çantama bir alma qoymuşdun.','İndi mən də hər səhər','qızımın çantasına alma qoyuram.']
# No upload inputs or personal media. Use the book as a still life.
def freeze():
 root=Path(__file__).resolve().parent
 page=(root/'index.html').read_text()
 page=page.replace('../../img/','/img/').replace('href="letter.css"','href="./letter.css"')
 page=page[:page.index('<footer>')]+'''<script src="./story.js"></script></body></html>'''
 styles=(root/'letter.css').read_text().replace('../../assets/','/assets/')
 copy=(root/'moments.js').read_text().split('const words = ')[1]
 code="""'use strict';
const words = """+copy+"""
const record = """+json.dumps(record,ensure_ascii=False)+""";
const $=s=>document.querySelector(s);
const put=(s,v)=>$(s).textContent=v;
const [name,who,place,...lines]=record;
$('nav').remove();
put('h1 span',words.az[0]);put('h1 i',words.az[1]);
put('.address strong',name);put('.address small',words.az[27]);
put('#from',who+' '+words.az[3]);
put('#unseal .cta',words.az[2]);
put('article h1',name+',');put('#place',place);
put('#letter',lines.join('\\n'));put('.sign i',who);put('#replay',words.az[28]);
$('#unseal').onclick=()=>{
 $('#cover').hidden=true;$('#opened').hidden=false;
 $('#memory').src='/foto/kitab.jpg';$('#memory').alt='Açıq kitab və fincan';
 window.scrollTo(0,0);$('article h1').focus({preventScroll:true})
};
$('#replay').onclick=()=>{
 $('#cover').hidden=false;$('#opened').hidden=true;
 window.scrollTo(0,0);$('#unseal').focus({preventScroll:true})
};
"""
 return {'index.html':page,'letter.css':styles,'story.js':code}
if __name__=='__main__':
 folder=Path(sys.argv[1]);origin=sys.argv[2];out=Path(sys.argv[3])
 u=urlsplit(origin)
 assert u.scheme=='https' and u.hostname.endswith('--preview.chatgpt.site') and u.netloc==u.hostname and u.path=='/buket-letter/' and not u.query and not u.fragment
 assert urlsplit(home).path==u.path and folder.name=='buket-letter'
 with sync_playwright() as a:
  b=a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer'])
  p,diag=page(b,390,'az')
  p.goto(home+'?s=book&l=az')
  p.locator('#edit').tap()
  for i,s in enumerate(record):
   field=p.locator('input').nth(i)
   field.fill(s)
   assert field.input_value()==s
  p.locator('form .cta').tap();p.locator('#unseal').tap()
  assert p.locator('#letter').inner_text().splitlines()==record[3:] and p.locator('.sign i').inner_text()==record[1]
  p.context.close()
  files=freeze()
  slug='demo-'+hashlib.sha256(''.join(files.values()).encode()).hexdigest()[:12]+'/'
  dest=folder/slug
  dest.mkdir(exist_ok=True)
  for filename,body in files.items():
   target=dest/filename
   if target.exists():assert target.read_text()==body
   else:target.write_text(body)
  target=origin+slug
  def verify(path):
   p,d=page(b,390,'az')
   assert p.goto(home+path).status==200
   assert p.locator('.address strong').inner_text()==record[0]
   assert p.locator('input,form,footer,a').count()==0
   p.locator('#unseal').tap()
   p.wait_for_function('document.querySelector("#memory").naturalWidth>0')
   assert p.locator('#letter').inner_text().splitlines()==record[3:]
   assert p.locator('.sign i').inner_text()==record[1] and p.locator('#place').inner_text()==record[2]
   assert not d
   p.screenshot(path=out/'sealed.png')
   p.locator('#replay').tap()
   p.context.close()
  verify(slug)
  qr=qrcode.QRCode(border=6,box_size=10,error_correction=qrcode.constants.ERROR_CORRECT_H)
  qr.add_data(target); qr.make(fit=True)
  im=qr.make_image().convert('RGB')
  decoded=zxingcpp.read_barcode(im).text
  assert decoded==target and all(v not in target for v in record)
  verify(decoded.removeprefix(origin))
  im.save(out/'owner-qr.png')
  (out/'owner.json').write_text(json.dumps(dict(target=target,localReadback=True,customerDelivery=False)))
  print(target)
  b.close()
