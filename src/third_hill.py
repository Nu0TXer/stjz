"""The continuous slope behind the third teaching block.

Plan conventions and (x,z,height) coordinates as in relief.py. Historical
ways constrain the bends, not the levels. The public photos constrain the
order of the terraces. Neither the grades nor the stair counts are a survey.
"""
from math import atan2, hypot, pi
from relief import (DECEMBER, THIRD_LEVEL, UPPER, cross_sections,
                    lane, slope)


def _shoulder(m, start, sign, toes):
    """Follow the same mitres as the lane, including the hairpin at the wing."""
    edge = [(x+2.45*nx*sign,z+2.45*nz*sign,h-.24)
            for x,h,z,nx,nz in cross_sections(UPPER)[start:start+len(toes)]]
    slope(m, edge, toes)


def terrain(m, plate):
    # The west approach used to terminate at the front wall. Leave a
    # complete cross-walk between the final landing and the doorway.
    h=DECEMBER
    plate([(284.2,73.8),(286.6,45.3),(310,31),(349,30),(355,41),
           (350,72),(346,81.1),(313,80.7),(307,76.6),(299,74.9)],
          h,34.1,'#96AA65','#ACA587',shade_edges=0)
    slope(m,[(284.2,73.8,h),(286.6,47.4,h),(310,31,h),(349,30,h),
             (355,41,h),(350,72,h),(346,81.1,h)],
            [(272,78,44),(264,46,36),(302,17,35),(353,17,34.9),
             (368,39,36),(356.5,69,40.1),(350.4,84.5,42.6)])
    # Hold the slope below the landings. Both shoulders meet the same
    # cut line under the high road. The east end tapers into the old lane.
    _shoulder(m,1,-1,[(232,132,37.8),(264,127,40.2),(280,121,46.6),
                      (280,111,46.6),(278,99,46.6),(279,86,46.5),(299,90,48),
                      (313,89,52.3),(324,90,48.7),(345,91,40.9),(352,83,41.8),
                      (359,69,39.9),(370,53,38.3),(393,39,38)])
    # Cut a swath slightly wider than each flight, with a constant-depth
    # bench under each landing. The banks return to the road at the foot.
    slope(m,[(279,86,46.5),(299,90,48),(309,89,48.3),(313,89,52.3),
             (324,90,48.7),(345,91,40.9),(352,83,41.8)],
            [(277,76,42.2),(299,75.4,55),(309,76,55),(313,82,56),
             (324,82,52),(345,82,40),(350,72,53)])
    slope(m,[(279,86,46.5),(277,76,42.2),(272,78,44)],
            [(299,90,48),(299,75.4,55),(284.2,73.8,h)])
    slope(m,[(284.2,73.8,h),(297.8,74.9,h),(298.2,75.2,59.5)],
            [(280,85,46.5),(297,87,50),(298.4,83,54.25)])
    slope(m,[(303,75.6,59.83),(304.5,83.5,53.5),(306,91.7,48.6),(307.3,98,45.1)],
            [(309,77.1,59.89),(309.6,83.5,59.7),(311,91.7,51.7),(311,98,45.18)])
    for r in (-1,1):
        verge=[(x+r*1.82,z-r*.36,y-.64) for x,z,y in WEST]
        side=[(x+r*5,z-r*1,y-1.32) for x,z,y in WEST]
        slope(m,verge,side)
    # Cross stair. Its front bank faces the school, and the back wall
    # meets the upper lawn. The recess stops before the turn at x=311.
    front=[(x-.18,z+1.68,y-.58) for x,z,y in EAST]
    slope(m,front,[(346,96.9,39),(337,97.1,40.45),(333,97.2,41.02),
                   (324,97.6,42.78),(320,97.8,43.4),(311,99.4,44.16)])
    rear=[(x+.18,z-1.88,y-.55) for x,z,y in EAST]
    slope(m,rear,[(346,81.1,h),(337,81,h),(333,80.9,h),(324,80.8,h),
                  (320,80.7,h),(312.8,80.55,h)],('#7E9462','#A1A48A','#92A965','#89986F'))
    slope(m,[(350,72,h),(346,81.1,h),(346,85.74,42.8)],
            [(355.7,69,40.1),(351,83,42.5),(351,86.1,42.6)])
    _shoulder(m,1,1,[(232,151,27.27),(263,149,27.2),(288,146,26.8),
                     (296.56,142.7,27.7),(297.1,139.9,33.7),
                     (306.94,109.67,41.15),(310,109.53,41.06),(316,109.92,41.22),
                     (323,110,39.73),(355,102.36,35),(362,107,34.8),
                     (373,96,22),(394,73,21.9),(418,62,21.78)])
    # The rise outside the stair and the planted wedge inside the turn.
    # Keep the toe below each tread. At the bottom the soil meets the
    # flat cross walk, not the surface of the basketball court.
    slope(m,[(296.59,125.4,43.1),(296.59,132.4,39.1),(296.59,134,38.9),
             (296.59,140.2,35.2),(296.59,142.62,28.39)],
            [(291.5,129.8,40.1),(288,135,35.8),(287,139,32),
             (288,141.6,27.8),(291.25,142.03,28.2)])
    slope(m,[(299.69,121.1,43.25),(299.69,126.31,43.2),(299.69,132.43,39.12),
             (299.69,134.04,39.1),(299.69,140.24,35.12)],
            [(304,116.2,42.7),(304,126.31,42.5),(304,132.43,40.5),
             (304,134.04,39.2),(304,140.24,35.18)])
    # Close the entire inner curve under the verges. This was an open
    # trough at lower-campus elevation under an elevated strip of road.
    slope(m,[(299.7,120.6,43.45),(304,115.5,43.31),(306.68,109.78,41.89),
             (310.51,105.34,43.11),(318.17,104.03,43.93)],
            [(299.7,126,42.8),(303.76,126,42.1),(304,118,42.1),
             (307.38,109.75,41.47),(318.17,110,41.75)])
    # Substrate and return below the two trees, behind the front parapet.
    m.box(309.4,32.36,136.46,18.48,5.71,8.09,'#899B60')
    m.box(310.6,28.65,137.8,14.99,12.88,5,'#9E9B84')
    slope(m,[(303.59,135.61,41.85),(307.45,135.61,41.47),(307.45,138.46,35.72)],
            [(302.3,139.95,35.23),(307.33,140.28,35.22),(307.5,140.28,35.19)])
    slope(m,[(351,86.2,42.83),(354.5,79.6,41.79),(358.7,69.9,40.27),(366.8,58,38.9)],
            [(351.6,96.5,38.52),(360.5,91,37.2),(363,78,35),(369,71,34)])
    _upper_ground(m)


def _upper_ground(m):
    # The closed path 527044170 meets 527044171 at the southeast
    # corner. The green fence is visible in the frontal school photo.
    with m.at(298.85,DECEMBER,59.72,-.089):
        b=m.box
        b(0,-.14,0,27.32,.48,26.82,'#D5C7AB')
        b(0,.072,0,23.82,.08,23.31,'#AD9275')
        for i in range(4):
            with m.at(ang=i*pi/2):
                length=16 if i==0 else 24
                x0=-12
                b(x0+length*.5,.23,12.03,length,.25,.32,'#F1E6D4')
                for j in range(length//4+1):
                    b(x0+4*j,2.39,12,.127,4.5,.127,'#2D6552')
                for y in (.51,1.37,2.17,3,3.8,4.58):
                    b(x0+length*.5,y,12,length,.061,.061,'#468263')
                for j in range(length):
                    b(x0+j+.5,2.49,12,.036,4.1,.036,'#518D70')
        # White concrete lattice over the two planes cut into the hill.
        for start,angle,count in [((-16,0,-14),0,8),((16,0,-14),.62,5)]:
            with m.at(*start,angle):
                w=count*4
                m.quad((0,0,0),(w,0,0),(w,12,-8),(0,12,-8),'#668248')
                m.quad((0,12,-8),(w,12,-8),(w,-8,-18),(0,-8,-18),'#567B44')
                for j in range(count+1):
                    m.beam((j*4,.1,0),(j*4,12.1,-8),.239,'#DFDFCC',4)
                for j in range(5):
                    m.beam((0,j*3+.1,-2*j),(w,j*3+.1,-2*j),.239,'#E8E5D3',4)


# Repeated short runs keep the intermediate platforms genuinely level.
# Each tuple gives the bottom and top of one flight in plan. Endpoints
# are measured along the clear walking surface, above the nosings.
WEST=[(305.37,100.68,44.56),(304.17,94.68,49.76),
      (303.65,92.08,49.76),(302.25,85.08,54.96),
      (301.73,82.48,54.96),(300.33,75.48,DECEMBER+.16)]
EAST=[(346,87.5,43.26),(337,86.6,48.89),
      (333,86.2,48.89),(324,85.3,54.52),
      (320,84.9,54.52),(311,84,DECEMBER+.16)]


def _ascent(m, steps, edge, points, width):
    for i,(a,b) in enumerate(zip(points,points[1:])):
        x,z,y=a
        X,Z,Y=b
        length=hypot(X-x,Z-z)
        if i%2:
            lane(m,[a,b],width,base=39,curb=False)
            for side in (-1,1):
                t=side*(width/2-.27)/length
                edge((x+t*(Z-z),y,z-t*(X-x)),(X+t*(Z-z),Y,Z-t*(X-x)),1.46)
        else:
            # A solid spandrel below each flight. The tread builder only
            # fills down to the level of its own lower landing.
            with m.at((x+X)/2,y,(z+Z)/2,atan2(x-X,z-Z)):
                m.box(0,(38.9-y)/2,0,width,y-38.94,length,'#BBB39D')
            steps(x,z,y-.04,X,Z,Y-.04,width,risers=13,skirt=.39)


def walks(m, steps, edge):
    lane(m,[(351,86.2,43.26),(354.5,79.6,42.21),(358.7,69.9,40.91),
            (366.8,58,39.23)],3.31,base=33)
    with m.at(366.32,36.61,58.56,-.886):
        m.box(0,0,0,4.31,5.27,2.02,'#D3C5AC')
    lane(m,[(357.5,97.4,38.14),(356.8,96.47,38.16)],3.66,base=32)
    with m.at(354.45,35.06,92.31,.514):
        m.box(0,0,0,3.48,6.14,9.57,'#A79C8D')
    steps(356.8,96.47,38.16,352.1,88.15,43.22,3.51)
    lane(m,[(352.1,88.15,43.26),(351,86.2,43.26)],3.59,base=36,curb=False)
    lane(m,[(305.69,105.42,44.55),(305.7,102.33,44.56),WEST[0]],3.92,base=36,curb=False)
    _ascent(m,steps,edge,WEST,3.8)
    _ascent(m,steps,edge,EAST,3.6)
    lane(m,[(351,86.2,43.26),(347.6,87.66,43.26),EAST[0]],3.65,base=37,curb=False)
    lane(m,[WEST[-1],(299.91,73.36,60.16),(310.9,76.1,60.16)],
         3.81,base=48,curb=False)
    lane(m,[(309.25,83.82,60.16),(309.6,79.58,60.16),
            (310.9,76.1,60.16)],3.61,base=43,curb=False)
    # Square-headed turn. Keep the full step width on the approach
    # and let the rail finish before the visitor turns up the walk.
    with m.at(311,60.16,84,-.099669):
        m.box(-1.78,-.67,0,3.61,1.337,3.64,'#D6C8B2')
    # Guard the two exposed edges without crossing the upper turns.
    edge((284.38,60.12,72.03),(297.72,60.12,73.18),1.29,'#557670')
    edge((313.27,59.96,80.47),(345.81,59.96,80.87),1.25,'#557670')
    edge((345.81,59.96,80.87),(349.55,59.96,72.04),1.25,'#557670')
    for x,z,y in ((300.24,84,54.71),(306.57,93.06,49.42),(313.89,79.8,60)):
        m.beam((x,y-2,z),(x,y+3.5,z),.117,'#455D56',6)
        m.box(x,y+3.72,z,.55,.65,.55,'#F5E6BC')
        m.box(x,y+4.1,z,.77,.13,.77,'#41685F')
    # Short spur at the back of the wing (way 527767800). Its turn is
    # separated from the rubber tiles by both the corner and the rail.
    # Leave a landing in front of the wall, with no exit through the mat.
    lane(m,[(321.48,101.89,43.91),(321.42,103.56,44.0)],3.27,base=37,curb=False)
    steps(321.25,108.1,THIRD_LEVEL-.04,321.42,103.56,43.96,3.22)
    m.box(321.25,38.4,109.01,3.31,2*(THIRD_LEVEL-38.4),1.91,'#BEB39C')
    edge((309.55,44.47,104.91),(315.9,44.47,104.45),1.28,'#536957')
    edge((315.9,44.47,104.45),(319.66,44.09,103.73),1.28,'#536957')
    edge((323.16,43.75,103.04),(354.92,38.31,101.7),1.28,'#536957')
