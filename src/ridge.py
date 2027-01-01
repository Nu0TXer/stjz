"""The upper courts and sea-facing ridge. Heights use the illustrated map frame.

Deliberately independent of the hall's lower apron.  Geometry is drawn from
public views, not surveyed footprints. See docs/实拍复核.md for uncertainties.
"""
from math import sin, cos, pi, hypot, atan2
from random import getstate, setstate, Random
from academy import _window, _panel, WHITE, STONE, TRIM, SHADE

IRON = '#536466'
TILE = '#BE6250'


def _sports_hall(m, plate, letters):
    """Pale vaulted roof with a rounded perimeter, ribs and a recessed arcade."""
    m.group('20 - Sports and arts hall / estimated')
    box, beam = m.box, m.beam
    with m.at(12, 17, 59, -.22), m.scaled(1.055,1,1.14):
        plate([(-35,-19),(28,-22),(36,-14),(36,23),(27,32),(-30,32),
               (-37,15)],0,-20,'#B8BEAF','#898F7C')
        # Entrance apron and low planted verge. Paving seams are illustrative.
        box(0,.016,25.85,23,.06,11.2,'#D5D0C2')
        for i in range(-5,6):box(i*2.25,.06,25.85,.056,.025,11.25,'#BAB7AB')
        for i in range(5):box(0,.059,22.65+i*2.14,23,.024,.063,'#B6B5AA')
        for s in (-1,1):
            for x,z,w,d in [(18.8,19.5,11.9,2.37),(29.05,11.92,1.54,5.63),(16.69,23.45,3.34,1.81)]:
                box(s*x,.32,z,w,.73,d,'#989C8D')
                box(s*x,.97,z,w-.27,.92,d-.27,'#718B52')
        n=52
        def point(i, y, factor=1):
            a=i*2*pi/n
            return 31*factor*cos(a),y,18.3*factor*sin(a)
        def ring(y,top,r,c):
            for i in range(n):
                m.quad(point(i,y,r),point(i+1,y,r),point(i+1,top,r),point(i,top,r),c)
        ring(0,15,.943,'#DDDCD2')
        # The stairs end on the sports deck. Keep the pool glazing below its sill.
        for y,top,bar in ((1.02,3.82,3.03),(7.1,13.11,11.58)):
            ring(y,top,.949,'#62828C')
            ring(bar,bar+.22,.953,TRIM)
            ring(top+.04,top+.53,.99,WHITE)
        ring(4.34,4.50,.99,TRIM)
        for i in range(n):
            beam(point(i,0,.958),point(i,14.6,.958),.46 if i%2==0 else .16,TRIM,5)
        ring(14.3,15.46,1.014,'#E9EAE5')
        ring(14.08,14.35,1.016,'#727E80')
        def shell(i,k):
            t=k*pi/20
            return point(i,15.44+6.2*sin(t),1.015*cos(t))
        for i in range(n):
            for k in range(10):
                m.quad(shell(i,k),shell(i+1,k),shell(i+1,k+1),shell(i,k+1),
                       ('#F2F3EF','#E9EDEB','#F6F5EF')[i%3])
        # Longitudinal seams track the curvature instead of flat roof decals.
        for t in (-.73,-.35,0,.35,.73):
            r=(1-t*t)**.5
            def rib(k):
                a=pi*k/20
                return 31.47*r*cos(a),15.52+6.21*r*sin(a),18.57*t
            for i in range(20):
                beam(rib(i),rib(i+1),.113,'#9EAFB5',4)
        from gym_court import entrance
        entrance(m,letters)
        z=-16.5
        for x in range(-18,19,6):
            t=x/31
            zz=z*(1-t*t)**.5
            with m.at(x,0,zz,atan2(z*x,31**2*(1-t*t)**.5)):
                box(0,12.86,-1.13,4.69,.16,.98,'#D9DBD0')


def _lattice(m):
    """An original double-line 金中 motif. No facsimile of the artwork or texture."""
    red, dark, bright='#E93123','#9C261F','#FF5544'
    paths=[
        [(-.32,3.65),(-.44,3.66),(-.68,4.81),(-1.85,5.87),(-2.75,6.64),
         (-3.26,6.92),(-3.8,6.13),(-4.71,4.99),(-5.71,4.12),(-6.51,3.71)],
        [(-4.69,4.75),(-3.47,4.86),(-1.96,4.97)],
        [(-5.23,3.54),(-3.8,3.63),(-1.5,3.78)],
        [(-3.1,4.72),(-3.26,2.86),(-3.2,1.11)],
        [(-4.88,2.74),(-4.47,2.41),(-4.15,1.85)],
        [(-1.6,2.97),(-2.33,1.85)],
        [(-5.8,1.03),(-3.3,1.4),(-.71,1.45)],
        [(1,5.17),(1.1,3.29)],[(1,5.17),(3.37,5.3),(6.01,5.46),(5.36,3.59)],
        [(1.08,3.31),(3.75,3.56),(5.49,3.59)],
        [(3.43,7.17),(3.49,4.12),(3.44,1.3),(3.61,.71)]]
    for z in (-.15,.15):
        for idx,line in enumerate(paths):
            w=.32 if idx in (0,6,10) else .26
            for (x,y),(u,v) in zip(line,line[1:]):
                l=hypot(u-x,v-y)
                dx,dy=w*(y-v)/l,w*(u-x)/l
                for side in (-1,1):
                    m.beam((x+side*dx,y+side*dy,z),(u+side*dx,v+side*dy,z),.104,red,5)
                steps=max(2,round(l/.31))
                def pt(k):
                    s=(-1)**k
                    return (x+(u-x)*k/steps+s*dx,y+(v-y)*k/steps+s*dy,z)
                for j in range(steps):
                    m.beam(pt(j),pt(j+1),.063,bright if z>0 else dark,4)
                m.beam((x-dx,y-dy,z),(x+dx,y+dy,z),.091,red,5)
                m.beam((u-dx,v-dy,z),(u+dx,v+dy,z),.091,red,5)
            for x,y in line:
                m.beam((x,y,-.23),(x,y,.23),.106,red,5)
    for x,h in [(-5,1),(-3.2,1.3),(-1.2,1.33),(3.5,.69)]:
        m.beam((x,0,0),(x,h,0),.081,IRON,6)


def _lookout_pool(m, blob):
    """Garden pool beside the tree. Only part of the bank is visible in 2025.

    Use the old basin as a scale cue, not as a surveyed waterline. Local +z
    faces the stairs. Keep the central hexagonal paving clear of the bank.
    """
    rng=Random(527767795)
    stone=('#AA7951','#BB9165','#D1A974','#956844','#C59766','#B58963')
    gravel=('#A98D70','#B8A68D','#D0B394','#8D7864','#C3AA87')
    def bank(t,offset=0):
        r=2.23+.12*sin(3*t+.35)+.10*cos(5*t)+.17*sin(2*t)+offset
        return 1.18*r*sin(t),.89*r*cos(t)
    def point(t,d,y):
        x,z=bank(t,d)
        return x,y,z

    # A dark strip at the foot of the wall, then shallow, staggered pebble
    # courses. Share the exact inner edge with the flat water triangles.
    n=44
    for i in range(n):
        a,b=2*pi*i/n,2*pi*(i+1)/n
        prev=None
        for d,y,col in ((.53,-.04,None),(.46,.51,'#896B46'),(.37,.57,'#B89A6F'),
                        (.05,.55,'#8D795B'),(0,.50,'#AA8F74'),(0,.19,'#695C46'),
                        (0,.16,'#484632'),(-.19,.16,'#315750'),(-.48,.16,'#386963')):
            edge=point(a,d,y),point(b,d,y)
            if prev:
                m.quad(*prev,edge[1],edge[0],col)
            prev=edge
        m.tri((0,.16,0),*edge,'#478579')
    for row in range(3):
        count=52+row
        for i in range(count):
            t=(i+.47*row+rng.uniform(-.09,.09))*2*pi/count
            h=.249+row*.112+rng.uniform(-.017,.017)
            # Set the same staggered pebbles on both sides of the coping.
            p=point(t,-rng.uniform(.03,.07),h)
            corners=[point(t+dt,.018,h+dy) for dt,dy in
                     ((-.065,0),(-.026,.057),(.054,.043),(.056,-.034),(-.03,-.048))]
            col=rng.choice(gravel)
            for j,v in enumerate(corners):
                m.tri(p,v,corners[j-1],col if j<3 else '#73624F')
            outside=point(t,.55,h)
            for j in range(5):
                a,b=corners[j],corners[j-1]
                m.tri(outside,(a[0]*1.21,a[1],a[2]*1.21),
                      (b[0]*1.21,b[1],b[2]*1.21),col if j<3 else '#897357')

    # Embed varied, angular stones in the edge, with larger outcrops towards
    # the tree and lower ones along the approach. No continuous capstone.
    for i in range(33):
        t=2*pi*(i+rng.uniform(-.16,.16))/33
        x,z=bank(t,rng.uniform(.26,.41))
        r=rng.uniform(.26,.49)*(1-.20*sin(t)-.15*cos(t))
        # Low at the open lip, increasingly rugged towards the rockery.
        # Small gaps reveal the pale pebble courses at oblique angles.
        h=r*rng.uniform(.61,1.34)
        if cos(t)>-.04 and sin(t)>-.75:
            h*=.46
            r*=.73
        blob(x,.552,z,r*1.18,h,r*.95,rng.choice(stone),6,.24)
    for t in (3.82,4.21,4.53,4.88,5.18):
        x,z=bank(t,.70)
        blob(x,.39,z,.74,rng.uniform(.56,1.02),.69,rng.choice(stone),6,.22)
    for t in (1.51,1.83,1.98,2.26,2.96,3.35,3.76,4.43,4.95,5.02,5.11):
        x,z=bank(t,.46)
        blob(x,.52,z,.33,.32,.31,'#728541',5,.20)
        for j in range(3):
            a=t+2*pi*j/3
            end=(x+.34*sin(a),rng.uniform(.9,1.61),z+.34*cos(a))
            m.beam((x,.41,z),end,.032,'#675638',4,.013)
            for k in range(3):
                b=a+2.1*k
                blob(end[0]+.105*sin(b),end[1]-.105*k,end[2]+.105*cos(b),
                     .16,.115,.14,('#ACBA62','#809E43','#52723F')[k],4,.2)
    for x,z,w in ((-1.29,.32,.54),(-.81,.42,.28),(.48,-.96,.61),
                  (.87,-.83,.37),(.66,.9,.56),(.10,.99,.25)):
        m.quad((x-w/2,.173,z),(x-.07,.173,z+.022),
               (x+w/2,.173,z),(x+.08,.173,z-.019),'#93B9A4')


def _deck_furniture(m, blob):
    """Jointed pale stone plinth and irregular planting pockets in 2025 views.

    The plaque is represented by its shape, without invented inscriptions.
    The perimeter drawn in OSM 527767781 includes the adjoining garden;
    it is not the outline of the paved deck.
    """
    state=getstate()
    rng=Random(417)
    stone=('#C4A293','#D7C1B5','#BF9D88','#D2B8AE','#E1C9B6')
    with m.at(0,0,-4.8,.155):
        for row in range(3):
            for i in range(-4,4):
                x=1.91*i+(row%2)*.96
                a,b=max(-6.75,x),min(6.75,x+1.91)
                if a>=b:continue
                m.box((a+b)/2,.287+.462*row,0,b-a-.027,.443,2.25,rng.choice(stone))
        m.box(0,1.485,0,13.66,.142,2.39,'#E3CFC6')
        m.box(-.13,.748,1.162,3.28,1.052,.09,'#98A3A5')
        m.box(-.13,.748,1.207,3.04,.834,.015,'#7B8A90')
        for side in (-1,1):
            for k in (-1,1):
                m.beam((-.13+1.495*side,.748+k*.401,1.21),
                       (-.13+1.495*side,.748+k*.401,1.246),.036,'#BCC8C6',6)
        with m.at(0,1.53,0):_lattice(m)
    # Tree side of the approach, facing the red lattice. Offset estimated.
    with m.at(-7.56,0,5.7):
        _lookout_pool(m,blob)
    setstate(state)


def _garden_edges(m, rim, blob):
    """View from the steps, BV1FrYR6zEjN at 03:01. Keep the centre walk open."""
    def lawn(cx, cz, outline):
        for i, (x, z) in enumerate(outline):
            u, v = outline[i-1]
            a, b = (x,.105,z), (u,.105,v)
            m.tri((cx,.17,cz),a,b,('#8FAE54','#91AF59','#94B15D')[i%3])
            m.quad(a,(x,0,z),(u,0,v),b,'#758B48')

    # Looking towards the characters, the hedge ends to the left of 金.
    # The stones and the fallen timber meet the back of the existing bank.
    lawn(-10.6,1.9,[(-14.65,-2.1),(-7.73,-3.66),(-7.42,.1),(-6.98,2.6),
                    (-8.2,3.77),(-11,5.9),(-14.55,5.18)])
    with m.at(-10.76,0,-2.08,.18):
        m.box(0,.83,0,6.29,1.53,1.61,'#44703B')
        for j in range(7):
            x=(j-3)*.88
            m.box(x,1.31,0,.909,1.22+.044*(j%3),1.75+.071*(j%2),
                  ('#587F39','#618B3F','#56853F')[j%3])
            blob(x,1.94,.54,.61,.23,.46,'#7EAA49',5,.16)
    m.beam((-11.4,.47,4.04),(-8.87,.77,3.11),.39,'#614838',8,.32)
    m.beam((-9.67,.67,3.39),(-9.39,1.13,3.12),.19,'#5A4433',6,.12)
    for x,z,size in [(-9.05,3.03,.64),(-8.33,2.8,.46),(-7.54,2.9,.53)]:
        blob(x,.44,z,size,.89*size,size*.94,'#B28A61',6,.24)

    # A second, low crown stands between the walkway and the tall side tree.
    lawn(9.2,3.83,[(4.23,.41),(10.86,.11),(13.74,1.17),(14.28,4.55),
                    (10.57,7.07),(6.07,7.94),(4.67,4.81)])
    with m.at(8.38,.13,2.92):
        trunk='#634C38'
        m.beam((0,-.1,0),(-.25,1.51,.05),.34,trunk,7,.245)
        m.beam((-.25,1.48,.05),(.23,2.97,-.08),.253,trunk,7,.12)
        for x,y,z,r in [(-1.51,2.13,.35,1.32),(1.32,2.19,.38,1.27),
                         (-.78,2.49,-.94,1.34),(.32,3.03,-.13,1.59)]:
            m.beam((-.24,1.46,.04),(x,y,z),.144,trunk,6,.066)
            blob(x,y,z,r,.51,.81*r,'#34643A',7,.12)
            for i in range(4):
                a=i*pi/2+.54
                blob(x+.52*r*cos(a),y+.33,z+.38*r*sin(a),r*.63,.49,.52*r,
                     ('#4C8043','#557F36','#54863C','#639342')[i],6,.15)

    # Pale blocks follow the curved railing in short straight segments.
    for k in (15,18):
        x,z=rim(k)
        u,v=rim(k+3)
        length=hypot(u-x,v-z)-.14
        with m.at((x+u)/2,0,(z+v)/2,atan2(z-v,u-x)):
            m.box(0,.418,1.37,length-.32,.82,.94,'#BDCBC6')
            m.box(0,.87,1.37,length,.21,1.13,'#F1EFE7')


def _lookout(m, plate, blob, tree):
    m.group('21 - Sea terrace / red lattice')
    box, beam = m.box, m.beam
    # The camera looks out across the hall roof with the bay beyond.
    with m.at(75,34.2,102,.99):
        def rim(i):
            a=-1.56+3.12*i/24
            return 17*sin(a),5-16*cos(a)
        outline=[rim(i) for i in range(25)]+[(7,10),(-12,14)]
        plate(outline,0,-10,'#BC928A','#ABA298')
        silver='#CAD7D6'
        for i,j in (rim(0),rim(24)):
            beam((i,0,j),(i,2.95,j),.113,silver,6)
        for k in range(24):
            x,z=rim(k);u,v=rim(k+1)
            beam((x,.12,z),(u,.12,v),.24,'#E2D3C0',4)
            if k and k%3==0:beam((x,0,z),(x,2.95,z),.107,silver,6)
            for y in (.71,1.43,2.14,2.89):
                beam((x,y,z),(u,y,v),.112 if y>2.8 else .066,silver,5)
        # Rows of flush, alternating hexagonal pavers in the central area.
        for r in range(-10,14):
            for c in range(-15,16):
                x=.908*c+.454*(r%2);z=2+r*.787
                if x*x+(z-5)**2>219 or z>10.6-.21*x or .52*x+z>12.7:continue
                def p(i):
                    t=i*pi/3
                    return x+.507*sin(t),.028,z+.507*cos(t)
                # Set the grey courses into the same mesh as the pink pavers.
                # Each odd row is offset half a tile towards the right.
                band=(c==0 and z>=-3.53 or r in (-2,5) and -6.12<x<6.4)
                palette=('#A29188','#AE9F96','#AA9A92','#BCAAA0') if band else (
                    '#DCACA4','#E1B0A8','#D8A29B','#DFADA7')
                colour=palette[(r*r+c*3)%4]
                for k in range(4):
                    m.tri(p(0),p(k+1),p(k+2),colour)
        for x in (-13.36,13.32):
            # Retain the left trunk position and lift the canopy above the crest.
            if x<0:
                with m.at(x,0,3.32),m.scaled(.8,1.26,.8):
                    tree(0,0,0,13.7)
            else:tree(x,0,3.32,12.34)
            for j in range(3):
                t=j*pi*2/3
                beam((x+1.7*cos(t),0,3.32+1.7*sin(t)),(x,4.72,3.32),.114,'#81634B',5)
            for j in range(9):
                t=j*pi/5
                blob(x+2.3*sin(t),.45,3.32+2.38*cos(t),.81,.66,.8,'#94826F',6)
        # Support stays, a stone-edged planting bed and the return rails
        # at each tree. Leave a clear walk between the trees.
        state=getstate()
        for side in (-1,1):
            x=13.34*side
            beam((x,.025,3.32),(x,.14,3.32),2.22,'#7B9258',14)
            for j in range(8):
                angle=j*.34+.45
                blob(x-side*2.42*sin(angle),.57,3.32+2.31*cos(angle),
                     .54,.62,.61,('#63814A','#7C9949','#95AF66')[j%3],5)
            for j in range(5):
                t=j*.94
                beam((x+.87*cos(t),.03,3.32+.75*sin(t)),
                     (x+.12,3.03,3.22),.22,'#D8CCB9',5,.13)
            for j in range(4):
                beam((x,4.4+j*.13,3.32),(x,4.48+j*.13,3.32),.77,'#A78C6C',8)
        _garden_edges(m,rim,blob)
        setstate(state)
        _deck_furniture(m,blob)


def _lab_threshold(m):
    """Inferred glazed bay at the end of the level Baibu footbridge.

    The bridge is slightly skew to the wall. Its centre projects to 7.56
    in this (reversed) facade frame. The sill runs under both deck corners.
    """
    with m.at(7.56,.96,0):
        m.box(0,-.081,.31,3.39,.15,.69,'#CAC4B6')
        _panel(m,0,1.43,.044,3.27,2.86,'#334851')
        for side in (-1,1):
            m.box(side*1.64,1.44,.143,.15,2.88,.28,TRIM)
            _panel(m,side*.78,1.17,.072,1.46,2.19,'#476369')
            _panel(m,side*.78,2.56,.072,1.46,.38,'#78939B')
            m.box(side*.134,1.09,.131,.046,.59,.079,STONE)
        m.box(0,2.88,.14,3.43,.14,.28,TRIM)


def _lab(m):
    """Indicative long pavilion. Do not print a building name on inferred facades."""
    m.group('22 - Laboratory / indicative')
    b=m.box
    with m.at(86,18,180,.19), m.scaled(1.055,1,1.04):
        b(0,11.72,0,33,24.5,12.23,'#D8D5CC')
        for j in range(5):
            y=j*4.75
            for sign in (1,-1):
                with m.at(0,y,6.12*sign,pi if sign<0 else 0):
                    for i in range(-3,4):
                        if sign == -1 and j == 1 and i == 2:
                            _lab_threshold(m)
                            _window(m,10.22,2.54,1.34,2.94,1,i+j)
                        elif sign == -1 and j == 1 and i == 1:
                            _window(m,4.06,2.54,3.24,2.94,3,i+j)
                        else:
                            _window(m,i*4.4,2.54,4.02,2.94,4,i+j)
                    b(0,.46,.12,33.57,.91,.73,TRIM)
                    b(0,4.03,.42,33.4,.26,.97,WHITE)
            for s in (-1,1):
                with m.at(s*16.51,y,0,s*pi/2):
                    _window(m,.64,2.45,7.3,2.4,5,j)
                    b(0,.46,.14,12.65,.91,.57,TRIM)
        b(-10.2,12.62,6.8,5.5,25.37,2.8,STONE)
        for j in range(5):_panel(m,-10.2,2.85+4.63*j,8.23,3.54,2.51,'#58737F')
        b(0,24.04,0,33.86,.52,13.58,WHITE)
        b(0,24.39,0,33.99,.26,13.73,'#C48958')
        b(0,24.6,0,32.77,.24,12.66,'#AEB6B4')
        b(-10,25.48,2,6.3,2.26,7.84,WHITE)
        b(-10,26.79,2,6.8,.43,8.34,'#C48958')
        # Short staggered returns, across from the first block. No room labels.
        for x,z in [(-20.6,-4.1),(20.6,5.4)]:
            with m.at(x,0,z,pi/2 if x>0 else -pi/2):
                b(0,12.08,0,23.8,24.75,9.74,'#D4D7CC')
                for k in range(5):
                    y=k*4.8
                    for side in (-1,1):
                        with m.at(side*11.93,y,0,side*pi/2):
                            _window(m,0,2.76,7.54,2.72,5,k)
                            b(0,.5,.13,10,.83,.6,TRIM)
                    with m.at(0,y,4.91):
                        for j in range(-2,3):
                            _window(m,j*4.46,2.61,4.1,2.7,4,j+k)
                        b(0,.48,.21,24.24,.88,.75,TRIM)
                b(0,24.5,0,24.26,.51,10.26,'#C48958')
                b(0,24.8,0,23.64,.19,9.66,'#A8B4AE')


def _shurui(m, letters):
    """Shurui Planetarium. The school photo shows the skin and the doorway.

    https://www.shantou.gov.cn/img/0/345/345966/2146257.jpg
    Width and height follow the image proportions, not surveyed dimensions.
    The centre follows way 1238839944. The entrance azimuth is inferred
    from the lab corner on the left and the rising stair wall on the right.
    """
    m.group('34 - Shurui Planetarium')
    b=m.box
    with m.at(84,18.04,157.76,pi/2+.212):
        # Pale cylindrical plinth with a stepped, slightly projecting cornice.
        for lo,hi,r,col in ((-.23,4.04,7.22,'#C8CDD3'),(3.99,4.13,7.47,'#E2E6EA'),
                           (4.13,4.29,7.43,'#647386'),(4.29,4.48,7.51,'#DEE3E9')):
            m.beam((0,lo,0),(0,hi,0),r,col,64)

        # The shell extends two bands below the equator. Stagger the joints
        # by half a panel. Inset the faces in-plane to avoid depth fighting.
        radius=7.83
        centre=4.46+radius*sin(pi/8)
        steel=('#5E6A7A','#66758A','#6F8096','#7489A2','#7B8FA9',
               '#8094AD','#8598B1','#8C9FB9','#93A6C0','#97AAC5')
        def panel(a,b,c,row):
            tri=(a,b,c)
            mid=[sum(v)/3 for v in zip(*tri)]
            inset=[tuple(.937*x+.063*y for x,y in zip(p,mid)) for p in tri]
            m.tri(*inset,steel[row])
            for j in range(3):
                m.quad(tri[j-1],tri[j],inset[j],inset[j-1],'#293848')
        def node(k,j):
            az=(j+.5*k)*pi/14
            el=(k-2)*pi/16
            r=radius*cos(el)
            return r*sin(az),centre+radius*sin(el),r*cos(az)
        for k in range(10):
            for j in range(28):
                p,q=node(k,j),node(k,j+1)
                if k==9:
                    panel(p,q,(0,centre+radius,0),k)
                else:
                    u,v=node(k+1,j),node(k+1,j+1)
                    panel(p,q,u,k)
                    panel(q,v,u,k)

        # The sign sits on the curved drum, immediately right of the door.
        with m.at(ang=-.11):
            b(0,2.41,7.19,2.75,3.21,.18,'#48515D')
            b(0,2.39,7.28,2.49,3.01,.09,'#202C37')
            b(0,2.4,7.338,.045,3.01,.04,'#354150')
            b(0,4.07,7.64,3.33,.15,1.32,'#6A7887')
            for j,glyph in enumerate('书锐天象厅'):
                with m.at(ang=(1.91+.6*j)/7.22):
                    letters(glyph,0,3.56,7.239,.58,'#222C37')
            for j in range(4):
                top=.13+(4-j)*.224
                z=7.57+j*.55
                b(0,top/2-.1,z,3.03,top+.2,.59,'#8A96A3')
                b(0,top-.02,z+.26,3.08,.071,.11,'#DEE2E4')
            for x in (-1.48,1.48):
                for j in (0,1.2,2.4):
                    z=7.47+j*.78
                    m.beam((x,.1,z),(x,2.34-.34*j,z),.056,'#364451')
                for y in (1.48,1.92,2.34):
                    m.beam((x,y,7.47),(x,y-.816,9.342),.056,'#364451')
        # Grey forecourt, red inlay and triangular grass beds. The left path
        # returns under the footbridge. Keep the middle below the bridge open.
        b(-1.97,.038,10.48,15.64,.17,3.36,'#B1B8BF')
        b(-1.97,.129,11.5,15.64,.023,.48,'#AB685C')
        b(-9.47,.032,1.62,3.31,.17,21.16,'#ABB4BA')
        b(-9.82,.123,1.62,.47,.02,21.16,'#B06357')
        for x,z,angle in [(-5.4,7.09,.89),(3.6,7.46,-.95)]:
            with m.at(x,0,z,angle):
                b(0,.047,0,7.91,.17,1.74,'#B1B8BF')
        b(-4.76,.024,-8.2,10.93,.16,1.46,'#B0B7BA')
        for z in (-5.2,.8,6.44):
            b(-12.04,.42,z,1.83,.83,5.39,'#ACB5B8')
            for j in range(4):
                b(-12.09,1.06,z+1.28*(j-1.5),1.73,.78,1.32,
                  ('#708346','#6C844D','#7E9049')[j%3])
        # Light retaining wall between the round plinth and the upper garden.
        with m.at(7.28,0,5.36,-.203):
            b(0,2.58,0,.48,5.55,12.68,'#D3D2CB')
            b(0,5.34,0,.61,.17,12.81,'#E1DBCF')
            for j in range(1,8):
                b(-.247,j*.67,0,.019,.024,12.63,'#ACADA7')


def _pavilion_court(m, blob):
    """The May 2026 planting photo shows two stone tables against a wall.

    The side of the pavilion is inferred. Keep all seats inside the lower
    terrace. The short apron meets the footpath beside the staff quarters.
    """
    from random import getstate, setstate
    box, beam = m.box, m.beam
    # Local origin is the sapling, (193.2, 17.22, 241.52) in the map frame.
    with m.at(225.2, 17.22, 235.52):
        box(0,-.164,.58,13.4,.328,5.76,'#8C8D86')
        for i in range(-4,5):
            box(i*1.36,.009,.58,.034,.019,5.74,'#737873')
        for i in range(-1,3):
            box(0,.012,i*1.24,13.38,.017,.032,'#797B76')
        # The neighbouring walk rises from y=17.22 to 17.33. The paving
        # stops just under its top surface, leaving the path edge visible.
        m.quad((-1.75,.004,3.44),(-.05,.108,7.44),(3.65,.108,7.44),
               (2.08,.004,3.44),'#A69D8C')
        for x in (-1.75,2.08):
            dx=1.7 if x<0 else 1.57
            m.quad((x,.004,3.44),(x+dx,.108,7.44),(x+dx,-.28,7.44),
                   (x,-.28,3.44),'#8E8574')
        # A low stone bench, staggered granite courses and clipped greenery.
        box(0,1.55,-2.66,13.4,3.78,1.47,'#CCCAB6')
        box(0,.36,-1.61,13.4,.74,.72,'#DED7BE')
        box(0,.76,-1.59,13.44,.16,.82,'#716E66')
        for row in range(5):
            ends = [-6.68]
            for i in range(9):
                x = -5.6 + i*1.42 - .6*(row%2) + .15*sin(i*2+row)
                ends.append(x)
            ends.append(6.68)
            for j,(a,b) in enumerate(zip(ends,ends[1:])):
                box((a+b)*.5,1.09+.49*row,-1.92,b-a-.052,.445,.12,
                    ('#A49A87','#A9A797','#968D7C','#B9AD95')[(j+row+j//3)%4])
        box(0,3.4,-2.65,13.49,.18,1.58,'#D2CBAD')
        box(0,3.73,-2.64,13.18,.56,1.09,'#466E3E')
        # Pedestals, tabletops and drum stools flank the planting pit.
        for x in (-4.18,4.18):
            beam((x,0,.08),(x,.26,.08),.64,'#B1A18D',10,r2=.51)
            beam((x,.24,.08),(x,1.22,.08),.43,'#CDC2AA',10,r2=.34)
            beam((x,1.18,.08),(x,1.37,.08),1.14,'#E4D9C1',16)
            for dx,dz in ((-1.74,.14),(1.74,.14),(0,1.81)):
                beam((x+dx,0,dz),(x+dx,.71,dz),.39,'#C1B39C',9,r2=.44)
                beam((x+dx,.71,dz),(x+dx,.84,dz),.44,'#DBD0B9',9,r2=.39)
        beam((0,0,0),(0,.086,0),1.28,'#B99262',11)
        beam((0,.06,0),(.13,5.92,.04),.172,'#725035',7,r2=.08)
        for i in range(3):
            a = i*2*pi/3 + .46
            beam((1.39*cos(a),.026,1.39*sin(a)),
                 (.074+.14*cos(a),3.54,.02+.14*sin(a)),.058,'#C69F70',5)
        beam((.075,3.23,.02),(.08,3.4,.02),.235,'#514837',7)
        box(.06,1.4,.158,.39,.52,.055,'#ECD5A5')
        box(.06,1.4,.192,.3,.44,.04,'#B93526')
        # blob uses the scene generator's PRNG. Preserve the rest of the ridge.
        state = getstate()
        try:
            # Two staggered rows soften the clipped edge above the stone seat.
            for i in range(16):
                blob(-6+.8*i,4.02+.05*sin(2*i),-2.68,.68,.47,.60,
                     ('#608848','#729745','#537A43')[i%3],5,.11)
            for i in range(15):
                blob(-5.6+.8*i,3.85+.06*cos(3*i),-2.23,.56,.39,.34,
                     ('#7FA350','#95AD50','#779C43')[i%3],5,.10)
            for i in range(7):
                a=i*2.4
                x,z=.96*cos(a),.88*sin(a)
                y=4.46+i*.38
                beam((.09,y-1.38,0),(x,y,z),.072,'#796042',5,r2=.047)
                blob(x,y,z,1.08,1.32,1.02,
                     ('#608D43','#769E41','#699449')[i%3],7,.18)
            blob(.08,6.94,0,1.25,1.29,1.13,'#8DB84D',7,.16)
        finally:
            setstate(state)


def _pavilion_rail(m):
    """Curved rail facing the court. Keep the upper landing open behind it."""
    def pos(t,y):
        return 6.9*cos(t),y,6.9*sin(t)

    def loop(y,w,h):
        # The two-sided metal straps lie in the chord plane between posts.
        profile=[(-.55,-1),(.55,-1),(1,-.62),(1,.62),
                 (.55,1),(-.55,1),(-1,.62),(-1,-.62)]
        def ring(d):
            return [(x*(w-d),y+v*(h-d),0) for x,v in profile]
        outside,inside=ring(0),ring(.058)
        for j in range(8):
            m.quad(outside[j-1],outside[j],inside[j],inside[j-1],'#798886')

    delta=pi/16
    r=6.9*cos(delta/2)
    for i in range(17):
        a=delta*i
        m.beam(pos(a,.4),pos(a,2.75),.084,IRON,4)
        if i==16:break
        for y,thickness in ((.95,.065),(2.29,.062),(2.74,.093)):
            m.beam(pos(a,y),pos(a+delta,y),thickness,IRON,4)
        t=a+delta/2
        with m.at(r*cos(t),0,r*sin(t),pi/2-t):
            loop(1.62,.34,.67)
            loop(2.515,.39,.204)


def _pavilion(m,plate,way,steps,blob,letters):
    """守素亭 and its return stair. See the city's 2026-11-23 reading event photo."""
    m.group('23 - Pavilion and stone steps')
    b=m.box
    plate([(229,229),(241,230),(244,239),(253,245),(254,254),(246,254),
           (229,250),(220,240)],17.14,3.82,'#BAB3A4','#998977')
    way([(238,249.1),(246,249),(253,253)],4.25,17.25)
    steps(238,248,17.19,238,232,22.46,5.25)
    plate([(230,224),(241,225),(241,233),(231,233)],22.42,13.8,'#CABB9F','#998875')
    # Bring the path from the tree court onto the hardstanding, clear
    # of the first riser of the new pavilion flight.
    from relief import lane
    lane(m,[(238,232.1,22.46),(238,229,22.444),
            (238,224,22.411),(238,220,22.24),(238,218,22.226),
            (237,214,22.36),(236,207,22.50)],4.05,'#BEB3A1',base=16,curb=False)
    _pavilion_court(m,blob)
    import forecourt
    with m.at(32,0,-6):
        forecourt.build(m,plate,blob,letters)
    with m.at(228,26.4,226,.655+pi/2),m.scaled(.81,1,.81):
        m.beam((0,-18,0),(0,0,0),6.91,'#847D6B',32)
        m.beam((0,0,0),(0,.47,0),7.13,'#D6C7AC',32)
        # Stagger the visible stone courses against a recessed mortar core.
        for row in range(7):
            y=-row*.79
            for i in range(14):
                a=(i-.5*(row%2))*pi/14
                t=a+pi/14
                r=7+.026*sin(3*i+row)
                color=('#B6AA90','#A69E8B','#C1B69C','#AEA38C')[(3*i+row+i//3)%4]
                def edge(v,h,radius):
                    return radius*cos(v),h,radius*sin(v)
                left,right=a+.004,t-.004
                u,v=edge(left,y-.068,r),edge(right,y-.068,r)
                m.quad(u,v,edge(right,y-.78,r),edge(left,y-.78,r),color)
                m.quad(u,v,edge(right,y-.01,6.87),edge(left,y-.01,6.87),'#C6BBA3')
        # Face the plaque and the gap between the front columns toward the
        # lower court. Rotate only the hexagon, leaving stairs and lamps fixed.
        yaw=-.30
        with m.at(0,0,0,yaw):
            b(0,6.08,4.015,3.24,1.29,.52,'#9F8549')
            b(0,6.08,4.282,3.15,1.20,.042,'#184539')
            letters('守素亭',0,6.08,4.329,.936,'#FFDD73',1.10)
        for i in range(6):
            a=pi*i/3-yaw
            with m.at(4*cos(a),0,4*sin(a),pi/2-a):
                b(0,6.16,0,1.19,.53,1.12,TRIM)
                b(0,6.45,0,1.49,.20,1.26,WHITE)
            m.beam((4*cos(a),.46,4*sin(a)),(4*cos(a),7.64,4*sin(a)),.49,WHITE,10)
            m.beam((4*cos(a),6.86,4*sin(a)),(4*cos(a+pi/3),6.86,4*sin(a+pi/3)),.7,TRIM,4)
            def point(j,r,h):
                t=a+j*pi/24
                return r*cos(t),h,r*sin(t)
            for j in range(8):
                def e(k):return point(k,6.11+.94*((k-4)/4)**2,7.58+1.4*((k-4)/4)**4)
                m.tri((0,11.41,0),e(j),e(j+1),('#C16542','#D67A49')[j%2])
                m.beam(e(j),e(j+1),.154,'#933E31',5)
            m.beam((0,11.48,0),e(0),.23,TILE,6)
        m.beam((0,11.39,0),(0,12.66,0),.45,'#924C39',6,r2=.04)
        _pavilion_rail(m)
        for x in (-8.72,13.74):
            m.beam((x,-1,0),(x,4.44,0),.105,IRON)
            for off in (-1,0,1):
                m.beam((x,3.8,0),(x+off,4.75+int(not off),0),.098,IRON)
                blob(x+off,5.05+int(not off),0,.51,.59,.51,'#FFF8DE',9,.01)


def _slope(m, crest, toe):
    """Join two illustrated contours with a shallow bench and vegetated toe.

    Each point is (x, height, z). The outside row is set slightly into the lower
    apron. The change in grade avoids one continuous vertical wall on the hill.
    """
    assert len(crest) == len(toe)
    last = crest
    for t,h,col in ((.11,.19,'#869863'),(.51,.63,'#7D995D'),(1,1,'#74935D')):
        row=[(x+(X-x)*t,y+(Y-y)*h,z+(Z-z)*t)
             for (x,y,z),(X,Y,Z) in zip(crest,toe)]
        for a,b,c,d in zip(last,last[1:],row[1:],row):
            m.quad(a,b,c,d,col)
        last=row


def _crossing(m):
    """The upper branch crosses to the lab wall above the ground-level approach."""
    # Ways 527044156 and 527767806. The school panorama shows a level branch
    # beyond the middle landing. Keep a ramp-free gap under the little bridge.
    b=m.box
    with m.at(71.67,23.6,150.63,.212):
        b(0,-.31,12.37,3.4,.62,24.87,'#A39481')
        b(0,.051,12.37,3.43,.12,24.85,'#D6C6B0')
        for z in (3,8,19.8,24.13):
            b(0,-3.1,z,2.66,5.68,.63,'#B0AAA0')
        for x in (-1.66,1.66):
            for z,Z in ([(0,9.45),(13.46,24.68)] if x<0 else [(0,24.68)]):
                b(x,.82,(z+Z)*.5,.128,1.58,Z-z,'#E5D9C6')
                b(x,1.65,(z+Z)*.5,.24,.12,Z-z,'#817F6F')


def _upper_stair(m,steps,blob,plate,way):
    """Five inferred flights between the gym path and the red garden walk."""
    b = m.box
    # Seen from below in the school's September 2025 drill photographs.
    # A circular iron frame surrounds a flat panel. The small print is omitted.
    def panel(x,y,side):
        with m.at(x,y,side*5.09,-side*.28):
            red='#AA3B32'
            for post in (-.52,.52):
                b(post,1.48,0,.071,2.28,.09,red)
            b(0,2.69,0,1.35,1.88,.11,red)
            b(0,2.69,0,1.22,1.75,.135,'#F6EDD8')
            b(0,3.38,0,.76,.085,.143,'#D9AA59')
            def rim(i):
                a=i*pi/9
                return 1.21*cos(a),2.69+1.21*sin(a),0
            for j in range(18):
                m.beam(rim(j),rim(j+1),.065,red,4)
            for s in (-1,1):
                for h in (-.48,0,.48):
                    m.beam((s*.68,2.69+h,0),(s*1.12,2.69+h*.74,0),.05,red,4)

    def lamp(x,z):
        dark='#384844'
        m.beam((x,.03,z),(x,3.98,z),.096,dark,7)
        m.beam((x,.05,z),(x,.61,z),.19,dark,7,r2=.13)
        def globe(dx,dz,high):
            foot=(x+dx,high-.31,z+dz)
            m.beam((x,3.96,z),foot,.055,dark,5)
            m.beam(foot,(x+dx,high-.19,z+dz),.11,dark,6,r2=.23)
            blob(x+dx,high,z+dz,.34,.35,.34,'#F8EDC9',7,.008)
        globe(0,0,5.06)
        for s in (-1,1):
            globe(s*.63,0,4.55)
        # Only the original three globes advance the shared scenery generator.
        state=getstate()
        try:
            for s in (-1,1):
                globe(0,s*.63,4.55)
        finally:
            setstate(state)

    # The complete huandeng/4 photograph shows a cropped fourth run and
    # the level side bridge after two descents. Way 527044156 places this
    # junction about 39% down from the garden. The lower run count is inferred.
    flights = [
        (47.2,152.4,18.20,53.65,150.85,20,17),
        (55.31,150.45,20,61.4,148.99,21.8,17),
        (63.15,148.57,21.8,69.05,147.15,23.6,17),
        (72.55,146.3,23.6,77.4,145.18,25.95,17),
        (79.05,144.8,25.95,83.68,143.72,28.30,16),
    ]
    for flight,(x,z,y,X,Z,Y,n) in enumerate(flights):
        length=hypot(X-x,Z-z)
        run,rise=length/n,(Y-y)/n
        with m.at(x,0,z,atan2(z-Z,X-x)):
            if flight==0:
                b(-.22,y+.015,0,.39,.055,8.27,'#58574B')
                for j in range(26):
                    b(-.22,y+.048,(j-12.5)*.318,.39,.025,.066,'#9E9987')
            # The high side of each run sits on masonry, not on the
            # preceding landing. Expose alternating pale granite nosings.
            b(length/2,(y+17.82)/2,0,length+.055,y-17.82,8.29,'#98917D')
            for j in range(n):
                h=(j+1)*rise
                b((j+.5)*run,y+h/2,0,run+.012,h+.02,8.32,('#C4BDB1','#B2AAA2')[j%2])
                b((j+.5)*run,y+h+.019,0,run+.016,.068,8.31,'#AAAEB0')
                b((j+.126)*run,y+h+.048,0,run*.36,.038,8.316,'#676F78')
            for side in (-1,1):
                # Tiled cheek rising with the tread noses. The hedge sits
                # outside the white coping, leaving the full stair width clear.
                a,c=side*4.14,side*5.59
                for end in (a,c):
                    m.quad((0,17.84,end),(length,17.84,end),
                           (length,Y+.51,end),(0,y+.51,end),'#DCD9C7')
                for xx,h in ((0,y),(length,Y)):
                    m.quad((xx,17.84,a),(xx,h+.51,a),
                           (xx,h+.51,c),(xx,17.84,c),'#BAB7A7')
                m.quad((0,y+.51,a),(length,Y+.51,a),
                       (length,Y+.51,c),(0,y+.51,c),'#F1EDDE')
                for j in range(8):
                    t=(j+.5)/8
                    b(length*t,y+t*(Y-y)+.64,side*4.98,length/8+.03,.64,1.23,
                      ('#597F42','#658A48','#527840')[j%3])
                panel(.48*length,y+.48*(Y-y),side)
    for x,z,y,w in ((54.48,150.65,20,1.91),(62.28,148.78,21.8,1.96),
                    (70.8,146.72,23.6,3.73),(78.23,144.99,25.95,1.87),
                    (85.5,143.3,28.3,4.1)):
        with m.at(x,y,z,.234):
            b(0,(17.91-y)/2,0,w,y-17.91,8.44,'#ADA294')
            b(0,.04,0,w,.15,8.33,'#C3C5C6')
            for sign in (-1,1):
                u=4.84*sign
                # Leave the whole level landing open to the lab footbridge.
                if w==3.73 and sign==1:
                    lamp(2.15,u)
                else:
                    b(0,(18.35-y)/2,u,w,y-17.33,1.51,'#E4DFCF')
                    b(0,.72,u+.12*sign,w,.45,1.19,'#567B40')
                    lamp(0,u)
    _crossing(m)
    steps(64.3,164,18.25,72.55,162.32,23.62,3.28)
    m.group('01 - Terrain')
    # Red walk and tables lie below the retaining wall behind them in the
    # school photograph (huandeng/4).
    plate([(77.4,128),(84.9,123.9),(96,123.7),(101.6,126.1),
           (103,138),(105.3,146.72),(95.5,146.91),(85.1,147.58),
           (84.1,139.11),(78.33,136.52)],28.16,17.84,'#C68370','#9D9078')
    way([(85.5,143.3),(93.2,139.4),(93.4,132.92)],3.7,28.22,'#C67361')
    # Square off the oblique upper end before the uphill road. The
    # final tread used to disappear into the back edge of the garden.
    steps(93.4,132.92,28.28,97.12,125.28,33.33,3.76,risers=9)
    plate([(95.39,123.6),(98.84,123.6),(98.84,126.16),(95.39,124.48)],
          33.36,28.08,'#D5CBB5','#9C8970',shade_edges=0)
    for x,z in ((95.67,124.58),(98.57,125.98)):
        m.beam((x,34.83,z),(x,34.83,123.71),.14,'#F1EDE0',4)
        m.beam((x,33.37,123.71),(x,34.83,123.71),.16,'#F1EDE0',4)
    # A low granite curb, rail and masonry fascia face the circular lecture room.
    for a,c in [((87.75,147.36),(95.5,146.91)),((95.5,146.91),(105.26,146.72))]:
        x,z=a;X,Z=c
        length=hypot(X-x,Z-z)
        with m.at(x,28.16,z,atan2(z-Z,X-x)):
            b(length/2,-1.51,.12,length,3.14,.48,'#958D7E')
            b(length/2,.15,.12,length,.29,.63,'#D1C8B6')
            for j in range(4):
                m.beam((length*j/3,.29,.12),(length*j/3,1.87,.12),.076,IRON)
            for y in (.87,1.87):m.beam((0,y,.12),(length,y,.12),.088,IRON)
    for x,z in ((85.7,133.32),(88.7,138.05),(99.8,136.7),(89.7,128.17)):
        m.beam((x,28.14,z),(x,29.62,z),.29,'#B7A699')
        m.beam((x,29.62,z),(x,29.89,z),1.27,'#E5D3BD',12)
        for j in range(4):
            a=j*pi/2
            u,v=x+1.85*cos(a),z+1.85*sin(a)
            m.beam((u,28.145,v),(u,29.03,v),.46,'#B5ABA2',8)
            m.beam((u,29.03,v),(u,29.14,v),.51,'#E4D4BD',8)
    _slope(m,[(51,19.14,147.15),(58,20.74,145.4),(69,23.4,142.82),
              (81.25,27.18,139.84),(84.1,28.1,139.11)],
           [(42,17.85,141.8),(51,17.86,135.3),(66,17.86,135.1),
            (78.34,17.86,136.49),(80.8,17.86,136.6)])
    _slope(m,[(51,19.12,155.23),(58,20.67,153.81),(67.8,23.42,151.35)],
           [(52,17.96,158.7),(60.54,17.96,158.6),(68.22,17.96,158.29)])
    _slope(m,[(74.1,23.62,150.02),(82.92,27.47,147.70),(93,28.1,147.08),(105,28.1,146.74)],
           [(75.35,17.92,155.3),(81.47,17.92,149.3),(94.01,17.92,149.2),(109,17.91,159.2)])


def _court_trees(m,tree):
    """The white rail and the teaching wing have separate rows of trees."""
    state=getstate()
    try:
        # The uphill aisle passes between the white posts and these trunks.
        # Flatten each crown across the aisle to keep it out of the windows.
        with m.at(155.53,37.92,104.56,-atan2(42.04,5.79)):
            for x,h in ((4.5,6.91),(11.66,9.08),(17.71,7.87),(23.2,9.45),
                        (30.22,8.29),(36.44,7.36)):
                with m.at(x,0,-2.12),m.scaled(1,1,.43):
                    tree(0,0,0,h)
        # Keep the four trunks in the strip between the two paths. Lift
        # the low branches above the approach to the Qiyi stair.
        for x,h in ((117.61,8.81),(124.31,10.29),(133.32,9.05),(140.76,8.23)):
            with m.at(x,33.08,102.93),m.scaled(1,1+2.8/h,.64):
                tree(0,0,0,h)
        # Tall narrow crown at the end of the path from the May portico.
        with m.at(113.56,33.27,115.97):
            m.beam((0,-.23,0),(0,9.1,0),.235,'#635441',6,r2=.069)
            for y,r,c in ((3.74,1.49,'#396243'),(4.9,1.25,'#43734A'),
                          (6.68,1.03,'#3C7048'),(8.23,.76,'#538457')):
                m.beam((0,y,0),(0,y+2.91,0),r,c,9,r2=.071)
    finally:
        setstate(state)


def _may_bend(m,plate):
    """Stone cheek under the bend between the May walk and the upper courts."""
    # Follow the outer edge of the carriageway until the red garden catches
    # up with it again. This also closes the sliver between the two aprons.
    face=[(101.3,127.6),(102.25,129.4),(102.99,131.43),(103.55,134.22),
          (104.01,138.14),(104.48,142.12),(105.18,145.64)]
    plate([(101.21,127.58),(103,127.54),(105.83,145.65),(104.36,145.65),
           (102.52,138.91)],28.143,17.87,'#C68370','#9D9078',shade_edges=0)
    plate([*face,(106.39,145.66),(105.32,127.09)],33.057,27.85,
          '#969D70','#968D79',shade_edges=0)
    for (x,z),(X,Z) in zip(face,face[1:]):
        d=hypot(X-x,Z-z)
        with m.at((x+X)/2,33.06,(z+Z)/2,atan2(z-Z,X-x)):
            m.box(0,0,.03,d+.064,.227,.32,'#D6CEB7')
            for i in range(1,6):
                m.box(0,-i*.85,.023,d+.013,.064,.055,'#847B67')


def build(m,plate,tree,blob,way,steps,letters):
    m.group('01 - Terrain')
    # The footpath behind the first block extends all the way to the lab,
    # turning inside the old campus road rather than stopping on bare air.
    plate([(-37,99),(-15.8,109.7),(-10,106.9),(20,101.8),(25,104.0),(38,101),(51,132),(59,155),
           (58,191),(31,190),(7,193),(-27,201),(-36,158)],
          18,-3,'#91AA69','#918F78',shade_edges=11)
    plate([(37,143),(71,136),(121,142),(138,169),(149,203),(152,212),
           (122,207.2),(101,209),(65,198),(53,192),(42,186)],
          18.02,-1,'#9AAE6D','#8A9373')
    way([(31.7,114.6),(33.7,129.7),(39.6,154.2),(47.2,152.4)],4.26,18.16)
    way([(37.41,168.08),(55.5,164.3),(64.3,164)],3.68,18.18)
    # Way 579250233 returns around the west end of the separate court.
    way([(-31.1,133.5),(-25.7,160.7),(-17.8,194),(31.3,184.5),(52,185.4),
         (59.96,196.15),(68,195.4),(101,204.5),(125.5,202.4),(148,208.4)],3.6,18.16)
    way([(118,203),(117.3,194.9)],3.68,18.17)
    _slope(m,[(-27,17.9,201),(7,17.9,193),(31,17.9,190),(53,17.9,192),
              (65,17.91,198),(101,17.91,209),(122,17.91,207.2),(152,17.91,212)],
           [(-38,1,230),(2,1,216),(29,1,218),(49,1,214),(66,1,217),
            (101,3.9,226),(123,3.9,222),(156,3.9,225)])
    m.group('33 - Baibu stairs and laboratory footbridge')
    _upper_stair(m,steps,blob,plate,way)
    for x,y,z,h in [(52,18,159,9),(53,18,134,8),(113.4,33,128.8,9),
                    (100.68,28.12,128.8,6.25),(128,18,163,8),(120.7,18,182,9)]:
        tree(x,y,z,h)
    plate([(181,204),(205,199),(223,217),(219,233),(197,235),(184,224)],
          22.01,3.8,'#8DAB63','#99947A')
    _sports_hall(m,plate,letters)
    _lab(m)
    _shurui(m,letters)
    m.group('01 - Terrain')
    # The lookout and May building are almost level. The red walk at the
    # head of the long stair is a separate, lower ledge below the granite.
    _may_bend(m,plate)
    # Keep a narrow apron on the May side of the hoop foot. Turn toward
    # the end line only once past the frame, short of the painted court.
    plate([(113.99,120.25),(114.04,110.65),(115.98,108.09),
           (116.47,108.03),(116.47,109.59),(115.31,111.13),(115.31,120.25)],
          33.21,32.98,'#C4B8A5','#A9917C',shade_edges=0)
    plate([(57.8,96),(66,82),(84.6,82),(87.2,93),(87,107),(81.4,117.4),
           (78.6,121.6),(63.4,117.8)],34.08,10,'#82A462','#948F78')
    steps(88.87,121.34,33.22,81.2,113.1,34.20,4.07,False)
    _slope(m,[(66,34.01,82),(57.8,34.01,96),(63.4,34.01,117.8),
              (78.6,34.01,121.6),(81.4,34.01,117.4)],
           [(60,16.72,73),(44,16.73,98),(41.44,17.85,128.1),
            (69,17.88,139.1),(81.3,28.11,133)])
    plate([(9,83),(53,82),(74,103),(86,124),(68,148),(42,137),(22,99)],
          16.88,0,'#8AAB61','#8C8F78')
    # Way 527044166 wraps all the way round the gym roof. The previous
    # truncated segment did not reconnect to the path at the entrance.
    plate([(-34,52),(-21,28),(14,25),(40,32),(54,52),(55,74),(45,91),
           (38,115),(-26,110),(-34,82)],16.93,-3,'#819D5A','#849074')
    _slope(m,[(-34,16.87,82),(-34,16.87,52),(-21,16.87,28),
              (14,16.87,25),(40,16.87,32),(54,16.87,52)],
           [(-62,-2,90),(-64,-2,41),(-37,-2,10),(17,-2,1),
            (46,-2,9),(71,-2,33)])
    _slope(m,[(-37,17.92,123),(-37,17.92,99),(-28,16.82,87.1)],
           [(-51,2,121),(-61,-1,93),(-62,-2,90)])
    way([(18.5,94.1),(-9.8,89.4),(-24.1,73.5),(-26.5,51.3),(-18.8,36.7),
         (-5.2,31.4),(15.2,30.9),(39.4,37.6),(49.3,54),(50.1,71.5),
         (40.5,86),(18.5,94.1)],3.76,17.14)
    import gym_court
    gym_court.approach(m,tree,blob)
    # Broken granite shoulder below the lookout and above the table area.
    for j in range(18):
        a=j*pi/17
        x,z=70-13*sin(a),106+26*cos(a)
        blob(x,20,z,7,11,8,'#87945F',8,.15,.75)
        blob(x-2,27.3,z,4.4,5.7,5,('#91897B','#ABA08C','#8E8D76')[j%3],8,.12)
    for j in range(24):
        a=j*2.41
        x,z=60+8*cos(a),111+25*sin(a)
        blob(x-2.4,26.7+3.15*cos(j),z,5.2,4.5,5.4,('#638D4E','#598445','#6B9648')[j%3],7,.19,.75)
    for x,y,z,h in [(-41,20,99.95,18),(-31,18,123,10),(34.9,18,107,13),
                    (39.35,18,114,16),(42,17,106,14),(42,17,122,16),
                    (57,17,129,16),(58,17,131,12),(58,17,102,13),
                    (73,32,122,9),(109.53,33.36,114.71,6),(152,33,137,9)]:
        tree(x,y,z,h)
    # Upper wooded brow and granite shoulder flanking the long stair.
    for x,y,z,h in [(73,29,127,10),(78.45,33.8,120.1,11),(118,33,147.19,15),
                    (125,32.9,147.12,14),(113,33,145,11),(82.4,34.08,90.5,7),
                    (73,26,133,8),(113.38,33.28,106.23,6.46),(152,33,107,7.67)]:
        if x==78.45:
            # Narrow the approach tree, keeping the roots clear of the stair.
            with m.at(x,y,z),m.scaled(.67,1.18,.67):
                tree(0,0,0,h)
        else:tree(x,y,z,h)
    for i in range(18):
        a=i*2.4
        blob(64+12*cos(a),20+3*sin(i),116+12*sin(a),6.4,9.6,5.8,
             ('#5F9148','#608549','#6D9C43')[i%3],7,.21,.77)
    _lookout(m,plate,blob,tree)
    with m.at(-32,0,6):
        _pavilion(m,plate,way,steps,blob,letters)
    m.group('13 - Green terraces')
    _court_trees(m,tree)
    for x,y,z,h in [(-44.8,7.66,76.6,17.6),(-37.34,21,93,18),(36,17,98,12),
                    (34,17,102,9),(-22.8,16.8,70.8,10),(53,17,92,8),
                    (66,17,83,17),(62,17,87,14),(58,19,114,16),
                    (63,23,116,10),(116,33,92,12),(152,39.8,92.3,10)]:
        tree(x,y,z,h)
    for i in range(14):
        a=pi*i/13
        blob(12-41*cos(a),8.4,75+35*sin(a),6.6,7.9,7.4,
             ('#5C8B4D','#648F50','#75934C')[i%3],7,.16,.73)
