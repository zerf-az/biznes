from pathlib import Path
for family,glob,weight in [('Manrope','manrope','400 800'),('Cormorant','cormorant','400 600'),('Caveat','caveat','400 700')]:
 for p in sorted(Path('../../assets').glob(glob+'*.woff2')):
  import subprocess
  codes=subprocess.check_output(['fc-query','--format','%{charset}\\n',str(p)]).decode().splitlines()[0].split()
  print('@font-face{font-family:'+family+';font-weight:'+weight+';font-display:swap;src:url('+str(p)+') format("woff2");unicode-range:'+','.join('U+'+x for x in codes)+'}')
