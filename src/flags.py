"""Three masts on the raised court, seen from the stairs to the third block.

Photo reference: https://mp.weixin.qq.com/s/Z4BVzwNtRIt8H9DPC1iN9g
The spacing, the wind and the flanking cloths' unmarked faces are illustrative.
"""
from math import atan2, cos, pi, sin
from random import Random


def _stars():
    # National flag construction sheet. The hoist is at the left of the
    # 30 x 20 drawing and the ordinate increases downwards.
    # https://www.hmo.gov.cn/2026/08/21/ARTIWKE1rlCR6FZJ8iOxTHXP260821.shtml
    for x, y in ((5, 5), (10, 2), (12, 4), (12, 7), (10, 9)):
        large = x == 5
        angle = -pi/2 if large else atan2(5-y, 5-x)
        outer = 3 if large else 1
        inner = outer * sin(pi/10) / sin(3*pi/10)
        ring = []
        for i in range(10):
            r = inner if i % 2 else outer
            ring.append((x + r*cos(angle+i*pi/5), y + r*sin(angle+i*pi/5)))
        for i, a in enumerate(ring):
            yield a, ring[i-1]


def _cloth(m, width, colour, phase, national):
    """Cut the stars into the fabric so both sides share a single surface."""
    # Each vertical strip retains its horizontal arc length. Shear the
    # fly end a little downwards without changing the 3:2 fabric area.
    scale = width / 30
    hem = [(.038, 0, .063)]
    for i in range(15):
        t = (i+.5)/15
        yaw = .43 + .34*sin(2.8*pi*t + phase) + .085*sin(5*pi*t)
        drop = .069 + .105*sin(2*pi*t + phase)
        x, y, z = hem[-1]
        hem.append((x + 2*scale*sin(yaw), y - 2*scale*drop, z + 2*scale*cos(yaw)))

    def point(u, v):
        k = min(int(u/2), 14)
        f = u/2-k
        x, y, z = [a+(b-a)*f for a, b in zip(hem[k], hem[k+1])]
        return x, y-v*scale, z

    # Split the two rows of smaller stars separately. Projecting one row's
    # tips into the other would introduce unnecessary sliver triangles.
    edges = list(_stars()) if national else []
    patches = ((0,8,0,20), (8,14,0,5.5), (8,14,5.5,20), (14,30,0,20))
    for left, right, top, base in patches if national else ((0,30,0,20),):
        local = [(a, b) for a,b in edges if left < a[0] < right and top < a[1] < base]
        _panel(m, point, colour, local, left, right, top, base)


def _panel(m, point, colour, edges, left, right, top, base):
    cuts = set(range(left, right+1, 2))
    cuts.update(round(x, 8) for (x, _), _ in edges)
    cuts = sorted(cuts)
    for a, b in zip(cuts, cuts[1:]):
        mid = (a+b)/2
        # Vertical intersections occur in pairs. At a star point the two
        # boundaries meet on one end, producing a triangle instead of a quad.
        borders = [(top, top), (base, base)]
        for (u, v), (U, V) in edges:
            if min(u, U) < mid < max(u, U):
                slope = (V-v)/(U-u)
                borders.append((v + slope*(a-u), v + slope*(b-u)))
        borders.sort(key=sum)
        for i, ((p, q), (r, s)) in enumerate(zip(borders, borders[1:])):
            tint = '#FFDF24' if i % 2 else colour
            start, end = point(a,p), point(b,s)
            if r-p > 1e-6:
                m.tri(start, point(a,r), end, tint)
            if s-q > 1e-6:
                m.tri(start, end, point(b,q), tint)


def _mast(m, height, width, colour, phase, national=False):
    steel = '#CFD6D6'
    m.box(0, .12, 0, .86, .26, 1.04, '#99978B')
    m.box(0, .32, 0, .68, .18, .82, '#E1DCCC')
    m.beam((0, .41, 0), (0, .98, 0), .235, '#7F8C91', 8, .153)
    m.beam((0, .91, 0), (0, height, 0), .126, steel, 8, .074)
    m.beam((0, height-.11, 0), (0, height+.05, 0), .126, '#A4B1B3', 8)
    m.beam((0, height+.05, 0), (0, height+.16, 0), .126, '#E0E5E0', 8, .045)
    with m.at(0, height-.19, 0):
        m.beam((.032, 0, .061), (.032, -width*2/3, .061), .028, '#FAF7E7', 4)
        _cloth(m, width, colour, phase, national)


def _wall(m):
    """A small original bronze skyline on a running-bond granite wall."""
    rng = Random(3507)
    stone = ('#D6CABA', '#C6BCAA', '#D2C5B1', '#CBBEAF', '#DCD1BF')
    # Local +Z faces the approach. Cover the old pilasters without widening
    # the footprint into the stair or the tree strip beside the road.
    m.box(0, 3.36, .19, 24, 6.82, .4, '#988E80')
    for row in range(8):
        y = row*.84+.04
        for i in range(13):
            x = -12 + 2*i - row % 2
            a, b = max(-12, x)+.033, min(12, x+2)-.033
            if b > a:
                m.quad((a,y,.416), (b,y,.416), (b,y+.79,.416), (a,y+.79,.416),
                       rng.choice(stone))
    m.box(0, 6.89, .17, 24.13, .25, .57, '#E0D6C4')
    green = '#34645C'
    for j in range(9):
        m.box(-12+3*j, 7.78, .348, .089, 1.56, .089, green)
    for y in (7.52, 8.01, 8.51):
        m.box(0, y, .348, 24.08, .081, .09, green)

    # Abstract stepped portico and two galleries. No borrowed inscription
    # or reproduction of the original panels.
    bronze, bright, dark = '#996841', '#C4925E', '#65462E'
    m.box(-.34, 3.53, .445, 17.92, 1.93, .116, dark)
    m.box(-.34, 3.52, .532, 17.70, 1.72, .13, bronze)
    for sign in (-1, 1):
        x = -.34 + sign*5.42
        m.box(x, 4.33, .66, 6.52, .2, .19, bright)
        m.box(x, 2.76, .65, 6.54, .15, .17, bright)
        for j in range(6):
            u = x-2.6+1.04*j
            m.quad((u-.3,2.96,.621), (u+.3,2.96,.621),
                   (u+.3,4.13,.621), (u-.3,4.13,.621), dark)
    m.box(-.34, 3.47, .56, 4.6, 3.12, .35, bronze)
    m.box(-.34, 3.34, .739, 3.9, 2.51, .045, dark)
    for j in (-1.5,-.5,.5,1.5):
        m.box(-.34 + j*1.09, 3.32, .798, .18, 2.52, .11, bright)
    for y, w in ((2,5.11), (4.65,4.8), (5.06,4.98), (5.32,2.98)):
        m.box(-.34, y, .72, w, .19, .28, bright)
    m.box(9.84, 3.32, .46, 1.64, 3.38, .148, dark)
    m.box(9.84, 3.32, .551, 1.48, 3.22, .053, bronze)


def build(m):
    m.group('35 - Flag terrace')
    # The wall of the upper court ends at x=345.275. Keep all three plinths
    # outside the playing surface and the existing mesh fence at x=344.65.
    with m.at(345.275, 22.41, 177.34, pi/2):
        _wall(m)
    for side, colour in ((1, '#F8CB2E'), (0, '#E4212B'), (-1, '#209470')):
        with m.at(345.34, 29.42, 169.8 + 3.38*side):
            if side:
                _mast(m, 15.63, 4.17, colour, side*.44)
            else:
                _mast(m, 16.76, 4.98, colour, .08, national=True)
