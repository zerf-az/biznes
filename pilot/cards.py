from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image, ImageFilter
import subprocess, qrcode, zxingcpp

for font in ['Serif','Sans']:
    pdfmetrics.registerFont(TTFont(font,'/usr/share/fonts/truetype/dejavu/DejaVu'+font+'.ttf'))
targets = {
    'owner':'https://9a233f5da14c8191b9eb083da65a44e7--3000--preview.chatgpt.site/?lang=az&view=buket',
    'public':'https://zerf.store/numune/buket/'
}
for name,url in targets.items():
    c=Canvas(name+'.pdf',pagesize=(65*mm,95*mm),invariant=1)
    c.setTitle('Zərf • '+name+' demo')
    c.scale(mm,mm)
    wine='#76283a'
    c.setStrokeColor(wine)
    c.setLineWidth(.22)
    c.roundRect(4,4,57,87,2,stroke=1,fill=0)
    c.setFillColor(wine)
    for angle in range(0,360,45):
        c.saveState()
        c.translate(32.5,84)
        c.rotate(angle)
        c.ellipse(-1,.35,1,4,fill=1,stroke=0)
        c.restoreState()
    def line(y,size,txt,font='Sans'):
        c.setFont(font,size/mm)
        c.drawCentredString(32.5,y,txt)
    line(71,19,'Anama' if name=='owner' else 'Sənin üçün','Serif')
    line(64,8.5,'Kameranı koda tut')
    qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,border=6)
    qr.add_data(url)
    matrix=qr.get_matrix()
    step=43/len(matrix)
    assert step>.5
    c.setFillColorRGB(0,0,0)
    for y,row in enumerate(matrix[::-1]):
        for x,on in enumerate(row):
            if on:
                c.rect(11+x*step,19+y*step,step+.012,step+.012,fill=1,stroke=0)
    c.setFillColor(wine)
    line(16,9,'Zərf  ·  DEMO','Serif')
    line(9,7,'Yalnız hesab sahibi üçün' if name=='owner' else 'zerf.store/numune/buket/')
    c.save()
    subprocess.run(['pdftoppm','-r','300','-singlefile','-png',name+'.pdf',name],check=True)
    img=Image.open(name+'.png')
    for version in [img,img.resize((307,449)).filter(ImageFilter.GaussianBlur(.55)),img.rotate(9,expand=True,fillcolor='white')]:
        assert [res.text for res in zxingcpp.read_barcodes(version)]==[url]
    print(name,img.size,round(step,3),'mm',url)
