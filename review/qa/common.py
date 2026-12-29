import os,json,sys,re,time
from pathlib import Path
from urllib.parse import urlsplit,parse_qs,unquote
from playwright.sync_api import sync_playwright,expect
def browser(a,engine='c'):
 return a.chromium.launch(executable_path='/usr/bin/chromium',args=['--disable-gpu','--disable-software-rasterizer']) if engine=='c' else a.webkit.launch(executable_path=os.environ['WEBKIT_PATH'])
def page(b,port,l,w,h=None,motion=False,dpr=1):
 h=h or {320:600,360:740,390:844,768:1024,1440:900}.get(w,815)
 host='https://zerf.store' if port=='live' else 'http://127.0.0.1:'+port
 ctx=b.new_context(viewport=dict(width=w,height=h),locale=dict(az='az-AZ',en='en-US',ru='ru-RU')[l],is_mobile=w<900,has_touch=w<900,device_scale_factor=dpr,reduced_motion='no-preference' if motion else 'reduce',service_workers='block')
 p=ctx.new_page();p.set_default_timeout(26000)
 log={'case':f'{port}-{l}-{w}','js':[],'http':[],'blocked':[],'console':[]}
 p.on('pageerror',lambda e:log['js'].append(str(e)[:150]))
 p.on('response',lambda r:log['http'].append([urlsplit(r.url).path,r.status]) if r.status>=400 else None)
 p.on('console',lambda m:log['console'].append(m.text[:130]) if m.type=='error' else None)
 def safe(r):
  req=r.request;u=req.url
  if req.method=='GET' and u.startswith((host+'/', 'blob:'+host+'/')) and (port!='live' or ('/musiqi/' not in u and req.resource_type!='media')):r.continue_()
  else:log['blocked'].append(urlsplit(u).path[:90]);r.abort()
 ctx.route('**/*',safe)
 return p,log,host+('/' if l=='az' else '/'+l+'/')
def snap(p,f):
 p.screenshot(path=f+'.jpg',quality=91,scale='css')
def go(p,s):
 p.locator(s).first.evaluate("e=>e.scrollIntoView({block:'start',behavior:'instant'})")
 p.wait_for_timeout(405)
def dom(p,s):
 return p.locator(s).first.evaluate("""root=>[root,...root.querySelectorAll('*')].filter(e=>!e.closest('svg')&&e.localName!='source'&&!e.closest('picture')).map(e=>{let r=e.getBoundingClientRect();return [e.localName+(e.id?'#'+e.id:'')+'.'+e.className,...[r.x,r.y,r.width,r.height].map(Math.round),Array.from(e.childNodes).filter(n=>n.nodeType===3).map(n=>n.textContent).join('').trim().slice(0,145)]})""")
