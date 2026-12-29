from PIL import Image
import zxingcpp,fitz
pdf=fitz.open('/workspace/scratch/buket/doc/Buket-QR.pdf')
p=pdf[0]
links={link['uri'] for link in p.get_links()}
assert links=={'https://zerf.store/numune/buket/'+e for e in ['#dil=az','#ad=Leyla&dil=ru','#ad=Aylin&dil=en']}
for dpi in [150,300]:
 pix=p.get_pixmap(dpi=dpi,colorspace=fitz.csGRAY,alpha=False)
 img=Image.frombytes('L',[pix.width,pix.height],pix.samples)
 actual={v.text for v in zxingcpp.read_barcodes(img)}
 print(dpi,len(actual),sorted(actual))
 assert actual==links
