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

# Height above the drawing datum, storeys, parapet, sides with open galleries.
# Way 527044099 carries a historical building:levels=6 tag.
DETAIL = {
    95: (44.12,6,TILE,(5,6)),
    96: (44.12,6,TILE,(5,7)),
    97: (42.18,6,GOLD,(7,2)),
    98: (42.18,5,GOLD,(2,5)),
    99: (42.18,6,GOLD,(7,4)),
    107: (26,5,STONE,()),
    109: (18.12,5,'#A7998B',(3,)),
    110: (18.12,5,'#A7998B',(3,)),
    111: (22.18,4,'#B97659',(1,)),
    112: (22.18,4,'#B97659',(0,)),
}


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
    # Small tiled returns at each end of the two peach blocks.
    if key in (95,96) and edge in (0,4):
        r = length*.45
        m.quad((-r,top+.91,.25),(r,top+.91,.25),
               (r,top+1.95,-2.19),(-r,top+1.95,-2.19),TILE)
        for sign in (-1,1):
            m.tri((sign*r,top+.91,.25),(sign*r,top+1.95,-2.19),
                  (sign*r,top+.91,-2.19),SAND)
        b(0,top+1.95,-2.19,2*r+.17,.19,.27,'#D99C7B')


def _residence(m, plate, key):
    base, levels, trim, _ = DETAIL[key]
    vertices = OUTLINES[key]
    top = levels*4.62
    with m.at(y=base):
        plate(vertices,top,-.27,'#9BA39E',SAND if key<100 else '#E4DDCF')
        for i,(x,z) in enumerate(vertices):
            X,Z = vertices[(i+1)%len(vertices)]
            with m.at((x+X)/2,0,(z+Z)/2,atan2(z-Z,X-x)):
                _front(m,key,i,hypot(X-x,Z-z))
        # A low stair head on the first straight return. On the red-roofed
        # buildings it sits behind, clear of the sloped section.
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


def build(m, block, plate, tree, way, steps):
    """Replace the generic upper row and link the two northern terraces."""
    m.group('01 - Terrain')
    plate([(95,60),(111,25),(169,36),(175,18),(210,30),(257,57),
           (249,81),(220,93),(180,96),(149,94),(97,78)],
          42.18,3.8,'#94AB6C','#8C9172')
    plate([(96,55),(115,26),(169,43),(158,89),(145,91),(96,75)],
          44.12,35.8,'#9CB370','#929777')
    # Upper path and turn beside the paired blocks, ways 527044153/154.
    way([(100,73),(147,88),(157,86)],2.91,44.26)
    steps(169,92,42.24,157,86,44.31,3.14,False)
    way([(169,92),(180,92),(196,92),(218,91)],3.03,42.31)
    way([(100,73),(105,55),(98,55)],2.7,44.27)
    way([(128,80),(134,61),(141,42)],2.5,44.25)
    # Narrow elevated passage between the two offset wings, way 527767788.
    with m.at(195.56,51.62,43.6,-.35):
        m.box(0,0,0,3.11,.47,3.64,STONE)
        for x in (-1.45,1.45):
            m.box(x,.65,0,.21,1.32,3.57,WHITE)
    # Short separate block beside the sports hall, with a return stair.
    plate([(48,57),(55,33),(89,36),(91,65),(84,69),(52,64)],
          26,1,'#92AE68','#879173')
    way([(56,62),(83,65),(86,54)],2.52,26.14)
    steps(86,54,26.18,90,62,34.31,3.13)
    m.box(91.3,29.94,62.9,5.66,8.76,4.32,'#A29B87')
    steps(93,62,34.31,98.7,55,44.25,3.01)
    # Room between the paired staff housing bars and the two smaller returns.
    plate([(-111,130),(-69,112),(-52,121),(-41,131),(-29,133),
           (-23,194),(-46,210),(-73,223),(-102,174)],
          18.12,-2,'#8FAC67','#94997A')
    plate([(-109,134),(-68,113),(-46,125),(-43,139),(-68,154),
           (-88,164)],22.18,16.82,'#93AC71','#8D9578')
    way([(-31,134),(-40,136),(-45,148),(-55,148.5),
         (-69,156.6),(-81,164),(-93,171)],2.28,18.27)
    way([(-46,148),(-42,158),(-29,184),(-27,191)],2.81,18.24)
    way([(-71,159),(-61,180),(-47,205)],2.69,18.24)
    steps(-45,146,18.28,-48,141.1,22.34,2.77)
    way([(-47,140),(-44,135),(-47,128)],2.52,22.31)
    m.group('28 - Upper dormitories')
    for key in (95,96,97,98,99,107):
        _residence(m,plate,key)
    m.group('29 - Northern residences')
    for key in (109,110,111,112):
        _residence(m,plate,key)
    m.group('13 - Green terraces')
    for x,y,z,h in [(99,44,66,9),(152,44,82,7),(166,42,61,10),
                    (199,42,81,11),(191,42,85,8),(195,42,75,8),
                    (228,42,78,8),(51,26,56,9),(55,26,40,7),
                    (-101,18,157,9),(-92,18,169,9),(-74,18,175,9),
                    (-60,18,200,9),(-37,18,159,9),(-39,18,171,8),
                    (-59,22,126,7),(-78,22,143,7),(-87,22,135,7)]:
        tree(x,y,z,h)
