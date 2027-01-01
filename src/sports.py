"""Stylized athletics ground. The origin is on the base of the model, Y up."""
from math import acos, cos, sin, pi


def build(m):
    """Draw the school track, its grass pitch, the small grandstand and lamps."""
    chalk = '#F7E1C8'
    white = '#FFF9E8'
    stone = '#E2DBBE'
    # The local frame is scaled by model.py. The straight nearer the hill is at -Z.
    z0, straight = 1.18, 10.81

    def turf(x, z, w, d, y, color):
        a,b,c,e = x-w*.5, x+w*.5, z0+z-d*.5, z0+z+d*.5
        m.quad((a,y,c),(a,y,e),(b,y,e),(b,y,c),color)

    def loop(r,y):
        pts=[]
        for k in (1,-1):
            for i in range(33):
                angle = (.5-i/32)*pi
                pts.append((k*(straight+r*cos(angle)),y,z0+k*r*sin(angle)))
        return pts

    def connect(a,b,color):
        for i in range(len(a)):
            m.quad(a[i-1],a[i],b[i],b[i-1],color)

    connect(loop(10.74,.01),loop(10.74,.128),'#AEA887')
    connect(loop(10.74,.128),loop(10.60,.178),stone)
    connect(loop(10.60,.178),loop(10.42,.178),'#CD634A')
    connect(loop(10.42,.178),loop(8.24,.178),'#C5533D')
    # The school panorama shows nine boundaries along the nearer curve.
    for n in range(9):
        r=8.25+n*.27
        half=.025 if n in (0,8) else .019
        connect(loop(r+half,.195),loop(r-half,.195),chalk)
    for side in (1,-1):
        x=9.2*side
        turf(x,side*9.33,.055,2.16,.204,white)
        for lane in range(8):
            z=side*(8.385+lane*.27)
            turf(x-side*(.23+lane*.59),z,.045,.26,.211,white)
            turf(-side*(6.8-lane*.76),z,.05,.22,.209,'#F5D09B')

    inside=loop(8.24,.178)
    for i,p in enumerate(inside):
        m.tri((0,.178,z0),inside[i-1],p,'#C96047')
    _d_areas(m,z0)

    # Natural turf. The school photograph shows very little contrast in the
    # grass. The training marks are deliberately faint and are interpretive.
    X,Z=12.60,7.80
    paint='#C0CC8C'
    for i in range(14):
        turf(X*((2*i+1)/14-1),0,2*X/14,2*Z,.201,
             ('#83A758','#88AB5A')[i%2])
    def line(x,z,w,d):
        turf(x,z,w,d,.225,paint)

    def arc(x,z,r,start,end,n,width=.065):
        def pt(i,radius):
            a=start+(end-start)*i/n
            return x+radius*cos(a),.231,z0+z+radius*sin(a)
        for i in range(n):
            m.quad(pt(i,r),pt(i+1,r),pt(i+1,r-width),pt(i,r-width),paint)

    line(0,0,.07,2*Z)
    arc(0,0,2.11,0,2*pi,32)
    turf(0,0,.18,.18,.239,white)
    for s in (-1,1):
        line(0,s*Z,2*X,.075)
        line(s*X,0,.075,2*Z-.075)
        for depth,half in ((3.80,4.45),(1.28,2.04)):
            line(s*(X-depth),0,.072,half*2)
            for k in (-1,1):
                line(s*(X-.5*depth),k*half,depth-.074,.072)
        a=acos((3.8-2.51)/2.11)
        mid=0 if s<0 else pi
        arc(s*(X-2.51),0,2.11,mid-a,mid+a,12)
        turf(s*(X-2.51),0,.16,.16,.237,white)
        for k in (-1,1):
            mid=pi*(.5 if s==1 else 0) if k==-1 else pi*(1.0 if s==1 else 1.5)
            arc(s*X,k*Z,.38,mid,mid+.5*pi,6)
        # Small white goal with a slanted back and cream woven net lines.
        for k in (-1,1):
            z=z0+k*.91
            m.box(s*X,.62,z,.07,.82,.07,white)
            m.beam((s*X,1.014,z),(s*(X+.60),.25,z),.024,white,n=4)
            m.box(s*(X+.3),.255,z,.60,.038,.038,white)
        m.box(s*X,1.027,z0,.07,.067,1.88,white)
        m.box(s*(X+.61),.244,z0,.055,.052,1.86,white)
        for j in range(1,9):
            z=z0-.91+j*1.82/9
            m.beam((s*X,1.014,z),(s*(X+.60),.25,z),.009,stone,n=3)
        for j in (1,2,3):
            m.box(s*(X+.15*j),1.014-.191*j,z0,.016,.017,1.8,stone)

    _grandstand(m)
    # Tall, slim, cross-arm poles on both sidelines. Keep the bridge exit free.
    for side in (-1,1):
        inner=5.13 if side<0 else 6.65
        for x in (-14.8,-inner,inner,14.8):
            z = z0 + side * (10.58 if abs(x)>10 else 11.41)
            with m.at(x,0,z,pi if side>0 else 0):
                m.box(0,.06,0,.26,.73,.26,'#E1D6BF')
                m.beam((0,.4,0),(0,5.5,0),.060,'#E4E0D3',6,.032)
                for y in (5.16,5.48):
                    m.box(0,y,0,.95,.046,.05,'#879794')
                    for dx in (-.35,.35):
                        m.box(dx,y,.046,.225,.121,.114,'#61726E')
                        m.quad((dx-.094,y-.039,.11),(dx+.094,y-.039,.11),
                               (dx+.094,y+.039,.11),(dx-.094,y+.039,.11),'#FAF8E4')


def _d_areas(m,z0):
    """The gate D has two back-to-back hoops per post. Nets are indicative.

    The old school panorama predates the red/green infill. Compare the
    2025 overhead outline and the relay picture in the 2026 festival album.
    Local X here goes across the oval, positive toward the stand.
    """
    white,red,ink='#FFF6DF','#C9533E','#664387'
    green,deep='#24896F','#297B67'
    lw=.026

    def rect(x,z,w,d,h=.223,c=white):
        l,r,a,b=x-w/2,x+w/2,z-d/2,z+d/2
        m.quad((l,h,a),(l,h,b),(r,h,b),(r,h,a),c)

    def arc(x,r,start,end,y=.229,c=white,width=lw,n=20):
        def at(i,k):
            a=start+(end-start)*i/n
            return x+k*cos(a),y,k*sin(a)
        for j in range(n):
            m.quad(at(j,r),at(j+1,r),at(j+1,r-width),at(j,r-width),c)

    def fan(x,r,start,end,h,col):
        def at(i):
            a=start+(end-start)*i/16
            return x+r*cos(a),h,r*sin(a)
        for j in range(16):
            m.tri((x,h,0),at(j+1),at(j),col)

    def basket():
        # A flat triangular truss carries a transparent board on each side.
        m.box(0,.272,0,.26,.13,.24,'#484354')
        m.box(0,.817,0,.097,1.11,.097,ink)
        m.box(0,1.186,0,1.02,.052,.071,ink)
        for s in (-1,1):
            m.beam((0,1.365,0),(.491*s,1.19,0),.024,ink,4)
            m.beam((.255*s,1.26,0),(.255*s,1.19,0),.018,ink,4)
            with m.at(s*.50,1.218,0,s*pi/2):
                for w,h,y,bar in ((.43,.34,0,.020),(.163,.119,-.042,.014)):
                    for side in (-1,1):
                        m.box(0,y+side*h/2,0,w,bar,.024,white)
                        m.box(side*w/2,y,0,bar,h,.024,white)
                m.box(0,-.094,.029,.077,.026,.067,red)
            arc(s*.597,.064,0,2*pi,1.124,red,.018,12)
            for k in range(6):
                dx,dz=cos(k*pi/3),sin(k*pi/3)
                m.beam((s*.597+dx*.056,1.12,dz*.056),
                       (s*.597+dx*.039,1.01,dz*.039),.0055,white,3)

    with m.at(15.37,0,z0+.11,pi/2):
        # A full court, with the outer practice keys facing the curved lanes.
        rect(0,0,6.80,3.53,.198,deep)
        rect(0,0,6.36,3.37,.206,green)
        rect(0,0,lw,3.36)
        arc(0,.396,0,2*pi)
        for s in (-1,1):
            rect(0,s*1.68,6.39,lw)
            with m.at(0,0,0,pi if s<0 else 0):
                fan(3.395,1.54,-pi/2,pi/2,.201,deep)
                rect(3.18,0,lw,3.35)
                rect(2.518,0,1.29,1.079,.214,red)
                rect(1.865,0,lw,1.1)
                rect(4.002,0,1.076,.942,.213,red)
                for k in (-1,1):
                    rect(2.518,.54*k,1.296,lw)
                    rect(3.046,1.498*k,.253,lw)
                    rect(4.002,.473*k,1.075,lw)
                arc(1.865,.404,0,2*pi)
                arc(2.912,1.513,pi/2,3*pi/2)
                arc(4.53,.484,-pi/2,pi/2,n=12)
                with m.at(3.464,0,0):
                    basket()

    # Two equal green rectangles, with attack lines and open, fine mesh.
    for s in (-1,1):
        with m.at(-15.77,0,z0-.25+2.35*s,pi/2):
            rect(0,0,4.24,2.29,.201,deep)
            rect(0,0,4.016,2.012,.208,green)
            rect(0,0,.021,2)
            for side in (-1,1):
                rect(0,side,4.024,.024)
                rect(2*side,0,.024,1.988)
                rect(.667*side,0,.022,1.988)
                m.beam((0,.203,1.203*side),(0,1.02,1.203*side),.026,'#33798C')
                m.box(0,.451,1.203*side,.09,.485,.091,'#285977')
                m.box(0,.97,1.003*side,.017,.426,.017,red)
            for k in range(-13,14):
                m.box(0,.78,k*.083,.009,.302,.009,'#374C4A')
            for k in range(5):
                m.box(0,.636+k*.075,0,.012,.011,2.18,'#465555')
            m.box(0,.969,0,.022,.038,2.435,white)
            m.box(0,.628,0,.016,.017,2.402,'#C8C4AE')


def _seat(m,x,y,z):
    """Shallow moulded shell, rounded shoulders and a lip above the terrace."""
    left,right=x-.091,x+.091
    a=(left,y+.057,z-.083)
    b=(right,y+.057,z-.083)
    c=(right,y+.057,z+.096)
    d=(left,y+.057,z+.096)
    m.quad(a,b,c,d,'#F9CD88')
    m.quad(d,c,(right,y+.035,z+.092),(left,y+.035,z+.092),'#D5995B')
    # Sloping back with bevelled corners, like the six rows seen in April.
    top=(x-.081,y+.19,z-.116),(x+.081,y+.19,z-.116)
    m.quad(a,b,top[1],top[0],'#FED598')
    m.quad(*top,(x+.068,y+.207,z-.12),(x-.068,y+.207,z-.12),'#FFE2AE')
    m.quad((x-.054,y,z-.025),(x+.054,y,z-.025),
           (x+.054,y+.057,z-.025),(x-.054,y+.057,z-.025),'#313D3D')


def _grandstand(m):
    """Six tiers and two independent aisles below the three fabric peaks."""
    cream, metal = '#F4EEE1', '#B6B8AE'
    # Capacity from the acceptance report. The two ends are cropped out
    # in the school photo, so the aisle width and stair count are inferred.
    m.box(0,-.22,-10.84,9.60,.77,2.68,'#C1B69E')
    m.box(0,1.21,-12.01,9.65,2.32,.17,'#C6CEC9')
    m.box(0,2.22,-11.922,9.67,.311,.055,'#E1E5DE')
    m.box(0,1.689,-11.922,9.65,.237,.042,'#344C44')
    for x in (-4.83,-1.61,1.61,4.83):
        m.box(x,1.165,-11.984,.343,2.46,.289,'#E4E7DF')
        m.box(x,2.064,-11.987,.168,.666,.17,cream)
    for row in range(6):
        z=-9.76-.38*row
        ht=.40+.246*row
        m.box(0,(ht+.10)/2,z,8.04,ht-.10,.38,'#2E4D45')
        m.box(0,ht-.014,z+.002,8.046,.029,.386,'#44675B')
        for seat in range(37):
            _seat(m,(seat-18)*.214,ht,z)
    # The top of every other step is level with a seat row. Previously
    # the full-width seating base occluded most of each intermediate step.
    for side in (-1,1):
        x=4.321*side
        m.box(x,.142,-9.485,.601,.071,.13,'#DAD3BE')
        for i in range(12):
            z=-9.55-.19*(i+.5)
            h=.4+.246*(i//2)
            if i%2==0:
                h-=.111 if i==0 else .123
            m.box(x,(h+.1)/2,z,.601,h-.1,.19,'#B4B6AD')
            m.box(x,h-.011,z+.002,.601,.024,.194,'#E6E1D2')
        m.box(x,.865,-11.88,.601,1.53,.1,'#D8D9CF')
        x=side*4.596
        for i in (0,3,6,9,11):
            z=-9.55-.19*(i+.5)
            h=.277+.123*i
            m.beam((x,h-.01,z),(x,h+.365,z),.016,metal)
        for offset,r in ((.116,.009),(.365,.019)):
            m.beam((x,.277+offset,-9.645),(x,1.63+offset,-11.735),r,cream)
            m.beam((x,1.63+offset,-11.735),(x,1.63+offset,-11.94),r,cream)
    # Keep the front wall and rail entirely between the two open aisles.
    m.box(0,.235,-9.53,8.038,.28,.096,'#E2E7DF')
    for h,r in ((.432,.009),(.683,.011),(.781,.02)):
        m.beam((-4.012,h,-9.522),(4.012,h,-9.522),r,'#C6CCCA',8)
    for i in range(61):
        x=(i-30)*.133
        if i%6==0:
            m.beam((x,.367,-9.522),(x,.781,-9.522),.017,'#A5B1B4')
        else:
            m.box(x,.556,-9.522,.009,.259,.011,'#B6C3C2')
    for s in (-1,1):
        with m.at(7.50*s,0,-10.61):
            # Pale wings remain lower than the last tier of seats.
            m.box(0,.43,0,3.98,1.82,1.80,'#ECE8DE')
            m.box(0,1.36,0,4.015,.079,1.84,'#BFCCC8')
            m.box(-s*1.54,1.56,0,.90,.75,1.80,'#F3EDE1')
            m.box(-s*1.54,1.97,0,.975,.085,1.85,metal)
            m.box(-s*.77,.69,.915,.94,.56,.065,'#3B555D')
            m.box(-s*.77,.69,.951,.043,.56,.044,metal)
            for i in range(4):
                m.box(0,.54+.146*i,-.911,3.04,.07,.028,metal)
    # Four masts separate the three tensioned bays. Each skin is a ring
    # stretched between the perimeter truss and a raised central apex.
    for x in (-4.83,-1.61,1.61,4.83):
        m.box(x,2,-11.99,.075,3.9,.08,cream)
        m.beam((x,2.12,-11.95),(x,3.19,-9.39),.057,metal,4)
        m.beam((x,3.91,-11.98),(x,3.26,-9.36),.025,cream,4)
        m.box(x,3.217,-10.78,.094,.095,2.92,cream)
    for z in (-12.23,-9.33):
        m.box(0,3.25,z,9.75,.14,.098,cream)
    for cx in (-3.22,0,3.22):
        rim=[(cx+dx*1.61,3.27,-10.78+dz*1.45) for dx,dz in
             ((-1,-1),(-1,0),(-1,1),(0,1),(1,1),(1,0),(1,-1),(0,-1))]
        mid=[(.65*cx+.35*x,3.47,-10.78*.65+z*.35) for x,_,z in rim]
        for i in range(8):
            m.quad(rim[i-1],rim[i],mid[i],mid[i-1],'#FAF7EE')
            m.tri(mid[i-1],mid[i],(cx,3.93,-10.78),'#FFFEF4')
