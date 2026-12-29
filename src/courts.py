"""Two-by-two ball courts and a separate stepped footbridge. Y is up."""
from math import sin, cos, pi
import trackside
import upstream


def build(m,letters):
    m.group('06 - Basketball courts')
    # Raised courts beside the sail sculpture. Their retaining wall is
    # visible above the approach to the hall in the school photographs.
    with m.at(323.6, 29.35, 169.8):
        m.box(0,-3.74,-.24,43.35,7.52,39.74,'#BFB5A6')
        for sign in (-1,1):
            with m.at(sign*21.67,0,-.24,sign*pi/2):
                for j in range(6):
                    m.box(0,-.64-j*1.17,.032,39.73,.09,.075,'#A69E95')
                for j in range(9):
                    m.box((j-4)*4.79,-3.6,.15,.52,7.25,.4,'#B7AEA2')
                m.box(0,-.16,.12,39.96,.38,.44,'#E2D9CB')
        m.box(0,-.16,19.72,43.56,.4,.33,'#E1DCD1')
        # Court margins are set back from the surrounding roads.
        m.box(0, .068, 0, 42.60, .136, 38.80, '#A35648')
        m.box(0, .146, 0, 42.43, .052, 38.62, '#C4544A')
        for x in (-10.45, 10.45):
            for z in (-9.46, 9.46):
                with m.at(x, 0, z):
                    _court(m)
        # Open, visually light wire fence. Keep a pedestrian gap on both sides.
        for sign in (-1, 1):
            if sign > 0:
                with m.at(0, 0, 19.16):
                    _fence(m, 42.1, 10)
            # Leave the painted wall side open to the stair landing,
            # as in the school festival photographs from the court.
            with m.at(sign * 21.05, 0, 0, pi/2):
                for dz in (-10.4, 10.4):
                    with m.at(dz, 0, 0):
                        _fence(m, 17.25, 4, 1 if dz < 0 else -1)
    # Lower courts facing the library. The April 2026 festival overview
    # shows the two volleyball courts beside Shuodong (OSM 527767752).
    with m.at(242,22.4,177):
        m.box(0,-.112,0,26.9452,.6188,24.3005,'#BB5B4C')
        for x in (-6.4,6.4):
            with m.at(x,0,0):
                _volleyball(m)
    with m.at(277,22.4,177):
        with m.scaled(1.59,1.4,1.31):
            m.box(0,-.08,0,21.73,.442,18.55,'#BB5B4C')
            _court(m)
    # Separate game surfaces confirmed by the 2025 overhead view and
    # the gym-to-classroom sightline. Keep both in the block's pick group.
    import gym_court
    m.group('03 - First teaching block')
    gym_court.games(m,_court,_volleyball,letters)
    m.group('07 - Footbridge')
    trackside.bridge(m)
    m.group('01 - Terrain')
    trackside.road(m,upstream.ROAD)
    trackside.promenade(m)


def upper_pair(m):
    # Reach the Second block tree strip, leaving a separate strip for the bars.
    for z in (113.3,135.8):
        with m.at(132,33,z):
            m.box(0,-.06,0,35.8,.41,20.85,'#C96D52')
            with m.scaled(1.64,1.17,1.24):
                _court(m,arched=True)


def _volleyball(m):
    """Long axis along Z, with a red aisle between the two green courts."""
    ivory = '#FFF8E6'
    half, line = 5.4, .085

    def patch(x,z,w,d,y=.26,color=ivory):
        l,r,a,b=x-w/2,x+w/2,z-d/2,z+d/2
        m.quad((l,y,a),(l,y,b),(r,y,b),(r,y,a),color)

    # Stop transverse paint exactly at the inside edges of the sidelines.
    patch(0,0,11.8,22.66,.23,'#3B9D82')
    patch(0,0,2*half-line,line)
    for side in (-1,1):
        patch(side*half,0,line,4*half+line)
        patch(0,side*2*half,2*half-line,line)
        patch(0,side*2*half/3,2*half-line,line)
        x=side*5.96
        m.beam((x,.19,0),(x,3.19,0),.075,'#285D4D',8)
        for y in (.78,1.54,2.30):
            m.beam((x,y,0),(x,y+.13,0),.081,'#BCD5A8',8)

    # Fine double-sided woven strips, separated in depth at crossings.
    thread='#374F4C'
    for i in range(-24,25):
        x=i*.24
        m.quad((x-.011,1.86,0),(x+.011,1.86,0),
               (x+.011,3,0),(x-.011,3,0),thread)
    for i in range(1,5):
        y=1.86+i*.228
        m.quad((-5.96,y-.011,.009),(5.96,y-.011,.009),
               (5.96,y+.011,.009),(-5.96,y+.011,.009),thread)
    m.box(0,1.86,0,11.92,.043,.04,'#B5C2AF')
    m.box(0,3,0,11.92,.096,.063,ivory)


def _court(m,arched=False):
    ivory = '#FFF8DF'
    line_width = .088

    def patch(x, z, w, d, h=.26, color=ivory):
        l, r, a, b = x-w/2, x+w/2, z-d/2, z+d/2
        m.quad((l,h,a), (l,h,b), (r,h,b), (r,h,a), color)

    def arc(x, radius, start, end, segments, color=ivory, y=.268, width=line_width):
        def point(i, r):
            angle = start + (end-start) * i / segments
            return (x + r*cos(angle), y, r*sin(angle))
        for i in range(segments):
            m.quad(point(i, radius), point(i, radius-width),
                   point(i+1, radius-width), point(i+1, radius), color)

    patch(0, 0, 19.1, 16.14, .191, '#358F7A')
    patch(0, 0, 17.86, 12.28, .210, '#43A58B')
    patch(0, 0, line_width, 12.24)
    arc(0, 1.20, 0, 2*pi, 20)
    for s in (-1, 1):
        patch(0, s*6.12, 17.9, line_width)
        # Work in a local frame extending toward the right-hand basket.
        with m.at(0, 0, 0, 0 if s > 0 else pi):
            patch(8.93, 0, line_width, 12.16)
            patch(7.09, 0, 3.68, 3.45, .235, '#C95747')
            patch(5.25, 0, line_width, 3.52)
            for k in (-1, 1):
                patch(7.09, k*1.715, 3.60, line_width)
                patch(8.39, k*4.35, 1.00, line_width)
            arc(5.25, 1.18, 0, 2*pi, 16)
            arc(7.88, 4.39, pi/2, 3*pi/2, 20)
            if arched:
                from gym_court import hoop
                hoop(m,arc)
                continue
            # White cantilever, translucent-looking board and burnt-orange hoop.
            m.box(9.71, .326, 0, .62, .30, .77, '#305857')
            m.box(9.77, 1.30, 0, .139, 1.89, .145, ivory)
            m.beam((9.77, 1.63, 0), (8.42, 2.54, 0), .069, ivory, 4)
            m.box(9.00, 2.49, 0, 1.63, .115, .125, ivory)
            m.box(8.21, 2.62, 0, .097, .83, 1.29, '#FEF8E6')
            m.box(8.143, 2.56, 0, .047, .40, .54, '#CE6E47')
            m.box(8.114, 2.56, 0, .021, .294, .445, ivory)
            arc(7.91, .256, 0, 2*pi, 10, '#CE5337', 2.392, .065)


def _fence(m, length, parts, end=0):
    for i in range(1,parts):
        m.box((i/parts-.5)*length, 1.55, 0, .095, 2.79, .092, '#346C58')
    if end:
        m.box(end * length/2, 1.55, 0,
              .104, 2.79, .104, '#366D5A')
    else:
        for s in (-1,1):
            m.box(s*length/2, 1.55, 0, .108, 2.79, .106, '#336750')
    for y in (.36, 1.50, 2.91):
        m.box(0, y, 0, length, .064, .058, '#498571')
