"""海关顶41号 | Hand-built architectural study. Coordinates are illustrative, Y up."""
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
  g=dict(asset=dict(version='2.0',generator='STJZ / Queshi, relative layout study 09',
      copyright='Original model (c) Nu0TXer, CC BY-NC-SA 4.0 https://creativecommons.org/licenses/by-nc-sa/4.0/ | Map data (c) OpenStreetMap contributors, ODbL https://www.openstreetmap.org/copyright | https://github.com/Nu0TXer/stjz/blob/main/CREDITS.md'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,accessors=acc,bufferViews=views,buffers=[dict(byteLength=len(data))],materials=[dict(name='Porcelain and jade',doubleSided=True,pbrMetallicRoughness=dict(roughnessFactor=.87,metallicFactor=0))])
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
def letters(text,x,y,z,h,col,step=1.11,*,emit=q,band=9):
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
  for dy in range(-96,902,band):
   a=pairs(dy+.1);c=pairs(dy+band-.1)
   if len(a)!=len(c):a=c=pairs(dy+band*.5)
   for j in range(0,len(a)-1,2):emit(pt(a[j],dy),pt(a[j+1],dy),pt(c[j+1],dy+band),pt(c[j],dy+band),col)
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
def plate(poly,y,lo,body,wall,*,shade_edges=None):
 # Ear-clipped flat contour. Keep corners along the stream and hill terraces.
 def orient(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 if sum(orient((0,0),p,poly[i-1]) for i,p in enumerate(poly))>0:poly=poly[::-1]
 pts=list(poly)
 def v(pt,t=y):return (pt[0],t,pt[1])
 for i,p in enumerate(pts):
  # Keep distant procedural trees fixed when insetting extra stair corners.
  shade=R(.94,1.03) if shade_edges is None or i<shade_edges else 1
  a=pts[i-1];q(v(a),v(p),v(p,lo),v(a,lo),tint(wall,shade))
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
def steps(x,z,y,X,Z,Y,w,rail=True,*,risers=None,skirt=.54):
 n=risers or round(max(hypot(X-x,Z-z)/1.14,(Y-y)/.63,2));rise=Y-y;L=hypot(X-x,Z-z)
 with m.at(x,y,z,atan2(x-X,z-Z)):
  for i in range(n):b(0,(i+1)*rise/n/2,-(i+.5)*L/n,w,(i+1)*rise/n+.08,L/n+.035,[ivory,'#e3d1af'][i%2])
  if rail:
   for s in (-1,1):
    a=s*(w/2-.27)
    edge((a,rise/n,0),(a,rise,-L),1.5)
    ln((a,.15,0),(a,rise,-L),skirt,'#b7b3a5',4)
def strip(x,y,z,w,d,col):b(x,y+.05,z,w,.1,d,col)
# Cutaway through the hills. The creek is recessed into the model and only runs
# along the lower diagonal, not around the school.
outline=[(13,122),(40,55),(97,16),(159,-3),(241,7),(301,9),(378,-8),(416,-2),(460,44),(496,107),(544,113),(587,130),(632,170),(647,225),(633,281),(580,330),(530,363),(461,379),(394,366),(330,351),(270,359),(198,345),(132,351),(66,328),(37,287),(40,244),(63,211),(29,180)]
plate(outline,-1,-15,'#a0b675','#ccba94')
import garage,trackside
# The garage physically cuts through the grass stratum to the base layer.
shelf=[(320+(x-320)*.992,185+(z-185)*.985)for x,z in outline]
plate(garage.cut(shelf,11),1.45,-1.01,'#8bad5d','#838e66',shade_edges=len(shelf))
plate([(29,119),(112,28),(221,25),(395,12),(473,114),(484,136),(332,290),(294,305),(248,337),(190,331),(97,327),(49,283),(83,210)],4,1,'#91b364','#758354')
# Irregular benches follow the occupied edges instead of burying the
# connecting road. Local support underneath the sloping walks is in relief.
import relief
import upstream
plate([(63,113),(97,51),(253,41),(381,33),(420,64),(430,101),
       (440,114),(457,130),(451,141),(416,174),(399,185),(398,203),
       (382,218),(346,226),(329,241),(324,251),(303,260),(290,265),
       (270,254),(245,230),(211,221),(184,205),(158,198),(126,188),(81,158)],
      18,3.5,'#8da961','#9C957E')
plate([(123,152),(153,107),(263,82),(340,73),(391,51),(418,65),
       (429,92),(407,117),(392,134.6),(395.35,138.1),(398,142),(392,172),(394,211),(376,219),
       (352,216),(331,209),(318,204),(295,201),(269,204),
       (247,216),(241,233),(221,225),(185,210),
       (168,201),(157,189),(137,181)],22,3.7,'#99b760','#9A947E',shade_edges=24)
# The library entrance is lower than the hall forecourt. The library
# stairs on the opposite side climb to the campus square.
plate([(240.9,219.35),(268,202),(318,202),(328,210),(342,220),(339,237),
       (327,244),(322,248),(313,257),(304,265),(294.5,265.5),(281.5,268.65),(277,259),
       (268,252),(249,241)],19.1,3.71,'#92AF64','#9D927D',shade_edges=14)
plate([(85,86),(104,42),(206,41),(236,70),(244,90),(263,111),
       (263,130),(231,137),(226,144),(208,144),(164,146.8),(130,148),
       (111,147),(108,142),(104,131),(99,125),(81,124),(75,116)],
      33,16.7,'#a9bd70','#92955F')
plate([(233,87),(242,81),(279.8,78),(281.24,124.6),(243,131.45)],relief.QIYI_BASE,18.1,grass,'#869159')
plate([(252,48),(313,28),(397,17),(402,40),(383,53),(367,66),(350,78),
       (342,90.2),(316,87.7),(296,92),(278,81)],35,3.9,'#a2b969','#738956')
# Uphill shoulder beneath the road from the dormitories to the dining halls.
plate([(259,126),(279,78),(308,75),(339,69),(356,68),(395,43),(413,43),
       (438,69),(440,93),(407,100),(365,105),(320,108),(287,129)],
      18.04,3.76,'#89A365','#8A9068')
# Track footprint. A half-turn puts the small grandstand on the outer bank.
with m.at(523,2.75,247,pi/4):
 terrace(0,0,126,70,0,-1.38,'#8fb96d','#9c916b',3.6,.005,.002)
 terrace(0,0,120,63,.35,-.03,'#e5d1ab','#b5aa8f',3.02,0,.005)
 for s in (-1,1):
  for j in range(5):
   if s>0:tree(120,0,(j-2)*10,R(7,10))
   else:tree(-110+j*4,.1,37+j*3.9,R(7,10))
# Preserve the seed position of the woods when removing the old overlapping
# channel, 19 contour samples and 52 random strokes. See trackside.promenade.
for _ in range(19+52*4):random.random()
# Lower paths from the September Third steps past the foot of the hillside
# stair to the street below the library. Keep a lowered crossing at each end.
def lower_lane(points,width,base,edges,color='#D1C4AB'):
 relief.lane(m,points,width,color,base=base,curb=False)
 # Trim both granite kerbs to the intersections of the mitred road edges.
 # Intervals are fractions of a segment, listed in increasing station order.
 for side in (-1,1):
  edge=[(x+side*nx*width/2,y-.025,z+side*nz*width/2)
        for x,y,z,nx,nz in relief.cross_sections(points)]
  for i,(a,d) in enumerate(zip(edge,edge[1:])):
   def pt(t):return tuple(v+t*(w-v) for v,w in zip(a,d))
   for start,stop in edges.get((i,side),[(0,1)]):
    ln(pt(start),pt(stop),.098,'#EBE1CA',4)
lower_lane([(229,292,4.32),(231.45,291.21,4.32),(248,280,4.35),
            (266,272.63,4.38),(276.15,271.77,4.48)],4.06,2.41,
           {(0,-1):[],(0,1):[],(1,-1):[(.154,1)],(1,1):[(.135,1)],
            (3,-1):[(0,.434)],(3,1):[(0,.651)]})
m.group('02 - Running track')
sport=Model();sports.build(sport)
with m.at(523,3.11,247,pi+pi/4):
 def sv(p):return(p[0]*5.22,p[1]*4,(p[2]-1.18)*5.22)
 for a,c,d,col in sport.items:tri(sv(a),sv(c),sv(d),col)
academy.build(m,letters)
courts.build(m,letters)
trackside.field_end(m,plate)
trackside.track_return(m)
garage.build(m,plate,blob,tree)
# Lower apron attached to the auditorium, separate from the sea terrace.
m.group('05 - Zhonghe Hall')
b(379,21,182,25.08,6.09,50.69,'#A59884')
b(384.9,22.55,214,27.7,3.38,13.7,'#c5b9a5')
b(384.9,24.31,214,27.8,.19,13.8,'#dccba9')
for x in range(372,398,7):
 b(x,13,218,1.4,20,1.4,'#b6b19c')
# Return behind the memorial garden, leaving the approach clear.
edge((394.51,24.41,220.51),(398,24.41,220),1.58,'#84928c')
edge((398,24.41,220),(398,24.41,211),1.58,'#84928c')
# Short returns from the court lane to the two doors of the lower aisle.
# Openings and plinth determine both ends. The intervening steps are inferred.
for door_z in (168.02,192.98):
 # Keep the northern branch beside the main stairs instead of cutting through them.
 path=([(352.5,180,22.47),(359.86,178.5,22.49),(361.21,174.9,22.53),(361.21,168.02,22.58)]
       if door_z<180 else [(352,door_z,22.50),(356.35,door_z,22.51),(360.42,door_z,22.58)])
 relief.lane(m,path,3.29 if door_z<180 else 4.68,'#D3C6AD',base=21.72,side=.65,curb=False)
 b(360.48,22.27,door_z,2.18,.62,4.59,'#D3C6AD')
 steps(361.55,door_z,22.54,365.16,door_z,24.91,4.58)
 b(366.02,23.46,door_z,1.76,2.98,4.6,'#CCC1B1')
 for sign in (-1,1):
  edge((365.16,24.95,door_z+2*sign),(366.7,24.95,door_z+2*sign),1.49)
m.group('08 - Library')
# A quarter fan between two straight wings. The pale radial roof looks
# towards the upper square, the lower entrance faces the stream.
def band(pts,y,h,col):
 for i,(u,v) in enumerate(pts[:-1]):
  x,z=pts[i+1];q((u,y,v),(x,y,z),(x,y+h,z),(u,y+h,v),col if type(col)==str else col[i%len(col)])
def library():
 with m.at(295.5,19.12,236.5,pi/4):
  def arc(offset):
   r=38+offset
   return [(-13+r*sin(i*pi/48),-r*cos(i*pi/48)) for i in range(25)]
  def shape(of):return arc(of)+[(-13.1-of,0),(-13.1-of,-22)]
  # Each plate retains a 27-edge shade sequence for the surrounding trees.
  plate(shape(1.1),.51,-.2,'#e7d5b3','#968870')
  plate(shape(0),23,.45,'#d9dddd','#e9e0cf')
  b(-17.65,11.52,-21.25,9.75,23.5,42.7,'#EAE4D6')
  b(2.4,11.5,-2,53.5,23.6,7.6,'#EDE7DD')
  ln((29,-.25,-2),(29,24.62,-2),4.04,'#eae3d8',24)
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
    with m.at(x,y,z,-i*pi/48):
     b(0,2.78,0,.86 if i%3==0 else .18,5.56,.64,white)
   # Front lounge, two strips of windows and the service wing.
   for k in range(13):
    u=k*3.84-20.75
    if u>16 or (-3<u<15 and j!=3):continue
    b(u,y+3.08,1.85,2.79,3.13,.24,'#486774')
    b(u,y+3.75,2.01,2.82,.16,.18,ivory)
    b(u,y+3.1,2.01,.13,3.17,.13,white)
   for k in range(9):
    z=-8.4-k*3.85
    b(-22.56,y+3.2,z,.22,2.93,2.9,teal)
    b(-22.72,y+3.93,z,.14,.13,2.94,ivory)
    b(-22.72,y+3.2,z,.14,2.94,.14,'#ACBDBE')
   b(-3.83,y+.88,1.97,41.15,.82,.65,white)
   b(-22.61,y+.88,-21.23,.63,.88,42.82,white)
   plate(shape(.95),y+1.26,y+.28,white,ivory)
  plate(shape(.53),23.83,22.2,'#eee9d9',white)
  band(arc(.35),23.76,.97,'#f7ecd9')
  for i in range(3,24,3):
   x,z=arc(.32)[i]
   ln((-13,23.95,-.25),(x,23.95,z),.094,'#dedacf',4)
  # Straight roof parapets and glazed spine ending at the circular tower.
  b(-17.65,23.51,-21.25,10.33,.72,43.07,'#ada89c')
  b(-17.65,24.1,-42.59,10.34,1,.39,white)
  for u in (-22.62,-12.7):b(u,24.1,-23.52,.46,1,38.39,white)
  b(-17.65,24.97,-32.46,7,2.41,7.3,ivory)
  b(-17.65,26.28,-32.46,7.37,.38,7.68,'#bab4a8')
  b(2.4,23.55,-2,54.1,.77,8.22,'#B6B4A9')
  b(2.4,24.07,1.98,54.1,1.18,.45,white)
  b(2.4,24.07,-5.86,54.1,1.18,.45,white)
  ln((29,24.62,-2),(29,25.07,-2),4.34,white,24)
  ln((29,25.06,-2),(29,25.16,-2),3.77,'#99B3B1',24)
  for i in range(4):
   def vault(x,k):
    a=k*pi/4
    return (x,24.35+1.84*sin(a),-2+2.84*cos(a))
   q(vault(-12,i),vault(29,i),vault(29,i+1),vault(-12,i+1),
     ['#7CA5AA','#ACC7C6','#94B1B6','#799498'][i])
   for k in range(19):
    x=-12+k*41/18
    ln(vault(x,i),vault(x,i+1),.106,white,4)
  import library_entry
  library_entry.build(m,letters)
  for a in (pi/4-.46,pi/4+.41):
   with m.at(-13,0,0,-a):
    b(0,1.49,-43.0,5.87,3.21,10.5,'#b6a693')
    b(0,3.052,-47.60,5.9,.15,1.43,ivory)
    if a>pi/4:steps(0,-47,3.1,0,-38.2,6.31,5.8,rail=False)
    b(0,6.17,-37.98,6.02,.57,1.78,'#d2c9ba')
  import library_court
  library_court.build(m,letters)
library()
# Fan the low portico paving out towards the path coming up from the gate.
# The highest edge abuts the lane, the lowest runs flush under the step.
m.group('01 - Terrain')
with m.at(295.5,19.12,236.5,pi/4):
 for i in range(10):
  def along(k,t):
   x=-6.68+k*2.536
   length=7.65-abs(k-5)*.72
   return (x,.01+.265*t,11.08+t*length)
  for j in range(4):
   t=j*.25;v=t+.25
   q(along(i,t),along(i+1,t),along(i+1,v),along(i,v),'#E2D8C7')
   # Tile bands pick up the red and grey paving in front of the seated figure.
   def tile_corner(k,u):
    x,y,z=along(k,u)
    return x,y+.013,z
   q(tile_corner(i+.039,t+.018),tile_corner(i+.961,t+.018),
     tile_corner(i+.961,v-.018),tile_corner(i+.039,v-.018),
     ['#B9947F','#AD8F7B','#BC9F88','#AB9082'][(i//2+j//2)%4])
  for k in (i,i+1):
   a=along(k,1)
   if k in (0,10):
    q(along(k,0),a,(a[0],-.16,a[2]),(a[0],-.16,11.08),'#B9AC93')
  a,c=along(i,1),along(i+1,1)
  q(a,c,(c[0],-.16,c[2]),(a[0],-.16,a[2]),'#B9AC93')
relief.lane(m,[(312.75,245.26,19.40),(315.7,248.47,19.49),(321,248,19.64)],5.8,base=18.9,curb=False)
relief.lane(m,[(304,256,19.51),(303.1,252,19.36),(302.3,250.6,19.29)],4.41,base=18.88,curb=False)
m.group('09 - Square and Sun and Moon')
plate([(212,151),(298,147),(305,150),(303,199),(269,204),(238,220),(209,210)],22.17,21.9,'#e5d8bc','#cebea4')
for i in range(9):strip(253,22.2,156+i*5,83,.26,'#cdbfa7')
for i in range(14):strip(216+i*6,22.23,175,.22,44,'#d3c4a9')
# Sun and Moon sculptural pair
terrace(214.5,173,11.3,12.1,22.48,21.4,'#90AD52','#BDA681',2.35,.006)
import forecourt
forecourt.approaches(m,plate)
import shuodong
shuodong.build(m,letters,blob)
with m.at(214.5,22.48,173,1.02):
 for j in (-1,1):
  for n in range(19):
   b(n-9,.55,j*4.32,.065,1,.07,'#526058')
  b(0,.76,j*4.32,18,.13,.13,'#526058')
 b(0,.45,0,16,.89,5.8,'#7d7a6c');b(0,1,0,15,.43,5.1,'#b09e81')
 def sphere(x,y,z,r,half):
  def p(a,t):
   u,v,d=cos(t)*cos(a),sin(t),cos(t)*sin(a)
   if half:u,v=u*.65-v*.76,v*.65+u*.76
   return (x+r*u,y+r*v,z+r*d)
  for i in range(36):
   a,t=i*D/36,(i+1)*D/36
   for k in range(-5,0 if half else 5):
    l,h=k*pi/10,(k+1)*pi/10
    col=['#466363','#617877','#849289','#535e59','#53696a','#adcac8','#dae8e8','#fffbea','#c7dae0','#cde8da'][k+5]
    q(p(a,l),p(t,l),p(t,h),p(a,h),tint(col,1-.16*cos(2*a)+.24*max(0,cos(a-1.43))**24))
   if half:tri((x,y,z),p(t,0),p(a,0),'#e3e8de')
 sphere(3.6,4.38,0,3.2,False);sphere(-4.29,3.26,0,2.12,True)
# Landings between the service road, the square and library.
relief.build(m,plate,way,steps,edge)
# The entry of Qiyi and its projecting portico face Guoying across the square.
m.group('01 - Terrain')
import motto_bank
motto_bank.build(m,letters)
import square_hill
square_hill.build(m,plate,steps,edge)
plate([(180,105),(218,100),(225,136),(186,142)],37.94,37.71,'#DBC6A6','#B09C80')
with m.at(202,37.98,121,.144):
 for j in range(-7,8):
  b(0,.005,j*2.27,36.4,.028,.059,'#D1BC9D')
  b(j*2.25,.013,0,.058,.026,34,'#D1BC9D')
 for sx in (-1,1):
  for sz in (-1,1):
   b(14.8*sx,.6,10.1*sz,1.01,1.31,9,'#568042')
   b(10.6*sx,.6,14.08*sz,9,1.31,1.02,'#689043')
way([(179,125),(185,123),(219,119),(230,115)],8.15,38.02)
way([(227,136),(221,104),(220,98)],3.8,38.02)
# The portico axis is normal to the facade. Centre and width match the
# seven small risers in the rotated, scaled Qiyi building at their outer edge.
with m.at(223.69,38.09,110.54,.1848):
 b(-1.12,-.38,0,2.42,.77,21.25,'#D6C7AE')
steps(223.69,110.54,38.11,236.59,108.13,46.8,21.2,False,risers=18)
for side in (-1,1):
 ln((223.69+side*1.95,38.43,110.54+side*10.45),(236.59+side*1.95,47.03,108.13+side*10.45),.51,'#E9DDC9',4)
for x,z in ((236.17,92.04),(242.4,124.32)):
 with m.at(x,46.8,z,.19):
  b(2,-4.61,0,6.5,9.33,11.21,'#95AD64')
  b(-1,.45,0,1,.95,10.92,'#628841')
  b(1.96,.45,5.15,6,.97,1.02,'#678C3D')
m.group('13 - Green terraces')
for x,z in [(187,109),(191,137),(216,105),(219,131),(229,95),(235,130)]:
 tree(x,37.8,z,10.35)
m.group('01 - Terrain')
for x,z in ((230.6,96.63),(235.7,123),(181.6,118.85),(183.6,131.6)):
 y=38.03
 ln((x,y,z),(x,y+5.17,z),.106,'#475F56',5)
 for off in (-1,0,1):
  ln((x,y+4.18,z),(x,y+4.94+.68*(off==0),z+.81*off),.096,'#516358',5)
  blob(x,y+5.39+.68*(off==0),z+.81*off,.47,.47,.47,'#FDF4D7',8,.015)
m.group('09 - Square and Sun and Moon')
# The stair shared by the hall and third block drops to the lower path.
# A lower stair on the square side leads to the upper games terrace.
plate([(301,142),(316,136),(317,143),(339,145),(343,147),(343,151),
       (301,151)],29.34,21.93,'#C9BFB0','#A99F91')
# End the lower handrails before the turn into the basketball court.
steps(299.1,162.7,22.37,299.1,149.58,29.51,4.57,risers=15)
b(300.2,25.91,147.29,6.17,7.21,4.6,'#C9BFB0')
steps(220,98,38.09,222,91.48,42.31,3.89)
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
# The two high courts behind the second block, by the May First building.
courts.upper_pair(m)
m.group('12 - Main gate')
# Stone lettering on the grassy side of the entry and the broad stair
# Broad street flight, landing linked to the side drive and the uphill road.
for z,y,Z,Y in ((285,4.54,271,13.91),):
 cx,half=335,10.6
 steps(cx,z,y,cx,Z,Y,half*2-.2,False)
 for x in (cx-half,cx+half):
  ln((x,y+.98,z),(x,Y+.84,Z),.62,'#c4bbaa',4)
  for v,h in ((z,y+.98),(Z,Y+.84)):
   b(x,h,v,1.25,1.9,1.24,'#b6a78f')
   blob(x,h+1.49,v,.89,.94,.89,'#E1C99D',9,.012)
b(335,9.02,268,22,9.78,6.1,'#c6bcaa')
b(335,13.94,268,22,.16,6.12,pave)
# The side room, canopy and wall follow the upper landing.
for x in (324.61,345.39):
 if x>335:edge((x,13.95,270.9),(x,13.95,265.1),1.15,'#B8B0A5')
 for z in (272.5,276,279.5,283):
  y=4.36+(285-z)*.68
  b(x,y+.5,z,.56,1.41,.63,'#C3BDAE')

relief.lane(m,[(334,285.2,4.61),(333,291,4.64),(326,296,4.61)],14.6,'#919285',base=1.1,curb=False)
# Stone retaining wall and paved drive curving behind the inscription.
# The side drive curves outside the entire planted island (527767804).
drive=[(312,302,4.65),(305.13,285.6,7.34),(306.99,275.8,10.1),
       (314.9,271.3,11.99),(320.6,268.8,13.22),(323.25,268.29,13.96),
       (325.4,267.9,14.01)]
# Ease into the narrower gap between the wall return and the stair post.
relief.lane(m,drive,(7.16,7.16,7.16,7.16,6.79,4.01,4.14),'#898C85',base=3.86,side=1.12)
relief.slope(m,[(324.3,271.2,13.84),(321.9,272.6,12.78),(316.2,275.1,11.45),
                (312.4,278.7,9.47),(311.24,283.3,7.44)],
               [(324.3,285.2,5.93),(321.6,289.4,5.8),(318.3,289.1,5.56),
                (314.4,289.3,5.34),(313.2,288.3,5.18)])
state=random.getstate()
plate([(309.63,283.1),(311.41,276.4),(320.5,273.56),(324.47,271.4),
       (324.41,286.63),(322.4,290.22),(316.2,291.26),(311.12,290.26)],
      5.9,3.91,'#89A458','#918573')
# Keep the landing open behind the stone. Neither side of the gate
# projects into the drive.
random.setstate(state)
import main_gate
main_gate.entrance(m,letters)
m.group('13 - Green terraces')
main_gate.grade(m,relief.GATE,palm,blob)
m.group('12 - Main gate')
def stone(x,y,z):
 p=[(-10.6,0),(-10.3,2.7),(-8.64,5.47),(-6.1,6.89),(-1.6,8.12),(3.2,8.52),(6.94,7.99),(9.04,6.35),(10.4,4.12),(10.75,1.36),(10,0)]
 for i,(a,h) in enumerate(p):
  c,d=p[i-1]
  f,g=(x+a,h+y,z),(x+c,d+y,z)
  tri((x,y+3.7,z+.16),f,g,C(['#726566','#675b59','#7b6e65']))
  q(f,(x+.8*a,h*.86+y,z-6),(x+.8*c,d*.86+y,z-6),g,'#594b47')
  tri((x,y+3,z-6),(x+.8*a,h*.86+y,z-6),(x+.8*c,d*.86+y,z-6),'#a29482')
 # The school's close-up reads right to left. Reverse the order in
 # which the glyphs are placed, never the contours of individual glyphs.
 inscription='廣東金中'
 letters(inscription[::-1],x,y+4.69,z+.235,3.29,'#E4BB76',1.123)
with m.at(316.63,5.88,287.3),m.scaled(.64,.64,.66):
 stone(0,0,0)
blob(319.1,8.21,279.4,2.42,2.27,2.54,'#837367',9,.08)
blob(322.17,6.69,288.46,2.46,2.26,1.89,'#907e6f',9,.065)
b(322.27,6.89,290.15,3.83,1.93,.27,'#3c4243')
for i in range(5):b(322.27,6.43+i*.22,290.31,2.97 if i!=4 else 1.4,.047,.06,'#978266')
# Traffic box in front of the broad stairs, seen in the 2026 entrance view.
b(334,4.42,289.2,28,.29,10.3,'#80827c')
for sign in (-1,1):
 b(334,4.69,289.2+sign*4.7,26,.09,.42,'#e6af48')
 for i in range(-2,3):
  with m.at(334+i*4.1,4.69,289.2,sign*.86):b(0,0,0,12.56,.092,.30,'#e6af48')
# Overhead canopy must remain distinct from the stepped entrance surface.
m.group('13 - Green terraces')
for x in (320,351.7):
 for dx in (-2.1,0,1.8):
  ln((x+dx,4.0,279 if x==320 else 275.2),(x+.4,19,278.6),1.14,'#6F5A44',7,r2=.78)
 for j in range(8):
  t=j*D/8
  p=(x+8.5*cos(t),28+2.1*cos(t*3),277+7*sin(t))
  ln((x,16,279),p,.94,'#66533D',6,r2=.31)
  blob(*p,6.41,5.28,6.31,C(['#326845','#407840','#547D3E','#397048']),8,.12,.62)
 blob(x,32,277,11.8,8.4,11.4,'#47743C',9,.14,.66)
 state=random.getstate()
 for i in range(39):
  a=i*2.4;r=R(5.3,15.72)
  dx,dz=cos(a)*r*.8,sin(a)*r*.78
  h=R(31,37)-.45*r
  if dx>8 and x==320:h+=3
  if i%3==0:ln((x+dx*.4,19,277+dz*.4),(x+dx,h,277+dz),.36,'#746249',6,r2=.09)
  size=R(2.25,4.3)
  blob(x+dx,h,277+dz,size*1.34,size,size*1.06,C(['#456F36','#4D8646','#51893E','#659541','#5F913C']),7,.17,.62)
 random.setstate(state)
m.group('12 - Main gate')
for x in [323.1,347]:
 for i in range(7):
  b(x,4.33+.615*(i+1),284-i*2,1.42,1.23*(i+1),2.05,'#A19786')
for x,z in ((290.65,272),(296,273),(319,276),(352.37,270),(355.2,267.4)):
 blob(x,9,z,4 if x==319 else 7,3.25 if x==319 else 7,3.1,'#588442',8,.23)
main_gate.boundary(m)
m.group('13 - Green terraces')
for x,z in [(301,279),(289.9,280.2),(297,277),(349,276.6),(287,269),(352,269),(294,284)]:
 palm(x,3.99 if x in (289.9,294) else 4.28,z,R(19,28))
for k in range(32):
 a=k*.1;blob(317.51+6.91*cos(a),5.86,285.66+5.65*sin(a),.79,.79,.85,C(['#75932e','#95ae33','#55842f']),5)
m.group('13 - Green terraces')
# Distinct folded wooded ridges at the rear and on both ends of the terrain
for x,z,rx,ry,rz in [(-123,161,18,31,42),(72,9,26,29,18),(136,4,45,47,18),(195,-3,41,46,15),(253,16,37,52,17),(329,12,66,51,16),(384,2,33,45,15),(439,17,24,48,16),(474,43,17,28,20),(494,53,17,24,17),(65,223,18,23,18),(48,268,17,29,30),(-10,215,19,21,16),(611,306,21,17,18),(626,246,20,23,42),(544,354,21,19,16),(443,398,19,17,16)]:
 blob(x,2,z,rx,ry,rz,C(['#5b9559','#639457','#739f57']),13,.082)
 for i in range(19):
  a=R(0,D);r=R(.14,.96);v=x+r*rx*cos(a);u=z+r*rz*sin(a);h=(1-.69*r)*ry
  blob(v,h,u,R(7,13),R(8,15),R(7,12),C(['#568844','#518951','#6c9d46','#54975a','#6fa250','#829d40','#528357','#397655']),6,.13,.73)
def grove(x,z,X,Z,y,n,lo,hi):
 for i in range(n):tree(R(x,X),y,R(z,Z),R(lo,hi))
for args in [(111,198,119,201,18,5,9,14),(58,174,63,191,18,3,8,13),(192,192,195,195,22,4,3.7,5.4),(51,290,67,318,17.34,8,11,23),(284,96,293,111,41.2,4,11,16),(355,48,365,55,40,4,9,14),(416,173,429,179,18,4,11,15),(373,232,382,239,4,3,9,16),(239,218.8,242.3,220.8,22,3,8,10),(341.8,214,345.4,224,21.35,5,8,13),(289,134,292,139,31.9,3,10,15),(513,64,521,68,3.5,8,9,16),(589,141,615,169,1.39,9,11,23),(371,368,394,374,1.4,7,8,17),(440,357,517,361,1.4,10,7,16)]:
 grove(*args)
for x,z in [(220,150),(235.02,142.4),(286.2,139.4),(285.7,135.15),(294,155)]:
 base={235.02:36.44,286.2:34.76,285.7:39.28}.get(x,22)
 tree(x,base,z,R(10,14)*(.54 if x==235.02 else .73 if x>280 and x<290 else 1))
for x in range(216,303,13):
 if x not in (268,281):tree(x if x!=294 else 304,22.07,208 if x>=250 else 200,R(9,14))
for z in (158,175,184,200):
 tree(363,22,z,R(6,9))
# Narrow crown above the wall, clear of the low street and the gate.
with m.at(353.25,4,265.62),m.scaled(.68,.9,.68):
 tree(0,0,0,R(13,22))
for x,z in [(355,252),(377,236),(405,198),(414,191),(470,156)]:
 tree(x,2.94 if x==470 else 4,z,R(13,22))
for i in range(4):palm(263+6*i,4,313-i*2,R(12,17))
for x,z in [(224,139),(239,139),(266,135),(274,133),(284,135),(402,169),(402,175)]:
 # At the narrow end of the bank the canteen foundation is close to
 # the street. Keep the two shrubs on the slope, off the road crown.
 size=(1.14,1.41,2.07) if x==402 else (4,4,3)
 blob(400.96 if x==402 else x,22.81 if x==402 else 24,z,*size,C(['#7ba651','#668f43','#a6b34c']),6)
# Pavilion location suggested by the historic garden plan and way 527767779.
m.group('01 - Terrain')
plate([(371,51),(380,30),(405,22),(414,35),(398,49),(384,61),
       (375.19,54.22),(379.43,50.75),(376.57,47.25),(371.51,51.39)],
      44.3,2,'#87A860','#8E9272',shade_edges=6)
steps(367,58,39.1,378,49,44.46,4.15)
way([(378,49),(389,40),(399,34)],3.7,44.46)
for x,z in [(379,37),(387,30),(392,27),(405,26),(410,33),(403,42),(394,44)]:
 tree(x,44.3,z,R(8,13))
m.group('31 - Hillside pavilion / Zhaoqing garden study')
with m.at(401,44.42,32,-.46):
 ln((0,-.15,0),(0,.41,0),4.44,'#D4CAAB',8)
 for i in range(6):
  a=i*D/6;t=a+D/6
  def pt(u,r,y):return (r*cos(u),y,r*sin(u))
  ln(pt(a,3,.31),pt(a,3,5.56),.189,'#9C5841',8)
  ln(pt(a,3,4.96),pt(t,3,4.96),.3,'#EBCEA3',4)
  if i not in (1,2):
   for v in (1,1.83):ln(pt(a,3,v),pt(t,3,v),.1,'#AD7054',5)
  for j in range(6):
   def e(k):return pt(a+k*D/36,4.43+.5*((k-3)/3)**2,5.5+.62*((k-3)/3)**4)
   tri((0,8.41,0),e(j),e(j+1),['#AF5336','#C2693D'][j%2])
   ln(e(j),e(j+1),.108,'#784431',5)
  ln(e(0),(0,8.42,0),.145,'#E0A461',5)
 ln((0,8.42,0),(0,9.3,0),.25,'#A15A36',6,r2=.05)
m.group('13 - Green terraces')
for x,z,y in [(218,155,22),(296,157,22),(295,189.68,26.85),(213,198,22),(241,218,22),(313,203,22),(355,225,19),(296,277,5),(346,284,4)]:
 ln((x,y,z),(x,y+7,z),.18,'#40504e',5);b(x,y+7.46,z,.86,1.27,.88,'#ffe394');b(x,y+8.2,z,1.14,.22,1.2,teal)
# Walks, stone paths, hedges and the continuation of the wooded slope
def planting(x,z,X,Z,y,n,r,kind=0):
 for j in range(n):
  t=j/max(n-1,1)
  color=C((['#668e42','#88ae46','#608f48','#72a744'],['#c65242','#b9525b','#cf8144','#d56f55'])[kind])
  px,pz=x*(1-t)+X*t,z*(1-t)+Z*t
  ground=y
  if 189.5<=pz<=204.01 and 304<=px<=346 and x in (306,324,326):
   top=relief.ramp_height(px)-.21
   ground=top if pz<194 else 22.17+(top-22.17)*max(0,(206.8-pz)/10.2)
  if x==392.48:
   # Let the low clipped planting rise with the hall wall.
   ground=23.37+(pz-181)*1.13/26
   r=1.06
  blob(px,ground+r*.31,pz,r,R(.6,1.03)*r,r*.95,color,5)
m.group('01 - Terrain')
relief.lane(m,[(322,209.5,22.38),(346,209,22.44),(352,200,22.5)],3.87,base=18.1)
# Cross the main road at its crown, then turn clear of the west library wing.
# The inferred bend keeps both edges outside the windows. The last two
# sections ease into the lower lawn at 19.10.
relief.lane(m,[(219,204,22.19),(240,212,22.54),(241.7,213.7,22.565),(245,217,22.31),
               (246.1,219.75,22.21),(246.4,222.85,22.11),(247.9,225.35,21.67),
               (255.1,232.55,19.34),(256.5,233.95,19.17),(257.6,235.05,19.11)],4.8,base=18.1)

# The exact bend is inferred. Leave room for the rear window sills and
# set the hedge outside the full width of the walk on the approach.
way([(310.9,76.1),(315.25,69),(317.6,51),(320.1,32.78),(343,32.7),(351,38),(348,61)],3.56,relief.DECEMBER+.08)
m.group('13 - Green terraces')
for x,z,h in [(318.5,71.4,9),(316.4,42,11),(352.3,50,10),(351,64.1,9),(315.3,75.07,9)]:
 tree(x,relief.DECEMBER,z,h)
for cx,cz,a in [(313.07,55,-.098),(352.17,54,-.12)]:
 with m.at(cx,relief.DECEMBER+.16,cz,a):
  b(0,.14,0,1.97,.37,17.2,'#B9BBA5')
  b(0,.73,0,1.76,1.18,17,'#608746')




for x in (247,274):
 for j in range(6):
  z=143+j*1.69
  y=33-(z-136)*.45
  blob(x,y,z,1.61,1.76,1.52,C(['#7A9858','#879E54','#77964B']),6)
# Plant the court margins, keeping both playing surfaces clear.
for x,z in [(231.3,158.59),(264.6,157.4)]:
 planting(x,z,x+16,z-.58,27.76,7,1.13)
for x in (231,272):
 planting(x,189.98,x+15,189.98,22.32,7,.96)
state=random.getstate()
random.seed(414)
for j in range(36):
 x=231.3+j*1.43
 z=158.1-.036*(x-256.35)
 r=R(.59,1.42)
 blob(x,27.97-r*.46,z,R(.86,1.32),r,.61,C(['#607F42','#819D4F','#5F843E','#648B49']),5)
# At the library court, a mature tree with a whitewashed, branching
# trunk and clipped hedge is visible in the 2026 festival photographs.
with m.at(283.32,22.18,203.03,-.08):
 b(0,.21,0,6.94,.45,4.09,'#B6A998')
 b(0,.46,0,6.5,.12,3.82,'#857359')
 for sign in (-1,1):
  planting(-2.8,1.59*sign,2.8,1.59*sign,.59,6,.81)
  planting(2.93*sign,-.57,2.93*sign,.57,.59,2,.8)
 for j in range(6):
  a=j*D/6
  dx,dz=cos(a),sin(a)
  elbow=(.45*dx,2.54,.44*dz)
  fork=(dx*1.16,7.35+R(-.6,.9),dz*1.16)
  crown=(dx*3.58,R(11.75,14.31),dz*3.23)
  ln((dx*.78,.31,dz*.67),elbow,.49,'#E1DBCA',6,r2=.38)
  ln(elbow,fork,.39,'#796447',6,r2=.34)
  ln(fork,crown,.34,'#685739',5,r2=.18)
  blob(*crown,R(3.42,4.32),R(3,4.16),3.16,C(['#4D753B','#5A843C','#709D4B']),7,.18)
 blob(0,14.78,0,4.61,4.1,4.37,'#6E984B',8,.135)
random.setstate(state)
for x in (296,):
 for z in (167,180,191):
  h=26.90 if z==191 else 22.22
  x=295.17 if z==191 else 296
  b(x,h+.55,z,5,1.1,1.36,'#a8794b')
  for j in (-1.9,1.9):b(x+j,h+.31,z,.34,1.14,1.4,ink)
# Keep the hedges on the bank outside the bend, beyond the low court.
for x,z,X,Z in [(249,231.9,266,247.9),(341.6,226,343.4,212),(336,238,342.5,226),
                (326,204,346,204),(295,168,295,188),(363,224,371,221),
                (381,151,384,153),(392.48,181,392.48,160)]:
 planting(x,z,X,Z,19.16 if x==249 else 20.24 if x==336 else 21.41 if x==341.6 else 22.17,round(hypot(X-x,Z-z)*.35)+1,1.37)
for x,z,X,Z in [(267,297,277,293),(289,278,302,277),(359,262,364,257),(393.8,228.34,397.94,224.95)]:
 planting(x,z,X,Z,4.71 if z==228.34 else 4.15,round(hypot(X-x,Z-z)*.44)+1,1.8,1)
# Palms and an understory strip on the gate side of the waterside walk.
m.group('13 - Green terraces')
for i in range(16):
 if i in (9,10,11):continue
 t=94.2
 x,z=garage.xy(t,724+i*5.4)
 r=R(1.35,2.6)
 blob(x,3.36,z,r,r*.77,r*1.2,C(['#658849','#4A793E','#719B4B','#789D4B']),6)
 if i in (0,4,8):palm(x,3.04,z,R(15,19))
# Follow the hillside, keeping the full width of the street free at the bend.
for x,z,y in [(364.61,253.31,5.74),(374.22,245.68,4.68),(383.84,238.06,4.11),
              (407.18,209.68,4),(414.28,199.54,4),(421.35,189.37,4),
              (428.41,179.19,5.67),(435.4,168.94,6.45),(442.19,158.49,7.51),
              (448.97,148.03,8.54)]:
 tree(x,y,z,R(11,18))
state=random.getstate()
random.seed(71303)
# A broken line of foliage on the hill side of the street, clear of the
# turn and the traffic lanes. The wall base carries the walk below.
for t,u,h in [(96,621.2,4.67),(119,618.7,5.33),(142,621.4,4.21),(155,622.9,4.41),
               (163,622.4,6.29),(169,621.4,7.44),(186,618.6,7.46),(191,617.8,5.94),
               (240,609.2,4.94),(251,607.2,5.83),(276,602.2,7.12),(296,598,8.31)]:
 x,z=garage.xy(t,u)
 tree(x,h,z,R(9.83,14.39))
 for j in range(4):
  r=R(1.17,2.1)
  blob(x+R(-1.31,1.31),h+.36,z+R(-1.3,1.3),r,r*.91,r*1.22,C(['#77A555','#557D43','#6A944E']),5)
random.setstate(state)
for i in range(12):
 x=437+10*i;z=354-i*.32
 tree(x,1.44,362 if x>493 else z,R(10,20))
for i in range(3):
 x,z=garage.xy(92.1,783+i*13)
 palm(x,3.04,z,R(14,20))
for x,z,xx,zz,y,n,lo,hi in [
 (103,89,125,92,33,3,8,12),(119,151,125,152,18,3,10,15),
 (191,187.9,195,190.2,22,3,6,9),
 (277,117,279,120,46.5,2,9,12),(281,77,295,80.21,53.6,6,8,14),
 (255,172,260,178,22,0,4,7),(402,190,409,203,18,4,12,17),
 (249,236,251,241,19,2,8,12),(323,211.96,331.75,212.14,22.1,3,8,14),(350,249,351,257,10,3,8,14),
 (255,263,259,269,4,3,12,17),
 (49,240,62,291,17.34,6,12,28),(201,321,218,340,4,6,12,19),
 (346,371,361,377,1.39,6,11,15),(365,386,372,394,1.35,7,9,14),(567,143.4,578,142.1,2.4,4,13,18),
 (468,101,473,118,4,3,14,19),(468,114,472,119,4,5,12,15),(359,223,362,227,19.76,2,9,12)]:
 grove(x,z,xx,zz,y,n,lo,hi)
# Narrow stairs on the tree-lined western hillside and two low stone landings.

m.group('01 - Terrain')
lower_lane([(238,341,4.64),(241,309,4.34),(231.45,291.21,4.33),(229,283,4.32)],
           5.2,2.21,{(1,-1):[(0,.906)],(1,1):[(0,.927)],
                     (2,-1):[(.253,1)],(2,1):[(.323,1)]})
way([(301,150),(297,160),(296,179),(296,192)],2.5,22.14)
relief.lane(m,[(238,341,4.64),(257,364,4.64)],4.8,'#A2A598',base=1.2,side=.9)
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
    # Sink the boulders on the inside of the upper bend below
    # the cross path to the pavilion, even with the tallest rock.
    level=top-4.45 if h>12 and sign<0 else top-.51
    blob(sign*(5.38+r),level,-length*t,r,R(2.6,4.4),r*.88,C(['#727B7B','#818784','#989994']),8,.26)
# The mapped walk descends through this strip. The exact stair ends
# and number of flights are unverified. Keep the walk to the pavilion open.
climb(229,283,4.26,229,271,9.46)
b(229,6.68,267,8.82,5.56,8,'#ACAFAD')
climb(229,263,9.46,233,254,13.4)
b(233,8.69,250,10,9.42,9.35,'#ACAFAD')
climb(228.5,250,13.4,216,244,17.26)
b(212,10.62,244,9.43,13.28,9.45,'#ACAFAD')
plate([(197,228),(209,232),(217,241),(216,253),(209,266),(197,258)],17.08,4,'#8BA462','#937F6B')
# Walk around the foot of the pavilion stair without crossing the risers.
relief.lane(m,[(212,244,17.26),(212.4,250.2,17.28),(214,254,17.32)],3.7,base=4,curb=False)
relief.lane(m,[(206,255.1,17.31),(201,254.9,17.30),(195,249,17.27)],4.83,base=4,curb=False)
for x,z in [(210,287),(212,304),(248,274),(251,258),(202,251),(217,250),(219,230),(237,240)]:
 tree(x,4,z,R(10,16))
for x,z in [(212,282),(214,269),(247,252),(248,266),(215,261)]:
 tree(x,4,z,16)
for sign in (-1,1):
 for i in range(34):
  z=R(252,283);x=(232 if z<262 else 229)+sign*R(7.5,13.2)
  r=R(1.12,2.86);h=5.26+.29*(283-z)
  # Set the low shrubs back uphill, outside the transverse walk.
  if sign>0:z=min(z,291.21-(x-231.45)*(11.21/16.55)-1.21*(2.24+1.22*r))
  blob(x,h,z,r,r*1.25,r,C(['#698E47','#618245','#739961','#567B3B']),6,.22,.64)
for x,z,y,w,h in [(235.8,280,5.4,2.3,3.4),(236,278,5.6,2.7,4.3),(222,265,9.4,2.8,5.4),(223.1,270,8.6,1.6,2.5)]:
 blob(x,y,z,w,h,w*1.1,'#B5ADA1',8,.16)

for a,e in [((225,9.51,271),(225,9.51,263)),((233,9.51,271),(233,9.51,264)),
            ((237,13.51,254),(237,13.51,246)),((237,13.51,246),(229,13.51,246))]:
 edge(a,e,2,'#30464a')
# The lower road enters the slope beside the library.
lower_lane([(300,305,4.63),(293,293,4.55),(280,277,4.51),(266,258,4.49),(253,242,4.43)],
           8,2.65,{(2,-1):[(0,.282),(.484,1)]},'#8B928A')
with m.at(258.3,4.21,248.8,.64):
 b(0,4.63,-.98,13.2,9.26,4.8,'#ADA99B')
 b(0,3.26,1.48,8.74,6.54,.08,'#253438')
 for j in range(16):
  a=j*pi/16;t=(j+1)*pi/16
  def arch(u):return (4.38*cos(u),6.44+2.04*sin(u),1.544)
  tri((0,6.43,1.54),arch(a),arch(t),'#253438')
  ln(arch(a),arch(t),.47,'#CBC3AE',5)
 for x in (-4.7,4.7):b(x,3.2,1.58,.72,6.4,.5,'#CBC3AE')
import heritage
heritage.build(m)
import residences
random.seed(4151)
residences.build(m,block,plate,tree,way,steps)
import ridge
random.seed(4152)
ridge.build(m,plate,tree,blob,way,steps,letters)
import context
random.seed(4153)
context.build(m,tree,block,blob,plate,way,steps,letters,palm)
# The granite outcrop under the red walk and the trees above the main
# court are visible in the two school panoramas. Leave the steps open.
m.group('13 - Green terraces')
state=random.getstate()
for x,z,w,h in [(63,135,4,6),(54,160,2.7,4.2)]:
 blob(x,21,z,w,h,w*1.14,C(['#B1A698','#AD9C84','#978E7E']),8,.17)
for x,y,z,h in [(50,18,134,14),(46,18,128,13),(56,18,168,9),(82.74,33,122.08,6),
                (302.13,39.49,132.57,8.2),(301.67,42.08,120.75,10.8),
                # Estimated grass pockets on opposite sides of the dining stair.
                (393.52,22,144.87,11),(393.6,22,129.38,10),
                (302.67,35.49,137.41,8.85),(361.5,22,158,11),(362,22,186,9),
                (283,29,139,10),(220,22,161,8),(131,18,198,8)]:
 tree(x,y,z,h)
planting(306,189.65,311,189.65,22.25,5,1.74)
planting(324,189.65,344,189.65,22.45,9,1.74)
planting(346.76,178.4,346.76,189,22.19,9,.97)
random.setstate(state)
# Small layered crowns break up the silhouette without changing the seeded layout.
m.group('13 - Green terraces')
for x,z,y,r in [(263.2,268.15,4,7),(248,291,4,5),(224,240,4,5),(287.9,272.5,7.6,6),
 (354,272,5,9),(300,268,5,7),(280.58,266.05,10.7,6),(275,250,6,8),(367,248,4,6),
 (362.8,253,7.81,7),(218,212,22,4.35),(238,198,22,4),(289,204,22,5),
 (365,179,22,5),(392.37,192,23.83,.78),(282.8,97.94,46.53,4.62),
 (284.63,144.4,28,2.85),(217.8,228.9,22,3.85),(188.5,191.8,22,3.25),(187,197,17,5),
 (232.71,148.9,32.32,2.14),(375,247,4,7),(287.36,142.4,30.14,3.39)]:
 tree(x,y,z,2.15*r)
 for j in range(5):
  angle=j*D/5
  blob(x+.69*r*cos(angle),y+r*R(1.03,1.85),z+.69*r*sin(angle),r*.73,r*.71,r*.72,C(['#699844','#5f9a4c','#7c9c45','#438055']),6,.23,.71)
# Pink flowering hedges on the square and by the two stair landings.
for x,z,y in [(244,151,22.8),(273,152,22.8),(285,203,22.3),(318,280,8.8),(282,290.5,3.97),(350.15,280,4.51),(355,262,4.5)]:
 for i in range(7):
  blob(x+R(-2,2),y+R(.4,1.1),z+R(-1,1),.82,.82,.83,C(['#d76d58','#f09e67','#ba5250']),5)
# More irregular crowns along the west slope and the exposed retaining walls.
m.group('13 - Green terraces')
for x,z,y,span in [(28,334,16,24),(69,354,15,21),(95,373,10,13),
                   (102,321,15,9),(55,294,15,14),(31,395,14,15),
                   (172,368,4.34,6),(171,467,4.34,3),(108.3,424,4.34,1.65),
                   (255,71,35,9),(285,109,40,5)]:
 # Keep the narrow bank's planting between the upper path and the low lane.
 radius_limit=5.05 if (x,z)==(108.3,424) else 6.8
 for i in range(8):
  a=i*2.4;d=R(.5,span);r=R(3,radius_limit)
  blob(x+d*cos(a),y+r*.85,z+d*sin(a),r*1.3,r*1.4,r,
       C(['#608C40','#76A44B','#55904F','#639B54','#51834B']),7,.15,.71)
# Low clipped planting follows the changes in level by the main buildings.
for x,z,X,Z,y in [(115,92,145,94,33.2),(118,147.55,153,146.59,32.43),
                  (245,130,258,129,46.6),(269,126,275,125,46.67),
                  (241.5,124,242,128,46.92),(141,184,162,187,22.1),
                  (326,200,345,200,22.22),(267,247,278,257,19.1),
                  (205.26,275.2,206.42,279.5,17.08),(168.75,284,168.75,291,17.08),
                  (107.15,114.22,111.64,113.94,33.22),(96.65,113.37,99.43,114.41,33.22)]:
 planting(x,z,X,Z,y,1+round(hypot(x-X,z-Z)/1.77),1.53)
# The December Ninth hill is wooded on both margins of the long stair.
# Save the random stream for the remaining campus planting.
state=random.getstate()
for x,y,z,h in [(311.5,49.5,94,7.5),(319,48.1,93,9.5),(335,46.5,92,7.7),
                (344,41.3,94,9.8),(352.2,45.3,76,8.3),(350.33,59.94,71.28,6.36),
                (292.2,47.1,96.8,9.9),(297.61,47.94,93.88,8.8),(295.3,55.5,80,8),
                (276,44,74,15),(275,39.5,62,13),(279,48,58,14),
                (282,48.5,50,11),(291,66.6,33,10),(298,66.4,33,13),
                (326,50.12,91.55,11.3),(341.6,43.42,91.7,11.4),
                (311.5,60,43.9,8),(306.86,57.3,79.31,5.98)]:
 tree(x,y,z,h)
for x,z,X,Z,y in [(316.1,81.41,322,81.86,59.63),(335,83.03,345.57,83.5,59.31),
                  (298,80,297,78,55),(284.8,74,291,74.35,59.6),
                  (328,91,332,91,47),(290,95,295,95,45.3)]:
 planting(x,z,X,Z,y,6,1.37)
random.setstate(state)
import chuntao
chuntao.build(m,letters,blob)
import flags
flags.build(m)
upstream.build(m,tree,blob,plate,way)
import waterfront
waterfront.build(m,tree,blob,plate,way)
import exercise
exercise.build(m,blob)
import gardens
gardens.build(m,letters,blob,palm,tree)
import garden_marks, dining_detail, interiors
garden_marks.build(m,letters,blob)
dining_detail.build(m,letters,blob)
# Floor studies come last so the viewer can draw the exterior alone.
interiors.build(m,letters)
m.dump()



