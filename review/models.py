"""Zərf studio. Blender 4.3 CPU Cycles. No source images or downloaded resources.
blender -b -t 3 -noaudio -P models.py -- patisserie 940 40
"""
import bpy as bpy
import sys,random
from mathutils import Vector,Euler
from math import pi,sin,cos,exp,sqrt,atan2
from pathlib import Path
kind,side,samples=sys.argv[-3:]; random.seed(2512)
u=random.uniform; choose=random.choice; tau=pi*2
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.samples=int(samples)
sc.cycles.use_adaptive_sampling=True;sc.cycles.adaptive_threshold=.035
sc.cycles.use_denoising=False; sc.cycles.max_bounces=6
sc.render.resolution_x=sc.render.resolution_y=int(side);sc.render.resolution_percentage=100
sc.render.film_transparent=True
sc.world=bpy.data.worlds.new('midday');sc.world.color=(.32,.29,.26)
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
def point(o,t=(0,0,0)):
 o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(loc,pow,size,col,shape='DISK'):
 bpy.ops.object.light_add(type='AREA',location=loc)
 l=bpy.context.object;point(l);l.data.energy=pow;l.data.shape=shape;l.data.size=size;l.data.color=col
def camera(loc,t,dim):
 bpy.ops.object.camera_add(location=loc)
 sc.camera=c=bpy.context.object;point(c,t);c.data.type='ORTHO';c.data.ortho_scale=dim
def mat(name,col,metal=0,rough=.38,sheen=0,bump=None):
 m=bpy.data.materials.new(name);m.use_nodes=True
 tree=m.node_tree;n=tree.nodes['Principled BSDF'].inputs
 n['Base Color'].default_value=(*col,1);n['Metallic'].default_value=metal;n['Roughness'].default_value=rough;n['Sheen Weight'].default_value=sheen
 if bump:
  noise=tree.nodes.new('ShaderNodeTexNoise')
  noise.inputs['Scale'].default_value=bump[0];noise.inputs['Detail'].default_value=3.5
  mapped=tree.nodes.new('ShaderNodeBump');mapped.inputs['Strength'].default_value=bump[1];mapped.inputs['Distance'].default_value=.018
  tree.links.new(noise.outputs['Fac'],mapped.inputs['Height']);tree.links.new(mapped.outputs['Normal'],n['Normal'])
 return m
def put(obj,m,smooth=True):
 obj.data.materials.append(m)
 for f in obj.data.polygons:f.use_smooth=smooth
 return obj
def mesh(v,f,m,smooth=True):
 d=bpy.data.meshes.new(m.name);d.from_pydata(v,[],f)
 o=bpy.data.objects.new(m.name,d);sc.collection.objects.link(o)
 return put(o,m,smooth)
def sheet(fn,m,n=32,t=28):
 return mesh([fn(i/n,j/t) for i in range(n+1) for j in range(t+1)],[(i,i+t+1,i+t+2,i+1) for i in range(n*(t+1)) if i%(t+1)<t],m)
spheres={}
def bulb(p,r,m):
 if not spheres.get(m):
  bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1)
  obj=put(bpy.context.object,m);spheres[m]=obj.data
 else:
  obj=bpy.data.objects.new(m.name,spheres[m]);sc.collection.objects.link(obj)
 obj.location=p;obj.scale=(r,r,r) if type(r) in (int,float) else r
 return obj
def line(ps,r,m):
 d=bpy.data.curves.new('thread','CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=2
 a=d.splines.new('POLY');a.points.add(len(ps)-1)
 for a1,p in zip(a.points,ps):a1.co=(*p,1)
 o=bpy.data.objects.new('filigree',d);sc.collection.objects.link(o);d.materials.append(m)
def wheel(r,a,z):return Vector((r*sin(a),-r*cos(a),z))
def rim(r,z,h,m):
 line([wheel(r,tau*i/256,z) for i in range(257)],h,m)
def drum(r,z,h,m,soft=.02):
 bpy.ops.mesh.primitive_cylinder_add(vertices=192,radius=r,depth=h,location=(0,0,z))
 o=bpy.context.object;b=o.modifiers.new('curled','BEVEL');b.width=soft;b.segments=5
 o.modifiers.new('tangent','WEIGHTED_NORMAL')
 return put(o,m)
def diamond(r,a,z,size,m,stretch=1.3):
 mesh([wheel(r+.045,a,z)]+[wheel(r,a+size*cos(i*pi/4)/r*(.25 if i%2 else 1),z+stretch*size*sin(i*pi/4)*(.25 if i%2 else 1)) for i in range(8)],[(0,j+1,(j+1)%8+1) for j in range(8)],m,False)
gold=mat('honey foil',(.98,.49,.112),.83,.21)
pearl=mat('gilded sugar',(.95,.72,.39),.53,.19)
cream=mat('vanilla',(.96,.736,.56),0,.38,.05,(125,.13))
def patisserie():
 sc.world.color=(.16,.19,.24)
 light((-4,-5,6),730,4,(1,.86,.75))
 light((4,-4,3),490,3.2,(.58,.7,1))
 light((2,3,4),940,2.2,(1,.63,.35))
 light((-2,0,5),250,2.6,(1,.62,.29))
 light((0,-4,1.25),50,3.2,(.70,.77,1))
 camera((0,-16,5.45),(0,0,1.84),5.6)
 navy=mat('indigo icing',(.011,.046,.103),.1,.4,.07,(240,.20))
 marine=mat('blue velvet',(.013,.082,.137),0,.42,.045,(124,.18))
 mocha=mat('dark couverture',(.058,.013,.009),.11,.24)
 caramel=mat('copper chocolate',(.355,.114,.027),.55,.26)
 glaze=mat('white chocolate',(.87,.66,.48),.09,.25)
 pink=mat('wild berry cream',(.89,.177,.251),.02,.33)
 fruit=mat('raspberries',(.40,.002,.018),.02,.30,0,(31,.18))
 fruit2=mat('cranberries',(.32,.002,.009),0,.24)
 blueberry=mat('blueberries',(.022,.017,.044),.11,.35,.085)
 # hand-thrown porcelain pedestal with gold rim
 drum(1.47,-.092,.092,navy,.038);rim(1.453,-.095,.029,gold)
 sheet(lambda x,y:wheel(1.32-.70*sin(pi*y)**.6,x*tau,-.08+.43*y),navy,144,24)
 drum(2.41,.34,.10,marine,.04)
 drum(2.53,.424,.10,gold,.04);rim(2.54,.449,.025,pearl)
 drum(2.495,.481,.04,navy,.02);rim(2.315,.51,.018,gold)
 # tiers
 drum(2.046,1.154,1.31,navy,.08)
 drum(1.38,2.32,1.145,cream,.072)
 rim(2.038,.594,.023,gold);rim(2.035,.661,.007,pearl)
 rim(2.045,1.585,.012,gold)
 rim(1.38,1.94,.019,gold);rim(1.38,1.99,.007,caramel)
 # rim of poured ganache including unequal rounded drips
 def ice(r,top,m,count,scale):
  lengths=[u(.03,.27)*scale for _ in range(count)]
  def drip(x,t):
   j=(x*count+.5)%count;i=int(j);w=(j-i-.5)*2
   d=lengths[i]*exp(-7*w*w)+.026*(1+cos(w*pi))
   return wheel(r+.026+.011*cos(t*pi)+.013*sin(t*pi),x*tau,top-.051-t*(.062+d))
  drum(r+.035,top-.025,.111,m,.049)
  sheet(drip,m,count*30,9)
  line([drip(i/(count*30),1) for i in range(count*30+1)],.016,m)
 ice(2.046,1.78,marine,35,.71)
 ice(1.38,2.895,mocha,27,1)
 # hand-piped star tip kisses and berries
 def puff(p,r,m,twist):
  def f(t,s):
   a=t*tau
   v=(sin(pi*s**.55)**.63)*r*(1.17-.64*s)*(1+.16*cos(a*8-s*twist))
   return Vector(p)+Vector((v*cos(a)+r*.34*s**4,v*sin(a)+r*.1*s**5,r*(1.80*s-.16)))
  sheet(f,m,57,18)
 def raspberry(p,r):
  bulb(p,r*.75,fruit2)
  for k in range(4):
   for j in range(10-k):
    bulb(p+wheel(r*(.69-.049*k**1.77),j*tau/(10-k)+k*.4,r*(k*.44-.44)),r*.29,fruit)
 for cnt,r,z,sz in [(39,1.78,1.85,.166),(29,1.15,2.942,.138)]:
  for i in range(cnt):
   a=i*tau/cnt
   if z>2 and cos(a)>.02 and abs(sin(a))<.87:continue
   p=wheel(r,a,z)
   if i%6==0:raspberry(p+Vector((0,0,.091)),sz*.92)
   elif i%6==3:
    bulb(p+Vector((0,0,.072)),sz*.88,blueberry)
    bulb(p+Vector((.12,-.01,.15)),.055,gold)
   else:puff(p,sz,cream if i%6!=2 else pink,10)
  for i in range(cnt*3):
   a=i*tau/cnt/3
   if z>2 and cos(a)>.12 and abs(sin(a))<.81:continue
   bulb(wheel(r+sz*.88,a,z+.028),u(.016,.05),choose([gold,gold,pearl]))
 for i in range(106):
  a=u(-1.5,1.5);z=u(.77,1.456)
  if abs(a)<.67 and .80<z<1.405:continue
  if i<45:diamond(2.044,a,z,u(.029,.078),gold)
  else:bulb(wheel(2.045,a,z),u(.01,.025),choose([gold,pearl]))
 for i in range(88):bulb(wheel(2.086,i*tau/88,.58),.059,pearl if i%3 else gold)
 for i in range(46):bulb(wheel(1.405,i*tau/46,1.876),.057,pearl)
 for i in [-1,1]:
  for j in range(3):
   p=Vector((i*(1.52+j*.212),-.25+j*.11,1.85))
   line([p,p+Vector((i*.12,0,.62-j*.124))],.009,gold)
   q=p+Vector((i*.12,0,.62-j*.124));bulb(q,.088-.012*j,gold if j!=1 else pearl)
def render():
 sc.render.filepath='./'+kind+'-'+str(side)+'.png'
 bpy.ops.render.render(write_still=True)
if kind=='patisserie':patisserie();render()

def florals():
 camera((0,0,14),(0,0,0),6)
 light((-4,4,6),730,4,(1,.86,.77))
 light((3,-1,4),430,4,(.85,.82,1))
 light((3,4,.5),700,2.6,(1,.65,.38))
def flowers():
 # One texture atlas, four separately sculpted varieties. Each flower remains a native button.
 florals()
 for var,(x,y,rot,colors) in enumerate([
  (-1.5,1.5,(-.23,-.25,.4),[(.30,.001,.018),(.47,.006,.031),(.68,.018,.053),(.84,.05,.07)]),
  (1.5,1.5,(.29,.09,.4),[(.85,.094,.18),(.95,.21,.31),(.98,.38,.42),(1,.55,.58)]),
  (-1.5,-1.5,(-.12,.25,-.1),[(.64,.058,.011),(.89,.18,.059),(.98,.34,.12),(1,.55,.20)]),
  (1.5,-1.5,(.24,-.16,.4),[(.82,.49,.25),(.99,.7,.41),(.98,.79,.58),(1,.90,.77)])]):
  palette=[mat('petal',c,0,.39,.075) for c in colors]
  R=Euler(rot).to_matrix()
  layers=[(4,.2,1.32),(5,.38,1.26),(5,.59,1.2),(6,.87,1.16),(7,1.14,1.03),(7,1.47,.84),(8,1.74,.57),(8,1.92,.35)]
  if var in [1,3]:layers=[(6,.19,.98),(7,.41,1.10),(7,.61,1.2),(8,.81,1.22),(9,1.01,1.18),(8,1.26,1.05),(10,1.56,.83),(11,1.78,.65),(12,1.9,.24)]
  for row,(count,rad,h) in enumerate(layers):
   for k in range(count):
    a=tau*k/count+row*2.4;A=u(.85,1.13);H=u(-.14,.13)
    def petal(x0,q):
     w=x0*2-1;z=-.55+(h+.55+H)*q**.78-(.39*w*w+.045*sin(13*x0+a)+.045*sin(7*x0-a))*q**3
     if var in (1,3):z+=.08*sin(23*x0+a)*q**5
     b=a+w*A*(.42+2.35/count)*(.73+.27*q)-(.34 if var in (0,2) else .11)*q
     d=rad*(.12+.88*sin(q*1.76)**1.36)+(.16+.09*cos(8*x0+a)+.04*sin(21*x0))*q**7*(row+.4)/7+.155*w*q+.1*cos(w*4)*q
     if kind=='buds':
      # Cup the tips and lift the outer petals around the same centre.
      reach=row/(len(layers)-1)
      d*=1-.25*q**3-.075*(1-reach)*q
      z+=.93*reach**1.68*q**2
      b+=.2*(1-reach)*q**2
     return R@Vector((d*cos(b),d*sin(b),z))*.648+Vector((x,y,0))
    sheet(petal,palette[max(0,min(3,(row+random.randrange(-1,2))//2))],32,16)
  if var in [1,3]:
   for i in range(25):
    r=u(.04,.19)
    p=R@Vector((r*cos(i*2.4),r*sin(i*2.4),u(.72,.80)))+Vector((x,y,0));bulb(p,.024,choose([gold,pearl]))
def wrap():
 florals()
 twig=mat('sprig',(.065,.17,.055),0,.48)
 sage=mat('sage',(.12,.30,.17),0,.42)
 fern=mat('fern',(.017,.085,.033),0,.51)
 leafmat=[sage,fern,twig,mat('eucalyptus',(.041,.13,.096),0,.46,.06)]
 paper=mat('champagne',(.74,.50,.31),0,.58,0,(95,.16))
 parchment=mat('cream paper',(.95,.82,.65),.04,.58,0,(96,.17))
 blush=mat('blush paper',(.93,.60,.52),0,.6)
 ribbon=mat('carmine silk',(.32,.002,.019),.34,.26,.15)
 wax=mat('wax',(.292,.003,.021),.07,.3)
 def stem(p,q,r=.04):
  line([p,q],r,choose([twig,fern]))
 # radiating, creased back panels
 for i,(x,y,z,m) in enumerate([(-2.88,.95,-.97,parchment),(-2.05,1.97,-1,blush),(1.84,2.02,-1,parchment),(2.89,.84,-.91,parchment),(-2.62,.13,-.81,paper),(2.65,.21,-.79,paper)]):
  side=-1 if x<0 else 1
  def panel(t,q):
   return (x*q+side*(.38-1.35*q)*t,-1.87+(y+1.87)*q+(t-.55)*.60*side,z+.28*q*sin(pi*(t+.08))+.22*abs(t-.38))
  sheet(panel,m,14,14)
  line([panel(t/24,.985) for t in range(25)],.009,gold)
 for i in range(13):
  x=u(-2.2,2.2)
  stem((-.24*x+u(-.12,.12),u(-2.98,-2.58),-.51),(x,1.26,-.40),u(.034,.053))
 def leaf(p,q,width,m):
  p=Vector(p);q=Vector(q);a=q-p
  b=Vector((-a.y,a.x,0)).normalized();tint=u(-.42,.42)
  def section(t,f):
   v=(2*f-1)*width*sin(pi*t)**.78*(1+.036*cos(t*103))
   return p+a*t+b*(v+.05*sin(t*pi))+Vector((0,0,.13*sin(t*pi)+tint*v+.15*abs(v)+.052*sin(t*7)))
  sheet(section,m,40,8)
  line([section(i/24,.5) for i in range(25)],.006,twig)
 for i in range(29):
  a=i*.163-.77;r=u(.77,1.02);x=2.89*cos(a)*r;y=.51+2.18*sin(a)*r
  leaf((.51*x,.23*y,-.28),(x,y,-.04),u(.145,.39),choose(leafmat))
 # Golden baby's breath
 for a in [-.34,.21,.82,1.41,1.73,2.28,2.9,3.54]:
  c=Vector((2.43*cos(a),.51+1.82*sin(a),.24))
  p=Vector((.66*c.x,.61*c.y,-.12))
  for j in range(13):
   q=c+Vector((u(-.37,.33),u(-.35,.37),u(-.18,.28)))
   line([p,p.lerp(c,.66),q],.008,twig if j%2 else gold)
   bulb(q,u(.032,.067),pearl if j%4 else gold)
   if j%2:
    for z in range(5):bulb(q+Vector((.039*cos(tau*z/5),.039*sin(tau*z/5),0)),.033,cream)
 # Wrap folds. The edges curl towards the viewer.
 for s in (-1,1):
  for a in range(3):
   def flap(t,q):
    x=.18*s+(2.23-.19*a)*s*q+(.22-.84*t)*s
    y=-2.47+.12*a+(2.68-.2*a)*q+.53*t-.4*q*t
    z=.05+.14*a+.38*t+.21*(1-(2*t-1)**2)+.15*sin(pi*q)+s*.09
    return (x,y,z)
   sheet(flap,[blush,paper,parchment][a],32,28)
   line([flap(.03,t/50) for t in range(51)],.009,gold)
   line([flap(t/50,.986) for t in range(51)],.009,gold)
 # Collar and ribbon tails
 for s in (-1,1):
  def tail(t,q):
   return (s*(.24+1.25*t+.22*sin(7*t)), -1.74-.99*t+.29*(q-.5)+.15*abs(q-.5),.88+.4*sin(5*t)+q*.05)
  sheet(tail,ribbon,45,8)
  for i in (.07,.93):line([tail(t/50,i) for t in range(51)],.008,gold)
  def loop(t,q):
   a=t*tau
   return (s*(.63-.56*cos(a)), -1.8+.22*sin(a)+.17*(1-cos(a))+.21*(q-.5),1.10-.22*sin(a)+.14*(q-.5)*cos(a)+.07*sin(pi*q))
  sheet(loop,ribbon,68,14)
  for i in (.065,.935):line([loop(t/72,i) for t in range(73)],.008,pearl)
 # signature red wax medallion
 for r,z,h,m in [(.303,1.41,.09,gold),(.296,1.47,.091,wax)]:
  o=drum(r,z,h,m,.03);o.location.y=-1.78
 for r,m in [(.258,gold),(.242,wax)]:
  line([(r*cos(tau*i/96),-1.78+r*sin(tau*i/96),1.517) for i in range(97)],.009,m)
 # Engraved custom monogram, drawn as strokes
 line([(-.117,-1.691,1.525),(-.103,-1.649,1.525),(.112,-1.649,1.525),(-.102,-1.911,1.525),(.108,-1.911,1.525),(.121,-1.862,1.525)],.015,pearl)
 line([(-.092,-1.78,1.525),(.087,-1.78,1.525)],.007,gold)
if kind in ('buds','florets'):flowers();render()
if kind=='sleeve':wrap();render()
