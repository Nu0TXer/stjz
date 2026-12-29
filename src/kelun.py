"""Court elevation of 克伦科教楼. See docs/硕洞与克伦科教楼.md.

In this frame the right-hand wing of way 527044116 runs from x=-18.7
to x=11.42. The floor of the upper forecourt is y=0. +Z looks towards
the playing courts. The photograph constrains the facade, not its survey.
"""
from math import cos, sin, pi
from random import choice, getstate, setstate

LIME='#F9F5E9'
ASH='#D8D2C3'
TILE='#E9DFCA'
BRONZE='#473D39'
STONE=('#D3AA84','#D9B38C','#CBA986','#E1BA92','#D5AC8F','#CCA685')
GLASS=('#595761','#645F61','#4A4A55')
DOOR_X=5.63


def _arch(m,half,rise,spring,height,outer,trim,depth,wall):
    """An extruded elliptical reveal. All crowns are open underneath."""
    n=16
    def ring(i,r,z):
        a=i*pi/n
        return (half+r)*cos(a),spring+(rise+r)*sin(a),z
    for i in range(n):
        a,b=ring(i,0,0),ring(i+1,0,0)
        c,d=ring(i,trim,0),ring(i+1,trim,0)
        m.quad(a,b,d,c,LIME)
        m.quad(a,ring(i,0,-depth),ring(i+1,0,-depth),b,ASH)
        if wall:
            # The shallow back of this moulding sits in the stone face.
            m.quad(c,d,ring(i+1,trim,-.125),ring(i,trim,-.125),LIME)
        else:
            m.quad(c,d,(d[0],height,0),(c[0],height,0),LIME)
            m.quad(ring(i,0,-depth),ring(i+1,0,-depth),(b[0],height,-depth),
                   (a[0],height,-depth),ASH)
    for s in (-1,1):
        m.box(s*(half+trim/2),spring/2,-depth/2,trim,spring,depth,LIME)
        if not wall:
            w=outer-half-trim
            m.box(s*(outer-w/2),height/2,-depth/2,w,height,depth,LIME)


def _portal(m,letters):
    """Stonework, the actual opening, five treads and a sheltered inner lobby."""
    z=4.35
    with m.at(DOOR_X,0,z):
        _arch(m,4.02,2.26,5.99,11.46,5.91,.43,1.01,True)
        # Cut the staggered masonry courses against the same elliptical
        # intrados as the white trim. A continuous mortar backing stops at it.
        def inside(y):
            h=max(0,(y-5.99)/2.51)
            return 4.26*max(0,1-h*h)**.5
        for side in (-1,1):
            def face(x,y,u,v,l,r,d,col):
                a,b=max(l,x),max(l,u)
                c,e=max(a,r),max(b,r)
                if a<c or b<e:
                    m.quad((side*a,y,d),(side*c,y,d),(side*e,v,d),(side*b,v,d),col)
            for row in range(22):
                y=.52*row
                end=y+.52
                # Split the last course near the crown to avoid a flat spot.
                count=4 if 11<=row<=16 else 1
                for k in range(count):
                    a=y+k*.52/count
                    b=y+(k+1)*.52/count
                    face(inside(a),a,inside(b),b,0,5.92,-.169,'#96785F')
                    if k==0:
                        a+=.033
                    for j in range(6):
                        left=(j-.5*(row%2))*1.24
                        right=min(5.92,left+1.24)
                        if left>=right:
                            break
                        face(inside(a),a,inside(b),b,max(.012,left+.017),right-.013,
                             -.082-.009*((j+row)%3),STONE[(3*row+j+side)%6])
                if y>=8.32:
                    m.box(side*5.87,y+.26,-2.2,.135,.522,4.22,STONE[row%6])
            m.box(side*5.16,1.49,-.52,1.48,3,.99,'#E2D9C9')
            # The festival view from the pavilion side shows light through
            # the return arch. The opposite reveal is drawn symmetrically.
            with m.at(side*5.89,0,-2.58,side*pi/2):
                _arch(m,1.36,1.78,5.89,8.32,1.82,.23,1.87,False)
            m.box(side*5.16,9.87,-2.51,1.42,3.16,3.72,TILE)
        m.box(0,11.64,-2.08,12.08,.42,4.77,LIME)
        m.box(0,9.86,-2.19,9.14,3.04,4.01,TILE)
        m.box(0,8.32,-2.6,8.85,.13,3.45,ASH)
        for x in (-3.1,-1.55,0,1.55,3.1):
            for d in (-1.41,-2.89):
                m.beam((x,8.21,d),(x,8.27,d),.089,BRONZE,6)
        # The lettering is above and to the right of the arch, not centred.
        letters('克伦科教楼',2.12,10.56,.006,1.024,'#292826',1.07)
        for i in range(5):
            top=.288*(i+1)
            m.box(0,top/2,.57-.555*i,10.05 if i==0 else 8.02,top,.56,'#B49A83')
            m.box(0,top-.043,.60-.555*i,10.09 if i==0 else 8.04,.086,.59,'#DFC7AF')
        m.box(0,.72,-3.15,8.04,1.44,2.57,'#C8B6A5')
        m.box(0,3.97,-4.03,5.79,5.06,.29,'#232C32')
        for x in (-2.87,-1.47,0,1.47,2.87):
            m.box(x,3.97,-3.846,.083,5.1,.097,'#51443E')
        m.box(0,6.17,-3.83,5.85,.123,.15,BRONZE)
        for x in (-1.64,-1.31,1.31,1.64):
            m.box(x,3.24,-3.74,.06,1.12,.079,'#C6B398')


def _window(m,x,y,width,glass,screen=False):
    m.box(x,y,.062,width,2.94,.132,glass)
    for i in range(5):
        m.box(x+width*(i-2)/4,y,.176,.104,3.05,.16,BRONZE)
    for h in (-1.46,.52,1.47):
        m.box(x,y+h,.172,width+.13,.113,.17,BRONZE)
    m.box(x,y-1.21,.298,width+.21,.055,.076,'#B4ADA2')
    if screen:
        m.box(x,y-2.16,.47,2.22,1.19,.94,'#918F83')
        m.beam((x,y-2.15,.925),(x,y-2.15,.98),.53,'#555854',12)
        for i in range(6):
            m.box(x,y-2.69+i*.209,1.06,2.74,.105,.14,LIME)
        for s in (-1,1):
            m.box(x+1.32*s,y-2.16,.59,.094,1.21,1.06,LIME)


def _loggia(m):
    # Continuous white arcade with a rounded corner cantilever at the right.
    for i in range(14):
        x=-17.52+i*2.37
        with m.at(x,21.91,1.29):
            _arch(m,.885,.81,3.75,5.11,1.185,.125,1.17,False)
            m.box(0,1.94,-1.26,1.83,3.75,.13,GLASS[i%3])
            for j in range(8):
                def head(k):
                    return .885*cos(k*pi/8),3.79+.79*sin(k*pi/8),-1.16
                m.tri((0,3.79,-1.16),head(j),head(j+1),GLASS[i%3])
            m.box(0,2.1,-1.18,.093,3.62,.094,BRONZE)
            m.box(0,3.08,-1.17,1.81,.1,.097,BRONZE)
            m.box(0,.58,-.69,1.79,.078,.08,BRONZE)
            m.box(-1.099,1.89,.26,.098,3.69,.132,ASH)
            m.box(-1.099,1.92,.112,.224,3.81,.32,LIME)
    m.box(-2.11,21.78,.61,33.31,.43,1.99,LIME)
    m.box(-2.11,27.16,.61,33.31,.41,1.98,LIME)
    m.box(12.95,24.45,-3.11,3.12,5.76,6.21,TILE)
    m.box(15.16,24.44,-3.11,1.38,5.67,6.18,TILE)
    for h in (21.74,27.16):
        m.box(15.11,h,-3.11,1.94,.41,6.28,LIME)
    for j in range(3):
        with m.at(16.02,21.91,-1.05-2.08*j,pi/2):
            _arch(m,.81,.81,3.75,5.11,1.04,.11,.18,False)
    with m.at(14.48,0,0):
        for i in range(8):
            def corner(k,r,h):
                a=k*pi/16
                return r*sin(a),h,r*cos(a)
            for y in (21.54,26.96):
                m.tri(corner(i,0,y),corner(i,1.6,y),corner(i+1,1.6,y),LIME)
                m.tri(corner(i,0,y+.41),corner(i,1.6,y+.41),corner(i+1,1.6,y+.41),LIME)
                m.quad(corner(i,1.6,y),corner(i+1,1.6,y),corner(i+1,1.6,y+.41),
                       corner(i,1.6,y+.41),LIME)
            m.quad(corner(i,1.45,21.92),corner(i+1,1.45,21.92),
                   corner(i+1,1.45,27.11),corner(i,1.45,27.11),TILE)


def build(m,letters,palm):
    # Six palette draws replace those of the old right wing. This keeps the
    # seeded crowns and flower borders in unrelated parts of campus unchanged.
    shades=[choice(GLASS) for _ in range(6)]
    with m.at(21.4,5.13,0,pi/2):
        b=m.box
        b(-3.64,10.91,-6.09,30.12,32.18,12.18,TILE)
        b(-3.64,27.14,-6.04,30.54,.44,12.49,LIME)
        b(-3.64,27.39,-6.1,29.71,.15,11.68,'#C3BCAC')
        b(-8.19,28.06,-7.3,7.02,1.37,5.32,TILE)
        b(-8.19,28.79,-7.3,7.37,.25,5.62,LIME)

        # Three rows of mullioned windows above the ground arcade. One bay
        # of the lowest row disappears behind the taller sandstone portal.
        for i in range(6):
            with m.at(-16.19+i*5.02,0,0):
                for j in range(3):
                    if i>=4 and j==0:
                        continue
                    _window(m,0,8.62+j*5.14,4.14,shades[(i+2*j)%6],
                            (j==1 and i in (1,3,5)) or (j==2 and i in (2,4)))
        # Stop the lowest horizontal sunshade at the side of the portico.
        b(-9.49,5.96,.42,18.58,.282,1.05,LIME)
        for h in (11.15,16.31):
            b(-3.64,h,.42,30.28,.282,1.05,LIME)
        for i in range(35):
            h=6.22+i*.435
            if h<21.5:
                b(-3.64,h,.016,30.1,.022,.022,'#CDBFA8')
        for j in range(5):
            with m.at(-16.865+j*3.67,0,.78):
                _arch(m,1.24,1.28,3.92,5.96,1.835,.16,.72,False)
                b(0,2.62,-.741,2.47,5.26,.061,'#CEC3B0')
                for h in (1.12,2.24,3.36,4.48):
                    b(0,h,-.68,2.43,.046,.03,'#B3A995')
        _loggia(m)
        _portal(m,letters)

        # Continue the dark window rhythm around the two unphotographed ends.
        for side,x in ((-1,-18.7),(1,11.42)):
            with m.at(x,0,-6.09,side*pi/2):
                for j in range(5):
                    for i in (-1,1):
                        _window(m,2.82*i,3.46+5.14*j,4.46,shades[j])
                    b(0,.82+5.14*j,.26,12.36,.25,.63,LIME)
        with m.at(-3.64,0,-12.18,pi):
            for j in range(6):
                for i in range(6):
                    if i<3 and j<4:
                        continue
                    _window(m,(i-2.5)*5.02,-2.02+5.14*j,4.1,shades[i])
                b(0,-4.59+5.14*j,.19,30.38,.21,.69,LIME)

        # The upper apron joins the playing-court level, not the low courtyard.
        b(-3.46,-2.6,1.8,30.52,5.2,3.63,'#C3B69F')
        b(1.94,-2.6,9.77,21.02,5.2,12.34,'#C4B9A4')
        # Reach the inner edge of the upper road on a small skewed incline.
        # Its centreline runs from (202,212) to (170,199) in the campus frame.
        def approach(x):
            t=(x+4.35628)/29.80272
            road=26.95311-17.45846*t
            edge=.35-.08*t
            return [(x,.004,10.68),(x,edge-.017,road-3.14),
                    (x,edge-.042,road)]
        left,right=approach(-2.28),approach(11.65)
        for j in (0,1):
            m.quad(left[j],right[j],right[j+1],left[j+1],'#C9BEAB')
            for row in (left,right):
                p,q=row[j:j+2]
                m.quad(p,q,(q[0],-.25,q[2]),(p[0],-.25,p[2]),'#AA9784')
        # Cap the narrow return of the raised paving.
        b(12.19,.26,8.69,.445,.53,10.26,'#E5D8BF')
        b(12.19,.56,8.69,.51,.12,10.30,LIME)
        for x in (-6.18,-2.36,1.46,5.28,9.10):
            b(x,.009,10.57,.041,.018,10.72,'#998E7F')
        for i in range(3):
            b(1.94,.011,6.72+i*3.86,21.02,.021,.049,'#9F9487')
        b(-9.56,.32,2.08,15.62,.66,2.86,'#BCAB91')
        b(-9.56,.691,2.08,15.23,.12,2.35,'#83945D')
        state=getstate()
        # Higher, narrower fronds form the palm's centre.
        palm(-7.52,.682,2.38,17.21)
        for j in range(12):
            t=j*pi/6
            def leaf(r,h,d=0):
                return -6.91+r*cos(t)-d*sin(t),h,2.38+r*sin(t)+d*cos(t)
            mid=20.52+1.22*sin(t*3)
            for side in (-1,1):
                p=leaf(2.14,mid-.41,side*.49)
                m.tri(leaf(0,17.83),leaf(2.16,mid),p,'#648444')
                m.tri(leaf(2.16,mid),leaf(4.69,mid-.93),p,'#73934C')
        setstate(state)
