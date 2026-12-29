"""Package a single offline file for the owner. No traffic or writes to the published tree."""
from pathlib import Path
from mimetypes import guess_type
from base64 import b64encode
import sys,re,json
root=Path(__file__).resolve().parent
def read(name):return (root/name).read_text()
def inline(name):
 p=(root/name).resolve()
 assert p.is_relative_to(root.parents[1]) and p.suffix in {'.webp','.woff2','.jpg'}
 return 'data:'+guess_type(name)[0]+';base64,'+b64encode(p.read_bytes()).decode()
def pack():
 html=read('index.html')
 style=re.sub(r'url\((\.\./\.\./[^)]+)\)',lambda m:'url('+inline(m[1])+')',read('letter.css'))
 html=re.sub(r'src="(\.\./\.\./[^"]+)"',lambda m:'src="'+inline(m[1])+'"',html)
 html=html.replace('<link rel="stylesheet" href="letter.css">','<style>'+style+'</style>')
 photos={k:inline('../../foto/'+k+'.jpg') for k in ['cay','deniz','kitab']}
 script=read('letter.js').replace("'../../foto/'+moments[id].pic+'.jpg'",'offlinePhotos[moments[id].pic]')
 return html.replace('<script src="moments.js"></script><script src="letter.js"></script>', '<script>const offlinePhotos='+json.dumps(photos)+';\n'+read('moments.js')+'\n'+script+'</script>')
if __name__=='__main__':
 target=Path(sys.argv[1])
 assert target.suffix=='.html' and not target.resolve().is_relative_to(root.parents[1])
 target.write_text(pack())
