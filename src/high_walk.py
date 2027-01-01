"""Level walk from July First's rear doors to the hillside stairs.
Plan coordinates (x,z,height). The panorama locates the branch and
local recollections establish the level connection to the second floor.
"""
from math import atan2, hypot
from relief import DECEMBER, QIYI_UPPER, lane, slope

BRANCH=[(274.52,88.27),(279.2,87.4),(290,86.94),(299.6,84.96),(304.16,84.67)]
FRONT=[(309.6,79.58),(313.4,78.6),(321,79.18),(329.3,80.37),
       (339.8,81.12),(344.1,81.25),(346.6,76.8),(348,61)]
RIM=[(310.8,81.44),(318.8,81.89),(324,82.25),(333,82.78),
     (337,83.02),(346,83.61),(350.45,73.26)]
# One shared break line for the fenced terrace and the bank above the
# level path. A parallel edge here exposed the bottom of the hill.
COURT_LIP=[(284.2,73.8),(291,74.34),(298.95,74.9),(301.64,75.08)]


def grade(m,plate):
    # Close the seam between the dormitory pad, July First and the hill.
    plate([(250,55),(275,44),(281,70),(280,95),(280.5,118),(277,119),
           (271,89),(240,85)],41.88,32.9,'#8AA161','#89905F',shade_edges=0)
    slope(m,[(244,81.4,46.75),(264,78.8,46.75),(273,78,46.8),(278.9,78,46.68)],
            [(249,74,42.12),(258,58,41.73),(269,49,41.72),(280,68,42.1)])
    # Stop both banks at the paving edges, below the rear threshold.
    slope(m,[(275.1,89.36,53.07),(279.1,88.61,53.08),(290.19,88.12,53.09),
             (299.79,86.12,53.12),(302.44,86.17,52.93)],
            [(277.3,100,46.65),(282,103,45.75),(291.1,104,44.76),
             (297.7,99,44.79),(301.87,94.38,48.01)])
    slope(m,[(276.5,76.4,47)]+[(x,z,DECEMBER) for x,z in COURT_LIP],
            [(274.23,87.04,52.99),(279.12,86.19,52.98),(289.88,85.73,52.84),
             (299.37,83.72,52.89),(302.3,83.4,52.91)])
    slope(m,[(350.45,73.26,60),(351.2,68,60),(352,61,60),(353.1,54,60),(355,41,60)],
            [(352.58,79.12,41.91),(357,69.5,40.4),(361.5,62.72,39.35),
             (365.18,57.26,39.02),(370,46,35)])
    # The east stairs descend below a stone retaining wall.
    for a,b in zip(RIM,RIM[1:]):
        x,z=a
        X,Z=b
        length=hypot(X-x,Z-z)
        low=max(42.9,60-(X-310)*.51)
        with m.at(x,DECEMBER,z,atan2(z-Z,X-x)):
            m.box(length/2,(low-60)/2-.35,0,length+.018,60-low+.7,.4,'#ACA28F')
            m.box(length/2,.018,0,length+.02,.24,.59,'#E2D6BB')
            for j in range(1,6):
                m.box(length/2,-j*.83,.204,length,.05,.017,'#999483')
            n=round(length/2.1)
            for k in range(n):
                for j in range(4):
                    m.box((k+.24+.49*(j%2))*length/n,-.42-j*.83,.204,
                          .04,.79,.017,'#968F82')


def _rail(m,a,b,y,light=False):
    x,z=a
    X,Z=b
    span=hypot(X-x,Z-z)
    n=max(1,round(span/2.74))
    steel='#697F7C' if not light else '#B0C2BB'
    with m.at(x,y,z,atan2(z-Z,X-x)):
        for i in range(n+1):
            m.box(span*i/n,.78,0,.119,1.56,.127,steel)
        for h in (.49,.99,1.53):
            m.box(span/2,h,0,span+.04,.091,.094,steel)


def walks(m):
    y=QIYI_UPPER
    lane(m,[(x,z,y) for x,z in BRANCH],2.92,'#D6CCB5',base=45.9,curb=False)
    for sign in (-1,1):
        side=[(x,z+1.38*sign) for x,z in BRANCH[:-1]]+[(302.33,84.79+1.38*sign)]
        for a,b in zip(side,side[1:]):
            _rail(m,a,b,y,True)
            m.beam((a[0],y-.16,a[1]),(b[0],y-.16,b[1]),.193,'#E6D6BD',4)
    # The stair has a break in its west railing beside this stone apron.
    with m.at(303.24,y,84.68,-.07486):
        m.box(0,-.35,0,2.12,.691,3.06,'#D4C7B3')
    lane(m,[(x,z,DECEMBER+.16) for x,z in FRONT],2.65,'#D2C2A5',base=58.9,curb=False)
    lane(m,[(343.17,58.17,60.14),(348,58.68,60.15),(348,61,60.16)],
         3.26,'#D4C6AE',base=59,curb=False)
    for a,b in zip(RIM,RIM[1:]):
        _rail(m,a,b,60.05)
    # White globe shades. The spacing and number are schematic.
    # Keep the globe on its rail post, with the rim clear of the walk.
    for x,z,h0 in [(299.25,86.43,y),(318.8,81.89,60),(337,83.02,60)]:
        top=h0+(.64 if h0==y else 0)
        m.beam((x,h0-.48,z),(x,top+3.09,z),.119,'#596C62',6)
        m.box(x,top+3.06,z,.42,.16,.42,'#43594F')
        for h,k,r,R in [(3.11,3.31,.23,.43),(3.31,3.61,.43,.43),(3.61,3.81,.43,.2)]:
            m.beam((x,top+h,z),(x,top+k,z),r,'#FFF8DB',8,r2=R)
