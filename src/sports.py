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

    # Two terracotta D-zones, one sand pit at either end of the jumping runway.
    inside=loop(8.24,.178)
    for i,p in enumerate(inside):
        m.tri((0,.178,z0),inside[i-1],p,'#D36549')
    for s in (-1,1):
        turf(-13.7, s*4.72, 2.0, 2.86, .205, '#F1D2A0')
        turf(-13.7+s*.19, 0, .037, 6.6, .215, chalk)
        turf(15.03, -.9+s*.23, 4.60, .038, .215, chalk)
    turf(17.35,-.9,.88,.51,.222,'#E6C5A8')

    # Natural turf. The school photograph shows very little contrast in the
    # grass. The training marks are deliberately faint and are interpretive.
    X,Z=12.60,7.80
    paint='#D1D998'
    for i in range(14):
        turf(X*((2*i+1)/14-1),0,2*X/14,2*Z,.201,
             ('#8FB55C','#94B85F')[i%2])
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


def _grandstand(m):
    """Small bank of yellow seats with three fabric peaks and two low wings."""
    cream, shadow, metal = '#F4EEE1', '#666F70', '#B6B8AE'
    # The 2021 report gives a capacity of 222. Row divisions are indicative.
    m.box(0,-.22,-10.84,9.60,.77,2.68,'#C1B69E')
    m.box(0,1.08,-12.01,9.29,2.08,.17,shadow)
    for row in range(6):
        z=-9.76-.38*row
        ht=.40+.246*row
        m.box(0,(ht+.10)/2,z,9.13,ht-.10,.38,shadow)
        for x in (-4.34,4.34):
            m.box(x,ht-.18,z+.177,.42,.114,.17,cream)
            m.box(x,ht-.015,z,.42,.04,.32,cream)
        # Two double-sided faces per chair, all batched into the same mesh.
        for seat in range(37):
            x=(seat-18)*.214
            l,r=x-.093,x+.093
            m.quad((l,ht+.054,z+.103),(r,ht+.054,z+.103),
                   (r,ht+.054,z-.09),(l,ht+.054,z-.09),'#EDAC43')
            m.quad((l,ht,z-.09),(r,ht,z-.09),
                   (r,ht+.24,z-.126),(l,ht+.24,z-.126),'#FFCA56')
    m.box(0,.235,-9.53,9.15,.28,.096,cream)
    for s in (-1,1):
        x=4.59*s
        m.beam((x,.32,-9.57),(x,1.866,-11.93),.079,cream,n=4)
        for i in range(4):
            m.box(x,.524+.48*i,-9.60-.742*i,.07,.46,.066,metal)
        m.beam((x,.75,-9.57),(x,2.28,-11.93),.028,cream,n=4)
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
