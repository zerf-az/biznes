"""Confirm all catalog routes and preserve their contents outside the two sample entrances."""
from pathlib import Path
import subprocess,json,sys,urllib.request
base=sys.argv[1]
ref='c246bd77c897ed485fef4923c24bcdb2b29fc9f8'
def original(p):
 return subprocess.check_output(['git','show',ref+':'+p])
links=sorted(set(Path('numune').glob('*/index.html'))-{Path('numune/hekaye-tpl/index.html')})
assert len(links)==26
for file in links:
 s=str(file)
 content=urllib.request.urlopen(base+'/'+str(file.parent)+'/',timeout=15).read()
 assert content==file.read_bytes(),s
 before=original(s)
 if file.parent.name in ('buket','ad-gunu'):
  assert content.replace(b'''      // Public samples and their editor previews only. The native gift works independently.
      var art = document.createElement("script");
      art.src = "/reveal/scene.js";
      document.head.appendChild(art);
''',b'')==before,s
 else:assert content==before
 print(file.parent,'OK')
