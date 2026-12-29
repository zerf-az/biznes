from pathlib import Path
import json,subprocess
for key,n in [('jump-c',6),('he-w-jump',2),('he-final-w',3),('keep2',3),('he-last',3)]:
 rows=[json.loads(line) for line in open(key+'.log')]
 assert len(rows)==n, key
 for d in rows:
  assert d.get('ok') and not d['js'] and not d['http'],d
  if 'entryAxe' in d:
   assert d['entryAxe']==d['bookmarkAxe']==[] and d['replay']==[True,1,0]
  else:
   assert d['after'][:3]==[True,True,0] and abs(d['album'][0])<20 and abs(d['letter'][0])<20
   if d['id'].endswith(('edit','home')):assert d['text'] and d['order']
print('Story checks passed')
assert Path('pre-he.log').read_text().count('OK https://')==8
work='/tmp/zerf-salon-release'
old=subprocess.check_output(['git','-C',work,'show','HEAD:numune/hekaye/index.html'])
new=(Path(work)/'numune/hekaye/index.html').read_bytes()
assert new.split(b'      // Progressive presentation')[0] + new.split(b'        document.head.appendChild(memory);\n      }\n')[1] == old
print('Original story wrapper and contents preserved outside the six-line loader')
