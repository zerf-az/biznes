from pathlib import Path
import sys,json
from PIL import Image
import zxingcpp
def rows(f,n):
 data=[json.loads(x) for x in Path(f+'.log').read_text().splitlines()]
 assert len(data)==n,(f,len(data))
 for x in data:
  assert x.get('ok') and not x.get('js') and not x.get('http'),x
  assert not x.get('#tag') and not x.get('main'),x
  if x['id'].endswith('-off'):continue
  assert not [v for v in x.get('console',[]) if 'interactive-widget' not in v],x
  if 'target' in x:
   codes=zxingcpp.read_barcodes(Image.open(x['id']+'-code.png'))
   assert [v.text for v in codes]==['https://zerf.store'+x['target']],x['id']
   assert x['noPersonalRequest']
   if x.get('review'):assert x['shown']==3 and x['cleanFragment'],x
 return data
if len(sys.argv)>1 and sys.argv[1]=='live':
 data=rows('tag-live',3)
 assert {d.get('demo') for d in data}=={'Aylin','Nərgiz','Leyla'}
 assert rows('final-live',1)[0].get('review')
 print('PASS live tag images, same-device targets, three names and locales plus complete reviewer path')
else:
 b=rows('edit-base',3); c=rows('edit-final',6); w=rows('edit-w',3)
 for base,after in zip(b,c):
  assert base['case'][5:]==after['case'][5:] and base['words']>after['words'] and base['height']>after['height']
  print(base['case'][5:],base['words'],after['words'],'terms',base['height'],after['height'],'CSS px')
 tags=rows('tag-c',6)+rows('tag-w',3)+rows('tag-check',2)
 assert {x['demo'] for x in tags if x.get('demo')}=={'Aylin','Nərgiz','Leyla'}
 assert {'flat','three.js r170'}==set(x['renderer'] for x in tags if x.get('review'))
 assert 3==len(Path('tag-scan.log').read_text().splitlines())
 print('PASS 9 final layout checks, 3 baselines, 11 gift path checks incl. repeat, QR decode from 8 unique screen captures')
