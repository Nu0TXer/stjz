"""Outdoor bars at Haiguanding. Local recollections fix the six zones.

These are illustrative layouts, not a measured inventory. The two stations
on the field are outside the running lanes, away from the stands. Positions
and uncertainties are recorded in docs/公告栏与单双杠.md.
"""
from math import pi

import third_terrace

PAINT = '#236B77'
STEEL = '#CAD1CC'
BASE = '#596862'
BAND = '#E8B45B'


def bars(m, width, depth, *, reverse=False):
    """One compact bay, with distinct high bar and parallel rail silhouettes.

    Origin at the surface of the host paving. Rails span local X. The light
    collars, foot sockets and surface seams are model details, not markings.
    """
    b=m.box
    b(0,.012,0,width,.052,depth,'#83665A')
    # Small, inset blocks of resilient surfacing with end borders.
    count=round(width/1.28)
    pitch=(width-.14)/count
    for j in range(count):
        x=(j-(count-1)/2)*pitch
        for k in (-1,1):
            b(x,.04,k*(depth-.14)/4,pitch-.028,.025,(depth-.14)/2-.029,
              ('#AB624F','#AF6954','#B16A55')[(j+k)%3])

    def post(x,h,z):
        def section(y,top,r,col):
            m.beam((x,y,z),(x,top,z),r,col,8)
        section(.049,.138,.224,BASE)
        section(.137,.33,.139,'#445956')
        section(.32,h+.11,.10,PAINT)
        section(h-.115,h+.064,.12,BAND)
        section(h+.105,h+.166,.103,BASE)

    with m.at(0,0,0,pi if reverse else 0):
        # Shared centre post carries a slightly lower second grip.
        left=-width*.5+.88
        spans=[(left,3.53),(left+2.24,3.53),(left+4.48,3.02)]
        for x,h in spans:
            post(x,h,0)
        for (x,h),(xx,hh) in zip(spans,spans[1:]):
            m.beam((x,hh,0),(xx,hh,0),.061,STEEL,8)
            if hh<h:
                m.beam((x,hh-.10,0),(x,hh+.095,0),.119,BAND,8)
        # Long parallel rails sit on four legs, with exposed rounded ends.
        cx=width/2-2.41
        for z in (-.455,.455):
            for side in (-1,1):
                x=cx+side*1.27
                post(x,1.63,z)
                m.beam((cx+side*1.72,1.865,z),(cx+side*1.79,1.865,z),.079,BASE,8)
            m.beam((cx-1.75,1.865,z),(cx+1.75,1.865,z),.078,STEEL,8)


def lower_slope(m):
    """Run down from the volleyball end to the gym ring, then turn onto
    a low level area. The outer edge is cut back along the road's bend.
    """
    with m.at(5.5,18,154.4,-2.93):
        # Share strip edges to prevent submerged joints across the taper.
        def row(t):
            z=77.04+5.41*t
            y=.198-.967*t
            return [(10.03+2.97*t,y,z),(21.42+.91*t,y,z)]
        for i in range(8):
            u,v=i/8,(i+1)/8
            for a,c,col in [(u,v-.009,'#BD876C'),(v-.009,v,'#D3AC90')]:
                p,q=row(a)
                r,s=row(c)
                m.quad(p,q,s,r,col)
                for j,k in ((p,r),(q,s)):
                    m.quad(j,k,(k[0],-2.52,k[2]),(j[0],-2.52,j[2]),'#A5947D')
        # Low-side landing engages the gym loop at the inside corner.
        m.box(18.15,-3.775,84.93,12.53,6.00,5.05,'#AB9983')
        m.box(18.15,-.811,84.93,12.55,.093,5.06,'#C5AD91')
        with m.at(18.93,-.7645,84.91):
            bars(m,10.22,3.65)


def build(m, blob):
    m.group('01 - Terrain')
    lower_slope(m)
    # Beside the UPPER pair by May First, not the lower library court.
    m.box(152.81,33.014,122.4,5.83,.231,16.27,'#CDA78D')
    with m.at(152.64,33.1295,122.4,-pi/2):
        bars(m,13.34,4.06,reverse=True)

    # Ground-level path from the third block towards the dining halls.
    # The narrow apron meets the junction from both directions.
    m.box(394.31,22.17,119.56,7.36,.56,13.47,'#B1A28C')
    m.box(394.31,22.439,119.56,7.38,.057,13.49,'#D2BE9E')
    with m.at(394.86,22.4675,119.61,-pi/2):
        bars(m,11.52,3.96)

    m.group('11 - Third teaching block')
    third_terrace.build(m, blob)

    # Track axes follow src/trackside.py. The mountain lane and the far
    # corner by the basketball end are on opposite sides of the oval.
    m.group('02 - Running track')
    with m.at(518.75,2.98,159.75,pi/4):
        bars(m,11.81,3.46,reverse=True)
    with m.at(509.25,2.75,347.25,pi/4):
        bars(m,13.88,4.34)
