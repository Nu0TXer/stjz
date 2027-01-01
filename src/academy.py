"""Three hillside landmarks in the 2017 illustration's coordinate system.

The image establishes the composition. Heights, bay spacing, the back elevations
and roof detailing are artistic estimates. All elevations are local to a terrace.
"""
from math import pi
from relief import QIYI_BASE, QIYI_UPPER

WHITE = '#FFF8E9'
STONE = '#EAE6D9'
SHADE = '#C3C5BC'
TRIM = '#F5F0DF'
DARK = '#304953'
PANES = ('#517982', '#557E89', '#70959B', '#5E858D', '#658990')


def _panel(m, x, y, z, w, h, color):
    """Flat detail on an elevation facing local +Z."""
    a, b = x-w*.5, x+w*.5
    lo, hi = y-h*.5, y+h*.5
    m.quad((a, lo, z), (b, lo, z), (b, hi, z), (a, hi, z), color)


def _window(m, x, y, w, h, n, seed=0, frame=DARK, glass=PANES):
    """A shadow reveal, divided panes and a transom, relative to the wall."""
    _panel(m, x, y, .04, w, h, frame)
    span = (w-.17) / n
    for i in range(n):
        dx = (i-(n-1)*.5)*span
        _panel(m, x+dx, y-.09, .077, span-.115, h-.44,
               glass[(i+seed) % len(glass)])
    _panel(m, x, y+h*.23, .104, w, .105, frame)


def _stairs(m, z, w, top, depth, count):
    tread = depth/count
    for i in range(count):
        height = top*(count-i)/count
        m.box(0, height*.5, z+(i+.5)*tread, w, height, tread,
              ('#D7CEC0', '#E6DDCB')[i % 2])


def _hip(m, x, y, z, w, d, rise, color):
    """Slate hip with distinct eave, ridge caps and thin parallel tile courses."""
    with m.at(x, y, z, pi/2 if d > w else 0):
        a, b = max(w, d)/2, min(w, d)/2
        k = a-b*.74
        m.box(0, -.19, 0, a*2, .38, b*2, '#55666C')
        m.box(0, -.505, 0, a*2-.5, .25, b*2-.5, WHITE)
        m.beam((-k, rise, 0), (k, rise, 0), .19, '#94A29D', n=5)
        for s in (-1, 1):
            left, right = (-s*a, 0, s*b), (s*a, 0, s*b)
            hi, lo = (s*k, rise, 0), (-s*k, rise, 0)
            m.quad(left, right, hi, lo, color)
            m.tri(right, (s*a, 0, -s*b), hi, '#667B82')
            for corner, peak in ((right, hi), (left, lo)):
                m.beam(corner, peak, .14, '#99AAA8', n=4)
            for i in range(-int(k/1.36), int(k/1.36)+1):
                p, q = i*1.36, i*1.36+s*.108
                m.quad((p, .03, s*b), (q, .03, s*b),
                       (q, rise+.03, 0), (p, rise+.03, 0), '#899A9B')


def _school(m):
    # U-plan with a shaded through-passage below the central gallery.
    box = m.box
    floor = 5.3
    box(0, .09, 118.5, 74.6, .18, 47.8, '#E3D5B9')
    box(0, .208, 125, 44.3, .065, 34.7, '#F1E4CE')
    for s in (-1, 1):
        for x in (5, 20.6):
            box(s*x, .256, 126, .29, .05, 32.4, '#BCA987')
        # Low planting remains inside the court, behind the front beam.
        for z in (116.8, 133.6):
            box(s*14, .58, z, 12.5, .71, 7.35, '#D4C5A9')
            box(s*14, .98, z, 11.88, .31, 6.73, '#84AC62')
            box(s*14, 1.26, z-1.9, 10.6, .49, 1.48, '#689853')
            box(s*14, 1.11, z+3.53, 10.8, .31, .95, TRIM)
    for z in (111, 122, 128.5, 140.4):
        box(0, .254, z, 41.2, .052, .28, '#C1AE96')

    # Back bar and two side bars, with their gallery fronts facing the courtyard.
    for x, z, w, d in [(0, 101.2, 74, 12.4), (-30.5, 124.7, 13, 34.6),
                       (30.5, 124.7, 13, 34.6)]:
        box(x, 3.5*floor, z, w, floor*5, d, STONE)
        box(x, floor-.16, z, w, .46, d, '#ADB3AC')
        box(x, 31.88, z, w, .54, d, WHITE)

    def gallery(length, bays):
        pitch = length/bays
        for k in range(1, 6):
            y = floor*k
            for i in range(bays):
                x = (i+.5)*pitch - length/2
                # An open gallery reads as several dark planes, with
                # daylight visible on the floor slab and a slim transom.
                _window(m, x, y+2.6, pitch*.79, 3.35, 3, i+k,
                        glass=('#41626D','#365660','#4E717B'))
            # A recessed window wall behind a solid balustrade and fine rail.
            box(0, y, 1.03, length, .42, 2.34, TRIM)
            box(0, y-.29, 1.16, length, .18, 2.13, '#A0ABA9')
            box(0, y+.81, 1.9, length, 1.28, .36, WHITE)
            box(0, y+1.48, 1.9, length, .125, .46, '#9BA9A7')
            box(0, y+1.74, 1.9, length, .095, .13, '#4C6B71')
        box(0, 31.92, 1, length, .6, 2.38, WHITE)
        for i in range(bays+1):
            x = i*pitch-length/2
            box(x, 16.06, 1.82, .54, 32.12, .69, WHITE)
            box(x, 2.6, .11, .86, 5.2, .94, STONE)
            box(x, .8, 1.82, .82, 1.29, .95, SHADE)

    def outer(length, bays):
        pitch = length/bays
        for i in range(bays+1):
            x = i*pitch-length/2
            box(x, 2.65, -.55, .9, floor, .92, STONE)
            if i < bays:
                for k in range(1, 6):
                    _window(m, x+.5*pitch, k*floor+2.79, pitch*.74, 2.95, 3, i+2*k)
        for k in range(1, 6):
            box(0, k*floor+.81, .095, length, .26, .38, WHITE)

    with m.at(0, 0, 107.4):
        gallery(44.2, 7)
    with m.at(0, 0, 95, pi):
        outer(73, 16)
    # Projecting rear bar shown on the map. A shallow tiled coping
    # wraps the flat roof. The rear window arrangement remains inferred.
    box(0,16,91.42,52.54,32,7.16,'#E6E6DA')
    with m.at(0,0,87.84,pi):
        outer(51.9,11)
        for i in range(-5,6):
            _window(m, i*4.65,2.53,3.31,3.23,3,i)
    for side in (-1,1):
        with m.at(side*26.27,0,91.42,side*pi/2):
            for k in range(6):
                _window(m,0,k*floor+2.58,3.31,2.68,3,k)
    box(0,32.18,91.4,53.02,.38,7.91,'#929D9F')
    for i in range(-33,34):
        x=.794*i
        m.quad((x-.4,32.14,87.1),(x+.4,32.14,87.1),
               (x+.4,33.54,89.2),(x-.4,33.54,89.2),
               ('#966B5D','#A97D6B')[i%2])
    box(0,33.49,89.32,53.6,.23,.27,WHITE)
    # A recessed, shadowed rear screen against the slope. The open front
    # and side bays remain walk-through instead of exposing bare hillside.
    box(0, 2.63, 97.63, 49.42, 5.24, .69, '#3A5053')
    with m.at(0, 0, 97.975):
        for i in range(-3,4):
            _window(m, 6.35*i, 2.41, 5.51, 3.65, 3, i,
                    frame='#283F43', glass=('#3B565D','#42616A'))
        box(0, 4.58, .32, 44.85, .21, .81, SHADE)
    box(0, .207, 102.12, 48.52, .16, 8.27, '#96A19D')
    for z in (101.95,107.25):
        box(0,4.7,z,48.34,.44,.64,'#A7B4B0')
        for x in (-20,-6.65,6.65,20):
            box(x,2.47,z,.83,4.92,1.08,'#ABB7B2')
    # Low lintel, four columns and shadowed entrance passage. The paired
    # towers sit on broad plinths rather than interrupting this passage.
    box(0, 5.34, 142.05, 74.87, 1.51, 2.34, STONE)
    box(0, 6.15, 142.22, 75.21, .19, 2.41, WHITE)
    box(0, 4.61, 142.06, 74.95, .27, 2.42, SHADE)
    for x in (-20, -6.65, 6.65, 20):
        box(x, 2.4, 142.03, .89, 4.8, 1.64, WHITE)
        box(x, .44, 142.04, 1.03, .72, 1.88, SHADE)
        box(x,4.34,142.04,1.2,.37,1.98,TRIM)
    # Recessed floor across the undercroft, with a red threshold on the
    # court side. Do not extend the basketball surface under the building.
    box(0,.255,141.29,42.91,.065,2.34,'#D4CBBF')
    for k in range(3):
        box(0, .12+.065*k, 143.86-.62*k, 42.92, .155, .65,
            ('#B9594D','#CB7360','#D88470')[k])
    # The enclosed stairwells visually anchor the open undercroft.
    for side in (-1, 1):
        box(side*30.5, 2.63, 101.2, 10.7, 5.25, 10.9, SHADE)
        with m.at(side*30.5, 0, 106.65):
            _window(m, 0, 2.32, 6.94, 4.29, 4, frame='#4A6264')
            box(0, 4.61, .24, 7.34, .18, .71, WHITE)
        with m.at(side*24, 0, 124.7, -side*pi/2):
            gallery(34.6, 7)
        with m.at(side*37, 0, 118.5, side*pi/2):
            outer(46, 10)
        with m.at(side*30.5, 0, 142):
            # End walls: three tall slit windows, the small square vents
            # above them and one deeply recessed bay on the court side.
            box(0, 2.55, -.81, 12.95, 5.1, 3.91, '#D5D4C9')
            box(0, .52, -.77, 13, .85, 4.04, '#B6B8B1')
            box(side*1.45, 19.4, .3, 9.94, 26.8, .77, STONE)
            with m.at(side*1.45, 0, .685):
                for i in (-1, 0, 1):
                    x = 1.95*i
                    _panel(m, x, 12.37, .045, .99, 12.39, '#304D58')
                    for j in range(6):
                        _panel(m, x, 7.25+j*2.01, .079, .86, 1.88,
                               PANES[(i+j) % len(PANES)])
                    # Two groups of openings facing the gym, 3 rows then 2.
                    for y in (21.45, 22.84, 24.23, 28.47, 29.86):
                        _panel(m, x, y, .049, .93, .83, '#465D63')
                        _panel(m, x, y-.32, .085, .96, .17, '#788F93')
                for y in (10.52, 14.69, 18.84, 25.46, 27.52):
                    _panel(m, 0, y, .104, 9.89, .08, '#C5C7C1')
            for k in range(1, 6):
                x = -side*5.01
                _panel(m, x, k*floor+2.9, .06, 2.88, 4.49, '#676760')
                _panel(m, x+side*.29, k*floor+2.71, .079, 1.98, 3.11, '#505754')
                box(x, k*floor+5.02, .28, 2.86, .25, .55, '#CAC7BC')
                _panel(m, x-side*.94, k*floor+2.9, .108, .31, 4.15, '#A8A89D')
                box(x, k*floor+.71, .39, 2.86, 1.32, .66, WHITE)
                box(x,k*floor+1.47,.39,2.81,.18,.72,'#B5C0BD')
            for sign in (3.7, 6.42):
                box(-sign*side, 19.3, .4, .39, 26.51, .73, WHITE)
            # Return plinths are tiled below the slit windows.
            for h in (1.47,2.72,3.97):
                _panel(m,0,h,1.17,12.89,.081,'#BABCB8')
            for x in (-3.22,0,3.22):
                _panel(m,x,2.62,1.19,.061,3.95,'#C0C3BB')
            box(0, 32.32, -6.2, 13.4, .62, 13.93, WHITE)
    # The aerial view shows a flat roof framed by narrow pitched tile
    # strips. Leave the centre exposed, including the setback service cores.
    def roof_edge(length):
        box(0, 32.46, .6, length, .57, 2.66, WHITE)
        def line(x1,x2,dy,col):
            m.quad((x1,32.75+dy,2), (x2,32.75+dy,2),
                   (x2,34.53+dy,-.88), (x1,34.53+dy,-.88), col)
        line(-length/2, length/2, 0, '#A88C82')
        for i in range(-int(length*.56), int(length*.56)+1):
            line(i*.86, i*.86+.086, .043, '#C8A79B')
        box(0, 33.27, -.88, length, 2.51, .32, TRIM)
        box(0,32.08,1.68,length,.19,.59,'#849393')
        box(0, 34.6, -.88, length, .24, .51, '#8C9796')
        for x in (-length/2,length/2):
            m.tri((x,32.75,2), (x,32.75,-.88), (x,34.53,-.88), '#818C90')
    with m.at(0, 0, 95, pi):
        roof_edge(74.21)
    for side in (-1,1):
        with m.at(side*30.5,0,142):
            roof_edge(16.75)
        with m.at(side*37, 0, 118.63, side*pi/2):
            roof_edge(44.95)
        with m.at(side*24, 0, 124.73, -side*pi/2):
            roof_edge(32.54)
        # Roof detail behind the pitched edge is inferred.
        x=side*30.5
        box(x,32.22,118.87,10.79,.18,42.74,'#909F9F')
        box(x,32.66,135.8,10.79,.16,9.18,'#909F9F')
        box(x,33.16,101.6,7.91,2.12,6.24,STONE)
        box(x,34.29,101.6,8.37,.37,6.77,'#9CABA9')
        for j in (-1,0,1):
            _panel(m,x,32.98+j*.34,104.79,5.51,.19,'#55686F')
        # Fine expansion joints and the raised maintenance curb on the
        # flat roof remain below the tile crest in a court-level view.
        for j in range(4):
            box(x,32.34,108.9+6.05*j,10.72,.06,.13,'#798789')
        box(x,32.5,130.73,10.9,.52,.29,TRIM)
    box(0,32.22,101.93,50.19,.18,10.78,'#98A4A3')
    box(0, 32.84, 108.52, 44.24, 1.32, .58, STONE)
    box(0, 33.57, 108.52, 44.41, .22, .76, WHITE)


def _qiyi(m, letters):
    """Three storeys of pale masonry, pale stone quoins, and a taller central bay."""
    box = m.box
    accent, cornice = '#A8C9D0', '#93ACA9'
    glass = ('#435C62', '#54696B', '#334F59', '#5E7273')
    box(0, .9, 0, 28.7, 1.8, 23.46, SHADE)
    box(0, 9.08, 0, 28, 14.77, 23, '#F1F1E9')
    box(0, 9.68, 12.45, 12.72, 16.05, 3.12, WHITE)
    box(0, .88, 12.75, 13.08, 1.76, 4.42, '#D7D2BE')
    box(0, 1.69, 14.76, 13.96, .27, 4.58, STONE)
    _stairs(m, 17.05, 14.45, 1.795, 6.1, 7)

    def parapet(width, depth, top):
        box(0, top-.93, 0, width+.75, .46, depth+.75, cornice)
        box(0, top-.6, 0, width+.41, .27, depth+.42, accent)
        box(0, top-.13, 0, width+.14, .74, depth+.14, WHITE)
        box(0, top+.28, 0, width+.43, .16, depth+.43, accent)
        box(0, top+.38, 0, width-1.08, .1, depth-1.08, '#A4B6B4')
        for side in (-1, 1):
            n = round(width/1.86)
            for i in range(n):
                x = (i+.5-n/2)*width/n
                box(x, top+.61, side*(depth/2-.19), 1.12, .53, .62, accent)
            for i in range(1, round(depth/2)):
                z = i*depth/round(depth/2)-depth/2
                box(side*(width/2-.19), top+.61, z, .62, .53, 1.05, accent)

    parapet(28, 23, 16.49)
    # A raised return behind the taller front parapet, visible from above.
    box(0, 16.66, 8.7, 12.72, 2.46, 10.58, WHITE)
    with m.at(0, 0, 8.7):
        parapet(12.72, 10.58, 18.02)
    for side in (-1, 1):
        for z in (-11.28, 11.28):
            box(side*13.78, 8.56, z, .76, 14.96, .76, accent)
            for j in range(10):
                y = 1.99+j*1.45
                box(side*13.52, y, z, 1.29, .72, .84, accent)
        box(side*6.14, 9.55, 13.79, .82, 15.97, .81, accent)
        for j in range(11):
            box(side*5.89, 2.36+j*1.39, 13.8, 1.41, .68, .87, accent)
        with m.at(14*side, 0, 0, side*pi/2):
            for i in range(-2, 3):
                for k in range(3):
                    _window(m, i*4.03, 4.19+4.65*k, 2.15, 2.78, 2, k+i, DARK, glass)
    # The long side of the administration footprint continues well behind
    # the front parapet. The layout of its rear windows is an estimate.
    with m.at(0,0,-20.25):
        box(0,7.56,0,26,15.12,17.7,'#E8E8DC')
        box(0,.91,0,26.3,1.82,17.95,SHADE)
        parapet(26,17.7,15.48)
        for side in (-1,1):
            with m.at(13*side,0,0,side*pi/2):
                for j in range(4):
                    for k in range(3):
                        _window(m, (j-1.5)*4, 4+k*4.32, 2.41, 2.7, 2, j+k, DARK, glass)
    with m.at(0, 0, -29.1, pi):
        for i in range(6):
            for k in range(3):
                if k==1 and i in (4,5):
                    continue
                _window(m, (i-2.5)*4.27, 4.19+k*4.65, 2.39, 2.8, 2, i+k, DARK, glass)
        # A level threshold on the uphill wall. Bay and door design are
        # inferred. The walking level is shared with the stair landing.
        with m.at(8.54,QIYI_UPPER-QIYI_BASE,0):
            box(0,-.12,1.68,4.76,.24,3.4,STONE)
            _panel(m,0,1.86,.067,3.58,3.72,DARK)
            for s in (-1,1):
                _panel(m,.825*s,1.71,.084,1.54,3.22,'#6A5948')
                _panel(m,.825*s,2.18,.108,1.33,2.02,'#4D737C')
                box(s*.18,1.54,.17,.046,.69,.07,TRIM)
                box(s*1.94,1.97,.31,.47,3.94,.89,WHITE)
                box(s*1.94,3.78,.95,.32,.28,1.99,STONE)
            box(0,4.04,1.39,4.85,.31,3.13,WHITE)
            box(0,4.26,1.38,4.65,.13,2.98,'#93A4A2')
    for k in range(3):
        y = 4.19+4.65*k
        with m.at(0, 0, 11.5):
            for side in (-1, 1):
                for i in (8.55, 11.12):
                    _window(m, i*side, y, 1.85, 2.91, 2, k, DARK, glass)
                box(9.85*side, y-1.53, .115, 5.18, .18, .33, STONE)
        with m.at(0, 0, 14.01):
            if k:
                for side in (-1, 1):
                    _window(m, 4.24*side, y+.27, 1.41, 2.73, 2, k, DARK, glass)
                _window(m, 0, y-.11, 4.49, 2.56, 4, k, DARK, glass)

    # The 2026 front and oblique views show four banded piers and a
    # three-panel parapet. Keep the two outside pairs clear of the door.
    limestone, seam = '#E1D5C4', '#B9AFA2'
    for side in (-1, 1):
        with m.at(side*4.57, 0, 14.01):
            _window(m, 0, 3.94, 1.18, 2.58, 2, 1, '#553F37', glass)
        for x in (2.49*side, 3.99*side):
            box(x, 4.0, 16.18, .67, 4.4, 1.11, limestone)
            for j in range(1, 9):
                box(x, 1.83+j*.48, 16.18, .678, .024, 1.12, seam)
            for y, w, depth in ((5.88,.73,1.18), (6.07,.82,1.31)):
                box(x, y, 16.18, w, .18, depth, TRIM)
        # Slim rail follows the seven short upper steps. Its run ends
        # on the intermediate landing, not beneath the longer flight.
        x=6.79*side
        for j in (0,3,6):
            y=1.795*(7-j)/7
            box(x,y+.45,17.05+(j+.5)*6.1/7,.056,1.02,.102,'#636568')
        m.beam((x,2.85,17.25),(x,1.19,22.88),.066,'#624D41',6)
        # Low timber troughs occupy the ends of the top landing.
        x=3.37*side
        box(x,2.066,16.86,2.83,.485,.37,'#684837')
        for j in range(-8,9):
            box(x+j*.162,2.068,17.063,.138,.455,.053,'#A46D4B')
            box(x+j*.162,2.34,16.92,.158,.14+.032*(j%4),.277,
                ('#9B3244','#C33C46','#803445','#BF545B')[j%4])
    box(0, 6.39, 15.47, 9.14, .51, 3.44, WHITE)
    box(0, 7.08, 16.92, 9.08, 1.18, .32, STONE)
    box(0, 7.77, 16.95, 9.24, .23, .51, accent)
    box(0, 6.66, 16.95, 9.24, .13, .53, '#DBD8CD')
    for x in (-4.43,-1.47,1.47,4.43):
        box(x,7.17,17.118,.134,1.06,.148,WHITE)
    for side in (-1,1):
        box(4.43*side,7.16,15.44,.23,1.24,3.25,STONE)
    # Fine tile joints and a brown transom frame sit behind the plaque.
    for i in range(-30,31):
        _panel(m,i*.181,4.28,14.027,.009,4.91,'#D0CDC2')
    for j in range(18):
        _panel(m,0,1.92+j*.27,14.028,11.11,.014,'#D0CDC2')
    _panel(m,0,3.45,14.065,4.48,3.32,'#573A33')
    for i in (-1,0,1):
        _panel(m,i*1.564,4.673,14.105,1.178 if i else 1.79,.665,'#53636A')
    for side in (-1,1):
        _panel(m,side*.74,3.032,14.116,1.42,2.396,'#895340')
        _panel(m,side*.74,3.47,14.15,1.198,1.327,'#453C37')
        _panel(m,side*1.88,3.06,14.12,.503,2.27,'#465462')
        box(side*.17,3.01,14.215,.046,.559,.075,'#BBA275')
    box(0,5.618,14.28,2.08,.848,.566,'#282526')
    with m.scaled(1/1.47,1,1):
        letters('樓公辦',0,5.585,14.595,.583,'#FFCA62',1.48,band=6)
    box(0, 10.95, 15.04, 6.15, .55, 2.76, WHITE)
    box(0, 11.51, 16.2, 6.12, .78, .4, STONE)
    box(0, 11.98, 16.17, 6.22, .16, .5, accent)


def _hall_return(m, ivory, ledge):
    """Lower projection below the plain gable, facing the Third block.

    The long parapet, relief strips and high openings are visible behind
    the sail in the 2025 examination album. Depth and sill levels are fitted
    between the main roof and the lane behind the hall.
    """
    b=m.box
    b(2,-1.54,-25.29,20.21,5.03,2.46,ledge)
    b(2,6.31,-25.26,19.71,11.05,2.27,'#E1DACC')
    b(2,11.96,-25.47,20.29,.32,2.74,ivory)
    b(2,12.16,-25.43,20.41,.13,2.91,ledge)
    b(2,12.25,-25.29,19.94,.07,2.45,'#929595')
    b(2,12.32,-26.81,20.42,.28,.14,ivory)
    for sign in (-1,1):
        b(2+sign*10.14,12.32,-25.43,.14,.28,2.73,ivory)
    with m.at(2,0,-26.4,pi):
        for j in range(-3,4):
            b(j*3.05,6.25,.075,.27,11.04,.23,'#D0C6B6')
        for j in (-2,2):
            x=3.05*j
            _panel(m,x,9.65,.21,1.42,1.98,'#DDCFB9')
            _panel(m,x,9.65,.225,1.22,1.74,'#414B47')
            b(x,8.745,.232,1.48,.109,.31,ivory)
            b(x,9.65,.241,.073,1.73,.072,'#8F9286')
        b(0,3.31,.087,19.76,.19,.196,ledge)
        b(0,.99,.091,19.79,.27,.204,'#BBC0B4')


def _auditorium(m):
    """Shallow pitched hall, clerestory vents and a lower side aisle."""
    box = m.box
    ash, ivory, ledge = '#DFDFD7', '#F5F0DF', '#D0CEC5'
    dark = ('#325260', '#426068', '#47666E', '#556F76')
    box(0, .46, 0, 24.36, .92, 49.51, ledge)
    box(2, 7.04, 0, 19.7, 12.88, 48.4, ash)
    box(-9.47, 4.8, -1.5, 5.29, 8.1, 45.56, ivory)
    box(-9.47, 8.86, -1.5, 5.92, .5, 46.32, ledge)
    box(-9.47, 9.18, -1.5, 6.12, .27, 46.47, ivory)
    box(-9.47, 9.35, -1.5, 5.28, .15, 45.63, '#ADBBB9')
    box(2, 13.18, 0, 20.32, .55, 49, ivory)
    box(2, 13.64, 0, 20.92, .41, 49.68, '#88999E')
    box(2, 16.35, 0, .58, .35, 49.97, '#C9C9C2')
    _hall_return(m,ivory,ledge)
    for s in (-1, 1):
        # Gabled ends, deep framing and a raised verge on each rake.
        with m.at(2, 0, 24.2*s, 0 if s > 0 else pi):
            m.tri((-9.85, 13.38, 0), (9.85, 13.38, 0), (0, 16.29, 0), ash)
            m.tri((-9.81, 13.89, .872), (9.81, 13.89, .872), (0, 16.3, .872), ivory)
            for e in (-1, 1):
                m.beam((0, 16.36, .9), (e*10.46, 13.85, .9), .26, ledge, n=4)
                if s > 0:
                    for j in range(3):
                        _panel(m, e*(j+.5)*.86, 14.54, .92, .58, .32, '#9A9F9A')
            if s > 0:
                for i in range(-2, 3):
                    x = i*3.61
                    _window(m, x, 8.68, 2.26, 3.41, 3, i, DARK, dark)
                    box(x, 6.95, .15, 2.62, .22, .47, ivory)
                    for u in (-1, 0, 1):
                        for v in (0, 1):
                            p, q = x+.64*u, 11.3+v*.64
                            m.quad((p-.24, q, .06), (p, q-.25, .06),
                                   (p+.24, q, .06), (p, q+.25, .06), '#88948F')
                for i in range(6):
                    box((i-2.5)*3.61, 6.99, .14, .55, 12.11, .46, WHITE)
                for i in (-1, 0, 1):
                    x = i*3.61
                    _panel(m, x, 3.08, .06, 2.88, 4.34, '#513E35')
                    for e in (-1, 1):
                        _panel(m, x+.66*e, 2.91, .09, 1.22, 3.98, '#9C6248')
                        _panel(m, x+.66*e, 3.57, .12, .97, 1.85, '#6F4639')
                box(0, 5.52, 1.23, 12.2, .44, 3.15, ivory)
                box(0, 5.79, 1.23, 12.42, .18, 3.27, ledge)
                box(0, .45, 1.1, 12.55, .9, 2, ledge)
                # The outside apron is .355 above this assembly's datum.
                with m.at(0,.355,0):
                    _stairs(m, 2.1, 12.48, .545, 1.6, 3)
                for e in (-1, 1):
                    box(5.41*e, 3.08, 1.69, .58, 4.57, .65, ivory)

        x = 2+s*10.46
        z = s*25.08
        m.quad((x, 13.84, z), (x, 13.84, -z), (2, 16.36, -z), (2, 16.36, z), '#737F89')
        # Grey tiled pitches, with fine rows parallel to the ridge.
        for i in range(-26,27):
            z1=.934*i
            m.quad((x,13.877,z1),(x,13.877,z1-s*.049),
                   (2,16.397,z1-s*.049),(2,16.397,z1),'#919DA5')
        for j in range(1,14):
            def line(u,w):
                return (2+s*10.46*u,16.391-2.52*u,w)
            t=j/14
            m.quad(line(t,25.03),line(t,-25.03),line(t+.012,-25.03),
                   line(t+.012,25.03),'#596870')
        with m.at(2+9.85*s, 0, 0, s*pi/2):
            for i in range(-4, 5):
                x = i*5.09
                # The court view shows open chevron bands above the low aisle.
                # Continue the same rhythm onto the partly hidden return.
                for k in (0,1):
                    y=11.18+.57*k
                    _panel(m,x,y,.061,4.06,.493,'#657575')
                    for j in range(12):
                        a=x-2.03+4.06*j/12
                        h=.229 if j%2 else -.229
                        m.quad((a,y+h,.086),(a+.104,y+h,.086),
                               (a+.441,y-h,.086),(a+.337,y-h,.086),ivory)
                    box(x,y+.259,.095,4.29,.098,.195,ivory)
                if s > 0:
                    _window(m, x, 5.84, 3.86, 7.63, 4, 4-i, DARK, dark)
                    for j in (-1, 0, 1):
                        _panel(m, x, 5.1+j*1.59, .167, 3.85, .157, '#243F48')
                    box(x, 1.98, .14, 4.16, .32, .55, ivory)
            for i in range(10):
                box((i-4.5)*5.09, 6.94, .175, .59, 12.33, .44, ivory)

    # Side entrance and large dark metal casements facing the basketball courts.
    with m.at(-12.115, 0, -1.5, -pi/2):
        for i in range(-3, 4):
            x = i*6.24
            if i == -3:
                # Side clerestory visible below the Third building in the
                # 2026 admissions image. The next bay contains the door.
                for k in range(1,9):
                    box(x,k*.985+.89,.029,5.75,.042,.062,'#C5C4BB')
                for k in (-1,0,1):
                    u=x+k*1.28
                    _panel(m,u,6.69,.073,1.026,1.167,'#435051')
                    box(u,6.69,.096,.066,1.164,.078,'#A2ADA7')
                    box(u,6.05,.1,1.176,.095,.24,ledge)
            elif abs(i) == 2:
                _panel(m, x, 3.45, .07, 3.44, 5.09, '#4C4139')
                for e in (-1, 1):
                    _panel(m, x+e*.75, 3.32, .1, 1.4, 4.81, '#92583E')
                box(x, 6.17, .27, 4.13, .31, .78, WHITE)
            else:
                _window(m, x, 4.5, 4.81, 5.52, 4, i+4, '#253E49', dark)
                for j in (-1, 0, 1):
                    _panel(m, x, 4.12+1.16*j, .148, 4.81, .14, '#263F48')
                box(x, 1.69, .15, 5.02, .29, .48, ivory)
        for i in range(8):
            box((i-3.5)*6.24, 4.85, .15, .51, 7.97, .47, WHITE)
    with m.at(-9.64, 0, -24.28, pi):
        # Narrow high lights over the side passage at the Third stairs.
        for i in range(-2,3):
            _panel(m,i*.79,6.85,.057,.62,.63,'#495962')
            _panel(m,i*.79,6.84,.069,.046,.63,ivory)
        box(0,6.47,.081,4.13,.098,.19,TRIM)
    with m.at(-9.64, 0, 21.28):
        _window(m, 0, 5.61, 3.42, 1.31, 3, 0, DARK, dark)


def build(m, letters):
    m.group('03 - First teaching block')
    # This U faces the staggered basketball and volleyball courts by the gym.
    # Keep it distinct from the block by the auditorium.
    with m.at(5.5, 18, 154.4, -2.93):
        with m.scaled(.77,1.035,.86):
            with m.at(0,0,-118.5):
                _school(m)
    m.group('04 - Qiyi building')
    with m.at(254.4,QIYI_BASE,104.8,-1.386), m.scaled(1.47,1,.783):
        _qiyi(m, letters)
    m.group('05 - Zhonghe Hall')
    with m.at(379, 24.05, 182):
        _auditorium(m)
