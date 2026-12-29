"""Between the May First courts and July First Square, in drawing units."""
from math import atan2, hypot
from relief import lane, slope


def build(m, plate, steps, edge):
    # Set the face just behind the exercise strip. At the far end it has
    # to turn into the Second block without swallowing its lower floors.
    plate([(156,103),(166.2,100),(167,94.6),(224,93.6),(233,87),(242,124),
           (236,135),(224,143.7),(186,145),(162,146.6)],
          37.8,32.84,'#9DAE68','#CFC6AD',shade_edges=0)
    with m.at(156,33,103,-atan2(43.6,6)):
        length=hypot(43.6,6)
        b=m.box
        b(length/2,2.37,.05,length,4.74,.31,'#E6E1D0')
        b(length/2,.34,.2,length,.69,.25,'#BDBBAF')
        b(length/2,4.73,.16,length,.25,.61,'#FFF3D8')
        for i in range(10):
            b((i+.5)*length/10,2.33,.214,.061,3.98,.045,'#C6C3B8')
        edge((.3,4.84,.12),(length-.36,4.84,.12),1.29,'#607871')
        for i in range(11):
            x=1.72+i*3.81
            b(x,5.09,-.93,3.73,.71,1.14,('#59834D','#639053')[i%2])
    # Two routes around the dormitory end. A diagonal view from the
    # lookout should show the full wall, a level court and both ascents.
    plate([(113.9,102.85),(155.96,102.85),(161.94,146.57),(113.9,146.57)],
          33.058,32.87,'#C67C63','#A29985',shade_edges=0)
    lane(m,[(128.6,97.35,33.33),(128.6,101.51,33.33),(144.25,101.51,33.34)],2.31,base=32.8,curb=False)
    steps(144.25,101.51,33.3,156.9,101.51,38.12,2.68,risers=12,skirt=.28)
    lane(m,[(156.9,101.51,38.16),(166.6,101.51,38.16),(171,97.4,38.18)],
         2.68,base=32.9,curb=False)
    # Fill between the ramp and the stair. The small gaps along the
    # edge are below the step nosings so the treads stay completely flat.
    slope(m,[(129,99.9,33.19),(144.25,99.9,35.13),(156.9,99.9,36.79),(166,99.9,37.95)],
            [(129,100.51,33),(144.25,100.51,33.13),(156.9,100.51,37.68),(166,100.51,37.69)])
    slope(m,[(129,94.81,33.17),(147,94.81,35.51),(166,94.81,37.97)],
            [(129,92,34.8),(147,93,40.8),(166,93,41.8)])
