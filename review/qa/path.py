from common import *
def gift(p,url,gift,i,l,custom=True):
 name='Лейла' if l=='ru' else 'Leyla';note={'ru':'Тот чай в Баку','az':'Bakıda içdiyimiz çay','en':'Tea in Baku'}[l]
 p.goto(url,wait_until='domcontentloaded');p.locator('.letter-tabs button').nth(i).click();p.locator('.letter-field input').fill(name)
 expect(p.locator('.inscription strong')).to_have_text(name)
 if custom:
  p.locator('.ink-link').click()
  panel=p.locator('.ink-panel')
  if i==2:
   panel.locator('input[type=date]').fill('2024-02-14')
   panel.locator('.write-story summary').click()
   panel.locator('textarea').fill(note+'\n\nBakı 2024')
   panel.locator('input[type=file]').first.set_input_files(str(Path(os.environ['B'])/'foto/cay.jpg'))
   p.wait_for_timeout(590)
  elif i==1:
   panel.locator('input[type=number]').fill('27');panel.locator('input').nth(2).fill(note)
  else:
   for j,x in enumerate([note,'Səhər','Bakı']):panel.locator('input').nth(j+1).fill(x)
  panel.locator('.ink-submit').click()
 else:p.locator('.letter-field button').click()
 f=p.locator('iframe[src*="/numune/'+gift+'/"]').element_handle().content_frame()
 f.locator('.btn-seal' if i==2 else '.gate-btn').wait_for()
 assert note not in unquote(f.url)
 return f,name,note
if __name__=='__main__':
 port,mode,l=sys.argv[1:4]
 with sync_playwright() as a:
  b=browser(a)
  p,log,url=page(b,port,l,390,motion=mode!='direct')
  if mode=='direct':
   p.goto('http://127.0.0.1:'+port+'/numune/hekaye/#dil='+l,wait_until='domcontentloaded');f=p;f.locator('.btn-seal').wait_for()
  else:f,_,_=gift(p,url,'hekaye',2,l)
  key='story-'+port+'-'+mode+'-'+l
  def save(n):
   snap(p,key+'-'+n);Path(key+'-'+n+'.json').write_text(json.dumps(dom(f,'body'),ensure_ascii=False))
  p.wait_for_timeout(570);save('a');f.locator('.btn-seal').tap()
  for n,ms in [('b',490),('c',1600),('d',2220)]:p.wait_for_timeout(ms);save(n)
  print(log,f.evaluate("""()=>[innerHeight,document.body.scrollHeight,document.documentElement.scrollHeight,[...document.querySelectorAll('body > *:not(script):not(style)')].map(e=>[e.className,e.id,e.offsetHeight,e.scrollHeight]).slice(0,25)]"""))
  for j in range(1,14):
   pos=f.evaluate("""()=>{let k=document.scrollingElement;k.scrollBy({top:innerHeight*.86,behavior:'instant'});return [k.scrollTop,k.scrollHeight]}""")
   p.wait_for_timeout(600);snap(p,key+'-'+str(j))
   if pos[0]==0:break
  b.close()
