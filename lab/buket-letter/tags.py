"""Print only allowlisted public samples. No name, target or customer upload input."""
from pathlib import Path
import sys, json, qrcode, zxingcpp, fitz
from PIL import Image
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as C
from reportlab.lib.utils import simpleSplit
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
base='https://zerf.store/numune/buket/'
samples=[('az','Nərgiz',base+'#dil=az','Sənin üçün','Kameranı QR-koda tut','Buketi yığ'),
 ('ru','Leyla',base+'#ad=Leyla&dil=ru','Для тебя','Наведи камеру на код','Собрать букет'),
 ('en','Aylin',base+'#ad=Aylin&dil=en','For you','Scan with your camera','Gather the bouquet')]
burg='#771932'
def tags(out):
 for name,font in [('body','NotoSans-Regular'),('bold','NotoSans-Bold'),('serif','NotoSerif-Regular')]:
  pdfmetrics.registerFont(TTFont(name,'/usr/share/fonts/truetype/noto/'+font+'.ttf'))
 doc=Canvas(str(out/'Buket-QR.pdf'),pagesize=A4)
 doc.setTitle('Zərf · Buket / 3 public samples / DEMO')
 doc.setAuthor('Zərf')
 def line(x,y,s,size,font='body',color='#381a24',center=False):
  doc.setFillColor(C(color));doc.setFont(font,size)
  (doc.drawCentredString if center else doc.drawString)(x*mm,y*mm,s)
 def wrap(x,y,width,s,size=10):
  for i,t in enumerate(simpleSplit(s,'body',size,width*mm)):line(x,y-i*5,t,size)
 def card(x,y,i):
  lang,name,url,title,cmd,_=samples[i]
  doc.saveState();doc.translate(x*mm,y*mm)
  doc.setLineWidth(.52);doc.setStrokeColor(C(burg))
  doc.roundRect(3*mm,3*mm,59*mm,89*mm,2*mm)
  for X,dx in [(0,-1),(65,1)]:
   for Y,dy in [(0,-1),(95,1)]:
    doc.line((X+dx)*mm,Y*mm,(X+dx*3)*mm,Y*mm)
    doc.line(X*mm,(Y+dy)*mm,X*mm,(Y+dy*3)*mm)
  for h,s,size,font in [(85,'Zərf   ·   DEMO   /   '+lang.upper(),8,'bold'),(73,title,17,'serif'),(66,cmd,8.8,'body'),(14,name+'   ·   DEMO',9,'bold'),(8,url.removeprefix('https://'),6.4,'body')]:
   line(32.5,h,s,size,font,burg,True)
  qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,border=6)
  qr.add_data(url);qr.make(fit=True);a=qr.get_matrix()
  step=43*mm/len(a)
  assert step>0.65*mm
  doc.setFillColorRGB(0,0,0)
  for j,row in enumerate(a[::-1]):
   for k,v in enumerate(row):
    if v:doc.rect(11*mm+k*step,19*mm+j*step,step+.012,step+.012,fill=1,stroke=0)
  doc.linkURL(url,(0,0,65*mm,95*mm),relative=1,thickness=0);doc.restoreState()
 line(15,278,'Zərf   /   Buket',21,'serif',burg);line(159,279,'DEMO    •    A4',10,'bold',burg)
 line(15,265,'Три образца для показа у прилавка',14,'bold')
 wrap(15,256,174,'Открытые примеры Zərf. Личные заказы не создаются. Нажми на бирку прямо в PDF или наведи на неё камеру второго телефона. В примере будет предложение заказать открытку.',10)
 card(19,135,0);card(117,135,1);card(19,16,2)
 line(19,125,'01    AZ     /     Buketi yığ',9,'bold',burg)
 line(117,125,'02    RU     /     Собрать букет',9,'bold',burg)
 line(94,104,'03    EN     /     Gather the bouquet',10,'bold',burg)
 wrap(94,93,96,'Сначала виден отправитель. Нажми кнопку сборки. Сверь имя с биркой, затем коснись цветка, чтобы прочитать записку.',10)
 wrap(94,67,96,'Печать A4, масштаб 100 %. После обрезки 65 × 95 мм. Сверь линейку и проверь на двух телефонах. Не закрывай код лентой.',10)
 wrap(94,41,96,'Не выдавать с покупкой. Если сканирование не удалось, нажми на бирку в PDF. Внизу каждой бирки указан её адрес.',9.4)
 doc.line(94*mm,16*mm,144*mm,16*mm)
 for k in range(6):doc.line((94+10*k)*mm,16*mm,(94+10*k)*mm,18*mm)
 line(148,15,'50 мм',8)
 doc.showPage();doc.save()
def check(out):
 doc=fitz.open(out/'Buket-QR.pdf');p=doc[0];links=p.get_links()
 checks=[]
 for i,(x,y) in enumerate([(19,135),(117,135),(19,16)]):
  clip=fitz.Rect(x*mm,(297-y-95)*mm,(x+65)*mm,(297-y)*mm)
  uri=[r['uri'] for r in links if r['from'].contains((clip.tl+clip.br)/2)]
  assert uri==[samples[i][2]]
  for dpi in (96,150,203,300):
   px=p.get_pixmap(clip=clip,dpi=dpi,colorspace=fitz.csGRAY)
   im=Image.frombytes('L',(px.width,px.height),px.samples)
   for deg in [0,14]:
    image=im.rotate(deg,expand=True,fillcolor='white')
    decoded=zxingcpp.read_barcode(image)
    assert decoded and decoded.text==uri[0]
    import cv2,numpy as np
    assert cv2.QRCodeDetector().detectAndDecode(np.array(image))[0]==uri[0],(i,dpi,deg)
    checks.append(dict(target=uri[0],dpi=dpi,angle=deg,engines=['ZXing','OpenCV'],pdfLinkMatches=True))
 (out/'tags.json').write_text(json.dumps(checks,indent=1))
 print('digital render cases',len(checks))
def verify(out):
 import os
 with sync_playwright() as a:
  b=a.webkit.launch(executable_path=os.getenv('WK'))
  rows=[]
  for l,name,url,_,_,button in samples:
   p=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,reduced_motion='reduce',locale='en-US')
   p.context.route('**/*',lambda r:r.continue_() if r.request.method=='GET' and (r.request.url.startswith('blob:') or r.request.url.split('#')[0]==base) else r.abort())
   response=p.goto(url,wait_until='domcontentloaded')
   p.locator('.gate-btn').wait_for()
   p.wait_for_timeout(1000)
   tx=p.locator('body').inner_text()
   assert response.status==200 and p.locator('html').get_attribute('lang')==l and name in tx and button in tx
   p.screenshot(path=out/('public-'+l+'.png'))
   rows.append(dict(browserLocale=p.evaluate('navigator.language'),target=url,http=response.status,lang=l,recipient=name,button=button,engine=b.version))
   p.close()
  b.close()
  (out/'public.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True)
 tags(out);check(out)
 if '--public' in sys.argv:verify(out)
