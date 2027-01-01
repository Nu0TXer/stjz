"""From the hillside pavilion to the two dining halls and the waterside.

Plan refs: OpenStreetMap contributors, ways 527044171, 527044173, 527044169,
527044151 and 519262166. The heights, plantings and secondary facades are
illustrative. The two low roofs in the trees have no assumed school use.
"""
from math import hypot
from random import getstate, seed, setstate

from relief import HALL, UPPER, UPPER_WIDTH, cross_sections, slope, lane

GARDEN = 41.72
TOP = (395.88, 35.41)
FOOT = (403.15, 42.37)
STREET_GAP = 4.62


def offset(section, d, dy=0):
    x, y, z, nx, nz = section
    return x + nx*d, y + dy, z + nz*d


def advance(a, b, length):
    k = length / hypot(a[0]-b[0], a[2]-b[2])
    return tuple(u+(v-u)*k for u, v in zip(a, b))


def apron(m, near, far, paint, base, curb=True):
    """Three shared edge points preserve the camber through a skew junction."""
    for i in (0, 1):
        m.quad(near[i], near[i+1], far[i+1], far[i], paint)
    for i in (0, 2):
        p, q = near[i], far[i]
        m.quad(p, q, (q[0],base,q[2]), (p[0],base,p[2]), '#A19888')
        if curb:
            m.beam(p, q, .085, '#EBE1CA', 4)


def pavilion(m, plate, way, steps, edge):
    """Cut the second flight through the old vertical face of the terrace."""
    x, z = FOOT
    dx, dz = TOP[0]-x, TOP[1]-z
    length = hypot(dx, dz)
    def at(t, d):
        return (x+t*dx-dz*d/length, z+t*dz+dx*d/length)

    # The high walk meets the first flight from December Ninth and turns
    # just outside the pavilion. A recess leaves the whole new flight clear.
    plate([(371,51),(380,30),(405,22),(414,35),(407.4,41.5),
           at(1,2.12),at(1,-2.12),at(.18,-2.12),(394,50.62),(384.1,57.09),
           (375.19,54.22),(379.43,50.75),(376.57,47.25),(371.51,51.39)],
          GARDEN, 2, '#87A860','#988F79',shade_edges=6)
    # Continue the garden into the wooded side of the switchback. The two
    # cheeks taper towards the inside corners of the stair opening.
    slope(m,[(414,35,41.69),(407.4,41.5,41.69),(*at(.22,2.12),41.69)],
            [(424,52,29.47),(409.13,45.62,33.21),(406.82,43.16,33.88)])
    slope(m,[(414,35,41.69),(405,22,41.69),(380,30,41.69)],
            [(424,52,29.47),(423,16,21.43),(376,24,32)])
    slope(m,[(384.1,57.09,41.60),(394,50.62,41.60),(*at(.18,-2.12),41.60)],
            [(386.9,56.48,34.42),(394.3,51.27,34.2),(401.09,44.87,33.91)])
    steps(367,58,39.16,378,49,GARDEN+.16,4.15)
    # Set both rounded ends back from the opening. Otherwise the disc
    # at the bend projects over several of the upper treads.
    way([(378,49),(389,40),at(1.215,-.8),at(1.22,3.7)],3.7,GARDEN+.16)
    high = GARDEN+.215
    low = UPPER[15][2]-.025
    # Two short runs with a rest at the intermediate mapped node.
    mid = (low+high)*.5
    for a,b,y,h,n in [(0,.45,low,mid,8),(.59,1,mid,high,8)]:
        steps(*at(a,0),y-.04,*at(b,0),h-.04,3.62,risers=n,skirt=.27)
    for a,b,h in [(.45,.59,mid),(1,1.26,high)]:
        plate([at(a,-1.81),at(a,1.81),at(b,1.81),at(b,-1.81)],
              h,low-.4,'#E5D7B9','#ABA18B',shade_edges=0)
    for side in (-1,1):
        def rail(t,h,d):
            u,v=at(t,d*side)
            return u,h,v
        edge(rail(.45,mid,1.54),rail(.59,mid,1.54),1.5)
        # Strips outside the two handrails carry the exposed corners.
        for level in (low+.61,low+2.04,low+3.5,low+5.08,low+6.58):
            m.beam(rail(.17,level,1.96),rail(1,level,1.96),.065,'#A29782',4)
        a,b=rail(.135,GARDEN,1.99),rail(1,GARDEN,1.99)
        m.quad(a,b,(b[0],low-.18,b[2]),(a[0],low-.18,a[2]),'#A39A85')
        m.beam(a,b,.172,'#DDD6BD',4)
    # Drop the uphill kerb at the turn. The first step stops short of
    # the road, even at the outside corner of the mitre.
    a,b,c=[offset(node,-UPPER_WIDTH/2,-.025) for node in cross_sections(UPPER)[14:17]]
    near=[(u,low,v) for u,v in [at(0,-1.81),FOOT,at(0,1.81)]]
    apron(m,near,[advance(b,a,2.54),b,advance(b,c,2.54)],'#DCCFAF',29,False)


def junctions(m, street):
    """Join the high loop to the dining road and the low end to the curb."""
    lane(m,UPPER[:-1],UPPER_WIDTH,'#BFB7A5',base=14.83,side=3.42,
         curb_start={(12,3):4.07,(16,3):2.54},curb_end={(15,3):2.54})
    ridge = cross_sections(UPPER[:-1])
    hall = cross_sections(HALL[:-1])
    a,b,c=[offset(node,-2.74,-.025) for node in hall[10:13]]
    near=[offset(ridge[-1],d,-.025 if d else 0) for d in (2.595,0,-2.595)]
    apron(m,near,[advance(b,a,3.20),b,advance(b,c,4.82)],'#BFB7A5',16)
    # The last section meets the existing road along its edge. An earlier
    # version carried the foot of the slope across the yellow lane stripe.
    near=[offset(hall[-1],d,-.025 if d else 0) for d in (2.74,0,-2.74)]
    a,b,c=[offset(node,-5.45,-.03) for node in street[-4:-1]]
    apron(m,near,[advance(b,a,STREET_GAP),b,advance(b,c,STREET_GAP)],
          '#ABA99C',3.1,False)
    # Step down from the high wing to the lower return of the two halls.
    # Join the terrace underneath the retaining wall to BOTH sides of the
    # bend. Without these strips the base level showed through at x435.
    def bank(nodes, d, toes, drop=.15):
        crest=[offset(node,d,-drop) for node in nodes]
        slope(m,[(x,z,h) for x,h,z in crest],toes)
    bank(ridge[15:21], 2.55, [(399,65,21.97),(415,74,21.95),(428,81,21.91),
                               (432,87,19.5),(431,94,18.36),(433.7,99.1,18.05)])
    bank(ridge[15:21], -2.55, [(412,29,12),(444,41,11),(458,58,13),
                                (467,81,9.2),(466,96,7.1),(460,107,6.3)])
    bank(hall[11:17],-2.72,[(449,95,14.12),(455,98,10.38),(460,102,7.2),
                             (465,109,5.8),(470,118,4.7),(475,128,4.1)])
    # The inside of the elbow is bounded by the first hall's grass
    # shelf and the start of the downhill verge. Join the two kerbs
    # here too, or the root plane is exposed directly under the rail.
    # A single graded strip avoids a crack at the first bend. At the
    # foot of the long descent the low edge turns under the building.
    toes=[(436.63,17.97,112.46),(440,18,114),(447,17.66,122),
          (453,16.95,128),(456.8,8.6,133.3),(460,4.26,137.4)]
    lip=[offset(node,2.69,-.15) for node in hall[11:17]]
    for i, (a,b) in enumerate(zip(lip,lip[1:])):
        m.quad(a,b,toes[i+1],toes[i],('#8FA760','#87A261','#8A9F5A')[i%3])
    # A short apron fills the depression between the projecting end of
    # the upper building and the uphill branch. Keep its top below both.
    m.box(432.91,16.65,97.4,12.64,2.76,12.93,'#859C5B')
    m.box(439.48,16.65,100.74,1.42,2.74,8.83,'#869C5C')
    m.box(434.8,16.69,104.34,5.8,2.63,2.53,'#869C5C')

def neighbours(m, plate, roof, tree, blob):
    """Two low roof outlines across the school boundary, seen at 00:51/55.

    The only reliable details are the relative scale, change of roof colour
    and angle. Keep these in the landscape group without a school label.
    Coordinates are fitted to the June 2025 imagery; tree cover obscures
    exact facade positions, the foot of each wall and the path in between.
    """
    state=getstate()
    seed(227179)
    m.group('01 - Terrain')
    # Keep the outer return tucked into the slope, above the forest path.
    plate([(446.8,64),(458,49.6),(474.7,61.1),(475,70),(464.3,81),
           (451.9,74.6)],14.4,1.2,'#91A45F','#8C8A72')
    plate([(480,42),(492,25.8),(506,30.6),(511,40.7),(492,54.4)],
          10.4,1.13,'#809552','#898873')
    slope(m,[(451.9,74.6,14.37),(464.3,81,14.37),(475,70,14.37),(474.7,61.1,14.37)],
            [(459,96,5.1),(471,96.8,3.2),(485,77,2.1),(481,54,3)])
    slope(m,[(480,42,10.37),(492,54.4,10.37),(511,40.7,10.37),(506,30.6,10.37)],
            [(478,53,3.1),(496,72,2.5),(526,48,4.2),(521,22,4.1)])
    # Mid-slope green behind the blind corner of the service road.
    slope(m,[(443,65,21.65),(448.5,78,18.74),(451.12,94,14.21),(451,106,14.65)],
            [(459,52,12.5),(462.3,75,13.76),(469,92,3.8),(467.2,109,5.7)])
    m.group('15 - Queshi / wooded slopes')
    def block(w,d,h,colour):
        m.box(0,h/2,0,w,h,d,colour)
        m.box(0,.41,0,w+.08,.82,d+.08,'#908879')
        for k in range(2):
            y=(k+.52)*h/2
            m.box(0,y+h*.227,0,w+.22,.21,d+.22,'#E3D7BC')
            for face in (1,-1):
                for j in (-1.5,-.5,.5,1.5):
                    m.box(j*w*.223,y,face*d/2,w*.135,1.82,.11,'#455352')
                    m.box(j*w*.223,y-.94,face*d/2,w*.155,.119,.32,'#E1D6BC')
        for j in (-1,0,1):
            m.box(w/2,.49*h,j*d*.267,.17,h*.98,.45,'#DBC8A6')
    with m.at(460.15,14.42,64.12,-.81):
        block(15.18,11.7,7.85,'#CFB18A')
        roof(0,7.96,0,16.4,13.05,2.71,'#AE4B35')
        with m.at(4.21,0,7.85):
            m.box(0,2.63,0,6.68,5.26,4.75,'#C49370')
            roof(0,5.43,0,7.52,5.81,1.4,'#B2533A')
    with m.at(495.11,10.42,39.15,-.84):
        block(16.52,11.6,6.93,'#D4D0BD')
        m.box(0,7,0,17.01,.34,12.15,'#CFD3CA')
        for z in (-5.79,5.79):
            m.box(0,7.51,z,16.95,.71,.31,'#EDE3CE')
        for x in (-8.29,8.29):
            m.box(x,7.51,0,.31,.71,11.6,'#DCDACF')
        m.box(4.3,7.65,1.87,5.55,1.33,3.77,'#9D9B8C')
        m.box(4.3,8.35,1.87,5.85,.22,4.07,'#EBE6D4')
    # Patches seen through the trees, not a new walk across the boundary.
    for x,y,z,h in [(449.4,15.45,64.5,10),(460,13.75,76,11),(470,14.16,69,12.2),
                    (474,8,74,12.4),(478,7,79,10.4),(484,10.1,42,10),
                    (500,10.1,46.7,10.72),(508,8.2,42,11.77),(497,10,31,8.62),
                    (427.63,18.18,98.87,7.9),(431.41,18,102.7,7.6),
                    (452.9,12,95.5,9.6),(459,8.9,101.1,10.8),
                    (459.7,7.04,113.2,8),(468,4.7,113.92,11.65)]:
        tree(x,y-.58,z,h)
    for x,y,z,r in [(413,38,40.5,3.25),(416,34.3,43,3.8),(416.6,32.72,47,3.09),
                    (420.65,31.41,48.54,3.65),(418.4,30.85,50.22,1.98),
                    (409.6,37.93,42.13,2.05),(388.4,41,54.45,1.51),
                    (391.9,41.51,51.47,1.39),(394.3,41.43,49.86,1.06),
                    (450.8,18.51,71,3),(454,11.33,90,4.4),(457,10.4,94,3.8),
                    (472,4,93,6.24),(475,5,87,7.14),(471,3,105,5),(468,5,107,5.2),
                    (463.8,6.6,111.67,3.7),(461.8,7,104,4.8),
                    (467.82,6,118.3,3.68),(464.93,6.31,115.91,3.14)]:
        blob(x,y,z,r,r*1.03,r*.92,'#688D51' if r<4 else '#577D4C',6)
    setstate(state)
