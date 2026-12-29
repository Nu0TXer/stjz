"""Court elevation of the library, in the local frame of model.library().

The school's April 2026 festival photos show the inscription in overlapping
sections, a white tiled band above the sunshades and blue-grey stair rails.
https://mp.weixin.qq.com/s/Cn3_Yql3sqF4C66CsBhWFA
"""
from math import cos, pi, sin


_WORDS = "富强民主文明和谐自由平等公正法治爱国敬业诚信友善"
_RED = '#BA303A'


def _arc(angle, y, radius):
    return -13 + radius*sin(angle), y, -radius*cos(angle)


def _fascia(m):
    # The ends die into the straight wing and the circular tower. Stay between
    # the last horizontal shade (10.39) and the upper glazing (12.30).
    section = (
        (10.46, 38.7), (10.46, 39.09), (10.71, 39.09),
        (11.97, 39.09), (12.19, 39.09), (12.19, 38.7)
    )
    colors = ('#979794', '#C7C4BB', '#F6F2E8', '#D0CCC3', '#EFEDE7')
    for i in range(23):
        left = (i+1)*pi/48
        right = i*pi/48
        for a, b, color in zip(section, section[1:], colors):
            m.quad(_arc(left, *a), _arc(right, *a),
                   _arc(right, *b), _arc(left, *b), color)


def _inscription(m, letters):
    # Request a single flat run. Coalesce the font's small scan strips along
    # straight strokes before bending the run, preserving corners and counters.
    strips = []
    ends = {}

    def edge_key(a, b):
        return round(a[1], 6), round(a[0], 3), round(b[0], 3)

    def collect(a, b, c, d, color):
        prev = ends.pop(edge_key(a, b), None)
        if prev:
            p, q, r, s = prev
            t = (a[1]-p[1]) / (d[1]-p[1])
            # Preserve the stroke edges within a fraction of a scanline.
            if max(abs(p[0]+t*(d[0]-p[0])-s[0]),
                   abs(q[0]+t*(c[0]-q[0])-r[0])) < .0005:
                prev[2:] = c, d
                ends[edge_key(d, c)] = prev
                return
        strip = [a, b, c, d]
        strips.append(strip)
        ends[edge_key(d, c)] = strip

    letters(_WORDS, 0, 0, 0, 1, _RED, step=2, emit=collect)

    def bend(point):
        # From the court, left to right is decreasing polar angle. The widest
        # spaces in the photographs fall after 和谐 and 法治.
        x, y, _ = point
        middle = (len(_WORDS)-1)/2
        i = round(x/2 + middle)
        dx = x-2*(i-middle)
        offset = 1.20*(i-middle) + .25*(i//2-5.5) + .89*(i//8-1)
        return _arc(pi/4 - (offset+1.08*dx)/39.15, 11.32+1.08*y, 39.15)

    for strip in strips:
        m.quad(*(bend(v) for v in strip), _RED)


def _rail(m,x,z0,h0,z1,h1,n):
    for i in range(n+1):
        t=i/n
        m.box(x,h0+(h1-h0)*t+.63,z0+(z1-z0)*t,.12,1.54,.12,'#667E90')
    for h in (.32,.68,.99,1.36):
        m.beam((x,h0+h,z0),(x,h1+h,z1),.094 if h>1 else .052,
               '#657F92' if h>1 else '#93A9B8',5)


def _west_steps(m):
    """Ascending door on the right, sunken opening on the left as seen
    from the court. The internal route beyond the opening is unknown.
    """
    b=m.box
    # Thirteen shorter treads reach the existing slab at the same elevation.
    for i in range(13):
        h=3.14+3.21*(i+1)/13
        z=-47+(i+.5)*8.09/13
        b(0,(h+3.01)/2,z,5.79,h-3.01,8.09/13+.008,'#989A97')
        b(0,h-.046,z-.013,5.82,.092,8.09/13+.017,'#DCD9CD')
    for x in (-2.71,2.71):
        _rail(m,x,-46.82,3.39,-39.44,6.35,6)
        _rail(m,x,-39.44,6.35,-38.22,6.35,1)
    b(0,6.23,-38.61,5.84,.24,.64,'#D4D3C7')
    # Shadow inside the upper doorway, white tiled jambs and louvres.
    b(0,8.38,-38.97,4.84,4.05,.19,'#383A3B')
    for x in (-2.44,-.73,.73,2.44):
        b(x,8.38,-39.13,.11,4.09,.14,'#B0B5B1')
    for x in (-2.61,2.61):
        b(x,8.35,-39.11,.27,4.09,1.18,'#E4E5DE')
    b(0,10.19,-39.35,5.52,.28,1.1,'#CBCBC4')
    b(0,9.66,-39.13,4.86,.11,.15,'#878C87')
    # The low landing occupies the existing gap in the ground contours.
    # Its roofline is open to daylight between the walk and the curved wall.
    b(5.99,1.49,-45.12,6.17,3.26,3.92,'#AAA398')
    b(5.98,3.08,-45.22,6.21,.14,4.19,'#A89F94')
    b(5.96,.20,-40.44,6.12,.65,5.55,'#C6BFB2')
    b(4.45,2.15,-38.61,2.93,3.28,.17,'#293333')
    for x in (3.04,4.29,5.8):
        b(x,2.15,-38.73,.113,3.28,.13,'#707775')
    for i in range(5):
        b(6.26+.55*i,2.28,-38.06,.52,2.81,.22,'#425759')
    b(5.94,3.86,-38.74,6.01,.21,1.05,'#D4D3C7')
    b(4.38,3.42,-38.72,1.16,.26,.068,'#AA9764')
    # Descend into the lightwell, then turn along the window strip.
    for j in range(9):
        h=3.15-2.62*(j+1)/9
        z=-43.13+(j+.5)*.416
        b(7.38,h/2,z,3.31,h,.43,'#958E83')
        b(7.38,h-.042,z,3.33,.084,.432,'#CCC6B8')
    for x in (5.82,8.93):
        _rail(m,x,-43.18,3.15,-39.62,.53,4)
    for y in (3.56,4.05,4.48):
        m.beam((3.06,y,-43.19),(5.82,y,-43.19),.063,'#7E929D',5)
    for x in (3.06,4.42,5.82):
        b(x,3.8,-43.19,.102,1.39,.12,'#73868D')
    # Edge band, mortar joints and the apron across both approaches.
    b(3,1.54,-47.44,12.13,3.16,.88,'#ABA395')
    for i in range(6):
        b(i*2.01-1.96,3.137,-47.49,.044,.022,.78,'#817A71')


def build(m, letters):
    _fascia(m)
    _inscription(m, letters)
    with m.at(-13,0,0,-pi/4+.46):
        _west_steps(m)
    with m.at(-13,0,0,-pi/4-.41):
        for x in (-2.72,2.72):
            _rail(m,x,-46.86,3.50125,-39.16,6.31,4)
            _rail(m,x,-39.16,6.31,-38.29,6.31,1)
