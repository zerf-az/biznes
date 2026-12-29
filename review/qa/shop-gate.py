import json
from pathlib import Path
for n,m in [('final-c',17),('w2',6),('flowc',4),('check-c',4)]:
 data=[json.loads(x) for x in open(n+'.log')]
 assert len(data)==m,n
 for d in data:
  assert d.get('ok') and not d['js'] and not d['http'] and not d.get('collisions'),d
  if 'links' in d:
   assert d['links']==26
   if 'fail' not in d['id']:assert d['featured']==3
print('31 checks passed, including 4 flows')
assert len([x for x in open('axe.log') if x.startswith('4181 ') and x.rstrip().endswith('[]')])==9
assert Path('pre-shop.log').read_text().count('OK https://')==6
