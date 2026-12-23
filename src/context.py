"""West terrace, staff housing, hills and bay. Illustration in the 2017 page frame.

The lower-left staff flats on the old map are kept separate from the western
dormitories. The west estate is an extrapolation, not a survey. See docs.
"""
from math import sin, cos, pi, exp, hypot
from random import Random


CHALK = '#f4ecdc'
LINTEL = '#e7dcc6'
GLASS = '#3e6571'
TILE = '#c66c47'
SHADOW = '#48616b'


def _facade(m, x, y, z, w, h, color):
    """A recessed strip of glazing on the surface of masonry."""
    m.quad((x-w/2, y, z), (x+w/2, y, z), (x+w/2, y+h, z), (x-w/2, y+h, z), color)


def _west(m, tree, block, plate, way, steps):
    m.group('14 - West campus / rebuilt dormitory terrace')
    box = m.box
    # The high side rises towards the main site. Both terraces are finished.
    plate([(-62,266),(-30,216),(25,210),(44,239),(53,278),(68,315),
           (39,337),(-32,325),(-57,309)], 10, -12, '#96b168', '#938c73')
    plate([(-46,249),(-22,222),(26,219),(46,269),(21,280),(-34,273)],
          15, 9.7, '#a6ba75', '#a8a18a')
    plate([(-41,282),(29,281),(46,313),(17,322),(-45,309)], 10.18, 9.9,
          '#e1d5b9', '#a79984')
    way([(-31,280),(-5,285),(28,282),(41,277)], 4, 10.37)
    way([(-39,276),(-45,290),(-42,312),(33,320),(51,306)], 4, 10.24)
    way([(-30,263),(-10,265),(8,266),(32,262)], 4, 15.14)
    way([(0,256),(1,265)], 6, 15.2)
    way([(-43,281),(-31,280)], 4, 10.37)
    way([(42,279),(49,302),(52,306)], 3.6, 10.32)
    steps(-8,283,10.38,-8,267,15.25,7)
    # Approach from the wooded side. The exposed edge carries a retaining wall.
    plate([(38,272),(59,281),(91,308),(90,316),(56,296),(41,283)],
          10.12, -3, '#bcc088', '#8e856e')
    way([(40,278),(56,288),(77,304)], 4, 10.39)
    steps(77,304,10.42,91,309,17.22,4.5)
    way([(91,309),(107,305),(116,305)], 3, 17.14)

    # One replacement building, six storeys in the 2021 public proposal.
    # Rhythm, hues, roofline and bay width are purposely schematic.
    with m.at(-1,15,246,.086):
        h, n, span = 5.15, 6, 55
        H = n*h
        box(0,H/2,0,span,H,14,CHALK)
        for side in (1,-1):
            with m.at(0,0,0,0 if side > 0 else pi):
                for i in range(n):
                    y = i*h
                    _facade(m,0,y+.56,7.04,span-2,3.86,SHADOW if side==1 else GLASS)
                    box(0,y+.14,7.95,span+.1,.45,2.04,CHALK)
                    box(0,y+1,8.86,span-.52,1.45,.32,'#d6c3ac')
                    box(0,y+1.81,8.86,span-.56,.18,.44,CHALK)
                for j in range(12):
                    x = (j-5.5)*4.82
                    box(x,H/2,7.12,.91,H,.55,LINTEL)
                    box(x,H/2,8.96,.48,H,.52,CHALK)
                for x in (-24,24):
                    box(x,H/2,9.36,6.25,H,.55,CHALK)
                    _facade(m,x,1.26,9.7,2.32,H-3.02,'#63848b')
                    for k in range(1,n):
                        _facade(m,x,k*h,9.74,2.36,.92,LINTEL)
        box(0,H+.4,0,span+1.1,.91,19.6,CHALK)
        box(0,H+.95,0,span-.1,.32,17.9,'#b5beb6')
        for side in (-1,1):
            box(side*23.96,H+1.85,4.4,6.12,2.89,8,CHALK)
            box(side*23.96,H+3.4,4.4,6.66,.29,8.64,'#b6aca0')
        box(0,4.16,10.77,10,.54,4.54,CHALK)
        for x in (-4,4):
            box(x,2.04,12.2,.49,4.08,.49,LINTEL)
        for side in (-1,1):
            for k in range(n):
                box(side*27.56, k*h+2.68, 0, .18, 2.45, 4.25, GLASS)
    # Existing neighbouring blocks, no letter or building name assigned.
    block(-13,299,10.19,42,11,4,-.121,'#ce8756','#f5e7cb')
    block(25,301,10.18,30,11,4,1.82,'#d7915f','#eee7d9')
    for x,z,y,h in [(-27,266,15,9),(17,263,15,11),(25,267,15,12),(-48,279,10,9),
                    (-24,314,10,12),(6,320,10,8),(38,310,10,12),(42,294,10,9),
                    (50,282,10,11),(-37,259,15,13),(21,225,15,12),(-17,229,15,10)]:
        tree(x,y,z,h)


def _flats(m, block, way, plate):
    """The teacher housing ensemble, including the arcaded link in the press photo."""
    m.group('19 - Staff housing / curved gallery')
    box = m.box
    # Retain the older L-shaped mass distinct from the bowed section.
    block(126,316,17,43,11,4,.02,'#bc7549','#f8e7cc',False)
    block(130,290,17,40,11,4,.022,'#c67d54','#f4e4ca',False)
    block(96,293,17,31,10,4,2.04,'#ce7749','#f6e6c7',False)
    way([(150,305),(116,305)], 3.7, 17.16)
    with m.at(144,17,253,.61):
        # A pale curved loggia around a glazed cylindrical core.
        plate([(-26,16),(-25,-4),(-8,-13),(10,-13),(27,-6),(26,16)],
              .29, -4, '#dacfb4', '#a5a18f')
        for level in range(5):
            for i in range(14):
                def point(j, r, dy):
                    a = (j-7)*.151
                    return (r*sin(a), .32+level*4.86+dy, 11.62-r*cos(a))
                a,b,c,d = point(i,16,0),point(i+1,16,0),point(i+1,20,0),point(i,20,0)
                m.quad(a,b,c,d,'#c5bcae')
                m.quad(a,b,point(i+1,16,1.56),point(i,16,1.56),CHALK)
                m.quad(d,c,point(i+1,20,1.56),point(i,20,1.56),LINTEL)
                m.quad(point(i,16,1.56),point(i+1,16,1.56),point(i+1,20,1.56),point(i,20,1.56),CHALK)
                if level<4 and i%2==0:
                    x,y,z=point(i,17,.1)
                    box(x,y+2.36,z,.83,4.84,.92,LINTEL)
        def drum(x,z,low,high,radius,color):
            m.beam((x,low,z),(x,high,z),radius,color,15)
        drum(0,-2,.25,22.5,5.65,CHALK)
        drum(0,-2,22.5,23,6.65,TILE)
        box(0,10.4,3.48,3.24,19,.78,'#61959b')
        for i in (-1,0,1):
            box(1.51*i,10.5,3.93,.18,19.2,.27,CHALK)
        for s in (-1,1):
            with m.at(s*18,.31,3,-s*.28):
                box(0,9.72,0,10.9,19.44,16.1,CHALK)
                drum(0,7,0,19.48,4.67,CHALK)
                for i in range(4):
                    drum(0,7,1.52+i*4.86,4.14+i*4.86,4.84,GLASS)
                    for a in (-1.13,-.44,.44,1.13):
                        box(sin(a)*4.8,2.8+i*4.86,7+cos(a)*4.8,.59,2.71,.59,CHALK)
                    _facade(m,0,i*4.86+1.26,8.12,10.53,2.39,GLASS)
                    box(5.5*s,2.7+4.86*i,0,.4,2.67,13.85,GLASS)
                    box(6*s,1.28+4.86*i,0,1.5,1.06,14,CHALK)
                box(0,19.57,0,11.65,.53,17.3,LINTEL)
                box(0,19.98,0,11.83,.43,17.45,TILE)
                box(0,20.2,0,8.7,.32,14.37,'#c6b7a1')
                drum(0,7,19.43,20.65,4.99,CHALK)


def _landscape(m, blob):
    """Continuous coast with low foreground shoulders and a rising eastern ridge."""
    m.group('15 - Queshi / wooded slopes')
    rng = Random(1877)
    rnd, pick = rng.uniform, rng.choice

    def ease(v):
        t=max(0,min(1,v))
        return t*t*(3-2*t)

    def coast(x):
        return -198-.32*(x-320)+28*sin(x*.009)-17*sin(x*.018)

    def hill(x,z):
        def peak(px,pz,rx,rz,h):
            return h*exp(-((x-px)/rx)**2-((z-pz)/rz)**2)
        # Clearance against both lobes of the site, including the rotated stadium.
        dist=max(-x+27,z-328,-z+16,x-473,x-z-382)
        u=(x-z-276)*.7071
        track=hypot(u-max(-57,min(57,u)),(x+z-770)*.7071)-78
        west=max(-x-55,x-63,206-z,z-323)
        mask=ease(min(dist,track,west)/92)*ease((z-coast(x))/82)
        base=(peak(667,-32,260,190,134)+peak(916,210,260,300,118)
              +peak(1140,-240,310,270,104)+peak(394,-141,120,87,63)
              +peak(109,-73,129,95,45)+peak(-209,123,212,123,70)
              +peak(-410,341,224,221,112)+peak(-66,516,160,116,55)
              +peak(560,550,174,135,39)+peak(820,688,302,221,78)
              +peak(225,721,245,167,65)+peak(-427,865,307,245,106))
        texture=(.97+.071*cos(x*.062-z*.024)+.081*sin(x*.029+z*.044)
                 +.093*cos(z*.015+x*.034)+.04*sin(z*.091-x*.126))
        return -.76+mask*(base*texture+5.6)+.26*sin(x*.092)*cos(z*.12)

    xs=[-950,-726,-555,-445,-352,-245,-168,-114]+list(range(-75,786,24))+[810,862,925,1000,1090,1210,1340,1480,1620]
    zs=[-640,-500,-390,-310,-240,-187,-140,-107,-79,-55]+list(range(-34,515,23))+[561,627,714,809,956,1145,1360]
    boundary=[(x,-1.31,coast(x)) for x in xs]
    row=boundary
    woods=['#608c5f','#669361','#629265','#729a63','#679267','#799e69']
    deep=['#447659','#518360','#4a8059','#5c8a5b','#639267','#538756']
    # Vary the samples as well as the seams to avoid a visible square grid.
    for j,z0 in enumerate(zs):
        nxt=[]
        for i,x0 in enumerate(xs):
            x=x0+(rnd(-6,6) if 0<i<len(xs)-1 else 0)
            z=max(coast(x)+6+j*3,z0+rnd(-6,6))
            y=hill(x,z)
            nxt.append((x,y,z))
            if not i:
                continue
            a,b,c,d=row[i-1],nxt[i-1],nxt[i],row[i]
            tint=deep if y>42 else woods
            if rng.random()<.5:
                m.tri(a,b,c,pick(tint));m.tri(c,d,a,pick(tint))
            else:
                m.tri(b,c,d,pick(tint));m.tri(d,a,b,pick(tint))
            if -220<x<872 and -157<z<566 and y>3 and rng.random()<.64:
                r=rnd(10,23)
                blob(x,y+1,z,r,r*.79,r*.95,pick(deep+woods),5,.18,.78)
                if rng.random()<.16:
                    blob(x-1,y+6,z-2,9,rnd(8,15),10,pick(['#abac93','#999e8e','#b6b094']),6,.16)
        row=nxt

    # Fill the foreground ridge with broad clumps. Keep a low saddle in
    # front of the running track rather than raising individual high trees.
    for _ in range(119):
        x,z=rnd(-165,758),rnd(511,780)
        r=rnd(15,42)
        blob(x,hill(x,z)-4,z,r,r*.69,r*.9,pick(deep+woods),6,.14,.76)
    for x,z in [(-49,322),(-28,334),(-4,342),(12,347),(45,339),
                (126,353),(169,348),(224,351),(384,372),(532,373),(595,328)]:
        blob(x,hill(x,z)+1,z,17,11,15,pick(woods),6,.12,.8)
    m.group('16 - Inner bay / opposite skyline')
    # Four strips of water have identical shared edges, never coplanar overlaps.
    def far(x):
        return coast(x)-445+35*cos(x*.007)
    row=boundary
    for t,col in ((.065,'#72b4b0'),(.26,'#72b4ba'),(.83,'#7cb4c0'),(1,'#88bfc2')):
        nxt=[(x,-1.31,(1-t)*coast(x)+t*far(x)) for x in xs]
        for i in range(1,len(xs)):
            m.quad(row[i-1],row[i],nxt[i],nxt[i-1],col)
        row=nxt
    for i in range(1,len(xs)):
        a,b=row[i-1],row[i]
        m.quad(a,b,(b[0],-1.31,b[2]-171),(a[0],-1.31,a[2]-171),'#96b8ae')
    # Thin broken reflections in the channel.
    for _ in range(208):
        x=rnd(-869,1437);z=coast(x)-rnd(48,380);w=rnd(3,29)
        m.tri((x,-.95,z),(x+w,-.95,z-.3*w+1.27),(x+w,-.95,z-.3*w-1.27),
              pick(['#99cfcd','#b7d9cd','#99c9c6','#9abfcb']))
    # Three depth planes with compressed atmospheric contrast. No real addresses.
    for tier in range(3):
        for i in range(59):
            x=-865+i*40+rnd(-5,5)+tier*13
            z=far(x)-31-tier*51+rnd(-6,6)
            height=(rnd(13,39)+tier*11)*(1+.85*rng.random()**4)
            color=pick(['#cad5d2','#b6c9c7','#b1c3c5','#a9c2c0','#c6cfc8'])
            w=rnd(21,32)
            with m.at(x,-1.31,z,.31):
                m.box(0,height/2,0,w,height,rnd(13,28),color)
                if height>46:
                    m.box(0,height+1.86,0,w*.65,3.84,10,'#b7c9c6')


def build(m, tree, block, blob, plate, way, steps):
    _west(m, tree, block, plate, way, steps)
    _landscape(m, blob)
    _flats(m, block, way, plate)
