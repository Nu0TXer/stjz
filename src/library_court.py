"""Court elevation of the library, in the local frame of model.library().

The school's April 2026 festival photos show the inscription in overlapping
sections, a white tiled band above the sunshades and blue-grey stair rails.
https://mp.weixin.qq.com/s/Cn3_Yql3sqF4C66CsBhWFA
"""
from math import cos, pi, sin
from random import getstate, setstate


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


def _east_steps(m):
    # Level across the whole approach before climbing. The path crosses
    # the old stair foot obliquely, leaving a notch on its outside corner.
    b=m.box
    b(0,1.55,-47.83,5.93,3.34,1.72,'#ACA390')
    b(0,3.31,-47.83,5.93,.18,1.72,'#CBC4B5')
    for j in range(12):
        rise=3.40+(6.35-3.40)*(j+1)/12
        z=-47+8.12*(j+.5)/12
        b(0,(rise+3)/2,z,5.83,rise-3,8.12/12,'#AEA99D')
        b(0,rise-.047,z-.014,5.85,.095,8.12/12+.032,'#E0DCCE')
    for x in (-2.71,2.71):
        _rail(m,x,-46.88,3.65,-39.39,6.35,6)
        _rail(m,x,-39.39,6.35,-38.44,6.35,1)
    # Recessed glazing inferred from the companion entrance. Stay just
    # outside the curved blades, which otherwise continue across the door.
    b(0,8.32,-39.51,5.02,4.0,.18,'#344D51')
    b(0,6.33,-39.31,5.12,.15,.94,'#D5D4CB')
    for x in (-2.45,-.92,0,.92,2.45):
        b(x,8.32,-39.62,.099,4.0,.11,'#AFBDB8')
    for x in (-2.58,2.58):
        b(x,8.37,-39.08,.25,4.16,1.32,'#E6E4DB')
    for x in (-.15,.15):
        b(x,7.86,-39.72,.063,.7,.104,'#CFCDC0')
    b(0,9.55,-39.62,4.92,.116,.11,'#99ACAA')
    b(0,10.26,-39.41,5.52,.26,1.32,'#E4E3DB')


def paving(m,plate,tree,blob):
    """Court trees stand in square pits, clear of both stairs and the low door.

    The 2026 campus film at 02:17 shows braced trunks, reddish hedge tips
    and a change of paving. Locations and individual tree counts are inferred.
    """
    state=getstate()
    m.group('01 - Terrain')
    # The east corner dropped to the lawn beneath the library. Fit a planter
    # between the existing cross-street and the side of the stair.
    plate([(291,201.95),(302.04,202.14),(302.74,203.6),(300.94,207.51),
           (291.23,206.56)],22.49,18.98,'#C2B9A9','#A39986',shade_edges=0)
    plate([(252.45,206.06),(258.55,201.26),(264.73,201.34),
           (265.17,203.54),(262.48,207.03),(255.07,210.34)],
          22.21,19.01,'#BCB9AF','#A39A8C',shade_edges=0)
    m.group('13 - Green terraces')
    tree(260.39,22.22,204.01,11.86)
    for x,y,z,a in [(255,22.21,208,-.6),(260.39,22.21,204.01,-.54),
                    (297.25,22.49,204.38,.04)]:
        with m.at(x,y,z,a):
            m.box(0,.039,0,2.21,.105,2.21,'#75654F')
            for side in (-1,1):
                m.box(side*1.14,.13,0,.16,.29,2.42,'#DCD7C8')
                m.box(0,.13,side*1.14,2.13,.29,.16,'#DCD7C8')
            for j in range(3):
                dx,dz=cos(j*2*pi/3),sin(j*2*pi/3)
                m.beam((dx*1.56,-.05,dz*1.56),(.13+dx*.25,3.81,-.11+dz*.25),
                       .044,'#83634C',5)
    # Slightly inclined uphill edge, with an uninterrupted paved strip
    # alongside the planted bed. Its kerb ends before the bottom riser.
    with m.at(296.15,22.49,206.26,-.094):
        m.box(0,.26,0,8.64,.57,1.32,'#998C7C')
        m.box(0,.56,0,8.76,.13,1.38,'#DBD0B9')
        for j in range(12):
            x=-3.92+j*.707
            blob(x,.89,0,.71,.71,.64,('#587442','#59763C','#6E8743')[j%3],5)
            blob(x,1.34,-.04,.59,.32,.52,('#A7754C','#A66345','#93904D')[j%3],5)
    setstate(state)


def build(m, letters):
    _fascia(m)
    _inscription(m, letters)
    with m.at(-13,0,0,-pi/4+.46):
        _west_steps(m)
    with m.at(-13,0,0,-pi/4-.41):
        _east_steps(m)


def service_wing(m):
    """Court end above the stair, registered to the existing straight wing.

    The two slots and paired returns follow the April 2026 shots towards
    友善. Thickness, blade pitch and rooftop plant dimensions are estimates.
    """
    box=m.box
    plaster,trim='#EAE4D6','#F6F2E9'
    box(-17.65,11.52,-21.075,9.75,23.5,42.35,plaster)

    # Split the outer skin around the openings. Glazing is set back from
    # the reveals so the jambs remain visible even from the side stairs.
    def screen(x,h,w):
        box(x,h,0,w,2.72,.06,'#354547')
        for i in range(10):
            y=h-1.18+.263*i
            m.quad((x-w/2,y,-.06),(x+w/2,y,-.06),
                   (x+w/2,y-.113,-.229),(x-w/2,y-.113,-.229),'#C6C6B8')
            box(x,y-.12,-.228,w,.053,.024,trim)
        for sign in (-1,1):
            box(x+w*.5*sign,h,-.13,.066,2.81,.24,trim)
            box(x,h+1.37*sign,-.13,w+.09,.078,.26,trim)

    def skin(a,b,low=-.23,high=23.27):
        box((a+b)/2,(low+high)/2,-42.425,b-a,high-low,.35,plaster)

    skin(-22.525,-20.86)
    skin(-16.64,-15.46)
    skin(-13.41,-12.775)
    low=-.23
    for h in (13.74,19.22):
        skin(-20.86,-16.64,low,h-.53)
        low=h+.53
        box(-18.75,h,-42.29,4.22,1.06,.044,'#31494F')
        for j in range(4):
            box(-20.32+1.046*j,h,-42.326,.987,.88,.033,
                ('#56737B','#4D666D','#58727A','#455E67')[j])
        for j in (-1,0,1):
            box(-18.75+j*1.045,h,-42.355,.055,1.03,.065,'#ADBCB9')
        box(-18.75,h-.528,-42.488,4.35,.089,.425,trim)
    skin(-20.86,-16.64,low)
    low=-.23
    for h in (8.55,14.03):
        skin(-15.46,-13.41,low,h-1.36)
        low=h+1.36
        with m.at(-14.435,h,-42.461):
            screen(0,0,2.05)
        with m.at(-12.751,h,-40.89,-pi/2):
            screen(0,0,2.15)
    skin(-15.46,-13.41,low)

    # The box stands behind the parapet, separate from the stair roof.
    with m.at(-16.42,23.87,-39.28):
        box(0,.13,0,5.47,.29,4.65,'#8C8980')
        box(0,1.58,0,5.13,2.67,4.39,'#566163')
        box(0,2.97,0,5.26,.18,4.46,'#B4B9B5')
        for side in (-1,1):
            for at in (-2.52,0,2.52):
                box(at,1.57,side*2.21,.125,2.68,.128,'#BDC1BD')
            for j in range(14):
                h=.41+j*.177
                box(0,h,side*2.218,5.11,.078,.123,'#929B9B')
                box(side*2.58,h,0,.099,.078,4.38,'#959E9D')
            u=side*1.218
            m.beam((u,3.04,0),(u,3.51,0),1.029,'#989E9F',16,.933)
            m.beam((u,3.51,0),(u,3.6,0),.96,'#C5CAC5',16)
            m.beam((u,3.58,0),(u,3.607,0),.831,'#475455',16)
            for j in range(6):
                a=pi*j/6
                dx,dz=.82*cos(a),.82*sin(a)
                m.beam((u-dx,3.628,-dz),(u+dx,3.628,dz),.021,'#A8B1AF',4)
            m.beam((u,3.595,0),(u,3.67,0),.185,'#808987',8)
            x=-3.53+.29*side
            z=1.43+.37*side
            m.beam((x,0,z),(x,1.94,z),.106,'#D4D7CA')
            m.beam((x,1.94,z),(-2.51,1.94,z),.105,'#CBD0C5')
