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


def _handrails(m):
    # The two eight-tread flights are built in library() with rail=False.
    # Set the posts on the outer edges of the treads and level off at the door.
    for angle in (pi/4-.46, pi/4+.41):
        with m.at(-13, 0, 0, -angle):
            for x in (-2.72, 2.72):
                for i in (0, 2, 4, 6, 7):
                    z = -46.86 + i*1.1
                    y = 3.1 + (i+1)*3.21/8
                    m.box(x, y+.66, z, .14, 1.5, .14, '#647C90')
                for h in (.33, .66, .99, 1.36):
                    top = h > 1
                    color = '#809CB5' if top else '#98ADBD'
                    r = .105 if top else .058
                    start = (x, 3.1+3.21/8+h, -46.86)
                    turn = (x, 6.31+h, -39.16)
                    m.beam(start, turn, r, color, 5)
                    m.beam(turn, (x, 6.31+h, -38.29), r, color, 5)


def build(m, letters):
    """Add the details inside library() after its two unrailed flights."""
    _fascia(m)
    _inscription(m, letters)
    _handrails(m)
