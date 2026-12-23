"""West terrace, staff housing, hills and bay. Illustration in the 2017 page frame.

The 2025 pan separates the staff flats, wooded shoulder and lakeside blocks.
The exact courtyard, bank curvature and level changes are inferred. See docs.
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


def _residence(m):
    """Folded light roof and open well seen from the hill in February 2025.

    The outside envelope is visible. The seams between the wings and the
    circulation around the well are illustrative, as are all bay counts.
    """
    box=m.box
    rim, shadow, stone='#b46b5e','#4f5057','#e3d5c6'
    h=5.15
    H=h*6
    def wing(width, bays, exposed):
        box(0,H/2,0,width,H,10.8,stone)
        for side in (1,-1):
            with m.at(0,0,0,0 if side>0 else pi):
                # Deep dark openings interleaved with narrow, pale dividers.
                for i in range(6):
                    y=i*h
                    _facade(m,0,y+.42,5.45,width-.51,4.25,shadow)
                    box(0,y+.19,6.02,width+.1,.46,1.88,CHALK)
                    box(0,y+.42,6.95,width+.1,.22,.18,rim)
                    box(0,y+1.11,6.8,width,.97,.16,'#8f7870')
                    box(0,y+1.65,6.8,width,.16,.28,CHALK)
                    if side==1 and exposed:
                        for j in range(bays):
                            x=(j+.5-bays*.5)*width/bays
                            _facade(m,x+.59,y+1.25,5.52,2.08,2.95,'#495e66')
                            _facade(m,x-1.3,y+1.44,5.55,.82,2.84,'#baa599')
                            _facade(m,x,y+1.71,6.83,.18,3.2,LINTEL)
                for j in range(bays+1):
                    x=(j-bays*.5)*width/bays
                    box(x,H/2,6.19,.64,H,1.65,CHALK)
                    box(x,H/2,7.06,.26,H,.15,stone)
                for i in range(6):
                    box(0,i*h+.37,7.15,width+.76,.24,.11,rim)
        for side in (1,-1):
            box(side*width*.5,H/2,0,.61,H,14.04,CHALK)
            for i in range(1,6):
                box(side*width*.5,i*h+.33,0,.75,.23,14.06,rim)
        box(0,H+.16,0,width+1,.49,14.55,CHALK)
        box(0,H+.55,0,width+1.28,.32,14.75,rim)
        box(0,H+.84,0,width+1.42,.3,14.98,CHALK)
        box(0,H+1.04,0,width-.67,.14,12.9,'#c5bab0')
    # Two parallel runs. Offset ends leave the courtyard open on the left.
    with m.at(0,0,15):
        wing(46,9,True)
    with m.at(-1.9,0,-15,pi):
        wing(42,8,False)
    box(17.27,H/2,0,12.2,H,16.34,CHALK)
    box(17.27,H+.55,0,13.08,.31,16.22,rim)
    box(17.27,H+.84,0,13.33,.29,16.32,CHALK)
    box(17.27,H+1.04,0,11.17,.12,17.17,'#c5bab0')
    for i in range(6):
        box(23.43,i*h+.34,0,.21,.27,16.4,rim)
        box(11.09,i*h+2.6,0,.23,3.15,13.96,GLASS)
        for z in (-4,0,4):
            box(23.41,i*h+2.69,z,.18,2.32,1.57,GLASS)
    # The tall blank shoulder, small rooftop cabin and two projecting posts.
    box(21.68,H*.5+1.28,-13.52,5.19,H+2.56,12.68,CHALK)
    box(21.68,H+2.71,-13.52,5.59,.34,13.23,stone)
    box(13.58,H+2.73,-14.48,10.99,3.38,7.86,CHALK)
    box(13.58,H+4.52,-14.48,11.58,.28,8.52,LINTEL)
    for x in (13.9,16.7):
        box(x,H+6.47,-15.1,.58,3.9,.61,CHALK)
    # Slightly lower projecting end visible against the near tree line.
    with m.at(-27,0,12.68):
        box(0,12.79,0,7.81,25.58,12.25,stone)
        for k in range(5):
            _facade(m,0,k*h+.55,6.18,6.8,3.71,shadow)
            box(0,k*h+1.06,6.65,7.79,1.53,.31,CHALK)
            box(0,k*h+.22,6.32,8,.32,1.17,rim)
        for x in (-3.56,.08,3.56):
            box(x,12.86,6.41,.48,25.72,1.1,CHALK)
        box(0,25.78,0,8.28,.49,14.21,rim)
        box(0,26.22,0,8.47,.44,14.4,CHALK)


def _west(m, tree, block, plate, way, steps):
    m.group('14 - West campus / rebuilt dormitory terrace')
    box = m.box
    # Low wooded shore and the continuous path in front of the buildings.
    bank=[(-108,267),(-97,281),(-83,291),(-64,299),(-42,305),
          (-21,312),(4,318),(31,322),(53,325),(69,322)]
    plate(bank+[(80,301),(51,240),(28,208),(-63,193),(-101,219)],
          5.7,-8,'#8cab64','#8e886f')
    way([(-103,268)]+[(x,z-4) for x,z in bank[1:-1]]+[(64,318),(71,312)],
        4.22,5.88,'#beb8aa')
    way([(-106,267)]+[(x,z-1) for x,z in bank[1:-1]]+[(68,321)],
        1.13,5.87,'#daceb9')
    # The dark pool is separated from the road and the foreground ridge.
    pool=bank+[ (65,336),(42,350),(11,359),(-12,362),(-41,356),
                (-66,344),(-84,331),(-98,314),(-110,289)]
    plate(pool,1.68,-3,'#3d8e85','#6a9072')
    for x,z,w in [(-58,318,13),(-39,331,7),(-21,340,14),(-9,322,6),
                  (-15,347,8),(12,331,14),(23,345,8),(6,354,4)]:
        m.tri((x,1.78,z),(x+w,1.78,z-.11*w+.27),(x+w,1.78,z-.11*w-.27),'#75b4a1')
    for (x,z),(X,Z) in zip(bank,bank[1:]):
        for y in (6.11,6.85):
            m.beam((x,y,z-.8),(X,y,Z-.8),.112,'#dedac9',4)
        for t in (0,.25,.5,.75):
            box(x+t*(X-x),6.2,z+t*(Z-z)-.8,.34,1.55,.34,CHALK)

    plate([(-93,250),(-74,212),(-26,207),(23,211),(39,251),(33,271),
           (2,284),(-28,289),(-67,279),(-86,267)],12,5.52,'#9db06c','#a99d84')
    with m.at(-1,12,252,.226):
        box(-2,.04,0,62,.17,48,'#d5ccbc')
        _residence(m)
    way([(-81,263),(-47,270),(-32,282),(-5,277),(21,272),(30,265)],3.63,12.27)
    way([(-36,280),(-36,286)],4.8,12.24)
    steps(-36,299,5.95,-36,286.6,12.3,5)
    way([(-36,299),(-36,303)],4.8,5.96)
    # Discrete older, shorter blocks beyond the new roof in the pan.
    block(-54,232,12,33,11,4,-.23,'#c59980','#efdfca',False)
    block(-60,256,12,27,10,4,-.27,'#bb775d','#efe6d7',False)
    block(-81,239,12,24,10,3,1.39,'#d6ccc2','#eee7d9',False)
    way([(-78,263),(-76,254),(-74,243),(-69,241),(-39,248)],3.6,12.22)

    # Low, broken red roofs on the water side. Their function is unknown.
    def roof(x,z,width,depth,n,ang):
        with m.at(x,5.7,z,ang):
            top=4.13*n
            box(0,top/2,0,width,top,depth,'#dcc5aa')
            for k in range(n):
                _facade(m,0,4.13*k+.76,depth/2+.04,width-1.42,2.65,'#54636a')
                box(0,4.13*k+.17,depth/2,width+.62,.35,1.51,CHALK)
                _facade(m,0,4.13*k+.87,-depth/2-.05,width-1.57,2.24,GLASS)
                for s in (-1,1):
                    box(s*width/2,k*4.13+2.1,0,.18,2.25,depth*.64,GLASS)
                    box(s*(width/2+.13),k*4.13+2.1,0,.22,2.31,1.22,LINTEL)
            for k in range(7):
                box((k-3)*(width-.62)/6,top/2,depth/2+.16,.47,top,.78,CHALK)
            a,b=width*.5+.61,depth*.5+.61
            x1,x2=-a+b*.75,a-b*.75
            box(0,top,0,a*2,.45,b*2,CHALK)
            for s in (-1,1):
                m.quad((-a,top+.25,b*s),(a,top+.25,b*s),
                       (x2,top+2.48,0),(x1,top+2.48,0),'#c55a42')
                m.tri((a*s,top+.25,-b),(a*s,top+.25,b),(x2*s,top+2.48,0),'#ad4937')
            box(0,top+2.47,0,2*x2,.3,.36,'#d06b50')
    roof(-9,297,24,11,2,-.21)
    roof(14,291,16,11,3,.11)
    roof(28,306,13,9,2,-.12)
    way([(4,314),(5,306),(15,304),(25,298),(38,282),(56,288),(72,300)],3.8,5.98)
    way([(69,312),(63,305),(52,299),(45,288)],3.14,5.94)
    plate([(55,281),(94,305),(90,315),(67,307),(53,299)],5.74,-3,'#a2b87b','#948b70')
    steps(72,300,5.91,91,309,17.22,4.5)
    way([(91,309),(107,305),(116,305)],3,17.14)

    # Wooded saddle between the residence and staff flats. Keep the red
    # roofs, courtyard and approach visible from the west camera.
    plate([(34,235),(49,207),(82,205),(105,225),(87,258),(69,276),(40,269)],
          13,-1,'#729c57','#8c9070')
    plate([(43,242),(61,215),(79,216),(95,228),(80,254),(67,265),(48,257)],
          19,12.8,'#76a268','#839460')
    for x,z,y,h in [(43,249,13,14),(55,230,19,18),(65,255,19,17),(77,238,19,23),
                    (78,224,19,18),(88,250,13,18),(59,262,13,16),(44,261,13,13),
                    (66,269,13,15),(78,213,13,20),(34,234,5.7,16),(32,256,12,14),
                    (-90,277,5.7,14),(-72,285,5.7,13),(-53,290,5.7,12),(-26,299,5.7,12),
                    (-23,302,5.7,8),(-2,307,5.7,10),(37,304,5.7,15),(51,310,5.7,12),
                    (47,298,5.7,13),(-39,257,12,9),(-28,219,12,12),(-5,214,12,12),
                    (-85,256,12,9),(-71,219,12,15),(-50,214,12,17),(-17,218,12,14),
                    (-66,247,12,8),(-97,266,5.7,12),(-44,275,12,10),(-57,272,12,9),
                    (23,303,5.7,8),(28,288,5.7,10),(57,278,5.7,14),(9,213,12,15)]:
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
        west=min(max(-x-116,x-70,193-z,z-373),
                 max(-x-28,x-80,41-z,z-201))
        mask=ease(min(dist,track,west)/92)*ease((z-coast(x))/82)
        base=(peak(667,-32,260,190,134)+peak(916,210,260,300,118)
              +peak(1140,-240,310,270,104)+peak(394,-141,120,87,63)
              +peak(109,-73,129,95,45)+peak(-209,151,184,93,57)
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
    for x,z in [(-77,357),(-55,368),(-30,379),(7,378),(51,355),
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
