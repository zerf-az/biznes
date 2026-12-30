"""Build the three public Zərf demonstration tags. No customer or order data."""
from pathlib import Path
import os,fitz,math,qrcode
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor as col
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
out=Path(os.environ['R'])/'buket/tag'
out.mkdir(exist_ok=True)
texts={
 'az':('Nərgiz','#dil=az','Sənə bir buket var','Kameranı koda tut','Buket üçün QR etiketi','Etiketə toxun və ya başqa telefonun kamerasını koda tut.','A4 kağızda 100% ölçüdə çap et. Kənar nişanlar boyunca kəs.','Lent üçün yuxarıdakı dairəni deş. Kodu örtmə.','Bu, açıq nümunədir. Müştərinin sifarişinə əlavə etmə.','Ölçünü yoxla'),
 'ru':('Leyla','#ad=Leyla&dil=ru','Тебе букет','Наведи камеру на код','Бирка для букета','Нажми на бирку или наведи на код камеру другого телефона.','Печатай на А4 в масштабе 100 %. Вырежи по меткам.','Сверху есть место для ленты. Оставь код открытым.','Это публичный пример. Не прикрепляй его к заказу.','Проверь масштаб'),
 'en':('Aylin','#ad=Aylin&dil=en','A bouquet for you','Scan with your camera','A tag for the bouquet','Tap the tag or scan the code with another phone.','Print on A4 at 100% and cut along the crop marks.','Punch the circle at the top for a ribbon. Keep the code clear.','This is a public sample. Do not attach it to a customer order.','Check the scale')
}
for key,file in [('sans','NotoSans-Regular'),('bold','NotoSans-Bold'),('face','NotoSerif-Regular'),('name','NotoSerif-Italic')]:
 pdfmetrics.registerFont(TTFont(key,'/usr/share/fonts/truetype/noto/'+file+'.ttf'))
wine='#751b34';ink='#352625';gold='#ad8251';taupe='#65524a'
W,H=A4
def text(x,y,s,font='sans',size=11,color=ink,align='left',limit=164):
 c.setFont(font,size);c.setFillColor(col(color))
 assert pdfmetrics.stringWidth(s,font,size)<limit*mm,s
 getattr(c,dict(left='drawString',center='drawCentredString',right='drawRightString')[align])(x*mm,H-y*mm,s)
def line(x,y,xe,ye,color=gold,width=.5):
 c.setStrokeColor(col(color));c.setLineWidth(width);c.line(x*mm,H-y*mm,xe*mm,H-ye*mm)
def dot(x,y,r,color=gold,fill=1):
 c.setStrokeColor(col(color));c.setFillColor(col(color));c.setLineWidth(.55);c.circle(x*mm,H-y*mm,r*mm,stroke=1,fill=fill)
def flourish(px,py,scale=1):
 c.saveState();c.translate(px*mm,H-py*mm);c.scale(scale*mm,mm);c.setStrokeColor(col(wine));c.setLineWidth(.21)
 c.bezier(0,0,4,-1.2,7,1.3,10,3.6)
 for a,b,r in [(2,-.27,53),(4,0,-32),(5,.45,80),(7,1.45,-19),(8.3,2.4,68),(9.8,3.4,30)]:
  c.saveState();c.translate(a,b);c.rotate(r);p=c.beginPath();p.moveTo(0,0);p.curveTo(1,.74,2,.7,2.9,.1);p.curveTo(1.65,-.45,1.18,-.75,0,0);c.drawPath(p);c.restoreState()
 c.restoreState()
def draw(lang,t):
 global c
 name,frag,greet,cue,title,scan,cut,tie,demo,scale=t
 url='https://zerf.store/numune/buket/'+frag
 path=out/(lang+'.pdf')
 c=Canvas(str(path),pagesize=A4,invariant=1,pageCompression=1)
 c.setTitle('Zərf · '+title+' · DEMO');c.setAuthor('Zərf')
 c.setSubject('Public sample · A4 · 65 × 95 mm')
 text(21,24,'Zərf','name',21,wine);text(189,23,'BUKET     /     DEMO     ·     '+lang.upper(),'bold',9,wine,'right')
 line(21,31,189,31);text(21,46,title,'face',23,wine);text(21,56,scan,'sans',11)
 x=72.5;y=81
 for a,b,s,r in [(x,y,-1,-1),(x+65,y,1,-1),(x,y+95,-1,1),(x+65,y+95,1,1)]:
  line(a+s,b,a+s*4,b,taupe);line(a,b+r,a,b+r*4,taupe)
 rect=(x*mm,H-(y+95)*mm,(x+65)*mm,H-y*mm)
 c.setStrokeColor(col(gold));c.setLineWidth(.55);c.roundRect((x+2.2)*mm,H-(y+92.8)*mm,60.6*mm,90.6*mm,3.8*mm)
 dot(105,y+7,1.75,gold,0)
 line(83,y+7,99,y+7);line(111,y+7,127,y+7)
 flourish(93,y+17,-1);flourish(117,y+17)
 text(105,y+18,'Zərf','name',14,wine,'center',34)
 text(105,y+30,name,'name',23,wine,'center',54)
 text(105,y+36.1,greet,'sans',9,ink,'center',55)
 qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=5,box_size=1)
 qr.add_data(url,optimize=0);qr.make(fit=True);pixels=qr.get_matrix();n=len(pixels)
 unit=38*mm/n
 c.setFillColor(col('#000000'))
 for j,row in enumerate(pixels):
  at=None
  for k,v in enumerate(row+[False]):
   if v and at==None:at=k
   if not v and at!=None:
    c.rect(86*mm+at*unit,H-(y+38)*mm-(j+1)*unit,(k-at)*unit,unit,stroke=0,fill=1);at=None
 text(105,y+80,cue,'sans',9,ink,'center',57)
 line(82,y+87,92,y+87);line(118,y+87,128,y+87)
 text(105,y+88,'DEMO  ·  '+lang.upper(),'bold',8.3,wine,'center',25)
 c.linkURL(url,rect,relative=0,thickness=0)
 text(105,193,url,'sans',10,wine,'center')
 c.linkURL(url,(40*mm,H-196*mm,170*mm,H-187*mm),relative=0,thickness=0)
 line(21,208,189,208)
 text(21,219,'65 × 95 mm     /     A4','bold',10,wine)
 text(21,229,cut);text(21,236,tie);text(21,248,demo,'bold',10,wine)
 text(21,271,scale+'   ·   50 mm','sans',9,taupe)
 line(21,277,71,277,ink,.85)
 for j in range(11):line(21+j*5,277,21+j*5,277-(3 if j%2==0 else 1.6),ink,.62)
 text(189,277,'zerf.store','face',12,wine,'right')
 c.showPage();c.save()
 with fitz.open(path) as pdf:
  page=pdf[0];box=fitz.Rect(x*mm,y*mm,(x+65)*mm,(y+95)*mm)
  assert [v['uri'] for v in page.get_links()]==[url,url]
  pix=page.get_pixmap(matrix=fitz.Matrix(8*25.4/72,8*25.4/72),clip=box,alpha=False)
  pix.save(str(out/(lang+'.png')))
 print(lang,url,'matrix',n-10,'module mm',round(38/n,3),'vector PDF bytes',path.stat().st_size)
for l,t in texts.items():draw(l,t)
