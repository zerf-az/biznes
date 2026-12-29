from pathlib import Path
import json
def rows(f,n):
 r=[json.loads(line) for line in open(f+'.log')]
 assert len(r)>=n, (f,'incomplete',len(r))
 return r
frames=rows('release-frame',10)
for d in frames:
 assert 'failure' not in d and d['veil']=='0' and not d['errors'] and d['stage'][2]==0,d
 if d['test'].startswith('bu'):
  assert all(d['hit']) and len(d['hit'])==9 and d['hold'][1]=='1' and d['stage'][0]=='rose'
 else:assert d['stage'][0]=='wish' and d['flames']==12
for file,n in [('cold-c',8),('cold-w-retry',6),('flow',8),('release-webkit',2)]:
 for d in rows(file,n):
  assert d.get('ok') and not d['js'] and not d.get('http'),d
  if 'mode' in d and d['mode']!='failure':
   assert not [e for e in d['errors'] if 'interactive-widget' not in e]
  if d.get('mode') in ('home','key'):assert d['review'] and d['order']
k=Path('release-keys.log').read_text()
assert k.count('tab bq-kart')==3 and k.count('next blow-all')==1 and 'Traceback' not in k and k.count(' []')==2,k
for d in rows('release-qr',4):assert not d[-1],d
print('Final frames, controls, keyboard, entry axe, cold visits, home to review and QR checks passed')
