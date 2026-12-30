"""Scan the rendered desktop/wallet assets against the known v2 public demos only."""
from pathlib import Path
import io,os,sys,fitz,zxingcpp,subprocess,hashlib
from PIL import Image
urls=dict(az='https://zerf.store/numune/buket/#dil=az',ru='https://zerf.store/numune/buket/#ad=Leyla&dil=ru',en='https://zerf.store/numune/buket/#ad=Aylin&dil=en')
def scan(img,wanted):
 f=zxingcpp.read_barcodes(img)
 assert [v.text for v in f]==[wanted], [v.text for v in f]
if __name__=='__main__':
 for l,url in urls.items():
  root=Path(sys.argv[1])
  pdf=root/(l+'.pdf')
  with fitz.open(pdf) as doc:
   assert len(doc)==1
   p=doc[0]; assert abs(p.rect.width/72*25.4-210)<.01 and abs(p.rect.height/72*25.4-297)<.01
   links=p.get_links();assert [a['uri'] for a in links]==[url,url]
   assert url in p.get_text() and ('DEMO  ·  '+l.upper()) in p.get_text()
   r=links[0]['from'];assert abs(r.width/72*25.4-65)<.01 and abs(r.height/72*25.4-95)<.01
  for dpi in [150,300]:
   im=Image.open(io.BytesIO(subprocess.check_output(['pdftoppm','-r',str(dpi),'-singlefile','-gray',str(pdf)])))
   scan(im,url)
  im=Image.open(root/(l+'.png'))
  for w in [178,216,im.width]:
   scan(im.resize((w,round(w*95/65)),Image.Resampling.LANCZOS),url)
  print(l,url,'A4, 65x95mm, two PDF links, raster 150/300 dpi + three image widths passed;',hashlib.sha256(pdf.read_bytes()).hexdigest()[:16])
