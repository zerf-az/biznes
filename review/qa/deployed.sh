#!/bin/bash
set -eu
cd "$1"
sha=$(git rev-parse HEAD)
status=$(gh api repos/zerf-az/biznes/pages/builds/latest --jq '[.status,.commit]|join(" ")')
echo "$status"
test "$status" = "built $sha"
python - <<'PY'
from pathlib import Path
import subprocess,concurrent.futures,hashlib
files=['index.html','buket/index.html','ru/index.html','en/index.html','numune/hekaye/index.html','numune/buket/index.html','numune/ad-gunu/index.html']
files+=list(map(str,Path('salon').glob('*')))
files+=['buket/ribbon.js','buket/ribbon.css']+list(map(str,Path('buket/tag').glob('*')))
def check(f):
 url='https://zerf.store/'+f.removesuffix('index.html')+('?v=2' if f.startswith('salon/choice.') else '?v=1' if f.startswith(('salon/','buket/ribbon.')) else '')
 blob=subprocess.check_output(['curl','--max-time','32','-fsSL',url])
 ok=blob==Path(f).read_bytes()
 print('OK' if ok else 'DIFF',url,hashlib.sha256(blob).hexdigest()[:12],flush=True);return ok
with concurrent.futures.ThreadPoolExecutor(4) as t:assert all(t.map(check,files))
PY
