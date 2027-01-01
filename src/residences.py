"""The two stepped residence clusters beside the first teaching block.

Historical outlines © OpenStreetMap contributors, ODbL 1.0. Coordinates
rounded in the drawing frame used by tests/landmarks.py. Numbers below are
OSM way suffixes (527044xxx), not present-day school or room numbers.
109 and 110 are the two outer rings of staff housing relation 7599244.
The south-facing panorama and the overhead imagery constrain roof colours
and orientation. Heights, individual bays and most rear walls are estimates.
"""
from math import atan2, hypot, pi

from academy import _window, _panel, WHITE, STONE, SHADE


# Ordered around each individual slab so local +Z faces outwards on every bay.
OUTLINES = {
    95: [(106.8,71.6),(120.2,76.2),(126.4,58.1),(132,54.7),(138.5,37.1),
         (118.5,29.7),(113.5,43.4),(106.2,64.4),(108.9,65.4)],
    96: [(134.4,81.5),(147.4,85.7),(153.6,66.3),(158.5,63.4),(164.7,44.6),
         (150.5,40.5),(145.2,57.6),(142.7,56.7)],
    97: [(169.6,84.4),(181.2,88.6),(190.1,64.1),(205.5,69.7),(212,51.7),
         (192.1,44.4),(188.6,54),(181.5,51.4)],
    98: [(170.7,44),(181.3,47.8),(184.9,37.8),(202.3,44.2),
         (205.8,34.4),(177.8,24.2)],
    99: [(207.3,84.3),(220.4,88.9),(229,64.3),(236.4,66.9),
         (233.9,74.2),(245.7,78.3),(251.7,61.3),(219.3,49.9)],
    107: [(55.4,59.5),(82.4,62.6),(84.9,40.6),(58,37.5)],
    109: [(-70.3,217.9),(-53.8,209.5),(-75.6,166),(-92.1,174.4)],
    110: [(-46.1,200.9),(-29.6,192.6),(-51.4,149.1),(-67.9,157.4)],
    111: [(-86.9,160.5),(-77.5,153.9),(-95.2,128.6),(-104.6,135.3)],
    112: [(-68.3,152.5),(-46.2,139),(-51.6,130.1),(-59.6,135),
          (-70.2,117.4),(-84.3,126)],
}

SAND = '#E9D8BC'
TILE = '#BD6D50'
GOLD = '#DC9E4A'
RAIL = '#586669'
# June 2025 image, in historical way order. Colour changes need not be changes
# of material. 99 has a darker short return, modelled separately.
ROOFS = {95:'#E6C1A5', 96:'#E0BCA4', 97:'#B46D52',
         98:'#858A85', 99:'#CABFB0'}

# Height above the drawing datum, storeys, parapet, sides with open galleries.
# Way 527044099 carries a historical building:levels=6 tag.
DETAIL = {
    95: (44.12,6,TILE,(5,6)),
    96: (44.12,6,TILE,(5,7)),
    97: (42.18,6,GOLD,(7,2)),
    98: (42.18,5,GOLD,(2,5)),
    99: (42.18,6,GOLD,(7,4)),
    107: (29,5,STONE,()),
    109: (18.12,5,'#A7998B',(3,)),
    110: (18.12,5,'#A7998B',(3,)),
    111: (22.18,4,'#B97659',(1,)),
    112: (22.18,4,'#B97659',(0,)),
}


def _door_apron(m, key, x):
    """Short infill to the existing walk, in the front wall's local frame.

    Width follows the canopy. Both outside corners overlap the walk edge
    by a small amount. The easternmost path crosses the wall at an angle.
    No new route to the recessed block is inferred.
    """
    ends={95:(1.76,1.72),96:(1.16,1.18),97:(1.39,1.44),99:(2.96,1.12)}
    if key not in ends:
        return
    left,right=ends[key]
    height=.218 if key in (95,96) else .209
    with m.at(x):
        def point(u,t):
            return u, .143+(height-.143)*t, .12+t*(left+(right-left)*(u+1.72)/3.44-.12)
        for a,b,col in ((-1.72,-1.55,'#D7C5A6'),(-1.55,1.55,'#E0D4BB'),(1.55,1.72,'#D7C5A6')):
            m.quad(point(a,0),point(a,1),point(b,1),point(b,0),col)
        for u in (-1.72,1.72):
            a,b=point(u,0),point(u,1)
            m.quad(a,b,(u,-.04,b[2]),(u,-.04,a[2]),'#A79985')
        m.box(0,.067,.259,3.08,.17,.385,'#D2C5AF')


def _front(m, key, edge, length):
    """Repeated window reveals and slender external galleries, local +Z."""
    _, levels, trim, galleries = DETAIL[key]
    b = m.box
    pitch = 4.62
    top = pitch * levels
    balcony = edge in galleries
    depth = 1.38 if balcony else .18
    b(0,top+.16,depth*.5,length+.13,.36,depth+.36,WHITE)
    b(0,top+.62,depth,length+.15,.64,.29,trim)
    if length < 3.6:
        return
    # Slender stair-light at the short end of the red and ochre blocks.
    short = key < 100 and edge == 0
    bays = 2 if short else max(1,round((length-1.2)/4.55))
    bay = (length-1.04)/bays
    if short:
        b(-length*.33,top/2,.11,1.98,top,.29,'#E8B49D')
    for j in range(levels):
        y = pitch*j
        if balcony:
            b(0,y+.18,.73,length,.38,1.62,WHITE)
            b(0,y+.76,1.39,length,.77,.21,'#D7B89F' if key<100 else STONE)
            b(0,y+1.29,1.39,length,.094,.13,RAIL)
        elif not short:
            b(0,y+.48,.12,length,.22,.32,STONE)
        for i in range(bays):
            x = (i+.5-bays/2)*bay
            if short:
                x += .87
            is_door = (not j and not edge and i==bays//2)
            if is_door:
                _door_apron(m,key,x)
                _panel(m,x,1.91,.24,2.75,3.68,'#44585C')
                _panel(m,x,1.63,.26,.095,3.24,'#D9DFD3')
                b(x,3.96,.83,3.55,.31,1.84,STONE)
            else:
                w = 1.5 if short else min(bay*.72,3.34)
                _window(m,x,y+2.51,w,2.62,2,i+j,frame='#647178')
                if key == 107 or (not balcony and j and (i+j)%4==0):
                    b(x,y+1.11,.28,w+.24,.17,.57,SHADE)
            if balcony and j and (i+j)%3==1:
                b(x+bay*.28,y+1.91,.45,1.09,.71,.74,'#DBDCD2')
                _panel(m,x+bay*.28,y+1.91,.83,.88,.48,'#879292')
    if balcony:
        for i in range(bays+1):
            x = (i-bays/2)*bay
            b(x,top/2,1.36,.27,top,.33,WHITE)
    elif key == 107:
        for i in range(bays+1):
            b((i-bays/2)*bay,top/2,.19,.44,top,.47,WHITE)


def _roof_grille(m, width, depth, count):
    """White bands and open slots visible from above. Pitch is inferred."""
    b = m.box
    for s in (-1,1):
        x = s*(width/2-.16)
        b(x,1.88,-depth/2,.32,.34,depth,WHITE)
        for z in (-.36,-depth+.36):
            b(x,.86,z,.29,1.72,.32,STONE)
    for j in range(count):
        z = -.22-j*(depth-.44)/(count-1)
        b(0,2.18,z,width,.27,.39,WHITE)


def _east_end(m, key, edge, length):
    """Roof only. Local -Z points into the block from each short end."""
    b = m.box
    if key in (95,96):
        if edge == 4:
            # The two long wings terminate at the woods in a dark band
            # followed by a much lighter comb. Do not span the gap between
            # these separate roofs or attribute a use to the slatted parts.
            w = min(length-.82,14.1)
            with m.at(-1.76 if key==95 else 0,0,-.22):
                _roof_grille(m,w,5.93,7)
                b(0,1.01,-8.02,w-.32,2.02,4.14,STONE)
                b(0,2.107,-8.02,w+.09,.21,4.38,'#905F52')
                b(0,2.256,-10.11,w+.13,.14,.26,'#C78363')
                _panel(m,0,1.25,-5.93,w-1.33,.68,RAIL)
        elif edge == 0:
            # At the court end the narrow white head and the recessed
            # darker deck sit side by side, not on the centreline.
            b(-3.62,1.17,-4.12,5.02,2.34,6.55,WHITE)
            b(-3.62,2.47,-4.12,5.44,.28,6.89,'#DDCDB9')
            _panel(m,-3.62,1.49,-.817,3.76,.8,RAIL)
            b(2.47,.19,-4.07,6.66,.38,6.71,'#80716A')
            for s in (-1,1):
                b(2.47+3.39*s,.82,-4.07,.27,1.02,7.15,STONE)
                b(2.47,.82,-4.07+3.42*s,6.62,1.02,.29,WHITE)
            b(0,.37,-8.03,length-.84,.74,.31,'#BB7D5C')
    elif edge == 0:
        if key==98:
            # The shorter return reads darker than the adjoining orange wing.
            b(.15,1.04,-5.65,8.76,2.08,6.33,SHADE)
            b(.15,2.18,-5.65,9.16,.24,6.68,'#747B79')
            _panel(m,.15,1.29,-2.45,6.54,.77,RAIL)
            return
        # The two narrow ends facing the court have a light, permeable rim.
        with m.at(0,0,-.32):
            _roof_grille(m,length-1.18,4.54,4)
        b(0,.17,-2.86,length-1.8,.34,4.11,'#657278')
        if key==99:
            # Break at the inside corner of the C-shaped roof.
            b(20.96,.15,-27.25,11.64,.3,16.87,'#BD7458')
            b(14.95,.36,-27.25,.4,.72,17.19,STONE)
            b(20.96,.42,-21.09,11.55,.24,.23,'#D5906B')
        else:
            for x in (2.25,12.3):
                b(x,.14,-35.33,.21,.28,17.4,'#CF8868')
            b(11.87,.17,-39.2,19.97,.34,.43,'#CF8868')


def _residence(m, plate, key):
    base, levels, trim, _ = DETAIL[key]
    vertices = OUTLINES[key]
    top = levels*4.62
    with m.at(y=base):
        plate(vertices,top,-.27,ROOFS.get(key,'#9BA39E'),SAND if key<100 else '#E4DDCF')
        for i,(x,z) in enumerate(vertices):
            X,Z = vertices[(i+1)%len(vertices)]
            with m.at((x+X)/2,0,(z+Z)/2,atan2(z-Z,X-x)):
                _front(m,key,i,hypot(X-x,Z-z))
                if key in ROOFS and i in (0,4):
                    with m.at(0,top,0):
                        _east_end(m,key,i,hypot(X-x,Z-z))
        if key in ROOFS:
            return
        # A low stair head on the gym-side and northern blocks.
        x,z = vertices[0]
        X,Z = vertices[1]
        with m.at((x+X)/2,top,(z+Z)/2,atan2(z-Z,X-x)):
            m.box(0,1.29,-5.26,5.2,2.58,4.13,STONE)
            m.box(0,2.71,-5.26,5.56,.27,4.64,trim)
            _panel(m,0,1.68,-3.16,3.35,.72,'#62757A')
        if key in (109,110):
            # Broken light-grey rooftop outlines in the overhead view.
            for f in (.42,.69,.85):
                x,z = vertices[0]
                X,Z = vertices[3]
                with m.at(x+(X-x)*f,top,z+(Z-z)*f,.47):
                    m.box(5.2,.83,0,4.26,1.66,3.21,'#C8C4B8')
                    m.box(5.2,1.71,0,4.65,.21,3.55,STONE)


def square_stair(m, steps, edge):
    """Turn from Qiyi Square onto the east end of the upper dorm walk."""
    run = hypot(2,6.52)
    steps(220,98,38.09,222,91.48,42.35,3.89,False,risers=7)
    # Local +Z points downhill. Stop the left rail on the last tread,
    # clear of the path that crosses the stair head at an oblique angle.
    with m.at(222,0,91.48,-atan2(2,6.52)):
        m.box(0,42.22,-1.08,3.89,.32,2.21,'#C8BDAC')
        for x,stop in ((-1.68,.87),(1.68,0)):
            edge((x,38.70,run),(x,42.39,stop),1.5)
            m.beam((x,38.24,run),(x,42.34,stop),.26,'#B7B3A5',4)


def build(m, block, plate, tree, way, steps):
    """Link the two stepped residence terraces and the foot of the gym loop."""
    from ridge import _slope
    m.group('01 - Terrain')
    # Leave two breaks in the crest for the flights down to the upper court
    # and to Qiyi Square. The front of this terrace previously cut both stairs.
    plate([(104.5,53),(112,25),(169,32),(175,18),(210,27),(257,56),
           (249,81),(224,92.1),(220,90.91),(217.7,92.78),(206,94),
           (183.9,93.12),(177,90.95),(171.08,90.21),(165,94.5),
           (148,93),(95,78),(96.6,66),(103.1,57.1)],
          42.18,3.8,'#94AB6C','#8C9172')
    plate([(104.78,52),(115,26),(169,39),(157.7,85.8),(156.3,89.4),
           (146.25,91.3),(95,75.05),(97.3,65),(103.77,57.12)],
          44.12,35.8,'#9CB370','#929777')
    _slope(m,[(104.5,42.1,53),(112,42.1,25),(169,42.1,32),(175,42.1,18),
              (210,42.1,27),(257,42.1,56),(249,42.1,81)],
           [(89.6,22,40),(91,1.1,0),(151,1.1,1),(171,1.1,-8),(222,1.1,0),
            (269,3.7,43),(259,32.8,87)])
    _slope(m,[(95,42.13,78),(148,42.13,93),(165,42.13,94.5)],
           [(87,32.9,90),(147,35.35,94.94),(167,37.91,94.93)])
    _slope(m,[(171.08,42.08,90.21),(177,42.08,90.95),(180,42.08,91.89),
              (183.9,42.08,93.12),(206,42.08,94),(217.7,42.08,92.78)],
           [(171.05,41.55,90.48),(177,37.71,91.93),(180,37.7,93.08),
            (183.8,37.7,96.45),(206,37.7,97.3),(218.25,37.7,95.5)])
    _slope(m,[(224,42.08,92.1),(249,42.08,81)],
           [(223.35,37.7,95.9),(250,37.7,86)])
    # Ways 527044152–154 ascend from the service road, then bend left.
    way([(100,72.7),(147.4,88.3),(157.7,85.8)],2.91,44.26)
    steps(167.52,90.88,42.32,157.7,85.8,44.31,3.14,False,risers=10)
    # Recess both cheeks behind the ramp's upper curb. A level apron
    # takes the bend before the first riser; the upper landing is shared.
    way([(179.7,98),(178.86,94.26),(177.12,93.49)],3.33,38.08)
    steps(177.12,93.49,38.16,170.6,92.02,42.32,3.22,risers=10,skirt=.29)
    plate([(166.65,92.31),(168.16,89.29),(171.16,90.26),
           (170.34,93.67),(166.71,93.29)],
          42.355,37.68,'#C8BDAC','#989679',shade_edges=0)
    # Back the cut in the grassy rim beneath the turn. Keep the toe of
    # the wedge against the last tread, above the penultimate riser.
    plate([(217.56,91.57),(220.49,90.46),(219.94,91.80),(217.56,92.30)],
          42.241,37.64,'#B7AB97','#989679',shade_edges=0)
    way([(168.34,91.03),(171.14,87.49),(181.6,91.45),(196,91.91),
         (213.54,91.55),(220.7,90.36),(222.32,90.43)],2.39,42.31)
    _slope(m,[(165,42.13,94.5),(166.72,42.08,93.23),(170.29,42.08,93.52),
              (174,39.73,94.36),(176.78,38.02,94.99)],
           [(167,37.91,94.93),(167.75,37.72,94.95),(170.36,37.72,94.98),
            (174,37.72,95.01),(176.8,37.72,95.16)])
    way([(128,81.8),(134,61),(141,42)],2.5,44.25)
    # Narrow elevated passage between the two offset wings, way 527767788.
    with m.at(195.56,51.62,43.6,-.35):
        m.box(0,0,0,3.11,.47,3.64,STONE)
        for x in (-1.45,1.45):
            m.box(x,.65,0,.21,1.32,3.57,WHITE)
    # The path to the gym-side block (527767786) is nearly straight. Its
    # vertical profile is inferred. Stop the slab short of the gym circuit.
    plate([(52,57),(55,33),(91,36),(90,49),(86.43,56.87),(87,65),
           (84,69),(53,64)],29,1,'#92AE68','#879173')
    _slope(m,[(52,28.89,57),(55,28.89,33),(91,28.89,36),(90,28.89,49)],
           [(50.8,16.86,54),(44,12,16),(103,12,16),(98,16.9,46)])
    _slope(m,[(53,28.89,64),(84,28.89,69),(87,28.89,65)],
           [(52.2,16.82,72),(80,16.82,84),(88,16.82,82)])
    way([(56,62),(83,65),(86.1,53.6)],2.52,29.14)
    way([(100,72.7),(106.4,54.9),(105.81,54.76)],2.7,44.27)
    # Solid footings under both runs, down to the lower apron.
    with m.at(86.1,0,53.6,-.061):
        m.box(4.03,13.45,0,8.11,31.43,3.06,'#899176')
        m.box(14.53,17.2,0,8.31,38.46,3.06,'#909078')
    steps(86.1,53.6,29.18,94.13,54.08,36.44,3.03)
    with m.at(95.35,32.54,54.15,-.06):
        m.box(0,-6.17,0,2.53,20.11,3.32,'#A29B87')
        m.box(0,3.88,0,2.53,.18,3.32,'#CCBDA6')
    steps(96.57,54.22,36.45,104.78,54.78,44.25,3.03)
    _slope(m,[(86.38,29,56.01),(94.12,35.83,55.69),(97,36.44,55.89),(104.4,43.57,56.35)],
           [(88.91,17.13,69.55),(93,17.28,76.7),(95,17.16,78.7),(99.1,17.08,69.2)])
    _slope(m,[(86.1,29,52.11),(94,35.76,52.66),(97,36.28,52.73),(104.6,43.72,53.09)],
           [(87.1,20,46.52),(91,17,41.3),(97,18,37.73),(103,18,39.71)])
    # Room between the paired staff housing bars and the two smaller returns.
    plate([(-111,130),(-69,112),(-52,121),(-41,131),(-29,133),
           (-23,194),(-46,210),(-73,223),(-102,174)],
          18.12,-2,'#8FAC67','#94997A')
    plate([(-109,134),(-68,113),(-46,125),(-43,139),(-68,154),
           (-88,164)],22.18,16.82,'#93AC71','#8D9578')
    _slope(m,[(-41,18,131),(-52,18,121),(-69,18,112),(-111,18,130),
              (-102,18,174),(-73,18,223),(-46,18,210),(-23,18,194)],
           [(-36,-2,107),(-53,-2,94),(-81,-2,83),(-136,-2,119),
            (-130,-2,185),(-85,-2,246),(-35,-2,228),(-18,-2,218)])
    way([(-31.1,133.5),(-39.7,135.6),(-41.1,143.4),(-44.6,146.15),(-47.4,148.9),(-49.82,146.52),(-55.7,148.71),
         (-69,156.6),(-81,164),(-93,171)],2.28,18.27)
    way([(-47.4,148.9),(-42,158),(-29,184),(-27,191)],2.81,18.24)
    way([(-71,159),(-61,180),(-47,205)],2.69,18.24)
    steps(-44.6,146.15,18.28,-45.34,140.35,22.34,2.55,False)
    way([(-45.34,140.35),(-44.58,135),(-47.71,128)],2.52,22.31)
    m.group('28 - Upper dormitories')
    for key in (95,96,97,98,99,107):
        _residence(m,plate,key)
    m.group('29 - Northern residences')
    for key in (109,110,111,112):
        _residence(m,plate,key)
    m.group('13 - Green terraces')
    for x,y,z,h in [(98.6,44,67.8,9),(152,44,82,7),(166,42,61,10),
                    (199,42,81,11),(191,42,85,8),(195,42,75,8),
                    (228,42,78,8),(55.5,29,48,9),(56,29,39,7),
                    (-101,18,157,9),(-92,18,169,9),(-74,18,175,9),
                    (-60,18,200,9),(-36,18,156,9),(-39,18,171,8),
                    (-59,22,126,7),(-78,22,143,7),(-87,22,135,7)]:
        tree(x,y,z,h)
