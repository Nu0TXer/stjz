"""Library entrance facing the stream. Local origin is the fan's straight wing.

See docs/图书馆前庭.md for the viewpoints and limits of the reconstruction.
The seating sculpture and right-hand plaza are in gardens and rao_court.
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
        # The lower glazing sits inside the line of the round balcony.
        # Leave a shallow covered threshold between glazing and columns.
        a=(i/n-.5)*pi
        return (6+sin(a)*r,h,2.13+cos(a)*(r-1.90)*.57)
    # Front door, vertical mullions and columns in front of the curtains.
    for i in range(n):
        glass=('#476D73','#54787C','#496970','#66858A')[i%4]
        m.quad(inner(i,9.62,.047),inner(i+1,9.62,.047),inner(i+1,9.62,6.82),
               inner(i,9.62,6.82),glass)
        m.beam(inner(i,9.66,.047),inner(i,9.66,6.82),.058,FRAME,4)
        if i not in (9,10):
            for h in (.64,1.23,1.79):
                m.beam(inner(i,9.95,h),inner(i+1,9.95,h),.044,FRAME,4)
            m.beam(inner(i,9.95,.057),inner(i,9.95,1.84),.059,FRAME,4)
    for i in (2,5,8,12,15,18):
        m.beam(inner(i,10.56,.037),inner(i,10.56,6.52),.43,TILE,12)
        m.beam(inner(i,10.56,6.15),inner(i,10.56,6.57),.47,SILL,12)
    # The central door used to float at the height of an invented stair.
    # Keep the sill only one narrow joint above the shared brick paving.
    m.box(6,.064,6.72,3.39,.067,.42,SILL)
    m.box(6,2.37,6.537,3.16,4.62,.21,'#294751')
    for x in (4.44,6,7.56):
        m.box(x,2.37,6.70,.117,4.62,.15,FRAME)
    m.box(6,4.67,6.70,3.33,.18,.16,TILE)
    for x in (5.77,6.23):
        m.box(x,2.04,6.81,.079,.96,.13,'#D8BE83')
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


def _noticeboard(m):
    """The freestanding timber case in the shade, left of the reading room."""
    wood,cap = '#744839','#603B37'
    for x in (-3.37,3.37):
        m.box(x,1.98,0,.32,3.96,.42,wood)
        m.box(x,.23,0,.41,.43,.52,cap)
    m.box(0,2.25,0,6.68,2.52,.23,cap)
    m.box(0,3.59,0,7.59,.32,.62,wood)
    m.box(0,3.76,0,7.7,.063,.68,cap)
    m.box(0,1.08,0,6.78,.16,.39,wood)
    m.box(0,2.28,.131,6.30,2.14,.06,'#C0D2C9')
    # Indicate the light panels and picture strips. The small print cannot
    # be read reliably in the oblique photograph.
    for j,col in enumerate(('#849A87','#8F9A76','#789AA1','#848D79')):
        x=(j-1.5)*1.52
        m.box(x,2.23,.17,1.46,1.89,.025,'#DDD5B8')
        m.box(x,2.97,.2,.81,.15,.034,'#995F4A')
        for i in range(2):
            m.box(x,2.64-i*.12,.201,1.16,.055,.031,'#ACAB8A')
        m.box(x,1.94,.197,1.29,.51,.031,col)
        m.box(x-.2,1.51,.197,.90,.088,.03,'#A28F7E')


def _lamp(m):
    """Twin down-facing lanterns on a forked cast-metal post."""
    metal='#3B4944'
    m.beam((0,0,0),(0,4.81,0),.089,metal,8,.065)
    for y,r,h in ((0,.19,.46),(.46,.127,.36),(4.21,.153,.15),(4.53,.116,.098)):
        m.beam((0,y,0),(0,y+h,0),r,metal,8)
    for sign in (-1,1):
        def p(i):
            return (.58*sign*(1-cos(pi*i/10)),4.05+.55*sin(pi*i/10),0)
        for i in range(10):
            m.beam(p(i),p(i+1),.044,metal,4)
        u=1.16*sign
        m.beam((u,4.13,0),(u,3.88,0),.078,metal,6,.26)
        m.beam((u,3.88,0),(u,3.37,0),.225,'#FFEDBF',6,.139)
        m.beam((u,3.37,0),(u,3.31,0),.165,metal,6)
        for side in (-1,1):
            m.beam((u+.217*side,3.88,0),(u+.144*side,3.36,0),.024,metal,4)


def _deck(m):
    # The steps belong to the wooden platform, not to the library door.
    # A passage behind the noticeboard leads past the west wing.
    m.box(-13.8,.351,9.29,14.6,.65,4.52,'#694D41')
    for k in range(11):
        m.box(-13.8,.643,7.26+k*.409,14.67,.104,.389,
              ('#986F57','#956B55','#996D57')[k%3])
    for j in range(2):
        h=.271+.209*j
        m.box(-17.91,h/2,12.0+(1-j)*.48,6.22,h,1.04,'#8F918A')
        m.box(-17.91,h-.025,12.488+(1-j)*.48,6.24,.074,.12,'#C1BEB1')
    with m.at(-14.83,.695,8.27):
        _noticeboard(m)

    # Recessed red flower strip between the timber edge and the pale paving.
    m.box(-10.68,.183,12.13,8.07,.32,1.15,'#806650')
    m.box(-10.68,.349,12.13,8.11,.074,1.18,'#AC9780')
    for j in range(19):
        x=-14.44+j*.416
        m.beam((x,.37,12.1),(x,.72+.065*sin(2*j),12.1),.365,
               ('#556D37','#65833D','#486C34')[j%3],6,.32)
        for side in (-1,1):
            h=.79+.104*sin(j+side)
            m.beam((x,.59,12.1+side*.269),(x,h,12.1+side*.269),
                   .095,('#C74329','#DF6336','#A32C26')[j%3],5,.139)


def approach(m):
    """Continue the red brick grid of Rao Garden across the library door.

    Local y=0 is the library datum. Bed and tiles share the garden's .037
    and .058 levels. The two low access spurs join the front at different
    heights, so let the outer edge rise independently on each side.
    """
    stone='#EEE7D6'
    brick=('#BB917C','#AE8D7E','#BD917B','#AC8877')
    def u(i):
        return 25.90+(i-13)*3.69
    m.box((u(0)+u(13))/2,-.065,7.73,u(13)-u(0),.204,11.22,stone)
    for i in range(13):
        for j in range(3):
            x,z=u(i)+1.845,4.27+j*3.58
            m.box(x,.0475,z,3.48,.021,3.38,brick[(i+2*j+3)%4])
            if i<4 and j>0:
                continue
            # Thin contrasting courses with staggered perpends.
            for k in range(1,6):
                t=z-1.69+3.38*k/6
                m.quad((x-1.73,.066,t),(x+1.73,.066,t),
                       (x+1.73,.066,t+.021),(x-1.73,.066,t+.021),'#A67E6B')
            for k in range(6):
                t=z-1.69+3.38*k/6
                for cut in (-.88,.28,1.44) if k%2 else (-1.46,-.30,.86):
                    a=x+cut
                    m.quad((a,.066,t+.021),(a+.02,.066,t+.021),
                           (a+.02,.066,t+.56),(a,.066,t+.56),'#A67E6B')
    # Match the crowns and both edges of the two flared paths. For the
    # outer points use local x, height relative to 19.12, then local z.
    # The two spurs meet at different elevations and neither is parallel
    # to the straight front edge of the reading room.
    rim=[(-11.,.096,14.05),(-7.28918,.145,14.19836),(-5.16188,.17,14.77853),
         (-3.03458,.145,15.35871),(.21,.21,16.69),(3.10592,.255,18.26955),
         (6.00334,.28,18.39185),(8.90076,.255,18.51414),(11.14,.219,17.84),
         (14.83,.171,16.35),(18.52,.109,14.18)]
    def point(i,t,h=0):
        x,y,z=rim[i]
        return (x,.037+(y-.037)*t+h,13.34+(z-13.34)*t)
    for i in range(len(rim)-1):
        a,b,c,d=point(i,0),point(i+1,0),point(i+1,1),point(i,1)
        m.quad(a,b,c,d,stone)
        def fill(i,t,dx):
            return tuple(x+(y-x)*dx for x,y in zip(point(i,t,.016),point(i+1,t,.016)))
        rows=2 if b[0]>3.0 and b[0]<15.0 else 1
        for j in range(rows):
            lo,hi=j/rows+.036,(j+1)/rows-.036
            m.quad(fill(i,lo,.028),fill(i,lo,.972),fill(i,hi,.972),
                   fill(i,hi,.028),brick[(i+2*j)%4])
        def side(l,r):
            m.quad(l,r,(r[0],-.12,r[2]),(l[0],-.12,l[2]),'#B9AC93')
        side(c,d)
        if i==0:
            side(d,a)
        if i==len(rim)-2:
            side(b,c)


def build(m,letters):
    _tower(m,letters)
    _entrance(m)
    with m.at(-.55,0,0):
        _deck(m)
    with m.at(-5.08,.053,6.70):
        _lamp(m)
