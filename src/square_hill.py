"""Between the May First courts and July First Square, in drawing units."""
from math import atan2, hypot
from relief import lane, slope


def _may_apron(m, plate):
    """Wrap the two porches in a rounded bed, with a short spur to the courts."""
    # The two open sections of coping are the feet of the portico steps.
    # Keep the road inside the existing bend; the reds stop at the court.
    west=[(93.81,108.31),(93.88,109.84),(94.28,111.64),(95.19,113.1),
          (96.61,114.26),(98.59,115.18),(101.37,115.97)]
    east=[(105.94,116.13),(108.24,116.1),(110.41,115.83),(111.91,115.21),
          (112.96,114.31),(113.47,112.99),(113.49,111.47)]
    plate([(93.51,102.84),*west,*east,(113.73,101.87),(112,100),(96.3,100)],
          33.317,32.93,'#A66353','#9D8C74',shade_edges=0)
    plate([(92.16,106.41),(95.45,106.42),(96,109.12),(102,113.2),
           (111.88,113.58),(113.55,108.7),(114.08,111.27),(114.21,121.84),
           (111.69,122.12),(110.24,122.96),(109.25,124.23),(108.59,126.73),
           (106.48,127.16),(105.53,121.11),(90.89,121.07)],
          33.293,32.89,'#BBB7AB','#958F7C',shade_edges=0)
    for contour,pocket in (
            (west,[(101.31,112.64),(95.76,112.63),(95.97,108.56)]),
            (east,[(112.06,111.49),(112.01,113),(106.02,113.01)])):
        # Low planted pockets sit behind a red brick margin and white lip.
        strip=[(x+.23*(104-x)/8,z-.37*(z-106)/10) for x,z in contour]
        plate(strip+pocket,33.366,33.17,'#757E49','#91866F',shade_edges=0)
        for (x,z),(X,Z) in zip(contour,contour[1:]):
            with m.at((x+X)/2,33.345,(z+Z)/2,atan2(z-Z,X-x)):
                m.box(0,0,0,hypot(X-x,Z-z)+.06,.223,.195,'#E5E0D2')
    # Twin opal globes at either end of the approach in the lookout view.
    for x,z in ((94.78,112.31),(112.42,114.68)):
        with m.at(x,33.27,z,-.35):
            m.beam((0,0,0),(0,4.22,0),.083,'#535F57',6)
            m.beam((0,0,0),(0,.53,0),.18,'#627264',7,r2=.132)
            for s in (-1,1):
                m.beam((0,3.34,0),(s*.47,3.91,0),.071,'#535F57',6)
                m.beam((s*.47,3.91,0),(s*.47,4.11,0),.073,'#566156',6,r2=.184)
                for h,H,r,R in ((4.07,4.31,.14,.32),(4.31,4.46,.32,.24),(4.46,4.61,.24,.05)):
                    m.beam((s*.47,h,0),(s*.47,H,0),
                           r,'#FAF5DD',8,r2=R)


def _court_wall(m,plate):
    """Court-facing retaining wall and the grey upper walk behind its rail."""
    # The rail and the end of the white wall turn back together. The
    # uphill corner stays clear of the last tread at x=156.9, z=101.51.
    rim=[(157.18,103.08),(156.51,103.19),(155.94,103.48),
         (155.59,104),(155.53,104.56),(161.32,146.6)]
    plate([*rim,(164.21,146.3),(158.69,103.07)],37.943,32.84,
          '#ADAFA8','#DEDCCF',shade_edges=0)
    # Run the stair landing gently down into the walkway past the last post.
    m.quad((157.28,38.13,102.83),(156.39,37.94,103.91),
           (158.51,37.94,103.91),(158.93,38.13,102.83),'#ADAFA8')
    points=[]
    for i,((x,z),(X,Z)) in enumerate(zip(rim,rim[1:])):
        length=hypot(X-x,Z-z)
        with m.at((x+X)/2,33,(z+Z)/2,atan2(z-Z,X-x)):
            b=m.box
            b(0,2.44,.035,length+.054,4.91,.19,'#E9E8DE')
            b(0,.28,.13,length+.06,.56,.18,'#C7C8BA')
            b(0,4.88,.065,length+.106,.215,.398,'#F3F1E7')
            if i==4:
                for k in range(1,10):
                    b((k/10-.5)*length,2.44,.136,.046,4.65,.019,'#D7D7CC')
        count=10 if i==4 else 1
        points.extend((x+(X-x)*k/count,z+(Z-z)*k/count) for k in range(count))
    points.append(rim[-1])
    for i,(x,z) in enumerate(points):
        if i not in (1,3):
            m.box(x,38.62,z,.257,1.38,.257,'#F1EFE4')
            m.box(x,39.325,z,.328,.107,.328,'#FAF7E9')
        if i:
            X,Z=points[i-1]
            for y in (38.44,38.85,39.19):
                m.beam((x,y,z),(X,y,Z),.058,'#627270',5)
    # Low white line on short supports beside the dormitory-side court.
    # The breaks reach both the ramp and the flat foot of the steps.
    for start,end in ((115.6,126.79),(130.51,142.31)):
        m.box((start+end)/2,33.84,103.49,end-start,.193,.612,'#EAE6D7')
        for i in range(5):
            m.box(start+.37+(end-start-.74)*i/4,33.47,103.49,.275,.636,.42,'#DCDCCE')


def build(m, plate, steps, _edge):
    # Set the face just behind the exercise strip. At the far end it has
    # to turn into the Second block without swallowing its lower floors.
    plate([(156,103),(166.2,100),(166.65,89.26),(224,90.43),(233,87),(242,124),
           (236,135),(224,143.7),(186,145),(162,146.6)],
          37.8,32.84,'#9DAE68','#CFC6AD',shade_edges=0)
    _may_apron(m,plate)
    _court_wall(m,plate)
    # Two routes around the dormitory end. A diagonal view from the
    # lookout should show the full wall, a level court and both ascents.
    plate([(113.9,102.85),(155.96,102.85),(161.94,146.57),(113.9,146.57)],
          33.058,32.87,'#C67C63','#A29985',shade_edges=0)
    lane(m,[(128.6,97.35,33.33),(128.6,101.51,33.33),(144.25,101.51,33.34)],2.31,base=32.8,curb=False)
    steps(144.25,101.51,33.3,156.9,101.51,38.12,2.68,risers=12,skirt=.28)
    lane(m,[(156.9,101.51,38.16),(166.6,101.51,38.16),(171,97.4,38.18)],
         2.68,base=32.9,curb=False)
    # A thin masonry return in the changing gap between the carriageway
    # and the stair. The stair overtakes the ramp just before its landing.
    sections=[(129,33.29,33.15),(144.25,35.25,33.15),(152.16,36.29,36.15),
              (156.9,36.9,37.79),(166,38.07,37.82)]
    for (x,h,y),(X,H,Y) in zip(sections,sections[1:]):
        m.quad((x,h,99.95),(X,H,99.95),(X,Y,100.19),(x,y,100.19),'#C3C0B5')
        m.quad((x,h,99.95),(X,H,99.95),(X,H-.07,100.045),(x,h-.07,100.045),'#ECE9DB')
    slope(m,[(129,94.81,33.17),(147,94.81,35.51),(166,94.81,37.97)],
            [(129,92,34.8),(147,93,40.8),(166,93,41.8)])
