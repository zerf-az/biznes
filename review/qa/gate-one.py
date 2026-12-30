import json
def take(f,n):
 rows=[json.loads(x) for x in open(f+'.log')]
 assert len(rows)==n and all(r.get('ok') and not r['js'] and not r['http'] for r in rows),f
 return rows
base=take('proof-base',1)[0]
assert not base['open'] and base['floating']==1
c=take('proof-c',7); w=take('proof-w',3)
assert set(x['renderer'] for x in w)=={'canvas'}
assert c[-1]['open']==False and c[-2]['no-draft']
for x in c[:-2]+w:
 assert x['matched'] and x['open'] and x['focus']=='summary' and not x['floating']
 assert not x.get('reviewAxe') and not x.get('buttonAxe')
 assert not any('interactive-widget' not in e for e in x['console'])
print('PASS baseline + 10 tests; 3 WebKit, 7 Chromium including opt-in, no draft and blocked resources')
