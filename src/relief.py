"""Graded campus approaches. The plan uses local drawing coordinates (x,z).
Road order follows OpenStreetMap contributors, ODbL 1.0, 575215368,
527044151, 527044169, 527767768/770/772. Heights are artistic estimates.
"""
from math import hypot, ceil
from random import Random


def cross_sections(points):
    """Shared mitres avoid disconnected steps and open wedges at bends."""
    directions=[]
    for (x,z,*_), (u,v,*_) in zip(points,points[1:]):
        span=hypot(u-x,v-z)
        directions.append(((z-v)/span,(u-x)/span))
    result=[]
    for i,(x,z,y,*_) in enumerate(points):
        a,b=directions[max(0,i-1)]
        c,d=directions[min(i,len(directions)-1)]
        denom=1+a*c+b*d
        assert denom>.2, (x,z)
        result.append((x,y,z,(a+c)/denom,(b+d)/denom))
    return result


def lane(m,points,width,color='#D1C4AB',base=3.78,side=1.55,curb=True,*,curb_start=None,curb_end=None):
    """Build a continuous crowned strip, a low granite skirt and earth fill."""
    prev=None
    for i,(x,y,z,nx,nz) in enumerate(cross_sections(points)):
        edge=(width[i] if isinstance(width,(tuple,list)) else width)*.5
        def pt(dx,h):return (x+dx*nx,h,z+dx*nz)
        h=min(y-.43,base)
        half=min(3.6,(y-h)*.54)
        row=[pt(-edge-side,h),pt(-edge-.35,y-half),pt(-edge,y-.15),
             pt(-edge,y-.025),pt(0,y),pt(edge,y-.025),pt(edge,y-.15),
             pt(edge+.35,y-half),pt(edge+side,h)]
        if prev:
            finish=color[i-1] if isinstance(color,(tuple,list)) else color
            for j,col in enumerate(('#879364','#AAA18B','#DBD1B9',finish,finish,
                                    '#DBD1B9','#AAA18B','#879364')):
                m.quad(prev[j],row[j],row[j+1],prev[j+1],col)
            if curb:
                for j in (3,5):
                    # End the raised kerb at a side street. Each entry
                    # specifies a distance to leave open along that edge.
                    a,b=prev[j],row[j]
                    gap=(curb_start or {}).get((i,j),0.)
                    tail=(curb_end or {}).get((i,j),0.)
                    if gap or tail:
                        length=hypot(b[0]-a[0],b[2]-a[2])
                        if gap+tail>=length:continue
                        delta=tuple((v-u)/length for u,v in zip(a,b))
                        a=tuple(u+gap*d for u,d in zip(a,delta))
                        b=tuple(v-tail*d for v,d in zip(b,delta))
                    m.beam(a,b,.098,'#EBE1CA',4)
        prev=row


def slope(m,high,low,colors=('#789656','#849F60','#91A969','#869F61')):
    """Join uneven contour edges with a broken vegetated shoulder."""
    assert len(high)==len(low)
    rng=Random(5192)
    prev=None
    for a,b in zip(high,low):
        row=[]
        for j,t in enumerate((0,.21,.62,1)):
            x,z,h=[u+(v-u)*t for u,v in zip(a,b)]
            if j in (1,2):
                h+=rng.uniform(-.3,.38)
            row.append((x,h,z))
        if prev:
            for j in range(3):
                m.tri(prev[j],prev[j+1],row[j],rng.choice(colors))
                m.tri(prev[j+1],row[j+1],row[j],rng.choice(colors))
        prev=row


# Routes use (x, z, height). Centreline samples include the shared landings.
# The first rising panel starts beyond the paired gate rails. A mitred
# turn at the sill previously buried the right motor wheels in asphalt.
GATE=[(335,268.2,14.05),(335,265.68,14.06),(335.27,264,15.06),
      (336.65,260.5,17.19),(338.22,256.24,19.69),(339,254,19.75),
      (344,240,20.77),(349,228,21.68),(353,216,22.5),(352,194,22.52)]
# The return skirts the outside of Rao Garden. The upper junction and
# the low gate approach stay put. The intermediate bend is an estimate.
LIBRARY=[(339,254,19.78),(333.5,252,19.73),(327,250,19.69),(321,248,19.64),
         (329.2,238.1,20.35),(334.6,232.8,20.86),(337.2,228.3,21.11),
         (337.72,221,21.55),(336.6,215.45,21.92),(334.62,211.3,22.25),
         (332.15,209.29,22.405),(322,209.5,22.39),
         (311,201,22.52),(277,198.5,22.5)]
# Confirmed fall: from the library bench down to the Zhonghe Hall turn.
# Keep the grade off the level playing surfaces, and run out flat at the T.
COURT_RAMP=[(268,193,24.54),(277,193.6,25.69),(286,194,26.62),
            (292,194,26.91),(300,194,26.91),(303,194,26.78),
            (311,194,26.07),(322,194,24.96),(333,194,23.85),
            (342,194,22.94),(346,194,22.63),(348.4,194,22.54),(352,194,22.54)]
AISLE=[(299.1,164.16,22.4),(299.35,168,22.65),(299.6,185.7,26.27),
       (299.6,189.7,26.84),(299.6,194,26.91)]
SPINE=COURT_RAMP[::-1]+[(258,198.5,22.49),
       (253,202,22.48),(226,222,22.57),(202,212,22.52),
       (170,199,22.44),(149,193.5,21.3),(137,190,20.22),
       (128,178.5,22.21),(120,167,25.64),(108,147,33.32),
       (106.8,128,33.38),(105.7,121,33.39),(97.8,121,33.39),
       (89.7,121,33.38),(91.8,96,33.39),(124,97.4,33.41),
       (129,97.35,33.42),(166,97.35,38.22),(179.7,98,38.22),(181.5,106,38.21)]
QIYI=[(181.5,106,38.21),(186,141,38.18),(223,136,38.19),
      (218,101,38.19),(181.5,106,38.21)]
HALL=[(353,216,22.54),(362,216.1,23.44),(371.5,216.3,24.46),
      (378,216.4,24.57),(386,216.5,24.57),(396,207,24.59),
      (396.4,181,23.57),(397.2,155,22.44),(402,146,21.01),
      (408,138.5,19.54),(423,122.5,18.54),(437.7,107,18.35),
      (444,109.8,18.29),(451.5,115.6,14.53),(458.3,122.5,9.84),
      (462.8,127.8,6.36),(465.6,131.25,4.88),(471,133.5,4.75)]
# Relative levels from the front and rear views. One drawing storey
# separates the door onto the mat from the sail court. The road passes
# ABOVE that mat. Heights are drawing coordinates, not spot elevations.
THIRD_BASE=35.32
THIRD_LEVEL=THIRD_BASE+5.7*1.17
THIRD_CREST=43.66  # flat stair junction before the high bend
# The rear walk is flush with July First's second-floor landing.
QIYI_BASE=46.8
QIYI_UPPER=QIYI_BASE+6.645
DECEMBER=60.0
UPPER_WIDTH=5.19
UPPER=[(223,136,38.21),(232,138.7,38.31),(263,135.3,40.43),(287,129.75,42.51),
       (291.85,123.97,THIRD_CREST),(296.2,118.78,THIRD_CREST),
       (304.32,106.89,44.51),(308.85,102.18,44.6),(315.7,101.66,44.6),
       # Round the rear wing before the projecting sill begins at x=332.59.
       (323,100.3,43.84),(332.1,98.67,42.293),(355,98.60,38.40),
       (362.2,94.4,37.6),(365,78,35.6),(389,58.6,34.65),
       (405,47,34.11),(425,59,30.55),(440,73,26.46),(446,85,22.64),
       (446,95,20.64),(441.6,102,18.44),(437.7,107,18.35)]
ACTIVITY=[(170,199,22.46),(169.14,202.15,22.44),(167,210,21.14),(152,222.3,19.62),(134,237,17.99)]
# The shoreline road follows way 519262166. The Tian-ti approach branches inland.
CREEK=[(257,364),(278,336),(300,305),(324,298),(335.2,293.2),(345,292),
       (353.5,287.5),(361,280),(365.7,270.7),(369,263),
       (398,240),(416,215),(441,179),(465,142),(472,139),(495,140)]


def ramp_height(x):
    for (a,_,ha),(b,_,hb) in zip(COURT_RAMP,COURT_RAMP[1:]):
        if x<=b:
            return ha+(hb-ha)*(x-a)/(b-a)
    return COURT_RAMP[-1][2]


def _court_grade(m,steps,edge,plate):
    """A paved incline with separate level platforms for the courts and library."""
    granite='#C9B99C'
    # The two sides differ. Retain earth above the library path, but run the
    # planting strip on the opposite side up to the high court wall.
    prev=None
    for x,z,h in COURT_RAMP:
        row=[(x,21.91,z-2.63),(x,h-.12,z-2.63),(x,h-.024,z-2.60),
             (x,h,z),(x,h-.024,z+2.60),(x,h-.18,z+2.68),(x,21.9,z+2.68)]
        if prev:
            for i,c in enumerate(('#AFA48F','#E1D6BF',granite,granite,'#DED2B6','#ADA18C')):
                m.quad(prev[i],prev[i+1],row[i+1],row[i],c)
            for side in (2,4):
                if x<=348.4 and not(side==2 and x==300):
                    m.beam(prev[side],row[side],.092,'#F3E9D4',4)
            if x<=346:
                # Spaced paving cuts subtly reveal the direction of descent.
                n=max(1,round((x-prev[3][0])/3.9))
                for k in range(n):
                    t=k/n
                    u,y,w=(v+(q-v)*t for v,q in zip(prev[3],row[3]))
                    for sign in (-1,1):
                        m.quad((u,y+.014,w),(u+.052,y+.014,w),
                               (u+.052,y-.01,w+sign*2.54),(u,y-.01,w+sign*2.54),'#B6A98F')
        prev=row
    # The centreline leaves the library approach on the lower level.
    # A short flight at the western fork follows OSM way 527044150.
    # A triangular infill at the inside corner and a broad, level landing
    # keep the full stair width on the shelf, clear of the main path wall.
    plate([(268.05,193.10),(266.64,190.65),(268.04,190.36)],
          24.515,21.95,granite,'#AFA48F',shade_edges=0)
    plate([(268.38,195.38),(271.68,195.35),(271.56,195.94),
           (270.42,198.75),(268.26,198.26)],
          24.84,21.85,granite,'#AE9F8D',shade_edges=0)
    plate([(275.43,200.87),(276.66,197.66),(278.4,197.56),(278.65,200.79)],
          22.52,21.85,'#D4C7AC','#B7AE9F',shade_edges=0)
    edge((268.39,24.84,195.77),(268.37,24.84,198.24),1.25,'#57766C')
    edge((268.37,24.84,198.24),(270.45,24.84,198.62),1.25,'#57766C')
    steps(276.3,199.3,22.52,270.95,197.22,24.8,3.16)
    # Tie the low walk to the outside of the first step.
    lane(m,[(277.85,198.56,22.51),(276.3,199.3,22.52)],3.16,base=21.73,curb=False)
    # Ramp down the gap between the two games terraces. The bench by the
    # corner is seated on the high landing rather than buried inside it.
    lane(m,AISLE,3.3,base=21.76,side=.55,curb=False)
    m.box(295.2,24.4,190.39,5.79,4.9,2.38,'#A89D87')
    m.box(295.2,26.8,190.39,5.88,.19,2.41,'#D7C9AE')
    # Low stone mowing strips are parallel to the gradient at the retaining
    # wall. A grass shoulder blends the lower edge into the existing paths.
    prev=None
    for x in (301.22,303,311,322,333,342,345.23,346,348.4):
        y=ramp_height(x)
        r=[(x,21.91,189.45),(x,y-.27,189.49),(x,y-.16,191.16),
           (x,y-.10,191.27),(x,y-.10,191.52),(x,21.91,191.52)]
        if prev:
            for k,c in enumerate(('#9F957F','#80A155','#D1C7AC','#DED2B9','#AAA086')):
                m.quad(prev[k],prev[k+1],r[k+1],r[k],c)
        prev=r
    # Keep the last one or two units above the lower path as a plinth.
    # Start the grass beyond the library fork, out of the narrowest part.
    prev=None
    for x,toe in [(303,197.5),(311,198.68),(316,202.5),(322,206.82),
                  (333,206.82),(342,206.82),(346,206.8),(348.4,202.75)]:
        y=ramp_height(x)
        r=[(x,y-.23,196.54),(x,22.17,toe),(x,21.83,toe)]
        if prev:
            m.quad(prev[0],prev[1],r[1],r[0],'#8CAC5A' if x<322 else '#91B363')
            m.quad(prev[1],prev[2],r[2],r[1],'#AFA58B')
        prev=r
    # Cap the exposed edges of the grassy shoulder.
    for x,z in ((303,197.5),(348.4,202.75)):
        m.tri((x,ramp_height(x)-.23,196.54),(x,21.83,196.54),(x,22.17,z),'#83A153')
    # Restrained tubular rails along the high drop, ending before the junction.
    for (x,z,h),(X,Z,H) in zip(COURT_RAMP[1:7],COURT_RAMP[2:8]):
        edge((x,h,z+2.46),(X,H,Z+2.46),1.16,'#57766C')
    for (x,z,h),(X,Z,H) in zip(COURT_RAMP[:3],COURT_RAMP[1:4]):
        edge((x,h,z-2.46),(X,H,Z-2.46),1.12,'#57766C')


def build(m,plate,way,steps,edge):
    m.group('01 - Terrain')
    # The downhill shoulder under the library; the lower road passes below.
    slope(m,[(275,259,19.07),(289,265,19.09),(305,264,19.08),
             (315,257,19.07),(321,248,19.17),(327,237,20.04),(346,218,21.89)],
            [(281,272,4),(290,276,4),(304,274,4),(318,263,10),
             (334,258,13.68),(341,238,15),(349,224,20.26)])
    slope(m,[(348,265,13.74),(345,254,15.91),(350,240,18.87),
             (355,228,20.57),(356,218,22.03),(379,220,22.1),(396,216,21.93)],
            [(351,273,4.03),(366,256,3.9),(373,249,3.93),
             (382,240,4),(388,235,4),(395,231,4),(402,220,4)])
    slope(m,[(273,126.1,46.8),(243,131.45,46.8),(240,120,46.64),(236,97.2,46.64),(232,88,46.8)],
            [(275,129.6,40.1),(241,134.56,38),(229,122.5,37.77),(225,99.7,37.73),(224,94,37.8)])
    # Shared contour strips below the two upper roads and the three
    # independent flights. Cover the old hollow behind the short wing.
    from third_hill import terrain
    terrain(m,plate)
    # The first hall is on the lower shelf. The adjacent building is
    # higher, but the service lane has to emerge back at the lower road.
    slope(m,[(449,114,14.47),(454,117,12.36),(460,125,7.61),(466,131,4.37)],
            [(453,99,4),(465,103,4),(473,113,4),(481,127,4)])
    slope(m,[(403,176,17.94),(421,167,17.92),(450,140,17.93),(456,131,17.92)],
            [(409,202,3.42),(427,185,3.4),(451,149,3.45),(462,136,3.41)])
    slope(m,[(358,107,31.9),(364,90,31.83),(384,65,31.14),(403,49,29.79)],
            [(361,115,21.91),(372,96,21.94),(393,73,21.88),(418,62,21.78)])
    # Close the wooded return behind the bridge, between the two ends
    # of the previous slope strips, down to the dry back of the street.
    slope(m,[(396,216,21.93),(398.4,211,20.5),(398.5,201,17.97),
             (401,188,17.94),(403,176,17.94)],
            [(402,220,4),(405,215,3.98),(407.5,211.9,4.02),
             (410.3,206,4.03),(409,202,3.42)])
    # Tower-side turn and rear road around the teaching blocks.
    # One strip through the library junction so both kerbs share the
    # same mitre. Asphalt extends beyond the end of the dashed line.
    surfaces=['#E3D6B9']+['#53565B']*5+['#ABA99C']*3
    lane(m,GATE,6.88,surfaces,side=3.26,
         curb_start={(1,3):3.25,(1,5):3.25,(5,3):2.6,(6,3):2.17})
    # The short upper cross-street between the two junctions is already
    # built by model.py. Avoid a second piece of asphalt at the same level.
    # The route begins at the road centre, but only lay new pavement
    # outside the carriageway. A slight overlap closes both acute corners.
    a,b=LIBRARY[:2]
    t=3.27/hypot(b[0]-a[0],b[1]-a[1])
    mouth=tuple(u+(v-u)*t for u,v in zip(a,b))
    lane(m,[mouth]+LIBRARY[1:-3],4.34,'#DED1B7',side=2.1,
         curb_start={(1,3):.2,(1,5):.2})
    lane(m,LIBRARY[-3:],4.34,'#DED1B7',side=2.1)
    lane(m,[(321,248,19.64),(313,252.2,19.58),(304,256,19.51)],4.42,base=15)
    # Low canopy entrance, sloping flank and the landing outside the hall.
    # Only the old road junctions are mapped. Grades are estimates.
    slope(m,[(329.2,238.1,20.11),(334.6,232.8,20.63),(337.2,228.3,20.89),
             (337.72,221,21.32),(336.6,215.45,21.68),(334.62,211.3,22.04),
             (332.15,209.29,22.1)],
            [(343,237,19.73),(346,232.8,20.44),(349,228.3,21.31),
             (350,221,21.75),(351,215.45,22.01),(351,211.3,22.05),
             (351,209.5,22.09)])
    slope(m,[(353,216,22.11),(362,216.1,23.18),(371.5,216.3,24.17)],
            [(355,226,20.5),(363,228,20.33),(376,224,20.74)])
    slope(m,[(353,216,22.1),(362,216.1,23.25),(371.5,216.3,24.19)],
            [(353,207,22),(362,204,22.04),(371.5,204,22.11)])
    slope(m,[(304,256,19.18),(313,252,19.17),(321,248,19.15),(330,251,19.3),(339,254,19.54)],
            [(303,267,14.4),(312,266,13.62),(322,264,13.52),(331,263,14.6),(337,261,16.1)])
    slope(m,[(339,254,19.56),(344,240,20.6),(349,228,21.57),(353,216,22.29)],
            [(343,261,13.6),(362,245,7.1),(369,233,10.7),(368,226,20.31)])
    slope(m,[(321,248,19.25),(328,250,19.44),(338,253,19.5),(344,240,20.26)],
            [(326.5,236.8,20),(331,237,19.9),(339,237,19.75),(342,235,19.91)])
    slope(m,[(355,226,20.5),(363,228,20.33),(376,224,20.74),(386,221,21.37),(398,220,20.71)],
            [(365,240,7.63),(372,239,6.89),(385,232,4.25),(393,228,3.94),(402,221,3.94)])
    # Low parapet around the outside of the rising approach.
    for a,b in [((347.68,20.88,241),(352.54,21.79,229)),
                ((352.54,21.79,229),(356.45,22.65,219.19)),
                ((356.45,22.65,219.19),(362.15,23.37,219.27))]:
        edge(a,b,1.28,'#788680')
    # The laboratory return and the top of the garden stair meet the
    # lower edge of this road. End the curb at the two openings.
    spine=SPINE[len(COURT_RAMP)-1:]
    lane(m,spine,5.22,'#CBBFA7',side=2.62,
         curb_start={(6,3):1.60,(8,3):4.16,(14,3):2.51},
         curb_end={(5,3):1.97,(7,3):2.43,(13,3):1.19})
    _court_grade(m,steps,edge,plate)
    lane(m,QIYI,4.83,'#CDBE9F',base=16)
    lane(m,HALL[:-1],5.48,'#ABA99C',side=2.21,
         curb_start={(6,5):5.15,(8,3):2.26,(10,3):2.11,(12,3):4.82},
         curb_end={(7,3):2.26,(9,3):2.12,(11,3):3.2})
    # Stop the side rails and ease the grade before entering the bend.
    for side in (-1,1):
        last=None
        for x,y,z,nx,nz in cross_sections(HALL[:-1])[12:17]:
            a=(x+side*2.62*nx,y,z+side*2.62*nz)
            if last:
                edge(last,a,1.24,'#63736A')
            last=a
    from east_bend import junctions
    from trackside import street_sections
    import upstream
    junctions(m,street_sections(upstream.ROAD))
    lane(m,ACTIVITY[1:],3.52,'#DACEB2',side=1.94,
         curb_start={(2,5):3.65},curb_end={(1,5):1.82})
    # The upper end also meets the spine at a bend.
    _join_mitre(m,ACTIVITY[:0:-1],3.52,5,3.78,spine,-2.61,(1.97,1.60))
    # Both low paths used to end on top of a sloping strip. Trim them
    # before the turn and share both sides of the main road's mitre.
    _side_turn(m,[(117.3,194.9,18.24),(126,192.4,19.05),(130.3,191.91,19.56)],
               3.7,7,14,spine,-2.61,(2.43,4.16))
    _side_turn(m,[(148,208.4,18.18),(154,209.3,19.13),(160.3,209.22,20.34)],
               3.7,2,4.1,ACTIVITY,1.76,(1.82,3.65))
    lane(m,[(352,194,22.57),(352.55,175,22.41)],
         7.6,'#E2D5BA',base=19)
    _hall_turn(m,[(381.52,147.45,22.40),(385,147.5,22.38),(388,149,22.4),
                  (391.56,151.14,22.416)],4.12,7,11.9)
    # Side path to the upper dining hall (527044176, 579250234).
    lane(m,[(388,149,22.4),(388.9,131,22.41),(389,111,22.48),
            (397.1,111.4,22.48),(408.1,99.9,22.47)],3.9,base=15)
    # The stair descends diagonally to a fork between the dining halls.
    # Ways 527767736/738. Landings, clearances and tread count are inferred.
    lane(m,[(388.76,134.3,22.44),(392.3,137.9,22.46)],3.55,base=17.85)
    with m.at(392.6,20.12,137.61,-.774):
        m.box(0,0,0,3.85,4.64,2.14,'#DACDB6')
    with m.at(400.12,18.72,130.27,-.774):
        m.box(0,0,0,3.89,1.84,2.45,'#D2C3A9')
    with m.at(396.265,18.72,134.03,-.798):
        m.box(0,0,0,3.70,1.80,8.54,'#A79C8D')
    steps(399.31,131.06,19.65,393.22,137,22.42,3.74)
    _hall_turn(m,[(409.4,120.8,19.44),(401,129.4,19.65),
                  (403.32,132.416,19.62)],3.89,9,17.5)
    # North walk from the rear school lane up to the pavilion path
    # (527044171/172). Leave the road below the first riser.
    from third_hill import walks
    walks(m,steps,edge)
    lane(m,[(223,136,38.25),(227,135.8,38.27),(227.4,143.6,38.26)],4.9,base=21.4)
    steps(228,154.24,27.56,227.4,143.6,38.21,6.6,risers=21)
    steps(227,162.4,22.49,228,157.78,27.53,5.5)
    # Lower apron spans the angled first riser and the two side paths.
    plate([(224.26,161.71),(229.75,162.9),(229.65,163.63),(224.26,163.36)],
          22.491,22.13,'#DDCFB3','#AE9F8C',shade_edges=0)
    # The cross-walk starts at x=227. Fill the entire turn between
    # the oblique 5.5-wide lower stair and the wider flight above it.
    # Recess the shared edge slightly below the last tread at h=27.57.
    plate([(224.63,154.37),(231.32,153.99),(231.05,157.87),
           (230.66,158.42),(225.24,157.24),(224.63,156.89)],
          27.56,22.13,'#DED0B3','#AE9F8C',shade_edges=0)
    edge((225.56,27.56,157.25),(225.04,28.06,154.42),1.5)
    edge((230.42,27.56,158.31),(230.62,27.58,157.72),1.5)
    lane(m,[(227,162.4,22.46),(225.6,187,22.48),(225.7,206,22.48),(226,222,22.6)],
         3.07,base=17.9)
    lane(m,[(227,156,27.6),(242,155.5,27.56),(282,154,27.58),
            (291.8,144,28.71),(297.06,144.83,29.51),(300.4,145.35,29.59)],
         3.71,base=21.9,curb_start={(1,3):4.26,(1,5):3.61})
    m.box(299.1,22.16,163.6,4.66,.47,2.03,'#DBCBB2')
    # The two lower pitches stop short of the high cross walk. Its court
    # face is a planted masonry retaining wall in the festival photographs.
    lane(m,[(226.93,163.9,22.46),(229.56,164.07,22.45),(231.5,163.75,22.44),(244,161.9,22.42),(282,160.6,22.43),
            (292,161,22.42),(295,163.84,22.42),(299.1,164.16,22.40)],3.26,'#D3BFA6',base=21.8,side=.55)
    with m.at(256.35,22.05,157.12,.036):
        m.box(0,2.7,0,52.05,5.4,1.78,'#A19784')
        m.box(0,5.57,0,52.16,.34,1.98,'#DACEB7')
        rng=Random(414)
        for j in range(6):
            for k in range(24):
                x=-26+k*2.28-1.14*(j%2)
                left,right=max(x,-26),min(x+2.28,26)
                if right-left>.1:
                    m.box((left+right)/2,.49+j*.89,.903,right-left-.037,.845,.092,
                          rng.choice(('#B9B09B','#C5B99E','#C3B69E','#CDC1A9')))
        for h in (6.25,6.97):
            m.box(0,h,-.55,52.06,.077,.082,'#3C6556')
        for i in range(19):
            m.box(-25.96+i*2.88,6.35,-.55,.116,1.38,.135,'#476555')
    _hall_road(m,edge)


def _hall_turn(m,branch,width,index,base):
    _side_turn(m,branch,width,index,base,HALL,-2.74,(width/2,width/2))


def _side_turn(m,branch,width,index,base,main,side,opening):
    """Fit a branch to a sloping bend. The signed distance selects the
    near edge. The lengths before and after the mitre match the curb gaps.
    """
    lane(m,branch,width,base=base,side=.92)
    _join_mitre(m,branch,width,index,base,main,side,opening)


def _join_mitre(m,branch,width,index,base,main,side,opening):
    x,y,z,nx,nz=cross_sections(branch)[-1]
    half=width/2
    start=[(x+nx*d,y-(.025 if d else 0),z+nz*d) for d in (half,0,-half)]
    a,b,c=[(x+side*nx,y-.025,z+side*nz)
           for x,y,z,nx,nz in cross_sections(main)[index-1:index+2]]
    def corner(v,length):
        scale=length/hypot(v[0]-b[0],v[2]-b[2])
        return tuple(p+(q-p)*scale for p,q in zip(b,v))
    end=(corner(a,opening[0]),b,corner(c,opening[1]))
    if side>0:
        end=end[::-1]
    for i in (0,1):
        m.quad(start[i],start[i+1],end[i+1],end[i],'#D1C4AB')
    for i in (0,2):
        p,q=start[i],end[i]
        m.quad(p,q,(q[0],base,q[2]),(p[0],base,p[2]),'#AAA18B')
        m.beam(p,q,.084,'#EBE1CA',4)


def _hall_road(m,edge):
    """Tie the high bridge into the hall bend, then descend towards dining.

    The 2025 aerial resolves the roofs, but not the grade under the trees.
    Both verges follow the lateral edges of the same mitred cross sections
    as the road. The outer bank falls away to the lower dining terrace.
    """
    # Start on the road edge and end on the exact first cross section
    # of the bridge. Averaged normals here used to leave a triangular gap.
    nodes=cross_sections(HALL)
    def rim(i):
        x,y,z,nx,nz=nodes[i]
        return (x+2.74*nx,y-.025,z+2.74*nz)
    p,q=rim(5),rim(6)
    left=tuple(a+.185*(b-a) for a,b in zip(p,q))
    join=cross_sections([(410.8,204,24.6),(424.55,205.45,24.6)])[0]
    def bridge(d):
        return (join[0]+join[3]*d,join[1],join[2]+join[4]*d)
    shoulder=[(left,(398.52,24.55,209.39)),
              ((402.42,24.59,202.34),(403.51,24.59,207.68)),
              (bridge(-2.53),bridge(2.53))]
    # The fan opens onto both the front apron and the downhill lane.
    middle=(401.61,24.575,205.51)
    fan=(left,p,shoulder[0][1],shoulder[1][1],shoulder[1][0])
    for i,v in enumerate(fan):
        m.tri(middle,fan[i-1],v,'#D3C6AD')
    m.quad(*shoulder[1],*reversed(shoulder[2]),'#D3C6AD')
    # Close the short exposed lip above the adjacent forecourt slab.
    tip=shoulder[0][1]
    m.quad(p,tip,(tip[0],24.36,tip[2]),(p[0],24.36,p[2]),'#BBAE99')
    for side in (0,1):
        for u,v in zip(shoulder,shoulder[1:]):
            a,b=u[side],v[side]
            m.quad(a,b,(b[0],3.26,b[2]),(a[0],3.26,a[2]),'#A59E8C')
        # The new first post sits outside the 5.48-wide road.
        route=[(399.14,24.42,203.13),(402.48,24.58,202.54),bridge(-2.31)] if not side else [
               (398.72,24.54,209.15),(403.48,24.58,207.48),bridge(2.31)]
        for a,b in zip(route,route[1:]):
            edge(a,b,1.31,'#7A807E')
            m.beam(a,b,.119,'#E2D6B9',4)
    # Section at each end, each grade break and each shift in the bank.
    last=None
    for i,t,reach,foot in ((5,.185,4.4,14.1),(5,.43,5.1,15.6),
                           (5,.79,5.36,17.28),(6,0,5.17,17.71),
                           (6,.41,4.51,17.91),(6,.65,2.12,17.94),
                           (6,.88,1.37,17.98),(6,1,1.48,17.94)):
        x,y,z,nx,nz=(a+(b-a)*t for a,b in zip(nodes[i],nodes[i+1]))
        def side_pt(d,h):
            return (x+nx*d,h,z+nz*d)
        # From the hall plinth across the planted bed to the inner kerb.
        # The two outer lips on the downhill side hold the graded bank.
        if last is None:
            m.quad((391.24,24.02,207.58),(393.30,24.43,205.78),
                   side_pt(-2.73,y-.15),(391.23,y-.21,z),'#809354')
        row=[(391.23,y-.21,z),side_pt(-2.73,y-.15),side_pt(2.73,y-.15),
             side_pt(3.05,y-.16),side_pt(3.57,y-.36),
             side_pt(3.71+reach*.24,y-1.24),side_pt(2.82+reach,foot)]
        if last:
            for j,colour in ((0,'#809354'),(2,'#CEBFA7'),(3,'#97AA62'),
                             (4,'#829C51'),(5,'#749354')):
                m.quad(last[j],last[j+1],row[j+1],row[j],colour)
            # Small, flush joints interrupt the long ribbon in close view.
            for j in (1,3):
                m.beam(last[j],row[j],.074,'#DCCEB3',4)
        last=row
