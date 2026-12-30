"""Small studies on the red paving and the lookout's existing pool.
See docs/观海平台近景.md for sources and placement limits.
"""
from math import cos, pi, sin
from random import Random, getstate, setstate


def _dial(m):
    # Granite socle, shaft and cap beneath the low rim.
    stone, shade, bronze = '#DFD4BF', '#AC9C89', '#806341'
    for y,h,foot,top,color in (
        (-.035,.15,1.537,1.537,shade),(.15,.265,1.54,1.355,stone),
        (.265,.417,1.25,1.17,shade),(.417,.51,1.18,.894,stone),
        (.51,1.38,.784,.63,'#CCC2B0'),(1.38,1.49,.687,.841,shade),
        (1.49,1.622,.87,.87,stone)):
        m.beam((0,y,0),(0,h,0),foot,color,8,top)

    # Equatorial dial. Local +z points approximately south; the style rises
    # towards the north pole at the site's latitude. No claim of true time.
    s,c=sin(23.34*pi/180),cos(23.34*pi/180)
    def p(a,r,side):
        x,v = r*sin(a),r*cos(a)
        return x,2.715+v*c+side*s,v*s-side*c
    def band(r0,r1,z0,z1,color):
        for i in range(48):
            a,b=i*pi/24,(i+1)*pi/24
            m.quad(p(a,r0,z0),p(b,r0,z0),p(b,r1,z1),p(a,r1,z1),color)
    band(1.243,1.243,-.119,.119,shade)
    for sign in (-1,1):
        for a,b,u,v,col in (
            (.061,.206,.136,.136,bronze),(.206,.82,.136,.136,stone),
            (.82,.85,.136,.136,bronze),(.85,1.151,.136,.136,'#EAE0C9'),
            (1.151,1.183,.136,.136,bronze),(1.183,1.243,.136,.119,stone)):
            band(a,b,sign*u,sign*v,col)
        for i in range(96):
            a=i*pi/48
            r=.858 if i%4==0 else 1.003 if i%2==0 else 1.059
            width=.016 if i%4==0 else .008
            z=.146*sign
            m.quad(p(a-width,r,z),p(a+width,r,z),p(a+width,1.158,z),
                   p(a-width,1.158,z),'#574F3F')
            if i%8==4:
                m.beam(p(a,.704,z),p(a,.704,.167*sign),.046,bronze,6)
        m.beam(p(0,0,.121*sign),p(0,0,.203*sign),.159,'#B48D55',10,.095)
        m.beam(p(0,0,.201*sign),p(0,0,1.279*sign),.071,'#5A5743',8,.027)


# Centre and azimuth in the pond frame, with the crest tilted away.
_FACE=(-3.32,3.31,.6,.72)
_TILT=.18


def _inscription(m,letters):
    """Make the horizontal inscription part of a tilted face of the rock.

    Keep the letter openings in the surrounding granite. Each scanline has
    recessed red floors and shaded cut edges rather than a sign in front.
    """
    tilt=_TILT
    def p(x,y,d=0):
        return x, y*cos(tilt)+d*sin(tilt), d*cos(tilt)-y*sin(tilt)
    rows={}
    def collect(a,b,c,d,color):
        rows.setdefault((a[1],c[1]),[]).append((a[0],b[0],d[0],c[0]))
    red='#EE3922'
    letters('梦之谷',0,0,0,1.175,red,step=1.095,emit=collect)
    face='#CEB994'
    x0,x1,y0,y1=-1.94,1.94,-.68,.68
    def band(a,b,left,right,u,v):
        if max(right-left,v-u)>1e-7:
            m.quad(p(left,a),p(right,a),p(v,b),p(u,b),face)
    last=y0
    cut=-.016
    for (a,b),spans in sorted(rows.items()):
        if a>last:band(last,a,x0,x1,x0,x1)
        left=u=x0
        for x,y,l,r in sorted(spans):
            band(a,b,left,x,u,l)
            m.quad(p(x,a,cut),p(y,a,cut),p(r,b,cut),p(l,b,cut),red)
            m.quad(p(x,a),p(l,b),p(l,b,cut),p(x,a,cut),'#9F2F20')
            m.quad(p(y,a),p(r,b),p(r,b,cut),p(y,a,cut),'#AD3C28')
            left,u=y,r
        band(a,b,left,x1,u,x1)
        last=b
    band(last,y1,x0,x1,x0,x1)
    # A mineral seam behind the ink closes tiny changes in stroke width.
    m.quad(p(x0,y0,-.035),p(x1,y0,-.035),p(x1,y1,-.035),p(x0,y1,-.035),'#8B412B')

    # The ledges break unevenly around the lettering. Carry the lower edge
    # down into the bank and taper the upper edge back into the ridge.
    edge=[(x0,y0),(-1.03,y0),(.14,y0),(1.18,y0),(x1,y0),(x1,.17),
          (x1,y1),(.94,y1),(-.28,y1),(-1.19,y1),(x0,y1),(x0,-.08)]
    lip=[(-2.16,-.77,-.14),(-1.21,-1.31,-.16),(.24,-1.22,.10),
         (1.52,-.93,-.05),(2.12,-.73,-.12),(2.31,.09,-.20),
         (2.02,.87,-.14),(1.13,1.14,-.075),(-.21,1.42,.04),
         (-1.42,1.26,-.12),(-2.02,1.01,-.26),(-2.36,-.17,-.19)]
    core=[(-1.82,-2.2,-.97),(-.96,-2.64,-.46),(.36,-2.67,-.55),
          (1.04,-2.26,-.65),(1.89,-1.66,-.87),(2.41,-.09,-1.19),
          (2.06,1.11,-1.05),(1.39,1.56,-.96),(-.28,1.79,-.5),
          (-1.16,1.64,-.76),(-2.18,.87,-.98),(-2.38,-.51,-1.22)]
    tone=('#A99070','#BDA785','#D5C1A2','#B9A07C','#C8B291','#948065')
    for j in range(len(edge)):
        a,b=p(*edge[j-1]),p(*edge[j])
        c,d=p(*lip[j-1]),p(*lip[j])
        e,f=p(*core[j-1]),p(*core[j])
        m.tri(a,b,d,face)
        m.tri(a,d,c,tone[(j+2)%6])
        m.tri(c,d,f,tone[(j+3)%6])
        m.tri(c,f,e,tone[j%6])
        m.tri(e,f,p(0,.11,-1.83),'#948367')


def _rockery(m,rng,letters):
    """Tree-side garden rocks, in the coordinate frame of the pond.

    Sweep offset contours to give the slabs a common slant and deep ledges.
    Concavities run vertically through the stack. The shape is interpretive.
    """
    stone=('#C8B699','#B5A487','#A7947A','#97856C','#C4AE8B','#AE9B83')
    dark=('#5E5447','#746853','#82735E')
    moss=('#76843E','#62753B','#83904E')
    def behind_face(x,y,z):
        # Trim protruding ledges in the inscription's local frame. Relax
        # the limit beyond its edges so the rest of the bank stays jagged.
        cx,cy,cz,yaw=_FACE
        u=cos(yaw)*(x-cx)-sin(yaw)*(z-cz)
        w=sin(yaw)*(x-cx)+cos(yaw)*(z-cz)
        v=cos(_TILT)*(y-cy)-sin(_TILT)*w
        depth=sin(_TILT)*(y-cy)+cos(_TILT)*w
        back=max(0,depth+.17-.68*max(0,abs(u)-2.3,abs(v)-1.08))
        return x-sin(yaw)*cos(_TILT)*back,y-sin(_TILT)*back,z-cos(yaw)*cos(_TILT)*back

    def crag(x,z,rx,rz,h,lean,phase):
        n=11
        radii=[rng.uniform(.79,1.14) for j in range(n)]
        for j in (2,6,9):radii[j]*=.75
        profile=[(-.05,1.21),(.19,1.05),(.28,1.09),(.315,.86),(.47,.84),
                 (.5,.975),(.68,.92),(.7,.69),(.78,.72),(.86,.669),(.965,.47),(1,.3)]
        for k,(f,width) in enumerate(profile):
            ring=[]
            for j in range(n):
                t=phase+2*pi*j/n+.069*sin(7*f+j)
                r=radii[j]*width*rng.uniform(.924,1.075)
                ring.append(behind_face(x+lean*f+.11*sin(f*9)+rx*r*cos(t),
                             h*(f+.046*cos(t-.57)+rng.uniform(-.011,.011)),
                             z+.13*sin(f*6+phase)+rz*r*sin(t)))
            if k:
                for i in range(n):
                    a,b,c,d=prev[i-1],prev[i],ring[i],ring[i-1]
                    cols=dark if k in (5,9) or i==6 else stone
                    if k in (3,7,10) and rng.random()<.28:cols=moss
                    m.tri(a,b,c,rng.choice(cols))
                    m.tri(a,c,d,rng.choice(cols))
            prev=ring
        for i in range(n):
            m.tri(ring[i-1],ring[i],behind_face(x+lean,h*1.04,z),rng.choice(stone[:3]))

    # The crest rises above the engraved slab. Leave the water side open.
    for row in [(-4.28,-.66,1.48,1.43,5.96,.56,.5),
                (-4.39,-1.68,.98,.95,4.48,.37,.2),
                (-3.04,-2.03,1.09,1.13,4.90,.22,.32),
                (-3.11,-1.09,.89,.95,2.81,.06,1.2),
                (-4.61,.84,1.08,1.12,4.14,.33,1.3),
                (-3.98,1.53,1.13,.95,2.45,.29,.16),
                (-2.43,-2.81,.89,.76,2.72,.24,2.29),
                (-1.69,-2.98,.97,.85,1.67,.17,1.08),
                (-3.46,.55,1.15,1.21,2.05,.41,.76),
                (-4.89,2.38,.76,.81,1.58,.07,.62)]:
        crag(*row)
    with m.at(*_FACE):
        _inscription(m,letters)
    for x,y,z,size in [(-4.25,.99,2.86,.93),(-4.08,2.24,1.84,.68),
                       (-3.19,2.02,.92,.58),(-2.29,2.72,-2.55,.66),
                       (-2.51,1.45,-1.79,.61),(-1.56,1.7,-2.9,.81),
                       (-3.44,1.45,1.66,.86),(-2.83,.88,1.56,.92)]:
        _fronds(m,rng,x,y-.14,z,size)
    for x,y,z,size in [(-3.81,5.89,-.7,1.37),(-3.66,5.71,-.35,1.03),
                       (-4.01,5.64,-.29,.93),(-3.07,4.86,-2.03,1.18),
                       (-2.71,4.83,-1.75,.98),(-4.7,4.03,.99,.91),
                       (-4.36,4.6,.52,1.07),(-3.64,4.91,.28,.75)]:
        _crown(m,rng,x,y-.16,z,size)
    for x,y,z in [(-4.74,4.03,2.21),(-4.98,3.99,1.90),
                  (-2.06,4.44,-1.46),(-2.46,4.69,-1.26)]:
        _trail(m,rng,x,y,z)


def _crown(m,rng,x,y,z,size):
    """Tapered arching leaves with a midrib and two differently lit halves."""
    for j in range(19):
        a=2.4*j+rng.uniform(-.19,.19)
        r=size*rng.uniform(.29,1.06)
        h=size*1.46-.79*r
        width=size*rng.uniform(.058,.145)
        col=('#86AD39','#ADD148','#779D32','#9CC04B')[j%4]
        def point(f,offset):
            d=r*(.48*f+.52*f*f)
            return (x+cos(a)*d+sin(a)*offset,y+h*f+.34*r*sin(f*pi)-.55*abs(offset),
                    z+sin(a)*d-cos(a)*offset)
        last=(x,y,z)
        edges={}
        for f,w in ((.38,.89),(.72,1.),(1,0)):
            end=point(f,0)
            for side,c in ((-1,col),(1,'#537D31')):
                v=point(f,w*width*side)
                if f==.38:m.tri(last,end,v,c)
                elif w:m.quad(last,end,v,edges[side],c)
                else:m.tri(last,end,edges[side],c)
                edges[side]=v
            last=end


def _trail(m,rng,x,y,z):
    """Small trailing leaf pairs, kept off the inscribed face."""
    p=(x-.31,y+.19,z-.4)
    for i in range(9):
        u,v,w=x+.075*sin(i*.8),y-.153*i,z+.083*cos(.59*i)
        m.beam(p,(u,v,w),.022,'#557033',4)
        for s in (-1,1):
            r=rng.uniform(.125,.25)*(1-.045*i)
            tip=(u+s*r,v-.184,w-.58*s*r)
            fold=(u+.55*s*r+.084,v-.052,w-.32*s*r+.073)
            m.tri((u,v,w),fold,tip,'#95B836')
            m.tri((u,v,w),tip,(u+.26*s*r,v-.141,w-.09*s*r),'#507932')
        p=u,v,w


def _fronds(m,rng,x,y,z,size):
    """Arching pairs of leaf facets with a central fold."""
    for j in range(12):
        t=j*2.4+rng.uniform(-.15,.15)
        w=size*rng.uniform(.048,.12)
        r=size*rng.uniform(.29,.88)
        h=size*1.12-.63*r
        def pt(a,b,lateral=0):
            return x+cos(t)*a-sin(t)*lateral,y+b,z+sin(t)*a+cos(t)*lateral
        q=pt(.41*r,.87*h)
        for s,col in ((1,'#92A842'),(-1,'#557A36')):
            e=pt(.39*r,.76*h,s*w)
            m.tri((x,y,z),e,q,col)
            m.tri(q,e,pt(r,h-.35*r),col)


def _water_garden(m,blob,letters):
    # The school photo shows a dark stone peeking above the surface.
    # Model the little rockery on the tree side, behind the low pebble lip.
    rng=Random(20260508)
    # One low striated stone, isolated from the bank by open water.
    outline=[(-.67,-.04),(-.52,-.36),(-.12,-.49),(.29,-.414),(.51,-.275),
             (.622,.131),(.434,.382),(.132,.451),(-.34,.407),(-.607,.244)]
    for y,r,offset in ((.06,1,0),(.35,.93,.022),(.57,.859,-.022),(.69,.617,-.097)):
        ring=[(x*r+offset,y+.07*cos(i*1.9)-x*.081,z*r)
              for i,(x,z) in enumerate(outline)]
        if y>.06:
            for j,p in enumerate(ring):
                color=('#796C63','#5A5051','#86776F','#716A68','#B1A697')[j%5]
                m.quad(prev[j-1],prev[j],p,ring[j-1],color)
        prev=ring
    for j,p in enumerate(ring):
        m.tri(p,ring[j-1],(-.15,.762,-.136),'#857877' if j%4 else '#B6A99B')
    for i,(x,z) in enumerate(((-1.6,-.32),(-1.38,.02),(-1.13,.27),(-1.38,.452),
                              (-.868,.739),(-.714,.98),(.858,.524),(1.18,.298),
                              (1.438,.17),(1.698,.366),(1.512,.644),(1.153,.755),
                              (1.397,1.034),(.798,1.067),(1.789,.917),(.987,-.846))):
        angle=.2+rng.random()*2*pi
        radius=rng.uniform(.128,.213)
        def edge(j):
            a=angle+j*pi/6
            return x+radius*cos(a),.176,z+.965*radius*sin(a)
        for j in range(11):
            m.tri((x,.17,z),edge(j),edge(j+1),
                  ('#AEC965','#8CB758','#A4C259','#BFD269')[(i+j//7)%4])
    _rockery(m,Random(29018),letters)
    for j in range(13):
        a=2.29+j*.116
        _fronds(m,rng,3.78*cos(a),.18,3.07*sin(a),rng.uniform(.87,1.5))
    for i in range(20):
        a=pi+.132*i
        x,z=3.897*cos(a),3.212*sin(a)
        blob(x,.397,z,.453,.49,.456,('#657D36','#7C9A49','#56703D')[i%3],6,.217)
        for j in range(6):
            b=j*pi/3+a
            top=(x+.494*cos(b),rng.uniform(.722,1.365),z+.494*sin(b))
            for sign in (-1,1):
                m.tri((x,.42,z),top,(x+.193*cos(b)+sign*.091*sin(b),.907,
                      z+.193*sin(b)-sign*.091*cos(b)),('#7A9943','#ABC25B','#5E884C')[j%3])
    # Violet flower heads on slender stems between the stones.
    for x,z in ((.38,-2.21),(.9,-2.102),(1.5,-1.883),(2.69,-.991),(2.962,-.48)):
        for j in range(3):
            X,H,Z=x+rng.uniform(-.206,.243),rng.uniform(1.04,1.73),z+rng.uniform(-.175,.171)
            m.beam((x,.47,z),(X,H,Z),.021,'#59763B',4,.012)
            blob((X+x)/2,(H+.47)/2,(z+Z)/2,.134,.11,.102,'#89A44D',5,.19)
            blob(X,H,Z,.082,.071,.083,('#B36A9F','#D698CA','#C894B0')[j],5)


def build(m,letters,blob):
    m.group('32 - Chuntao Garden')
    with m.at(85.18,28.16,128.38,1.545):
        _dial(m)
    m.group('21 - Sea terrace / red lattice')
    state=getstate()
    try:
        with m.at(75,34.2,102,.99),m.at(-7.56,0,5.7):
            _water_garden(m,blob,letters)
    finally:
        setstate(state)
