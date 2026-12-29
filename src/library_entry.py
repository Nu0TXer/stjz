"""Library entrance facing the stream. Local origin is the fan's straight wing.

See docs/公众号实拍复核.md for the viewpoints and limits of the reconstruction.
The seated stone figure is a silhouette study. No portrait or inscription is
inferred. Elevations are tied to the existing front steps.
"""
from math import pi, sin, cos

TILE = '#F6EEE0'
SILL = '#DACFBB'
FRAME = '#C2CECA'


def _entrance(m):
    """The door and two curved curtain walls have different radii."""
    n=20
    def p(i,r,h):
        a=(i/n-.5)*pi
        return (6+sin(a)*r,h,2.13+cos(a)*r*.54)
    def fascia(r,h,R,H,color):
        for i in range(n):
            m.quad(p(i,r,h),p(i+1,r,h),p(i+1,R,H),p(i,R,H),color)
    def inner(i,r,h):
        # The low glazing and rails stand on the top landing. Projecting the
        # upper balcony radius down onto the steps would block all three aisles.
        a=(i/n-.5)*pi
        return (6+sin(a)*r,h,2.13+cos(a)*(r-8.62))
    # Front door, vertical mullions and columns in front of the curtains.
    for i in range(n):
        glass=('#476D73','#54787C','#496970','#66858A')[i%4]
        m.quad(inner(i,9.62,.08),inner(i+1,9.62,.08),inner(i+1,9.62,6.82),
               inner(i,9.62,6.82),glass)
        m.beam(inner(i,9.66,.1),inner(i,9.66,6.82),.058,FRAME,4)
        if i not in (9,10):
            for h in (1.65,2.24,2.83):
                m.beam(inner(i,9.95,h),inner(i+1,9.95,h),.044,FRAME,4)
            m.beam(inner(i,9.95,.41),inner(i,9.95,2.87),.059,FRAME,4)
    for i in (2,5,8,12,15,18):
        m.beam(inner(i,10.56,.1),inner(i,10.56,6.52),.43,TILE,12)
        m.beam(inner(i,10.56,6.15),inner(i,10.56,6.57),.47,SILL,12)
    m.box(6,3.45,3.12,3.16,4.62,.21,'#294751')
    for x in (4.44,6,7.56):
        m.box(x,3.45,3.25,.117,4.62,.15,FRAME)
    m.box(6,5.72,3.25,3.33,.18,.16,TILE)
    for x in (5.77,6.23):
        m.box(x,3.04,3.38,.079,.96,.13,'#D8BE83')
    # Round balcony edge and a green, sloping glazed drum behind the rails.
    for i in range(n):
        for h,col in ((6.47,'#C5C0B3'),(8.02,SILL),(14.76,'#5D847A')):
            r=12.22 if h<10 else 8.75
            m.tri((6,h,2.12),p(i,r,h),p(i+1,r,h),col)
    fascia(12.22,6.47,12.22,8.02,TILE)
    fascia(12.33,6.44,12.33,6.69,SILL)
    fascia(12.31,7.93,12.31,8.15,'#E7DECF')
    fascia(8.83,14.63,8.83,14.91,FRAME)
    for i in range(n+1):
        m.beam(p(i,12.09,8),p(i,12.09,9.67),.092,FRAME,4)
        if i==n:
            break
        for h in (8.79,9.56):
            m.beam(p(i,12.09,h),p(i+1,12.09,h),.097 if h>9 else .051,FRAME,6)
        def glass(j,k,offset=0):
            return p(j,10.88-.5325*k+offset,8.02+1.675*k)
        for k in range(4):
            base=('#268970','#31A17E','#2C967C','#40B18A','#5FBF99','#348D77')
            col=base[(i//2+k//3)%len(base)]
            m.quad(glass(i,k),glass(i+1,k),glass(i+1,k+1),glass(i,k+1),col)
            if k:
                m.beam(glass(i,k,.044),glass(i+1,k,.044),.044,'#367368',4)
        m.beam(glass(i,0,.04),glass(i,4,.04),.058,'#296E62',5)
    for i in range(5):
        m.box(6,.23*i+.13,6.9-i*.98,25-i,.25,8.8-i,'#E7DDCA')


def _tower(m,letters):
    # The return at the open end curves down over recessed galleries.
    for j in range(4):
        y=5.48*j
        m.box(-15.31,y+.86,3.03,18.24,.84,2.19,TILE)
        m.box(-15.31,y+1.89,3.94,18.24,1.24,.29,'#E5DDCF')
        m.box(-15.31,y+2.58,3.94,18.34,.16,.44,TILE)
        for i in range(5):
            m.box(-23.42+4.13*i,y+2.81,3.32,.51,5.63,.56,TILE)
    def arch(i,y,z):
        a=i*pi/32
        return -6.1-18.59*cos(a),10.72+13.48*sin(a)+y,z
    for i in range(16):
        for y,z,Y,Z,col in ((0,4.66,-1.08,4.66,TILE),(-1.08,4.66,-1.08,2.04,SILL),
                            (0,2.04,0,4.66,TILE)):
            m.quad(arch(i,y,z),arch(i+1,y,z),arch(i+1,Y,Z),arch(i,Y,Z),col)
    # The name is fixed to the flat face beside the round end. The fine
    # signature beside it is illegible in the reference.
    m.box(21.55,11.89,2.096,8.98,23.79,.56,TILE)
    for j,c in enumerate('圖書館'):
        y=18.35-3.85*j
        letters(c,22.67,y,2.49,3.14,'#674123')
        letters(c,22.61,y+.085,2.55,3.14,'#F2C06B')
    m.box(18.83,3.22,2.4,1.22,.96,.11,'#9C4D40')
    for j in range(3):
        m.box(18.83,3.43-.19*j,2.48,.85,.048,.05,'#D8B083')
    # Wrap the ribbon windows across the straight-to-round transition.
    for y in (4.12,11.38,18.64):
        m.box(27.48,y,2.397,3.19,1.21,.105,'#516B75')
        for x in (25.92,27.47,28.99):
            m.box(x,y,2.46,.109,1.28,.13,FRAME)
        for j in range(12):
            with m.at(29,y,-2,(j+.5)*pi/12):
                m.box(0,0,4.148,1.118,1.26,.21,('#4D6976','#5A737D','#3C545E')[j%3])
                m.box(-.54,0,4.237,.093,1.28,.15,FRAME)
                for sign in (-1,1):
                    m.box(0,.666*sign,4.122,1.128,.112,.34,SILL)
    # High clerestory and light horizontal sun breakers above the canopy.
    m.box(3,19.88,2.2,28,5.24,.22,TILE)
    m.box(4,20.91,2.36,27.6,3.07,.12,'#617B80')
    for x in range(-10,19,4):
        m.box(x,20.93,2.51,.48,3.22,.45,TILE)
    m.box(4.02,16.5,2.24,24.45,2.6,.18,'#7C9997')
    for j in range(13):
        m.box(2*j-8,16.49,2.4,.12,2.71,.13,FRAME)
    for j in range(4):
        m.box(4.02,15.47+j*.71,2.5,24.45,.127,.49,SILL)


def _stone(m):
    """Stack irregular polygon rings for the quarry block, folds and head."""
    marble=('#E5E1D7','#EEECE5','#F5F2EA','#EAE6DF','#DCD9CD')
    def loft(rings,rough=0):
        def p(row,i):
            x,y,z,w,d=row
            a=(i+.5)*pi/5
            k=1+rough*sin(i*7.9+y)
            return (x+w*cos(a)*k,y,z+d*sin(a)*k)
        for j,(a,b) in enumerate(zip(rings,rings[1:])):
            for i in range(10):
                m.quad(p(a,i),p(a,i+1),p(b,i+1),p(b,i),marble[(i+3*j)%5])
        for i in range(10):
            m.tri(rings[-1][:3],p(rings[-1],i),p(rings[-1],i+1),marble[1])
    m.box(0,.13,0,6.76,.31,4.23,'#98938A')
    m.box(0,.57,0,6.55,.68,4.06,'#C2BFB5')
    m.box(0,.95,0,6.67,.14,4.16,'#D9D5C9')
    loft([(0,1,0,2.85,1.91),(.18,1.57,-.05,2.64,1.63),(.68,2.18,-.19,1.99,1.34),
          (.81,2.8,-.37,1.31,1.01),(1.05,3.34,-.44,.81,.65)],.17)
    with m.at(.05,0,0,.22):
        loft([(.1,2.04,0,1.32,1.12),(.31,2.88,0,.96,1.02),(.39,3.43,0,.71,.82),
              (.25,4.02,0,.68,.88),(.17,4.28,0,.49,.67),(.1,4.4,0,.34,.48)])
        loft([(-.06,4.28,0,.33,.42),(-.23,4.48,0,.46,.48),(-.17,4.88,0,.53,.55),
              (-.14,5.21,0,.49,.48),(-.13,5.4,0,.31,.31),(-.13,5.43,0,.15,.17)])
        m.beam((-.58,4.92,0),(-.78,4.76,0),.124,marble[2],5,.066)
        for s in (-1,1):
            m.beam((.31,2.54,.34*s),(-1.17,2.94,.42*s),.61,marble[1],8,.387)
            m.beam((-1.17,2.94,.42*s),(-1.58,1.59,.52*s),.411,marble[0],7,.295)
            m.beam((-1.58,1.54,.52*s),(-2.08,1.49,.53*s),.28,marble[4],7,.189)
            m.beam((.23,3.98,.68*s),(.11,3.19,.87*s),.291,marble[2],7,.236)
            m.beam((.11,3.19,.87*s),(-1.07,3.41,.49*s),.25,marble[1],7,.14)
        m.box(-1.1,3.34,0,.73,.19,1.22,marble[2])


def _court(m):
    # Keep the centre clear and the edges flush beneath the straight stair.
    for side in (-1,1):
        for i in range(2):
            x=6+side*(14.36+i*3.69)
            for j in range(3):
                z=4.27+3.58*j
                m.box(x,-.103,z,3.7,.28,3.59,'#EEE7D6')
                m.box(x,.047,z,3.48,.023,3.38,('#C8A38C','#AB9185')[(i+j)%2])
    with m.at(22.1,.055,9.15):
        _stone(m)
    m.box(-9.9,.22,10.74,5.87,.42,1.88,'#917362')
    for j in range(13):
        x=-12.6+j*.45
        m.beam((x,.41,10.74),(x,.85,10.74),.65,'#577439',6,.471)
        for s in (-1,1):
            m.beam((x,.72,10.74+s*.48),(x,.98+.16*sin(j+2*s),10.74+s*.48),
                   .121,('#C74329','#F46936','#A32C26')[j%3],5,.174)


def build(m,letters):
    _tower(m,letters)
    _entrance(m)
    _court(m)
