"""The inner entrance seen from the stair landing in the school's 2026 Q&A.
Pillar proportions, planting distances and the grade are illustrative. No
plaque text is inferred from the photograph.
"""
from math import cos, sin, pi, hypot
from random import getstate, setstate, seed


def _globe(m,x,y,z,r,color):
    for j in range(4):
        def p(i,k):
            a=i*pi/4
            b=(k-2)*pi/4
            return x+r*sin(a)*cos(b),y+r*sin(b),z+r*cos(a)*cos(b)
        for i in range(8):
            if j:
                m.tri(p(i,j),p(i+1,j),p(i+1,j+1),color)
            if j!=3:
                m.tri(p(i,j),p(i+1,j+1),p(i,j+1),color)


def _tiles(m):
    """Four swept faces, curved terminal tiles and a glazed ball finial."""
    cap='#E1A748'
    tip=(0,5.44,0)
    for side in range(4):
        with m.at(0,0,0,side*pi/2):
            w,d=(2.14,1.67) if side%2==0 else (1.67,2.14)
            def eave(t):
                return t*w,4.38+.39*t**4,d
            def mid(t):
                return t*w*.56,4.75+.26*t**4,d*.56
            for j in range(10):
                a,b=(j-5)/5,(j-4)/5
                tile=('#C98732','#DB9539')[j%2]
                m.tri(tip,mid(a),mid(b),tile)
                m.quad(mid(a),eave(a),eave(b),mid(b),tile)
                m.beam(mid(a),eave(a),.054,cap,3)
                m.beam(eave(a),eave(b),.09,cap,4)
                m.tri((0,4.18,0),eave(b),eave(a),'#EDD9B3')
            m.beam(tip,mid(1),.082,cap,4)
            m.beam(eave(1),(w+.065,5.01,d+.05),.092,cap,4,r2=.041)
    m.beam((0,5.32,0),(0,5.62,0),.19,'#C6832E',8,r2=.14)
    _globe(m,0,5.74,0,.19,cap)


def _post(m,sign):
    b=m.box
    stone='#CAADA0'
    trim='#E1C4AC'
    bronze='#60554D'
    b(0,2.04,0,1.98,4.16,1.64,stone)
    b(0,.16,0,2.06,.35,1.74,trim)
    b(0,4.13,0,2.37,.28,2.06,trim)
    b(0,4.33,0,2.81,.15,2.37,'#CEB595')
    for y,h in ((2.71,.63),(1.94,.72)):
        b(0,y,.858,1.08,h,.088,bronze)
        b(0,y,.91,.99,h-.08,.026,'#887362')
    for x in (-.3,.3):
        b(x,3.19,.96,.2,.19,.34,bronze)
        _globe(m,x,3.47,1.075,.251,'#FFF1D0')
    _tiles(m)
    # Low stone planter in front of each pier.
    b(sign*.18,.39,1.06,1.62,.54,.59,trim)
    for k in range(3):
        m.beam((sign*.18+(k-1)*.44,.62,1.05),
               (sign*.18+(k-1)*.51,1.05+.12*(k%2),1.05),.28,'#4D753F',6,r2=.21)
    # Compressed lattice, operator housing and small rollers at both edges.
    with m.at(-sign*1.03,0,.33):
        for k in range(4):
            x=-sign*k*.145
            b(x,.99,0,.057,1.75,.23,'#878680')
            for y in (.49,1.27):
                for s in (-1,1):
                    m.beam((x,y-.36*s,.165),(x-sign*.145,y+.36*s,.165),.032,'#D6CDB8',3)
        b(-sign*.69,.9,0,.31,1.62,.42,'#706F69')
        b(-sign*.69,1.23,.235,.203,.19,.05,'#AC5842')
        for k in (0,2,4):
            m.beam((-sign*.16*k,.124,0),(-sign*.16*k,.124,.2),.103,bronze,6)


def entrance(m):
    # Both pillars are above the street stairs. Keep the side drive open.
    for sign in (-1,1):
        with m.at(335+sign*4.93,14.02,265.55):
            _post(m,sign)
    m.box(335,14.078,266.32,7.87,.045,.137,'#80776A')


def grade(m,gate,palm):
    # Paint each dash in the local road plane, including the two changes
    # in pitch. Do not continue through the turn towards the library.
    for a,b in zip(gate[1:4],gate[2:5]):
        x,z,y=a
        dx,dz,dy=(v-u for u,v in zip(a,b))
        length=hypot(dx,dz)
        def p(t,r):
            return x+dx*t-r*dz/length,y+dy*t+.044,z+dz*t+r*dx/length
        n=max(1,round(length/2.54))
        for i in range(n):
            lo,hi=(i+.21)/n,(i+.78)/n
            m.quad(p(lo,-.079),p(hi,-.079),p(hi,.079),p(lo,.079),'#E8BD54')
    # Infill the right bank, above the wooded flank and below the kerb.
    # Palms sit on the middle of the grass strip.
    previous=None
    state=getstate()
    seed(29041)
    try:
        for i,(x,z,y) in enumerate([(337.76,257.55,18.92),(339,254,19.75),
                 (340.6,249.52,20.08),(342.2,245.04,20.41),(344,240,20.77),
                 (346,235.2,21.13),(348,230.4,21.5)]):
            row=[(x+3.41,y-.14,z),(x+5.7,y-.36,z),
                 (x+7.6,y-.58,z),(x+11.4,y-6.3,z)]
            if previous:
                for j,c in enumerate(('#8FAF5E','#90AF63','#769459')):
                    m.quad(previous[j],previous[j+1],row[j+1],row[j],c)
            if i<6:
                palm(x+5.7,y-.53,z,(16.9,18.3,17.5,17.7,16.4,16.1)[i])
            previous=row
    finally:
        setstate(state)
