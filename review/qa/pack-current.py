from pathlib import Path
import zipfile
files=['compare.jpg','release-desktop.jpg','cold.jpg','check.jpg','test1.jpg','wk1.jpg','wframe1.log','landscape.log','cold-c.log','cold-w-retry.log','flow.log','check-before.log','release-frame.log','release-keys.log','release-qr.log','release-webkit.log','check-after.log','live-qr.log','live-home.log','ci.log','verify.py','match.sh','keys.py','cold.py','frames.py','smoke.py','entrance.py','inspect_end.py']
for p in ['bu4061cru*jpg','ad4061cru*jpg','buket-4060-c-390*.jpg','ad-gunu-4060-c-390*.jpg','after-webkit*home*.jpg','after-chromium*390-home*.jpg','live-*.jpg','cold-4061-*-load-*.jpg','cold-4060-*-load-*.jpg','fresh-*jpg']:
 files.extend(str(x) for x in Path('.').glob(p))
with zipfile.ZipFile('Zerf-Continuity-QA.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
 for f in files:
  if Path(f).is_file():z.write(f)
 z.writestr('READ-ME.txt','Zərf · 92c6466 to f0eebb9 · review at experience/continuity.\ncompare.jpg is the matched Chromium fallback before/after at 390. cold.jpg is a controlled download interruption before scripts. Local 4060 is previous, 4061 is candidate. Both rendered using the same static files as their git revisions. Frame tests cover final CSS. flow.log, wk1, cold and landscape also include pre-cleanup observations. Only files marked live or check-after are direct production checks. No actual device, fulfillment, private order, printing or payment. No audio fetched from production. Client viewport interactive-widget is ignored by WebKit.\n')
print(len(files))
