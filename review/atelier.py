# Run with Blender 4.3 -b -t 3 -P atelier.py -- rose (or wish)
import bpy as B, random,sys
from mathutils import Vector, Euler
from math import *
random.seed(923)
u=random.uniform
kind=sys.argv[-1]
B.ops.wm.read_factory_settings(use_empty=True)
s=B.context.scene
s.render.engine='CYCLES';s.cycles.samples=24;s.cycles.use_denoising=False
s.render.resolution_x=s.render.resolution_y=840;s.render.resolution_percentage=100
s.render.film_transparent=True
s.world=B.data.worlds.new('studio');s.world.color=(.32,.27,.25)
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
def point(o,t=(0,0,0)):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(loc,pow,size,col):
 B.ops.object.light_add(type='AREA',location=loc)
 l=B.context.object;point(l);l.data.energy=pow;l.data.shape='DISK';l.data.size=size;l.data.color=col
light((-5,-3,8),1020,5,(1,.86,.76));light((2,4,3),960,3,(1,.7,.42));light((4,-4,2),420,4,(.69,.78,1))
B.ops.object.camera_add(location=(0,-6,9) if kind=='rose' else (4,-9,5))
s.camera=c=B.context.object;point(c);c.data.type='ORTHO';c.data.ortho_scale=6.35 if kind=='rose' else 6.75
def mat(col,metal=0,rough=.38,sheen=0):
 m=B.data.materials.new('satin');m.use_nodes=True
 n=m.node_tree.nodes['Principled BSDF'].inputs
 n['Base Color'].default_value=(*col,1);n['Metallic'].default_value=metal;n['Roughness'].default_value=rough;n['Sheen Weight'].default_value=sheen
 return m
def put(o,m):
 o.data.materials.append(m)
 for f in o.data.polygons:f.use_smooth=True
 return o
def mesh(v,f,m):
 d=B.data.meshes.new('cut');d.from_pydata(v,[],f);o=B.data.objects.new('fold',d);s.collection.objects.link(o);return put(o,m)
def sheet(fn,m,n=32,t=28):
 return mesh([fn(i/n,j/t) for i in range(n+1) for j in range(t+1)],[(i,i+t+1,i+t+2,i+1) for i in range(n*(t+1)) if i%(t+1)<t],m)
def bulb(p,r,m):
 B.ops.mesh.primitive_uv_sphere_add(segments=18,ring_count=10,radius=r,location=p);return put(B.context.object,m)
def line(ps,r,m):
 d=B.data.curves.new('wire','CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=3
 a=d.splines.new('POLY');a.points.add(len(ps)-1)
 for a1,p in zip(a.points,ps):a1.co=(*p,1)
 o=B.data.objects.new('filigree',d);s.collection.objects.link(o);d.materials.append(m)
def box(p,size,m,rad=.03):
 B.ops.mesh.primitive_cube_add(location=p);o=B.context.object;o.dimensions=size;B.ops.object.transform_apply(location=False,scale=True,rotation=False)
 b=o.modifiers.new('soft','BEVEL');b.width=rad;b.segments=5
 o.modifiers.new('edge','WEIGHTED_NORMAL');return put(o,m)
gold=mat((.86,.44,.105),.83,.22);pearl=mat((.98,.79,.5),.38,.21)
if kind=='rose':
 leaves=[mat((.025,.085,.042)),mat((.045,.14,.061)),mat((.077,.16,.088))]
 for k in range(14):
  a=k*2.4;length=u(2.23,3.09);width=u(.25,.61);tilt=u(-.43,.44)
  def leaf(x,y):
   t=.3+x*(length-.3);v=(2*y-1)*width*sin(pi*x)**.8*(1+.045*cos(x*90))
   return (t*cos(a)-v*sin(a),t*sin(a)+v*cos(a),-.57+.3*sin(x*pi)+tilt*x+.45*abs(v)+.12*sin(7*x+a))
  sheet(leaf,random.choice(leaves),75,10);line([leaf(i/30,.5) for i in range(31)],.009,gold)
 for a in (.83,1.06,1.92,3.48,3.74,5.6,5.8):
  for i in range(9):
   b=a+u(-.2,.2);r=u(1.94,2.83);p=(cos(b)*r,sin(b)*r,u(.05,.59))
   line([(0,0,-.6),(1.58*cos(a),1.58*sin(a),.05),p],.009,gold);bulb(p,u(.032,.087),pearl if i%3 else gold)
 for cx,cy,cz,scale,rot,petal in [(0,0,0,1,(-.35,.16,.4),[(.42,.004,.036),(.62,.011,.05),(.82,.048,.09),(.96,.105,.16)])]:
  R=Euler(rot).to_matrix()
  for row,(count,rad,h) in enumerate([(4,.2,1.32),(5,.38,1.26),(5,.59,1.2),(6,.87,1.16),(7,1.14,1.03),(7,1.47,.84),(8,1.74,.57),(8,1.92,.35)]):
   for k in range(count):
    a=2*pi*k/count+row*2.4;A=u(.89,1.15);H=u(-.12,.12)
    def petalpt(x,y):
     w=x*2-1;z=-.55+(h+.55+H)*y**.78-(.39*w*w+.045*sin(13*x+a)+.045*sin(7*x-a))*y**3
     b=a+w*A*(.42+2.35/count)*(.73+.27*y)-.34*y
     d=rad*(.12+.88*sin(y*1.76)**1.36)+(.16+.09*cos(8*x+a)+.04*sin(21*x))*y**7*(row+.4)/7+.155*w*y+.1*cos(w*4)*y
     return R@Vector((d*cos(b),d*sin(b),z))*scale+Vector((cx,cy,cz))
    sheet(petalpt,mat(petal[max(0,min(3,(row+random.randrange(-1,2))//2))],0,.39,.13),42,23)
else:
 blue=mat((.012,.055,.115),.09,.43);velvet=mat((.012,.085,.175),.12,.35)
 box((0,0,-.62),(3.24,3.24,2.16),blue,.065)
 box((0,0,.68),(3.38,3.38,.55),velvet,.055)
 for z,r in [(.435,3.393),(.52,3.391),(-1.58,3.246)]:box((0,0,z),(r,r,.023),gold,.01)
 for k in (0,1):
  for z,r,h in [(-.62,3.26,2.17),(.688,3.405,.569)]:
   box((0,0,z),((.483,r) if k else (r,.483))+(h,),gold,.032)
 for side in [-1,1]:
  for i in range(2):
   def ribbon(t,q):
    a=t*2*pi;w=q-.5
    return (side*((.75-.19*i)*(1-cos(a))+.04*cos(w*7)),side*(.27-.85*i)*(1-cos(a))+.5*w*cos(a*.5),1.09+(.37+.125*i)*(1-cos(a))+.38*sin(a)+.095*w*sin(a*1.5)+.04*sin(q*pi))
   sheet(ribbon,gold,58,16)
   for j in (.04,.96):line([ribbon(k/80,j) for k in range(81)],.011,pearl)
 box((0,0,1.26),(.56,.64,.51),gold,.17)
 for k in range(55):
  x=u(-1.49,1.49);z=u(-1.36,.2)
  if abs(x)<.4:continue
  r=u(.022,.105)
  p=[(x+cos(a*pi/4)*r*(.28 if a%2 else 1),-1.626,z+sin(a*pi/4)*r*(.28 if a%2 else 1.4)) for a in range(8)]
  mesh([(x,-1.66,z)]+p,[(0,j+1,(j+1)%8+1) for j in range(8)],gold)
for layer in ('base','top'):
 for obj in s.objects:
  if obj.type not in ('MESH','CURVE'):continue
  upper=(obj.type=='MESH' and len(obj.data.vertices)==43*24) if kind=='rose' else (obj.type=='CURVE' or len(obj.data.vertices)>80 or obj.location.z>.4)
  obj.visible_camera=(upper==(layer=='top'))
 s.render.filepath='./'+kind+'-'+layer+'.png'
 B.ops.render.render(write_still=True)
