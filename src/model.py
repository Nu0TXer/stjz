"""Shanshangjian | Hand-built architectural study. Coordinates are illustrative, Y up."""
import random, struct, json, math, sys
from pathlib import Path
from math import sin,cos,sqrt,pi,atan2,hypot
from contextlib import contextmanager
from functools import lru_cache
import sports
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.basePen import BasePen
random.seed(4150)
R=random.uniform
C=random.choice
D=pi*2
root=Path(__file__).resolve().parents[1]
def cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def unit(v):
 l=sqrt(sum(i*i for i in v)) or 1
 return tuple(i/l for i in v)
@lru_cache(None)
def rgb(c):return bytes.fromhex(c.lstrip('#'))
def tint(c,t):
 return '#'+''.join('%02x'%min(255,max(0,int(x*t))) for x in rgb(c))
class Model:
 def __init__(self):
  self.groups={};self.group('01 - Terrain');self.frame=(0,0,0,1,0);self.role=0
 def group(self,name):
  self.items=self.groups.setdefault(name,[])
  self.role=0
 def pos(self,p):
  x,y,z,c,s=self.frame
  return (x+c*p[0]+s*p[2],y+p[1],z-s*p[0]+c*p[2])
 @contextmanager
 def at(self,x=0,y=0,z=0,ang=0):
  old=self.frame
  l=old[3];k=old[4]
  self.frame=(*self.pos((x,y,z)),l*cos(ang)-k*sin(ang),k*cos(ang)+l*sin(ang))
  yield
  self.frame=old
 @contextmanager
 def scaled(self,width,height,depth):
  """Resize one subassembly in the local frame, including nested beams."""
  items=self.items
  start=len(items)
  X,Y,Z,c,s=self.frame
  def resize(v):
   dx,y,dz=v[0]-X,v[1]-Y,v[2]-Z
   x=(dx*c-dz*s)*width
   z=(dx*s+dz*c)*depth
   return (X+c*x+s*z,Y+y*height,Z-s*x+c*z)
  yield
  assert self.items is items
  for i in range(start,len(items)):
   a,b,d,col=items[i]
   items[i]=(resize(a),resize(b),resize(d),col)
 def tri(self,a,b,c,col):
  self.items.append((self.pos(a),self.pos(b),self.pos(c),col))
 def quad(self,a,b,c,d,col):
  self.tri(a,b,c,col);self.tri(a,c,d,col)
 def box(self,x,y,z,w,h,d,col):
  a,b=x-w/2,x+w/2;c,e=z-d/2,z+d/2
  f,g=y-h/2,y+h/2
  self.quad((a,f,e),(b,f,e),(b,g,e),(a,g,e),col)
  self.quad((a,f,c),(a,g,c),(b,g,c),(b,f,c),col)
  self.quad((a,g,c),(a,g,e),(b,g,e),(b,g,c),col)
  self.quad((a,f,c),(b,f,c),(b,f,e),(a,f,e),col)
  self.quad((a,f,c),(a,f,e),(a,g,e),(a,g,c),col)
  self.quad((b,f,c),(b,g,c),(b,g,e),(b,f,e),col)
 def beam(self,a,b,r,col,n=6,r2=None):
  if r2 is None:r2=r
  u=unit([y-x for x,y in zip(a,b)])
  v=unit(cross(u,(1,0,0) if abs(u[0])<.9 else (0,1,0)));w=cross(u,v)
  def edge(p,r,i):return tuple(p[j]+r*(v[j]*cos(D*i/n)+w[j]*sin(D*i/n)) for j in range(3))
  for i in range(n):
   aa,ab=edge(a,r,i),edge(a,r,i+1)
   ba,bb=edge(b,r2,i),edge(b,r2,i+1)
   self.quad(aa,ab,bb,ba,col)
   if i>0 and i<n-1:self.tri(edge(a,r,0),ab,aa,col);self.tri(edge(b,r2,0),ba,bb,col)
 def dump(self):
  data=bytearray();meshes=[];views=[];acc=[];nodes=[]
  def add(a,typ,attrib,norm=False):
   raw=a.tobytes()
   views.append(dict(buffer=0,byteLength=len(raw),byteOffset=len(data),target=34962))
   data.extend(raw)
   z=dict(bufferView=len(views)-1,componentType=typ,count=len(a),type=attrib)
   if norm:z['normalized']=True
   else:z.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
   acc.append(z);return len(acc)-1
  kept=0
  for name,faces in self.groups.items():
   if not faces:continue
   v=np.asarray([t[:3] for t in faces],dtype='<f4').reshape(-1,3)
   v-=(320,0,185);v/=4.8
   co=np.asarray([list(rgb(f[-1])) for f in faces],dtype=float)/255
   co=np.where(co<.04045,co/12.92,((co+.055)/1.055)**2.4)
   co=np.hstack([np.round(co*255),np.ones((len(co),1))*255]).astype('u1').repeat(3,axis=0)
   # The poles of the two spheres and the end points of the glyphs can
   # yield zero-area triangles after packing the coordinates into float32.
   t=v.reshape(-1,3,3)
   area=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)
   mask=np.repeat(area>1e-8,3)
   v,co=v[mask],co[mask]
   kept+=int(mask.sum())//3
   nodes.append(dict(name=name,mesh=len(meshes)))
   meshes.append(dict(name=name,primitives=[dict(attributes=dict(POSITION=add(v,5126,'VEC3'),COLOR_0=add(co,5121,'VEC4',True)),material=0)]))
   print(name,len(v)//3)
  g=dict(asset=dict(version='2.0',generator='STJZ / Queshi, relative layout study 04'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,accessors=acc,bufferViews=views,buffers=[dict(byteLength=len(data))],materials=[dict(name='Porcelain and jade',doubleSided=True,pbrMetallicRoughness=dict(roughnessFactor=.87,metallicFactor=0))])
  meta=json.dumps(g,separators=(',',':')).encode()
  meta+=b' '*(-len(meta)%4)
  payload=struct.pack('<4sII',b'glTF',2,28+len(meta)+len(data))+struct.pack('<I4s',len(meta),b'JSON')+meta+struct.pack('<I4s',len(data),b'BIN\0')+data
  (root/'stjz.glb').write_bytes(payload)
  print('triangles',kept,'bytes',len(payload))
m=Model();b=m.box;q=m.quad;tri=m.tri;ln=m.beam
white='#fff3d6';ivory='#f2e8ce';cream='#efdfbd';teal='#275963';rail='#fdf6db';ink='#455965';tile='#bc5740'
def disc(x,y,z,rx,rz,color,n=32):
 for i in range(n):
  u,v=D*i/n,D*(i+1)/n
  tri((x,y,z),(x+rx*sin(u),y,z+rz*cos(u)),(x+rx*sin(v),y,z+rz*cos(v)),color)
def blob(x,y,z,rx,ry,rz,col,n=7,rough=.13,shade=.8):
 a=R(0,6)
 def ring(h,r,offset):
  pts=[]
  for i in range(n):
   u=a+D*(i+offset)/n;f=R(1-rough,1+rough)
   pts.append((x+r*rx*f*cos(u),y+ry*(h+R(-rough,rough)),z+r*rz*f*sin(u)))
  return pts
 lo=ring(-.32,1,0);hi=ring(.49,.81,.43)
 for i in range(n):
  tri((x,y+ry,z),hi[i],hi[i-1],tint(col,R(.96,1.09)))
  tri(hi[i-1],hi[i],lo[i],tint(col,R(.9,1)))
  tri(hi[i],lo[(i+1)%n],lo[i],tint(col,R(shade,.95)))
  tri((x,y-ry,z),lo[i-1],lo[i],tint(col,shade))
def curve(x,z,rx,rz,p=2.75,dis=0,n=64):
 def f(t):return math.copysign(abs(t)**(2/p),t)
 return [(x+rx*f(cos(i*D/n))*R(1-dis,1+dis),z+rz*f(sin(i*D/n))*R(1-dis,1+dis)) for i in range(n)]
def terrace(x,z,rx,rz,top,base,ground,side,p=3.6,dis=.015,skirt=.05):
 rim=curve(x,z,rx,rz,p,dis)
 for i in range(len(rim)):
  xx,zz=rim[i];xx2,zz2=rim[i-1];a=(xx,top,zz);e=(xx2,top,zz2)
  f=(x+(xx-x)*(1+skirt),base,z+(zz-z)*(1+skirt))
  g=(x+(xx2-x)*(1+skirt),base,z+(zz2-z)*(1+skirt))
  tri((x,top,z),a,e,ground)
  tri((x,base,z),g,f,side)
  q(e,a,f,g,tint(side,R(.9,1.07)))
def line(points,r,color,n=5):
 for a,e in zip(points,points[1:]):ln(a,e,r,color,n)
def edge(a,e,height=1,col=rail):
 x,y,z=a;dx,dy,dz=[bb-aa for aa,bb in zip(a,e)];sz=math.ceil(hypot(dx,dz)/5.3)
 for k in range(sz+1):
  t=k/sz;b(x+t*dx,y+t*dy+height/2,z+t*dz,.36,height,.36,col)
 for v in (.38,1):
  ln((x,y+v*height,z),(x+dx,y+dy+v*height,z+dz),.16,col,n=4)
def roof(x,y,z,w,d,h,col=tile):
 k=min(w*.32,d*.38)
 A=(x-w/2,y,z+d/2);B=(x+w/2,y,z+d/2);E=(x-w/2,y,z-d/2);F=(x+w/2,y,z-d/2)
 L=(x-w/2+k,y+h,z);U=(x+w/2-k,y+h,z)
 q(A,B,U,L,col);q(F,E,L,U,tint(col,1.06));tri(A,L,E,tint(col,1.04));tri(B,F,U,tint(col,.9))
 b(x,y-.08,z,w,.16,d,tint(col,.78))
 for st,en in [(A,L),(B,U),(E,L),(F,U),(L,U)]:ln(st,en,.11,tint(col,1.16),5)
 for n in range(-int((w-2*k)*1.15),int((w-2*k)*1.15)+1):
  for sign in (-1,1):ln((x+n/2.3,y,z+sign*d*.5),(x+n/2.3,y+h,z),.026,tint(col,1.13),3)
# Mesh letter outlines, computed from an OFL CJK typeface, with scanline trapezoids.
class Outline(BasePen):
 def __init__(self,gs):super().__init__(gs);self.paths=[]
 def _moveTo(self,p):self.paths.append([p])
 def _lineTo(self,p):self.paths[-1].append(p)
 def _curveToOne(self,b,c,d):
  a=self.paths[-1][-1]
  for i in range(1,5):
   t=i/4;u=1-t
   self._lineTo(tuple(a[k]*u**3+3*b[k]*u*u*t+3*c[k]*u*t*t+d[k]*t**3 for k in (0,1)))
 def _closePath(self):pass
fontpath=Path(sys.argv[1]) if len(sys.argv)>1 else Path('C:/Windows/Fonts/NotoSerifSC-VF.ttf')
def letters(text,x,y,z,h,col,step=1.11):
 ft=TTFont(fontpath,fontNumber=2 if fontpath.suffix.lower()=='.ttc' else -1)
 gs=ft.getGlyphSet(location={'wght':700} if 'fvar' in ft else None)
 cmap=ft.getBestCmap()
 assert ft['head'].unitsPerEm==1000 and all(ord(c) in cmap for c in text),'Use Noto Serif SC with 1000 UPM'
 for k,ch in enumerate(text):
  pen=Outline(gs);gs[cmap[ord(ch)]].draw(pen);edges=[]
  for path in pen.paths:
   for a,c in zip(path,path[1:]+[path[0]]):
    if a[1]!=c[1]:edges.append((a,c))
  def pairs(Y):
   cuts=[]
   for (u,v),(r,s) in edges:
    if min(v,s)<=Y<max(v,s):cuts.append(u+(r-u)*(Y-v)/(s-v))
   cuts.sort();return cuts
  px=x+(k-(len(text)-1)*.5)*h*step
  def pt(X,Y):return px+(X-500)*h/1000,y+(Y-378)*h/1000,z
  for dy in range(-96,902,9):
   a=pairs(dy+.1);c=pairs(dy+8.9)
   if len(a)!=len(c):a=c=pairs(dy+4.5)
   for j in range(0,len(a)-1,2):q(pt(a[j],dy),pt(a[j+1],dy),pt(c[j+1],dy+9),pt(c[j],dy+9),col)
 ft.close()
def tree(x,y,z,h):
 # Keep canopies clear of both curves of the track in plan view.
 xx,_,zz=m.pos((x,y,z))
 u=(xx-zz-276)/sqrt(2);v=(xx+zz-770)/sqrt(2)
 j=u-max(-56.43,min(56.43,u));dist=hypot(j,v)
 clearance=57.5+.58*h
 if 0<dist<clearance:
  shift=(clearance-dist)/dist
  dx=(j+v)*shift/sqrt(2);dz=(v-j)*shift/sqrt(2)
  _,_,_,co,si=m.frame
  x+=co*dx-si*dz;z+=si*dx+co*dz
 c=C(['#43864b','#65a658','#619952','#599458','#80a942','#3e8650','#56954d','#87af4e','#47895b'])
 r=h*R(.31,.47)
 ln((x,y-.42,z),(x+.4,y+h*.7,z-.31),h*.047,'#755d40',5,r2=h*.02)
 blob(x,y+h*.71,z,r,h*.38,r*.92,c,6,.147,.69)
 if h>17:
  for j in (-1,1):
   blob(x+r*.58*j,y+h*R(.49,.73),z+R(-.38,.38)*r,r*.68,r*R(.66,.84),r*.67,tint(c,R(.88,1.09)),5,.16,.66)
def palm(x,y,z,h):
 ln((x,y,z),(x+h*.035,y+h,z),h*.034,'#98744b',7,r2=h*.018)
 x+=h*.035
 for i in range(14):
  a=D*i/14;l=R(.32,.59)*h;dx=l*cos(a);dz=l*sin(a)
  start=(x,y+h,z);peak=(x+dx*.62,y+h+l*.214,z+dz*.62);end=(x+dx,y+h-l*R(-.06,.51),z+dz)
  for k in [-1,1]:
   p=(peak[0]+k*.13*dz,peak[1]-.13*l,peak[2]-k*.13*dx)
   tri(start,peak,p,C(['#609951','#8db551','#659c35']))
   tri(peak,end,p,C(['#38804c','#549449','#7aa741']))
   for j in range(1,4):
    t=j/5
    def mid(t):return tuple(peak[s]*(1-t)+end[s]*t for s in range(3))
    u,v,w=mid(t)
    tri(mid(t-.12),mid(t+.14),(u+k*.105*dz,v-.25*l,w-k*.105*dx),C(['#68933e','#557e51','#789842']))
# The map underneath the drawing uses the 640 by 369 page from the 2017 photo set.
# +X right, +Z down on that page. Height +Y is inferred. Metres are not implied.
import courts,academy
sky='#ede5cc';rock='#a69984';grass='#8eb361';jade='#518764';pave='#e3d6b9'
def plate(poly,y,lo,body,wall):
 # Ear-clipped flat contour. Keep corners along the stream and hill terraces.
 def orient(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 if sum(orient((0,0),p,poly[i-1]) for i,p in enumerate(poly))>0:poly=poly[::-1]
 pts=list(poly)
 def v(pt,t=y):return (pt[0],t,pt[1])
 for i,p in enumerate(pts):
  a=pts[i-1];q(v(a),v(p),v(p,lo),v(a,lo),tint(wall,R(.94,1.03)))
 while len(pts)>2:
  for i,a in enumerate(pts):
   c=pts[i-2];d=pts[i-1]
   if orient(c,d,a)<=0:continue
   if any(min(orient(c,d,p),orient(d,a,p),orient(a,c,p))>=0 for p in pts if p not in [c,d,a]):continue
   tri(v(c),v(a),v(d),body);tri(v(c,lo),v(d,lo),v(a,lo),wall);pts.pop(i-1);break
  else:raise ValueError(pts)
def way(points,w,y,col=pave):
 for (x,z),(x1,z1) in zip(points,points[1:]):
  with m.at((x+x1)/2,y,(z+z1)/2,atan2(z-z1,x1-x)):
   b(0,0,0,hypot(x1-x,z1-z)+.02,.17,w,col)
 for x,z in points:disc(x,y+.097,z,w/2,w/2,col,14)
def steps(x,z,y,X,Z,Y,w,rail=True):
 n=round(max(hypot(X-x,Z-z)/1.14,(Y-y)/.63,2));rise=Y-y;L=hypot(X-x,Z-z)
 with m.at(x,y,z,atan2(x-X,z-Z)):
  for i in range(n):b(0,(i+1)*rise/n/2,-(i+.5)*L/n,w,(i+1)*rise/n+.08,L/n+.035,[ivory,'#e3d1af'][i%2])
  if rail:
   for s in (-1,1):
    a=s*(w/2-.27)
    edge((a,rise/n,0),(a,rise,-L),1.5)
    ln((a,.15,0),(a,rise,-L),.54,'#b7b3a5',4)
def strip(x,y,z,w,d,col):b(x,y+.05,z,w,.1,d,col)
# Cutaway through the hills. The creek is recessed into the model and only runs
# along the lower diagonal, not around the school.
outline=[(13,122),(40,55),(97,16),(159,-3),(241,7),(301,9),(378,-8),(416,-2),(460,44),(496,107),(544,113),(587,130),(632,170),(647,225),(633,281),(580,330),(530,363),(461,379),(394,366),(330,351),(270,359),(198,345),(132,351),(66,328),(37,287),(40,244),(63,211),(29,180)]
plate(outline,-1,-15,'#a0b675','#ccba94')
plate([(320+(x-320)*.992,185+(z-185)*.985)for x,z in outline],1.45,-1.01,'#8bad5d','#838e66')
plate([(29,119),(112,28),(221,25),(395,12),(473,114),(484,136),(332,290),(294,305),(244,345),(95,327),(49,283),(83,210)],4,1,'#91b364','#758354')
plate([(53,122),(73,96),(121,42),(218,62),(397,30),(468,138),(380,223),(357,238),(337,254),(298,265),(273,273),(263,266),(261,249),(247,241),(241,239),(240,235),(219,230),(210,228),(130,200),(80,161)],18,3.5,'#8dac5b','#a79e7c')
plate([(88,124),(215,91),(312,76),(395,74),(421,101),(438,119),(384,172),(370,203),(371,222),(350,261),(315,261),(281,270),(246,239),(241,234),(240,232),(226,229),(211,225),(165,201),(123,178)],22,17.6,'#99b760','#a49c83')
plate([(79,121),(79,86),(92,50),(208,36),(240,70),(276,77),(290,126),(271,138),(212,144),(163,145),(130,150),(73,151),(74,125)],33,3.8,'#a9bd70','#95a06a')
plate([(74,90),(104,35),(203,25),(242,85),(270,82),(280,124),(254,136),(221,140),(213,100),(144,97)],38,32.7,grass,'#869159')
plate([(88,71),(109,25),(185,13),(247,50),(232,87),(205,99),(126,95)],42,37.85,grass,'#929968')
plate([(252,48),(313,28),(397,17),(427,47),(375,73),(371,99),(324,105),(296,92),(278,81)],35,3.9,'#a2b969','#738956')
plate([(65,279),(165,220),(215,243),(230,307),(152,335),(84,318)],17,3,'#88b261','#9d9b73')
# Track footprint. A half-turn puts the small grandstand on the outer bank.
with m.at(523,2.75,247,pi/4):
 terrace(0,0,126,70,0,-1.38,'#8fb96d','#9c916b',3.6,.005,.002)
 terrace(0,0,120,63,.35,-.03,'#e5d1ab','#b5aa8f',3.02,0,.005)
 for s in (-1,1):
  for j in range(5):tree(120*s,0,(j-2)*10,R(7,10))
# Creek and its two ponds
water='#41968d'
plate([(348,310),(343,301),(361,277),(407,234),(452,195),(476,179),(484,184),(482,197),(435,243),(396,286),(360,314)],1.96,1.22,water,'#7c9975')
plate([(246,350),(266,326),(284,315),(312,314),(326,323),(326,337),(310,346),(278,352)],2.08,1.49,water,jade)
plate([(453,183),(470,165),(481,151),(511,140),(524,142),(510,162),(488,184),(475,188)],2.04,1.38,water,jade)
for i in range(52):
 t=R(.1,.94);strip(350+130*t+R(-5,5),2.1,305-122*t+R(-5,5),R(1.6,6),.27,'#84c2b1')
way([(238,341),(267,325),(300,304),(325,300),(352,275),(393,233),(427,199),(483,145)],13,4.27,'#9d9f94')
way([(238,341),(267,325),(300,304),(325,300),(352,275),(393,233),(427,199),(483,145)],10.5,4.52,'#8a9291')
way([(234,304),(265,279),(290,271),(314,271)],5,4.18)
m.group('02 - Running track')
sport=Model();sports.build(sport)
with m.at(523,3.11,247,pi+pi/4):
 def sv(p):return(p[0]*5.22,p[1]*4,(p[2]-1.18)*5.22)
 for a,c,d,col in sport.items:tri(sv(a),sv(c),sv(d),col)
academy.build(m)
courts.build(m)
# Lower apron attached to the auditorium, separate from the sea terrace.
m.group('05 - Auditorium')
b(383,21.54,214,31,1.15,13,'#c5b9a5')
b(383,22.19,214,31.1,.19,13.1,'#dccba9')
for x in range(369,397,7):
 b(x,13,218,1.4,17,1.4,'#b6b19c')
edge((368,22.3,220),(389,22.3,220),1.58,'#84928c')
edge((398,22.3,220),(398,22.3,208),1.58,'#84928c')
m.group('08 - Library')
# convex arc toward the square; shorter rear with cyan glass porch toward the gate
def band(pts,y,h,col):
 for i,(u,v) in enumerate(pts[:-1]):
  x,z=pts[i+1];q((u,y,v),(x,y,z),(x,y+h,z),(u,y+h,v),col if type(col)==str else col[i%len(col)])
def library():
 with m.at(286,22,234,.245):
  def arc(offset):return [(sin(t)*(65+offset),49.5-cos(t)*(65+offset)) for t in (-.611+i*1.222/24 for i in range(25))]
  def shape(of):return arc(of)+[(21+of,19+of),(-20-of,19+of)]
  plate(shape(1.1),.51,-.2,'#e7d5b3','#968870')
  plate(shape(0),23,.45,'#d9dddd','#e9e0cf')
  for j in range(4):
   y=5.48*j
   band(arc(.2),y+1.34,3.56,['#36565B','#48646C','#354F59'])
   # Horizontal blades on the court elevation, visible at the 2026 festival.
   if j in (0,1):
    for off in (3.91,4.38,4.85):
     pts=arc(1.11)
     for (u,v),(x1,z1) in zip(pts,pts[1:]):
      with m.at((u+x1)/2,y+off,(v+z1)/2,atan2(v-z1,x1-u)):
       b(0,0,0,hypot(x1-u,z1-v)+.04,.125,.76,'#B6BFC1')
   band(arc(.28),y+3.71,.12,'#b2cbc6')
   band(arc(.31),y+1.34,.14,'#e3e0cd')
   band(arc(.36),y+4.85,.19,'#e1decc')
   for (x,z),(X,Z) in zip(arc(.45),arc(.45)[1:]):
    b((x+X)/2, y+3.09,(z+Z)/2,.115,3.58,.115,'#b5c5c0')
   for i,(x,z) in enumerate(arc(.63)):
    with m.at(x,y,z,.611-i*1.222/24):
     b(0,2.78,0,.86 if i%3==0 else .18,5.56,.64,white)
   b(0,y+.42,19.2,42,.83,1,ivory)
   for side in (-1,1):
    for k in range(3):b(side*(12.9+k*3.43),y+2.98,19.2,2.2,3,.19,teal)
    # Lay out the returns along the actual two trapezoid edges.
    A,B=arc(0)[-1];dx,dz=(21 if side>0 else 20)-A,19-B
    length=hypot(dx,dz)
    with m.at(side*(A+dx*.5),y,(19+B)*.5,side*atan2(dz,-dx)):
     for k in range(-2,3):
      b(k*length/5,3.08,.19,3.88,3,.39,'#407480')
      b(k*length/5,3.6,.41,3.88,.14,.1,white)
      b(k*length/5,3.08,.41,.135,3,.1,ivory)
   plate(shape(.95),y+1.26,y+.28,white,ivory)
  for side in (-1,1):
   b(36.45*side,13,-2.6,1.65,26,7.3,ivory)
   for u in (-1,1):ln((side*(20.9+u*2.1),0,20.25),(side*(17.13+u*2.1),23,20.25),.7,'#edece6',4)
  plate(shape(.53),23.83,22.2,'#d2cfbe',white)
  band(arc(.35),23.76,.97,'#f7ecd9')
  b(0,24.3,15.9,41.4,1.1,1.2,white)
  b(-1,24.8,5,28,2.02,11,ivory);b(-1,25.83,5,28.4,.45,11.5,'#c0c4bb')
  for i in range(-3,4):b(i*3.32,26.51,5,2.9,1,5.6,'#95a8a6')
  # Bow canopy with transparent-looking faceted turquoise panels
  def top(i,r,y):
   a=-1.38+i*2.76/16
   return (sin(a)*r,y,17.8+cos(a)*r*.72)
  for i in range(16):
   a,c,e,f=top(i,11.4,10),top(i+1,11.4,10),top(i+1,7.8,15.1),top(i,7.8,15.1)
   q(a,c,e,f,['#399e9c','#45b6ae'][i%2])
   tri((0,15.1,17),e,f,'#5caba9')
   for p1,p2 in [(a,f),(a,c),(e,f)]:ln(p1,p2,.16,'#d3e3ce',4)
  for r,y0 in [(11.65,9.85),(11.71,10.85),(11.75,11.38)]:
   line([top(i,r,y0) for i in range(17)],.16,white,4)
  for i in range(17):ln(top(i,11.65,9.84),top(i,11.75,11.37),.119,rail,4)
  for i in range(-2,3):
   b(i*3.15,18.8,19.15,2.9,3.5,.38,'#547885')
   b(i*3.15,18.98,19.38,2.95,.15,.12,white)
  b(12.4,15.5,19.93,3.71,11.5,.42,'#eee8da')
  for j,c in enumerate('图书馆'):letters(c,12.4,19-j*3.17,20.23,2.97,'#253941')
  b(0,4.89,19.37,17,9.9,.44,'#2d6268')
  for i in [-8,-4,0,4,8]:b(i,4.9,20,.65,10,.72,white)
  for i in range(5):b(0,.23*i+.13,24.15-i*.98,25-i,.25,8.8-i,ivory)
  for sign in (-1,1):
   with m.at(18.4*sign,0,-13.55,.28*sign):
    steps(0,-8,.1,0,0,6.31,5.8)
    b(0,5.92,.31,6,.67,2.8,'#bcbdb7')
library()
m.group('09 - Square and Sun and Moon')
plate([(212,151),(298,147),(305,150),(303,199),(269,204),(238,220),(209,210)],22.17,21.9,'#e5d8bc','#cebea4')
for i in range(9):strip(253,22.2,156+i*5,83,.26,'#cdbfa7')
for i in range(14):strip(216+i*6,22.23,175,.22,44,'#d3c4a9')
# Sun and Moon sculptural pair
with m.at(276,22.25,201,.17):
 for j in (-1,1):
  for n in range(19):
   b(n-9,.55,j*4.32,.095,1,.1,'#526058')
  b(0,.76,j*4.32,18,.13,.13,'#526058')
 b(0,.45,0,16,.89,5.8,'#7d7a6c');b(0,1,0,15,.43,5.1,'#b09e81')
 def sphere(x,y,z,r,half):
  def p(a,t):
   u,v,d=cos(t)*cos(a),sin(t),cos(t)*sin(a)
   if half:u,v=u*.65-v*.76,v*.65+u*.76
   return (x+r*u,y+r*v,z+r*d)
  for i in range(18):
   a,t=i*D/18,(i+1)*D/18
   for k in range(-5,0 if half else 5):
    l,h=k*pi/10,(k+1)*pi/10
    col=['#466363','#617877','#849289','#535e59','#53696a','#adcac8','#dae8e8','#fffbea','#c7dae0','#cde8da'][k+5]
    q(p(a,l),p(t,l),p(t,h),p(a,h),tint(col,1-.13*cos(2*a)))
   if half:tri((x,y,z),p(t,0),p(a,0),'#e3e8de')
 sphere(3.6,4.38,0,3.2,False);sphere(-4.29,3.26,0,2.12,True)
way([(222,208),(248,204),(270,201)],4,22.1)
way([(296,203),(359,200),(362,149),(379,146),(397,133)],7,22.14)
way([(352,261),(358,233),(362,215),(386,215)],6,22.14)
way([(353,249),(342,252),(328,254),(312,258),(303,258)],6,22.11)
way([(222,148),(278,145),(298,145),(313,144)],6,22.12)
steps(255,154,22.3,255,134,38.1,15)
way([(255,137),(255,124)],12,38.04)
steps(201,145,22.2,201,131,33,9)
steps(286,116,22,285,88,35.21,7)
steps(314,118,22.25,314,100.4,35.1,6)
# The stair shared by the hall and third block drops to the lower path.
# A lower stair on the square side leads to the upper games terrace.
plate([(298,142),(319,135),(330,135),(331,143),(342,144),(342,154),
       (298,154)],29.34,21.93,'#C9BFB0','#A99F91')
steps(289,149,22.27,299,149,29.48,4.67)
steps(326,130,22.2,326,137,29.45,5.1)
steps(317,203,22.16,317,193,29.42,8.1)
way([(299,149),(313,149),(335,149)],3.3,29.48)
steps(230,83,38,224,75,42,4)
# School blocks. Most window counts, offsets and floor heights are inferred.
def block(x,z,y,w,d,n,ang=0,crown='#dbb065',body=ivory,wrap=True):
 with m.at(x,y,z,ang):
  h=5.15;H=h*n
  b(0,H*.5,0,w,H,d,body)
  for s in (-1,1):
   for j in range(n):
    a=j*h
    b(0,a+2.74,s*(d/2+.08),w-1.55,2.84,.35,C(['#326976','#4e7c83','#38616f']))
    b(0,a+.12,s*d*.5,w+.8,.43,1.2,white)
    if wrap and s==1:
     b(0,a+.99,d/2+1.36,w,1.55,.35,'#e7dbc3')
     b(0,a+.1,d/2+.67,w+.42,.45,1.7,white)
    if d>6.5:b(s*w/2,a+2.9,0,.29,2.2,d*.57,'#466c76')
   bars=max(2,int(w/4))
   for k in range(bars+1):
    xx=-w/2+.63+k*(w-1.26)/bars
    b(xx,H*.5,s*(d/2+.24),.55,H,.47,white)
    if wrap and s==1 and k%2==0:b(xx,H*.5,d/2+1.36,.52,H,.55,ivory)
   b(s*(w/2-.56),H*.5,d/2,1.09,H,1.25,white)
  b(0,H+.45,0,w+.95,.86,d+1.85,crown)
  b(0,H+.97,0,w-.65,.24,d+.08,'#bdc7c0')
  b(-w*.23,H+1.83,0,5.67,1.9,d*.68,white)
  b(-w*.23,H+2.91,0,6.04,.4,d*.74,crown)
import upper
upper.build(m,block,tree,steps,letters)
m.group('17 - Surrounding buildings')
# Two older courts on the west terrace
for zz in (113,134):
 strip(125,33.06,zz,33,19,'#cc7751');strip(125,33.16,zz,29,16,'#61a493')
 for x in (-14,0,14):strip(125+x,33.24,zz,.31,15,ivory)
 for z in (-7.5,7.5):strip(125,33.24,zz+z,28,.32,ivory)
 for k in range(18):
  a=k*D/18;t=(k+1)*D/18
  ln((125+cos(a)*2,33.36,zz+sin(a)*2),(125+cos(t)*2,33.36,zz+sin(t)*2),.106,white,3)
m.group('12 - Main gate')
# Stone lettering on the grassy side of the entry and the broad stair
steps(335,285,4.4,335,261,22.19,21,False)
for x in (324.4,345.6):
 ln((x,5.47,285),(x,22.77,261),.76,'#c4bbaa',4)
 for z,y in ((284.9,5.32),(261.2,22.76)):
  b(x,y,z,1.25,1.9,1.24,'#b6a78f')
  blob(x,y+1.49,z,.89,.94,.89,'#E1C99D',9,.012)
way([(334,283),(334,291),(326,296)],15,4.32)
terrace(304,284,21,10,6.64,4,'#9ab859','#7b914c',2.65,.007,.02)
def stone(x,y,z):
 p=[(-10.6,0),(-10.3,2.7),(-8.64,5.89),(-6.24,7.33),(-1.6,8.02),(3.2,8.19),(7.6,7.89),(9.8,6.31),(10.4,4.12),(10.75,1.36),(10,0)]
 for i,(a,h) in enumerate(p):
  c,d=p[i-1]
  f,g=(x+a,h+y,z),(x+c,d+y,z)
  tri((x,y+3.7,z+.16),f,g,C(['#726566','#675b59','#7b6e65']))
  q(f,(x+.8*a,h*.86+y,z-6),(x+.8*c,d*.86+y,z-6),g,'#594b47')
  tri((x,y+3,z-6),(x+.8*a,h*.86+y,z-6),(x+.8*c,d*.86+y,z-6),'#a29482')
 letters('广东金中',x,y+4.37,z+.235,3.15,'#E4BB76',1.16)
stone(297.5,6.51,288.2)
blob(311.9,7.9,282,5.2,3.9,4.3,'#837367',9,.08)
blob(318,7.1,288,6.3,4.7,4.4,'#907e6f',9,.065)
b(318.3,8.52,291.9,6.52,3.32,.48,'#3c4243')
for i in range(5):b(318.3,7.75+i*.33,292.17,5.4 if i!=4 else 2.4,.07,.09,'#978266')
# Traffic box in front of the broad stairs, seen in the 2026 entrance view.
b(334,4.42,289.2,28,.29,10.3,'#80827c')
for sign in (-1,1):
 b(334,4.69,289.2+sign*4.7,26,.09,.42,'#e6af48')
 for i in range(-2,3):
  with m.at(334+i*4.1,4.69,289.2,sign*.86):b(0,0,0,12.56,.092,.30,'#e6af48')
for x in (315,355):
 for dx in (-2.1,0,1.8):
  ln((x+dx,5,279),(x+.4,19,278.6),1.14,'#6F5A44',7,r2=.78)
 for j in range(8):
  t=j*D/8
  p=(x+11*cos(t),25+3*cos(t*3),277+7*sin(t))
  ln((x,16,279),p,.94,'#66533D',6,r2=.31)
  blob(*p,9.3,7.2,8.9,C(['#326845','#407840','#547D3E','#397048']),8,.12,.62)
 blob(x,32,277,15,8.4,12,'#47743C',9,.14,.66)
for x in [323.1,347]:
 for i in range(8):
  b(x,4.33+1.11*(i+1),283.5-i*3,1.42,2.22*(i+1),3.05,'#A19786')
for x,z in ((286,274),(296,273),(319,273),(350,270),(359,273)):
 blob(x,10,z,7,7,4,'#588442',8,.23)
for x,wd in [(302,40),(354,17)]:
 b(x,7.3,277,wd,4.4,1.3,'#e2dcca')
 for i in range(int(wd/2)+1):
  b(x-wd*.5+i*2,9.65,277,.58,4,1.1,'#a6613e')
 roof(x,11.6,277,wd+2.4,3.2,.98,'#e0a147')
for x,z in [(318,282),(286,282),(298,277),(350,281),(287,269),(352,269),(279,276)]:
 palm(x,4.28,z,R(19,28))
for k in range(32):
 a=k*.1;blob(304+20*cos(a),6.58,284+9.5*sin(a),1.79,1.1,1.25,C(['#75932e','#95ae33','#55842f']),5)
m.group('13 - Green terraces')
# Distinct folded wooded ridges at the rear and on both ends of the terrain
for x,z,rx,ry,rz in [(-37,152,22,22,39),(78,30,25,27,24),(141,27,45,53,22),(195,22,41,48,20),(253,29,43,53,20),(329,20,66,53,24),(385,28,47,61,32),(430,47,27,57,36),(470,90,24,45,30),(494,125,19,41,16),(84,227,29,25,29),(69,261,26,29,34),(182,316,29,34,29),(191,282,17,22,21),(-12,200,23,22,21),(611,306,21,17,18),(626,246,20,23,42),(544,354,21,19,16),(409,360,19,17,16)]:
 blob(x,2,z,rx,ry,rz,C(['#5b9559','#639457','#739f57']),13,.082)
 for i in range(19):
  a=R(0,D);r=R(.14,.96);v=x+r*rx*cos(a);u=z+r*rz*sin(a);h=(1-.69*r)*ry
  blob(v,h,u,R(7,13),R(8,15),R(7,12),C(['#568844','#518951','#6c9d46','#54975a','#6fa250','#829d40','#528357','#397655']),6,.13,.73)
def grove(x,z,X,Z,y,n,lo,hi):
 for i in range(n):tree(R(x,X),y,R(z,Z),R(lo,hi))
for args in [(79,134,96,142,32.7,4,9,12),(114,198,127,204,12,5,9,14),(58,174,63,191,18,3,8,13),(198,198,209,202,22,4,5,7),(58,290,81,318,4,8,11,23),(187,107,205,122,33,6,12,18),(205,104,221,135,33,5,13,19),(234,83,272,88,38,5,13,18),(289,95,302,123,22,4,11,16),(342,57,372,71,35,7,14,21),(416,173,429,179,18,4,11,15),(373,232,382,239,4,3,9,16),(238,210,242,217,22,3,8,10),(322,218,341,225,22,5,8,13),(293,135,306,139,22,3,7,11),(517,125,555,135,1.4,8,9,16),(589,141,615,169,1.39,9,11,23),(371,339,395,346,1.4,7,8,17),(440,357,517,361,1.4,10,7,16)]:
 grove(*args)
for x in [215,230,237,264,275,287,294]:
 tree(x,22,151,R(10,14))
for x in range(217,303,13):
 if x not in (269,282):tree(x,22.07,204,R(9,14))
for z in range(158,204,12):
 tree(363,22,z,R(6,9))
for x,z in [(349,265),(355,252),(377,236),(406,208),(419,196),(449,167),(461,156),(465,152)]:
 tree(x,4,z,R(13,22))
for i in range(4):palm(265+6*i,4,302-i*2,R(12,17))
for x,z in [(224,139),(231,139),(239,139),(266,135),(274,133),(284,135),(351,83),(375,77),(397,169),(401,173)]:
 blob(x,24,z,4,4,3,C(['#7ba651','#668f43','#a6b34c']),6)
for j in range(28):
 a=R(0,D);r=R(5,13);blob(201+r*cos(a),33.14,114+r*sin(a),R(1,3.7),R(1,5),R(1,3.8),C(['#819e5a','#d1ad61','#5f9e37']),5)
for cx,cy,cz in [(396,35,49)]:
 for x in [-3.1,3.1]:
  for z in (-3.1,3.1):b(cx+x,cy+3,cz+z,.61,6,.61,'#b15d43')
 b(cx,cy+.24,cz,9,.55,9,ivory)
 roof(cx,cy+6,cz,10.5,10.5,3.49,'#b45f3e')
for x,z,y in [(221,156,22),(296,157,22),(298,195,22),(218,196,22),(241,218,22),(313,203,22),(349,229,22),(369,211,22),(321,289,4),(348,289,4)]:
 ln((x,y,z),(x,y+7,z),.18,'#40504e',5);b(x,y+7.46,z,.86,1.27,.88,'#ffe394');b(x,y+8.2,z,1.14,.22,1.2,teal)
# Walks, stone paths, hedges and the continuation of the wooded slope
def planting(x,z,X,Z,y,n,r,kind=0):
 for j in range(n):
  t=j/max(n-1,1)
  color=C((['#668e42','#88ae46','#608f48','#72a744'],['#c65242','#b9525b','#cf8144','#d56f55'])[kind])
  blob(x*(1-t)+X*t,y+r*.31,z*(1-t)+Z*t,r,R(.6,1.03)*r,r*.95,color,5)
way([(270,221),(287,216),(300,214),(322,212),(347,209),(355,200)],4.2,22.07)
way([(219,204),(240,212),(250,222),(253,227)],4.8,22.07)
way([(308,202),(301,197),(300,159),(298,145)],3,22.19)
way([(218,138),(216,119),(221,104),(240,90),(265,93)],4.8,38.09)
way([(301,80),(311,78),(331,81),(367,76),(398,55)],4,35.08)
way([(185,203),(157,194),(125,186),(112,164)],3.8,18.07)
way([(92,104),(142,100),(163,100),(187,102),(210,99)],4.1,33.08)
way([(155,243),(176,254),(181,278),(155,303),(144,307)],4.5,17.08)
way([(401,139),(394,151),(393,179),(396,191)],4.9,22.08)
for x in (245,265):
 planting(x,136,x,151,22.4,6,2)
for z in (-1,1):
 for k in range(2):
  xx=221+49*k
  planting(xx,171+z*16,xx+16,171+z*16,22.23,7,1.56)
for x in (219,296):
 for z in (162,180,192):
  b(x,22.77,z,5,1.1,1.36,'#a8794b')
  for j in (-1.9,1.9):b(x+j,22.53,z,.34,1.14,1.4,ink)
for x,z,X,Z in [(246,234,267,257),(327,220,321,236),(339,247,342,232),(323,205,349,205),(298,155,298,193),(348,255,355,232),(388,149,389,151),(398,181,397,160)]:
 planting(x,z,X,Z,22.31,round(hypot(X-x,Z-z)*.35)+1,2.16)
for x,z,X,Z in [(267,297,277,293),(302,278,318,277),(359,262,364,257),(395,217,397,213)]:
 planting(x,z,X,Z,4.15,round(hypot(X-x,Z-z)*.44)+1,1.8,1)
# Bridge apron
with m.at(433,3.38,253,pi/4):
 b(0,-.2,0,13,.6,13,pave)
 b(0,0,4,7,.3,4,pave)
# Small trails, palms and a stone wall by the water
way([(374,319),(387,306),(427,265),(449,239),(475,211),(503,188)],5,2.98)
way([(475,157),(489,149),(500,145),(506,142)],3.5,4.31)
for i in range(16):
 x=356+i*7.6;z=314-i*7.79
 if 424<x<446:continue
 r=R(1.35,2.6);blob(x,2.59,z,r,r*.77,r*1.2,C(['#888c77','#9e937f','#9b9d8d','#b6b192']),6)
 if i%2==0 and x<399:palm(x+7,2.5,z+4,R(14,18))
for i in range(12):
 x=364+i*8.6;z=252.7-i*8.64
 if 385<x<406:continue
 tree(x,4,z,R(11,18))
for i in range(12):
 x=437+10*i;z=354-i*.32
 tree(x,1.44,362 if x>493 else z,R(10,20))
for i in range(3):palm(352+4*i,3.2,325-i*6,R(14,23))
for x,z,xx,zz,y,n,lo,hi in [
 (178,102,202,106,33,5,11,17),(94,82,128,92,38,5,12,16),(170,87,203,94,42,5,14,20),(111,33,166,38,42,6,12,23),
 (115,59,119,72,42,4,11,16),(158,47,159,72,42,5,13,17),(95,125,99,147,33,4,9,12),(114,151,120,152,18,3,10,15),
 (197,174,211,184,22,4,8,13),(209,151,212,178,22,5,7,11),
 (233,94,240,96,38,3,8,14),(265,126,276,128,38,4,9,16),(284,82,314,86,35,6,9,15),
 (255,172,260,178,22,0,4,7),(402,190,409,203,18,4,12,17),
 (243,236,246,241,22,2,8,12),(325,219,330,234,22,3,8,14),(342,251,345,258,22,3,8,14),
 (265,259,267,270,4,3,12,17),
 (65,237,89,293,4,6,12,28),(151,314,175,319,17,6,11,19),(210,321,238,340,4,6,12,19),
 (323,342,342,347,1.39,6,11,15),(334,312,345,334,1.35,7,9,14),(546,130,575,141,1.42,4,13,18),
 (454,101,484,135,4,3,14,24),(474,121,484,141,4,5,12,15),(359,222,367,228,22,2,11,14)]:
 grove(x,z,xx,zz,y,n,lo,hi)
# Narrow stairs on the tree-lined western hillside and two low stone landings.

way([(220,269),(213,258),(190,245),(178,243)],4.8,17.07)

way([(303,151),(297,160),(295,179),(295,192)],2.5,22.14)
m.group('18 - Hillside stairs')
# Independent stone path with iron handrails. No survey fixes these turns.
def climb(x,z,h,X,Z,H):
 length=hypot(x-X,z-Z)
 with m.at(x,h,z,atan2(x-X,z-Z)):
  n=round(length/1.05)
  for i in range(n):
   rise=(H-h)*(i+1)/n
   b(0,rise/2-1.6,-length*(i+.5)/n,8.7,rise+3.2,length/n+.018,C(['#9a9d99','#b0ada7','#a3a7a5']))
   b(0,rise-.08,-length*i/n,8.76,.18,.11,'#D7D5C8')
  for sign in (-1,1):
   u=sign*4.07
   for v in (.85,1.42,2):
    ln((u,v+.43,0),(u,H-h+v,-length),.082,'#253e44',5)
   for j in range(6):
    t=j/5;top=(H-h)*t
    b(u,top+1,-length*t,.17,2.79,.17,'#223c44')
    if (j<2 and h>5) or j==5:continue
    r=R(1.85,3.2)
    blob(sign*(5.38+r),top-.51,-length*t,r,R(2.6,4.4),r*.88,C(['#727B7B','#818784','#989994']),8,.26)
climb(250,288,4.21,250,276,10.57)
b(250,7.25,272,8.77,6.64,8,'#ACAFAD')
climb(250,268,10.57,255,259,13.88)
b(255,8.93,255,10,10,11,'#ACAFAD')
climb(250.5,255,13.88,235.5,255,17.24)
b(231,10.61,255,9,13.26,8.8,'#ACAFAD')
plate([(210,232),(224,236),(235,253),(229,262),(221,274),(211,271)],17.04,3.8,'#8BA462','#937F6B')
way([(231,255),(223,260),(220,269)],5,17.16)
way([(220,269),(217,271)],4.5,17.16)
way([(253,301),(250,293),(250,288)],6,4.17)
for x,z in [(235,282),(228,289),(264,271),(269,263),(184,230),(190,241),(227,246),(245,244)]:
 tree(x,4,z,R(15,24))
for x,z in [(236,280),(239,269),(264,257),(266,266),(241,264)]:
 tree(x,4,z,23)
for a,e in [((246,10.61,276),(246,10.61,268)),((254,10.61,276),(254,10.61,269)),
            ((260,13.95,260),(260,13.95,250)),((260,13.95,250),(251,13.95,250))]:
 edge(a,e,2,'#30464a')
import ridge
ridge.build(m,plate,tree,blob,way,steps)
import context
context.build(m,tree,block,blob,plate,way,steps)
# The granite outcrop under the red walk and the trees above the main
# court are visible in the two school panoramas. Leave the steps open.
m.group('13 - Green terraces')
state=random.getstate()
for x,z,w,h in [(67,126,5,7),(68,133,4,6),(72,137,3,6),(78,151,4.2,7),
                (83,152,3.6,6),(56,139,4,5),(51,158,2.7,4.2)]:
 blob(x,26,z,w,h,w*1.14,C(['#B1A698','#AD9C84','#978E7E']),8,.17)
for x,y,z,h in [(52,18,134,14),(46,18,128,13),(57,18,164,11),(85,33,134,10),
                (303,22,128,14),(309,22,129,10),(322,22,122,11),(331,22,108,8),
                (374,22,140,10),(386,22,145,12),(393,22,136,13),(380,22,121,10),
                (329,29.35,145,11),(362,22,170,11),(344,22,175,8),(359,22,190,9),
                (280,22,152,10),(226,22,162,9),(379,22,133,12),(140,18,187,8)]:
 tree(x,y,z,h)
planting(302,194,311,194,22.45,5,1.74)
planting(324,194,341,194,22.45,9,1.74)
planting(343,172,343,189,22.19,9,1.26)
random.setstate(state)
# Small layered crowns break up the silhouette without changing the seeded layout.
m.group('13 - Green terraces')
for x,z,y,r in [(272,273,4,7),(236,290,4,6),(228,241,4,6),(285,277,6,6),
 (360,277,5,9),(300,268,5,7),(267,257,4,6),(275,250,6,8),(367,248,4,6),
 (371,265,4,7),(308,274,5,6),(225,203,22,5),(240,193,22,4),(293,206,22,5),
 (365,179,22,5),(392,192,22,5),(311,82,32,6),(391,79,25,8),
 (280,149,22,5),(190,217,22,6),(210,201,18,7),(187,197,17,5),(190,154,22,4),
 (242,151,22,5),(183,235,17,5),(375,247,4,7),(260,145,22,5)]:
 tree(x,y,z,2.15*r)
 for j in range(5):
  angle=j*D/5
  blob(x+.69*r*cos(angle),y+r*R(1.03,1.85),z+.69*r*sin(angle),r*.73,r*.71,r*.72,C(['#699844','#5f9a4c','#7c9c45','#438055']),6,.23,.71)
# Pink flowering hedges on the square and by the two stair landings.
for x,z,y in [(245,151,22.8),(264,152,22.8),(280,203,22.3),(315,283,6.7),(285,287,6.7),(351,283,4.4),(355,262,4.5)]:
 for i in range(7):
  blob(x+R(-2,2),y+R(.4,1.1),z+R(-1,1),.82,.82,.83,C(['#d76d58','#f09e67','#ba5250']),5)
m.dump()



