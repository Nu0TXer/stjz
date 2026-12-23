"""Two different hillside classroom studies, retaining walls and shared buildings.

Units are those of the old plan, not metres. Keep the tentative layout separate
from the local elevations so that a better plan only requires moving the frames.
See docs/教学楼.md for source views and unresolved identifications.
"""
from math import pi, sin, cos
from academy import WHITE, TRIM, STONE, SHADE, _panel, _window

PEACH = '#D7A993'
ROSE = '#DDB59D'
SLATE = '#758782'
TILE = '#BF7751'
BRASS = '#DFAD56'
MARBLE = '#ECE9E1'
STEP = '#A99E90'
RAIL = '#617574'


def _second(m):
    """Offset wings and the external switchback seen behind the open gallery."""
    box = m.box
    H = 5.25
    # Stepped foundations follow the slope beneath each wing of the block.
    box(0, -2.1, 0, 80.8, 4.6, 12.43, SHADE)
    box(-34, -2.11, 14.4, 11.27, 4.63, 17.63, SHADE)
    box(3, -2.1, 17.87, 10.86, 4.64, 24.43, SHADE)
    box(-17, -2.19, 16.55, 24.76, 4.71, 21.51, '#D9D3BF')
    box(-17, .238, 18.47, 23.61, .14, 18.93, '#E6DECE')
    for side in (-1, 1):
        box(-17+side*8.44,.59,24,2.74,.66,6.59,SHADE)
        box(-17+side*8.44,1.01,24,2.37,.43,6.17,'#64884B')

    # Windows are set behind a walkable gallery slab. Warm panels stop at
    # the white posts and do not wrap onto the plain end wall.
    def run(width, depth, levels, bays, color, walk=True):
        unit = width/bays
        height = levels*H
        box(0, height/2, 0, width, height, depth, TRIM)
        for side in (-1, 1):
            with m.at(0, 0, side*depth/2, pi if side < 0 else 0):
                for j in range(levels):
                    y = j*H
                    for i in range(bays):
                        _window(m, (i+.5)*unit-width/2, y+2.7, unit*.82, 3.15,
                                3, i+j, frame='#48656A')
                    if side == 1 and walk:
                        box(0, y+.21, 1.04, width, .46, 2.56, WHITE)
                        box(0, y+1.05, 2.14, width-.04, 1.22, .26, color)
                        box(0, y+1.71, 2.14, width, .113, .35, WHITE)
                    else:
                        _panel(m, 0, y+.47, .11, width, .92, color)
                        box(0, y+4.54, .15, width+.09, .21, .46, WHITE)
                if side == 1 and walk:
                    for i in range(bays+1):
                        box(i*unit-width/2, height/2, 2.12, .45, height,
                            .57, WHITE)
            box(width*side/2, height/2, 0, .68, height+.3, depth+.09, WHITE)
        box(0, height+.24, 1 if walk else 0, width+.79, .57,
            depth+(2.81 if walk else .88), WHITE)
        box(0, height+.58, .9 if walk else 0, width, .18,
            depth+(1.94 if walk else 0), '#A7B1AA')
        for side in (-1, 1):
            box(0, height+.97, side*depth/2+(2.1 if walk and side==1 else 0),
                width+.74, 1.02, .55, color)
        return height

    # Preserve a central recess in the rear bar for the exposed stair flights.
    with m.at(-30, 0, -.65):
        run(19, 9.7, 5, 3, PEACH)
    with m.at(18, 0, -.65):
        run(43, 9.7, 5, 7, PEACH)
    box(-12, 13.12, -2.22, 17, 26.22, 6.56, '#95A29D')
    for k in range(5):
        with m.at(-12, k*H, 1.06):
            for x in (-6.24, 0, 6.24):
                _window(m, x, 2.74, 3.65, 3.43, 3, k)
        y = k*H
        # A single rising diagonal in each opening. A recessed landing
        # connects the upper end of each flight to the next gallery.
        for i in range(14):
            box(-12+(i-6.5)*.77, y+(i+1)*H/14, 4.54, .79,.45,2.78,STONE)
        for side in (-1,1):
            box(-12+side*6.86, y, 3.98, 3.11, .42, 5.27, WHITE)
        box(-12,y,2.08,10.83,.44,1.89,STONE)
        end = min(y+H,25.0)
        m.quad((-17.4,y+.17,6.05), (-6.6,end+.17,6.05),
               (-6.6,end+1.37,6.05), (-17.4,y+1.37,6.05), WHITE)
        m.beam((-17.4,y+1.44,6.05),(-6.6,end+1.44,6.05),.085,RAIL,4)
        box(-12, y+1.03, 6.49, 16.68, 1.22, .33, PEACH)
        box(-12, y+.16, 6.52, 16.81, .41, .39, WHITE)
    for x in (-20.32,-14.77,-9.23,-3.68):
        box(x, 13.26, 6.67, .51, 26.52, .69, WHITE)
    box(-12, 26.42, .36, 17.4, .51, 12.24, WHITE)
    for x in (-21, -10, 1):
        box(x, 27.75, 5.46, .58, 2.6, .58, TRIM)
    box(-10, 29.08, .25, 23.25, .65, 11.77, '#E5A554')

    # Receding left return with peach end panels, and a projecting, shorter
    # right return with deeply shadowed openings and projecting parapets.
    with m.at(-34, 0, 15.04, pi/2):
        height = run(16.64, 9.9, 5, 3, PEACH)
    with m.at(-34, 0, 23.73):
        for j in range(5):
            _panel(m, 0, j*H+2.67, .04, 8.66, 4.36, ROSE)
        box(0, height+.92, -.14, 10.53, 1.1, .38, PEACH)
    with m.at(1.97, 0, 18.4, pi/2):
        run(22.45, 8.48, 4, 4, STONE)
    with m.at(2.17, 0, 29.95):
        box(-.56, 11.02, .42, 7.84, 22.05, 1.09, TRIM)
        _panel(m,-.56,11.73,.984,6.71,17.72,'#E8DFCC')
        for side in (-1,1):
            box(-.56+3.76*side,11,.97,.25,21.72,.21,WHITE)
        # The historical wall inscription is omitted. Its present wording
        # has not been checked against a dated close-up.
        box(-.52, 22.45, -2.08, 8.43, .51, 6.61, TILE)
        for k in range(4):
            box(4.58, .86+k*H, -.18, 3.03, 1.42, .64, WHITE)
            box(4.58, 1.66+k*H, -.04, 3.24, .21, .61, SHADE)
            # Stepping balcony bands project beyond the corner opening.
            box(4.97,k*H+.31,-.18,3.58,.43,1.44,WHITE)
            box(6.56,k*H+.31,-11.45,.87,.43,22.43,WHITE)
            box(6.59,k*H+1.59,-11.45,.64,.21,22.61,WHITE)
        box(6.43,10.37,.21,.63,20.8,.66,TRIM)
    # Open access stair and solid sloping parapet on the outer corner.
    box(5.18,5.32,28.21,4.21,.45,3.47,STONE)
    for k in range(13):
        box(16.67-.77*k, .43+.395*k, 28.17, .79, .68, 3.22, STONE)
    for z in (26.49,29.85):
        m.quad((17.12,.21,z), (7.11,5.01,z),
               (7.11,6.85,z), (17.12,2.05,z), WHITE)
        m.beam((17.12,2.05,z),(7.11,6.85,z),.15,TRIM,4)
    box(17.01, 1.08, 28.17, .58, 2.14, 3.69, STONE)
    # Low planting and an entrance path connect the return to the square.
    box(19.45,.073,28.13,5.04,.19,4.19,'#DACBB2')
    box(21.57,.08,23.86,3.42,.18,11.73,'#DACBB2')
    box(10.83,.071,16.23,25.01,.15,3.71,'#DDCFB0')
    for i in range(3):
        box(10.94+3.08*i,.76,10.52,3.02,1.47,3.88,'#6E964F')
    for x in (-26.06,-7.67):
        box(x,2.77,24.31,.21,4.52,.21,RAIL)
        for j in (-1,0,1):
            hi = 5.86-abs(j)
            m.beam((x,4.08,24.31),(x+j*.88,hi,24.31),.095,RAIL,5)
            m.beam((x+j*.88,hi,24.31),(x+j*.88,hi+.73,24.31),
                   .47,'#FFF1C0',7)
    for x in (5, 32):
        box(x, 27.24, -1.65, 6.37, 2.43, 6.74, STONE)
        box(x, 28.62, -1.65, 6.85, .46, 7.12, TILE)


def _ring(m, radius, depth, y, h, color, span=.485, n=16, centre=26):
    """Concentric ribbon with a soffit, cap and returns. Curvature in plan."""
    def point(i, r, v):
        a = span*(2*i/n-1)
        return (r*sin(a), v, centre-r*cos(a))
    for i in range(n):
        r = radius+depth
        a,b,c,d = [point(k,l,y) for k,l in
                   ((i,radius),(i+1,radius),(i+1,r),(i,r))]
        e,f,g,j = [(x,y+h,z) for x,_,z in (a,b,c,d)]
        m.quad(a,b,f,e,color)
        m.quad(d,j,g,c,color)
        m.quad(e,f,g,j,color)
        m.quad(a,d,c,b,color)
        if i == 0:
            m.quad(a,e,j,d,color)
        if i == n-1:
            m.quad(b,c,g,f,color)


def _third(m):
    """Pale stone end walls, continuous concave galleries and axial stair."""
    box = m.box
    # Half-buried podium joins the high level at the rear and the central
    # flight below. The two cheeks carry the projecting masonry walls.
    box(0, -7.12, -.23, 40.72, 14.14, 23.91, '#B2A995')
    box(0, -.08, -.22, 40.97, .31, 24.22, '#D5CEC1')
    for s in (-1, 1):
        box(s*15.11, -6.59, 12.62, 10.13, 13.24, 3.12, '#BCB2A3')
        # Low outer balustrades and coursed retaining stone break up the
        # otherwise blank edge of the platform at the head of the stair.
        box(s*15.13,-.16,14.17,10.43,.44,.69,TRIM)
        for k in range(11):
            _panel(m,s*15.11,-1.18-k,14.22,10.03,.091,'#9D9787')
        box(s*15.11,-11.92,14.63,9.55,1.89,1.72,'#648852')
        box(s*15.11,-13.08,14.63,9.97,.83,2.05,STONE)
        for k in range(5):
            box(s*(10.31+2.4*k),.88,14.27,.11,1.93,.11,RAIL)
        for y in (.72,1.27,1.8):
            box(s*15.1,y,14.27,9.77,.105,.105,RAIL)
    # An open ground arcade. Recessed window wall sits behind three floors.
    _ring(m, 27.6, 6.71, .1, 5.22, '#84908C')
    _ring(m, 24.57, 9.71, 5.32, 15.62, MARBLE)
    for i in range(-4, 5):
        t = i*.113
        with m.at(sin(t)*21.98, 0, 26-cos(t)*21.98, -t):
            if i % 2 == 0:
                box(0, 2.76, 0, .74, 5.52, .97, STONE)
            box(0, 12.97, 0, .4, 15.45, .52, MARBLE)
        for k in range(3):
            with m.at(sin(t)*24.49, 5.39+5.17*k, 26-cos(t)*24.49, -t):
                _window(m, 0, 2.65, 2.58, 3.42, 2, i+k)
                if (i+k)%4==0:
                    box(0, 1.78, .37, 1.23, .76, .62, '#BCC5C3')
                    _panel(m, 0, 1.78, .7, .74, .52, '#909E9A')
        with m.at(sin(t)*34.3, 0, 26-cos(t)*34.3, pi-t):
            for k in range(4):
                _window(m, 0, 2.8+5.19*k, 3.11, 2.62, 2, k)
    for k in range(4):
        y = 5.25+5.17*k
        _ring(m, 21.42, 3.89, y, .45, MARBLE)
        _ring(m, 21.32, .39, y+.47, 1.16, '#DFDCD5')
        _ring(m, 21.21, .55, y+1.63, .15, WHITE)
        _ring(m, 21.18, .61, y+.09, .17, SHADE)
    _ring(m, 21.38, 13.03, 21.24, .23, SLATE)
    _ring(m, 34.21, .37, 21.29, .89, STONE)
    # Narrow canopy over the portal and the tapered sculpture at the landing.
    box(0,4.81,5.21,13.1,.36,5.94,STONE)
    for i in range(-4,5):
        box(i*1.45,5.12,5.22,.16,.3,6.08,WHITE)
    box(0,.38,9.33,4.54,.66,2.12,'#ACADA1')
    for s in (-1,1):
        for j in range(9):
            def p(t):
                return (s*(.53+sin(t*pi)*.49)-t*t*1.56,.67+8.09*t,9.33)
            m.beam(p(j/9), p((j+1)/9), .39-.035*j, WHITE, 5, .355-.035*j)
    for i in range(18):
        def point(j):
            t = j*pi/9
            return (2.13*sin(t),2.34+.47*sin(t),9.33+1.17*cos(t))
        m.beam(point(i),point(i+1),.16,TRIM,4)

    for s in (-1,1):
        # A blank central panel with a toothed ashlar border, using real
        # raised stones in the silhouette and small reveals in the frieze.
        with m.at(15.03*s, 0, 13.37):
            box(0,11.41,-9.33,9.79,22.82,18.66,MARBLE)
            box(0,10.8,.15,7.52,21.46,.44,'#E7E4DD')
            for sign in (-1,1):
                for j in range(21):
                    box(sign*4.29,.61+j, .27, 1.23, .94, .66, STONE)
            for y in (19.36,21.54,22.99):
                box(0,y,-9.35,10.53,.46,19.71,WHITE)
                box(0,y-.31,.45,10.63,.13,.67,SHADE)
            box(0,23.31,-9.3,10.67,.28,19.97,'#9DA6A4')
            for i in range(-5,6):
                _panel(m,.81*i,22.26,.14,.36,.45,'#66797C')
            with m.at(s*4.895,0,-9.33,s*pi/2):
                for k in range(4):
                    for j in (-1,1):
                        _window(m, 4.22*j, 2.82+5.23*k, 6.06, 3.36, 4, j+k)
                for j in range(-3,4):
                    box(2.09*j,10.79,.18,.29,21.34,.38,TRIM)
            with m.at(0,0,-18.66,pi):
                for k in range(4):
                    _window(m,0,2.79+5.11*k,6.77,3.22,4,k)

    # Wide pale stair, divided by a landing. Green flanks and handrails sit
    # outside of the treads along the actual inclined sections.
    for segment in (0,1):
        y0 = -13.24+segment*6.65
        z0 = 35.74-segment*12
        for k in range(12):
            height = y0+(k+1)*6.65/12
            box(0,(height-13.54)/2,z0-(k+.5)*.88,11.84,height+13.54,.883,
                (STEP,'#C4B7A1')[k%2])
        box(0,(y0+6.65-13.54)/2,z0-11.28,11.86,y0+6.65+13.54,1.46,STONE)
        for s in (-1,1):
            for x,dy,w,c in ((6.16,.04,.42,STONE),(6.16,1.64,.11,RAIL),
                             (7.44,.23,.94,'#64854C')):
                m.beam((x*s,y0+dy+.39,z0),(x*s,y0+6.65+dy,z0-10.57),w,c,5)
                box(x*s,y0+6.65+dy,z0-11.28,2*w,2*w,1.51,c)
            for k in range(5):
                box(6.16*s,y0+1.22+1.56*k,z0-.05-k*2.63,.13,1.51,.14,RAIL)
            for k in range(5):
                h = y0+1.39+1.31*k
                box(7.06*s,(h-13.31)/2,z0-(k+.5)*2.4,2.13,h+13.31,2.4,'#7C9258')


def _dining(m):
    """Long roadside block and a rounded neighbouring volume. Uses inferred."""
    box = m.box
    with m.at(426, 18, 146, .785):
        box(0,1.84,0,59.51,8.35,14.48,'#B2B4A6')
        box(0,12.45,0,59.53,13.23,14.51,STONE)
        for k in range(4):
            y = 4.74*k
            for side in (-1,1):
                with m.at(0,y,7.255*side,pi if side<0 else 0):
                    for i in range(-5,6):
                        _window(m,5.19*i,2.51,4.74,2.9,4,i+k)
                    box(0,.5,.1,59.69,.66,.44,WHITE)
            # White stair tower with a pink panel and slit windows.
            with m.at(29.81,y,0,pi/2):
                _panel(m,2.86,2.8,.07,5.31,2.97,ROSE)
                _window(m,-3.33,2.71,4.09,1.39,4,k)
        for x in (-26.03,25.95):
            box(x,10.33,7.51,1.41,20.71,1.53,WHITE)
        box(0,19.52,0,60.05,.94,15.53,TRIM)
        box(0,20.06,0,58.74,.28,14.27,'#999F9A')
        for j in range(-4,5):
            m.beam((5.5*j,20.24,5.96),(5.5*j,21.62,3.62),.19,SLATE,4)
        box(-3.5,21.59,-1.34,43.52,3.01,8.85,'#E0C3B1')
        box(-3.5,23.27,-1.34,44.23,.44,9.49,STONE)
    with m.at(439.3,22,102.5,1.01):
        # Convex rounded end facing the road. Recessed bands of glazing
        # wrap around it behind several cantilevered half-ring parapets.
        box(0,7.37,-4.46,16.08,23.01,9.12,STONE)
        with m.at(0,0,0,pi):
            _ring(m,.04,7.88,-4.25,4.33,'#B6B4A5',pi/2,14,0)
            for k in range(4):
                _ring(m,.04,8.37,4.71*k,.51,TRIM,pi/2,14,0)
                _ring(m,8.02,.31,4.71*k+.51,.96,STONE,pi/2,14,0)
                _ring(m,6.15,.29,4.71*k+.49,4.22,'#547079',pi/2,14,0)
            _ring(m,.04,8.37,18.84,.54,WHITE,pi/2,14,0)
            _ring(m,8.02,.24,19.38,.56,SHADE,pi/2,14,0)
            for i in range(-7,8):
                t=i*pi/14
                box(6.62*sin(t),9.7,-6.62*cos(t),.36,19.4,.36,TRIM)
        with m.at(0,0,-9.02,pi):
            for j in range(4):
                _window(m,0,2.36+j*4.68,13.67,2.86,7,j)
        box(0,19.11,-4.46,16.31,.55,9.46,SHADE)


def build(m, block, tree, steps):
    m.group('10 - Second teaching block')
    with m.at(172, 22, 161, .024):
        _second(m)
    m.group('11 - Third teaching block')
    with m.at(412, 35.32, 97, -.5):
        _third(m)
    m.group('17 - Surrounding buildings')
    _dining(m)
    block(162,133,33,35,12,5,1.76,BRASS,TRIM)
    block(94,113,33,16,13,3,-.08,'#D6B56D')
    for i, (x,z,w,ang) in enumerate(((108,60,40,1.2), (136,65,39,1.23),
               (173,72,33,1.29), (186,39,32,-.27), (217,51,35,-.29),
               (207,76,26,1.29), (232,72,16,1.29))):
        block(x,z,42,w,10.2,5,ang,(TILE,BRASS,BRASS)[i%3],'#F1DCC9', False)
    for x,z,w,angle in ((280,58,26,1.16), (325,57,41,-.13)):
        block(x,z,35,w,12,4,angle,'#B8B8AD')
