"""West terrace, staff housing, hills and bay. Illustration in the 2017 page frame.

The 2025 pan separates the staff flats, wooded shoulder and lakeside blocks.
The exact courtyard, bank curvature and level changes are inferred. See docs.
"""
from math import sin, cos, pi, exp, hypot, atan2
from random import Random, random, getstate, setstate, seed

import west_detail


CHALK = '#f4ecdc'
LINTEL = '#e7dcc6'
GLASS = '#3e6571'
TILE = '#c66c47'
SHADOW = '#48616b'


def _facade(m, x, y, z, w, h, color):
    """A recessed strip of glazing on the surface of masonry."""
    m.quad((x-w/2, y, z), (x+w/2, y, z), (x+w/2, y+h, z), (x-w/2, y+h, z), color)


def _residence(m):
    """Folded light roof and open well seen from the hill in February 2025.

    The outside envelope is visible. The seams between the wings and the
    circulation around the well are illustrative, as are all bay counts.
    """
    box=m.box
    rim, shadow, stone='#b46b5e','#4f5057','#e3d5c6'
    h=5.15
    H=h*6
    def wing(width, bays, exposed):
        box(0,H/2,0,width,H,10.8,stone)
        for side in (1,-1):
            with m.at(0,0,0,0 if side>0 else pi):
                # Deep dark openings interleaved with narrow, pale dividers.
                for i in range(6):
                    y=i*h
                    _facade(m,0,y+.42,5.45,width-.51,4.25,shadow)
                    box(0,y+.19,6.02,width+.1,.46,1.88,CHALK)
                    box(0,y+.42,6.95,width+.1,.22,.18,rim)
                    box(0,y+1.11,6.8,width,.97,.16,'#8f7870')
                    box(0,y+1.65,6.8,width,.16,.28,CHALK)
                    if side==1 and exposed:
                        for j in range(bays):
                            x=(j+.5-bays*.5)*width/bays
                            _facade(m,x+.59,y+1.25,5.52,2.08,2.95,'#495e66')
                            _facade(m,x-1.3,y+1.44,5.55,.82,2.84,'#baa599')
                            _facade(m,x,y+1.71,6.83,.18,3.2,LINTEL)
                for j in range(bays+1):
                    x=(j-bays*.5)*width/bays
                    box(x,H/2,6.19,.64,H,1.65,CHALK)
                    box(x,H/2,7.06,.26,H,.15,stone)
                for i in range(6):
                    box(0,i*h+.37,7.15,width+.76,.24,.11,rim)
        for side in (1,-1):
            box(side*width*.5,H/2,0,.61,H,14.04,CHALK)
            for i in range(1,6):
                box(side*width*.5,i*h+.33,0,.75,.23,14.06,rim)
        box(0,H+.16,0,width+1,.49,14.55,CHALK)
        box(0,H+.55,0,width+1.28,.32,14.75,rim)
        box(0,H+.84,0,width+1.42,.3,14.98,CHALK)
        box(0,H+1.04,0,width-.67,.14,12.9,'#c5bab0')
    # Two parallel runs. Offset ends leave the courtyard open on the left.
    with m.at(0,0,15):
        wing(46,9,True)
    with m.at(3.7,0,-15,pi):
        wing(30.8,6,False)
    box(17.27,H/2,0,12.2,H,16.34,CHALK)
    box(17.27,H+.55,0,13.08,.31,16.22,rim)
    box(17.27,H+.84,0,13.33,.29,16.32,CHALK)
    box(17.27,H+1.04,0,11.17,.12,17.17,'#c5bab0')
    for i in range(6):
        box(23.43,i*h+.34,0,.21,.27,16.4,rim)
        box(11.09,i*h+2.6,0,.23,3.15,13.96,GLASS)
        for z in (-4,0,4):
            box(23.41,i*h+2.69,z,.18,2.32,1.57,GLASS)
    # The tall blank shoulder, small rooftop cabin and two projecting posts.
    box(21.68,H*.5+1.28,-13.52,5.19,H+2.56,12.68,CHALK)
    box(21.68,H+2.71,-13.52,5.59,.34,13.23,stone)
    box(13.58,H+2.73,-14.48,10.99,3.38,7.86,CHALK)
    box(13.58,H+4.52,-14.48,11.58,.28,8.52,LINTEL)
    for x in (13.9,16.7):
        box(x,H+6.47,-15.1,.58,3.9,.61,CHALK)
    # Slightly lower projecting end visible against the near tree line.
    with m.at(-25.41,0,14.6), m.scaled(.615,1,1):
        box(0,12.79,0,7.81,25.58,12.25,stone)
        for k in range(5):
            # End wall facing the lake path. Recess the stair lights in a
            # vertical band, leaving the front half of the shoulder solid.
            box(-3.935,k*h+2.69,-2.14,.14,2.79,3.38,GLASS)
            box(-4.02,k*h+2.69,-2.14,.069,2.82,.168,LINTEL)
            box(-4.04,k*h+4.26,-2.14,.53,.19,4.39,CHALK)
            _facade(m,0,k*h+.55,6.18,6.8,3.71,shadow)
            box(0,k*h+1.06,6.65,7.79,1.53,.31,CHALK)
            box(0,k*h+.22,6.32,8,.32,1.17,rim)
        for x in (-3.56,.08,3.56):
            box(x,12.86,6.41,.48,25.72,1.1,CHALK)
        box(0,25.78,0,8.28,.49,14.21,rim)
        box(0,26.22,0,8.47,.44,14.4,CHALK)


def _incline(m, points, width, base, shoulder=1.0, handrail=False, rail_start=0):
    """A continuous walk with mitered corners, narrow stone edges and earth below.

    Stations are (drawing X, drawing Z, walking height). Anchor the sides in
    the lower bench so the slope cannot float between two flat terraces.
    """
    normal=[]
    for (x,z,_),(X,Z,_) in zip(points,points[1:]):
        dist=hypot(X-x,Z-z)
        normal.append(((Z-z)/dist,(x-X)/dist))
    rows=[]
    for i,(x,z,y) in enumerate(points):
        a,b=normal[max(0,i-1)],normal[min(i,len(normal)-1)]
        d=1+a[0]*b[0]+a[1]*b[1]
        nx,nz=(a[0]+b[0])/d,(a[1]+b[1])/d
        w=width/2
        def pt(r,h):
            return x+r*nx,h,z+r*nz
        row=[pt(-w-shoulder,base),pt(-w,y-.22),pt(-w,y),
             pt(-w+.21,y),pt(w-.21,y),pt(w,y),pt(w,y-.22),pt(w+shoulder,base)]
        if rows:
            prev=rows[-1]
            for k,col in enumerate(('#829956','#A79E87','#C8BDA7','#E3D6B9',
                                    '#C8BDA7','#A79E87','#91AD66')):
                m.quad(prev[k],prev[k+1],row[k+1],row[k],col)
            if handrail:
                a,b=prev[1],row[1]
                if i==1 and rail_start:
                    # Do not run the handrail across the adjoining court walk.
                    t=rail_start/hypot(a[0]-b[0],a[2]-b[2])
                    a=tuple(u+t*(v-u) for u,v in zip(a,b))
                for h in (.88,1.64):
                    m.beam((a[0],a[1]+h,a[2]),(b[0],b[1]+h,b[2]),.074,'#667572',5)
                n=max(1,round(hypot(a[0]-b[0],a[2]-b[2])/4))
                for j in range(n+int(i==len(points)-1)):
                    u,v,w=tuple(r+(s-r)*j/n for r,s in zip(a,b))
                    m.box(u,v+.87,w,.16,1.69,.16,'#62736C')
        rows.append(row)
    for row in (rows[0],rows[-1]):
        m.quad(row[0],row[1],row[6],row[7],'#899671')
        m.quad(row[1],row[2],row[5],row[6],'#B9AD97')


def _road_detail(m, road):
    """Lakeside edge and dashed centre stripe, following the road through bends."""
    from relief import cross_sections
    sections = cross_sections([(x,z,4.666) for x,z in road])
    for (x,y,z,nx,nz),(X,Y,Z,NX,NZ) in zip(sections,sections[1:]):
        def point(t,r):
            return (x+t*(X-x)+r*(nx+t*(NX-nx)),y,z+t*(Z-z)+r*(nz+t*(NZ-nz)))
        for side in (-4.75,4.75):
            m.quad(point(0,side-.09),point(0,side+.09),
                   point(1,side+.09),point(1,side-.09),'#D0B373')
        n=max(1,round(hypot(X-x,Z-z)/6))
        for i in range(n):
            a,b=(i+.23)/n,(i+.74)/n
            m.quad(point(a,-.103),point(a,.103),point(b,.103),point(b,-.103),'#DFB664')


def _west_fence(m):
    """Short runs of masonry posts and dark infill visible from the lake road."""
    for (x,z),(X,Z) in [((21,502),(36,502.5)),((36,502.5),(52,495.01)),
                         ((52,495.01),(66.7,485.5)),
                         ((66.7,485.5),(70.2,484.3)),((76.6,482),(90.7,476.6)),
                         ((90.7,476.6),(123.4,459.75))]:
        length=hypot(X-x,Z-z)
        n=max(1,round(length/5.4))
        with m.at(x,11.72,z,atan2(z-Z,X-x)):
            m.box(length/2,-3.633,0,length,7.31,.392,'#ADA88E')
            m.box(length/2,.13,0,length,.35,.57,'#D5CBB7')
            # White tiled plinth over the stone wall in DSC_3455.
            m.box(length/2,.44,0,length,.45,.58,'#E3DECF')
            for k in range(1,5):
                m.box(length/2,-k*1.46,.092,length,.085,.24,'#918A79')
                for j in range(n):
                    m.box((j+.25+.46*(k%2))*length/n,.73-k*1.46,.092,
                          .077,1.41,.24,'#958D79')
            # Close both ends of the stair opening, with no duplicate piers.
            for i in range(n+int(X in (70.2,123.4))):
                x0=i*length/n
                m.box(x0,1.48,0,.58,3.06,.62,'#BEBAA7')
                m.box(x0,3.03,0,.79,.21,.82,'#E1D8C7')
                m.box(x0,2.859,0,.704,.121,.75,'#A4957E')
                # Horizontal stone courses and the pale cap on the street face.
                for h in (.91,1.35,1.79,2.23,2.67):
                    _facade(m,x0,h,.318,.586,.026,'#857A68')
            for h in (.64,2.45):
                m.box(length/2,h,0,length,.105,.15,'#475452')
            for i in range(n*6):
                m.box((i+.5)*length/(n*6),1.52,0,.075,2.32,.086,'#475452')


def _west_footbridge(m, plate):
    """West lake footbridge. OSM 637557557 leads from the public road to
    637557556. The June 2025 view shows a light-coloured crossing, a bend
    and low roofs on the far bank. Width, profile and rails are inferred.
    """
    # Continue the land exactly along the existing water edge. The upper
    # end meets the outer-bank plate in waterfront.py at (286,391).
    plate([(286,391),(234,435),(194,490),(185,498),(181,519),(170,541),
           (144,553),(151,561),(181,557),(198,545),(229,521),(242,485),
           (236,468),(264,444),(292,415)],
          4.37,-2.35,'#89A565','#848470',shade_edges=0)
    # Keep the first section on the grass verge, off the road markings.
    # The model's actual shoreline leaves the two ends over dry ground.
    a,b=(199.44,453.39),(214.60,467.39)
    from relief import lane
    lane(m,[(188.24,446.59,4.588),(*a,4.591)],3.54,'#D4C6AC',
         base=4.02,side=.12,curb=False)
    lane(m,[(*b,4.591),(220.7,473,4.59),(220.1,482.2,4.58),
            (216.7,489.2,4.57),(213.7,496.4,4.56),(207.1,501.2,4.55)],
         [3.58,3.61,3.48,3.28,2.94,2.72],'#D4C6AC',base=4.02,side=.12,curb=False)
    length=hypot(b[0]-a[0],b[1]-a[1])
    with m.at(a[0],4.612,a[1],atan2(a[1]-b[1],b[0]-a[0])):
        # A clear span, capped abutments and a narrow stone walking surface.
        m.box(length/2,-.36,0,length,.47,3.96,'#9B9386')
        m.box(length/2,-.075,0,length+.88,.15,4.08,'#E0D6C0')
        for x in (1.86,length-1.55):
            m.box(x,-1.97,0,3.12,3.17,3.81,'#918C7E')
            m.box(x,-.69,0,3.18,.38,4.03,'#ADAA99')
        for j in range(1,8):
            m.box(j*length/8,.003,0,.046,.021,3.65,'#B6AD9E')
        for side in (-1,1):
            z=side*1.91
            # An opening at the bank lets the waterside footpath join.
            for start,end in ((.09,1.29),(3.83,length-.09)):
                m.box((start+end)/2,.07,z,end-start+.21,.16,.32,'#BEB29D')
                n=max(1,round((end-start)/2.44))
                for k in range(n+1):
                    x=start+(end-start)*k/n
                    m.box(x,.87,z,.237,1.52,.245,'#E6DECA')
                    m.box(x,1.64,z,.31,.115,.32,'#F2E8D4')
                for y in (.57,1.02,1.46):
                    m.box((start+end)/2,y,z,end-start,.094,.12,'#687B77')


def _wooded_roofs(m):
    """Two small roofs behind the upper court, OSM 527201455 / 527201456.

    The 2025 overhead view shows the gap and change of roof colour. Height,
    eaves and openings are illustrative. Neither use nor access is known.
    """
    box=m.box
    for x,z,w,d,level,red in [(74.6,415.3,12.4,10.4,11.85,True),
                              (88.4,407.6,13,10,11.72,False)]:
        with m.at(x,level,z,.58):
            # The wooded bank dips below the old terrace at the north end.
            # Seat both plinths in the slope without flattening the hollow.
            box(0,-1,0,w+.52,2,d+.52,'#998F7C')
            box(0,.11,0,w+.65,.25,d+.65,'#D1C4AA')
            box(0,2.04,0,w,3.72,d,'#D9C9B0' if red else '#D6D3C6')
            for side in (-1,1):
                v=side*d/2
                for u in (-w*.3,0,w*.3):
                    _facade(m,u,1.17,v+side*.04,2.22,1.84,'#475E60')
                    box(u,2.09,v+side*.07,.11,1.89,.12,'#B5B5A2')
                    box(u,1.11,v+side*.1,2.52,.16,.31,LINTEL)
                for t in (-d*.22,d*.22):
                    box(side*w/2,2.31,t,.14,1.45,1.92,'#596E71')
            if red:
                west_detail.tiled(m,w,d,4.03,1.34,'#AB5746')
            else:
                box(0,3.99,0,w+.67,.34,d+.67,'#E4DECE')
                box(0,4.18,0,w-.14,.15,d-.14,'#A6ABA5')
                for side in (-1,1):
                    box(0,4.28,side*d/2,w+.28,.29,.28,'#D3D1C5')
                    box(side*w/2,4.28,0,.28,.29,d-.28,'#D3D1C5')


def _west(m, tree, plate, way, steps):
    """Two shores of the long pond west of the main entrance, in the map frame."""
    m.group('01 - Terrain')
    box=m.box
    # Split way 527201454 at the outside edge of the low bridge. The
    # two visible water levels are separate. Hidden drains are unknown.
    bank=[(60,530),(69,522),(84,507),(105,489),(119,482),(152,469),
          (166,476),(179,476),(201,457),(232,430),(242,403),(271,371),
          (309,317),(336,320),(345,311),(351,305)]
    pool=bank[:-2]+[(337.18,313.02),(360.08,330.02),(351,332),(313,366),(286,391),
               (234,435),(194,490),(185,498),(181,519),(170,541),
               (144,553),(123,558),(103,563),(84,581),(72,601),
               (49,627),(31,614),(45,596),(61,591),(67,559)]
    plate(pool,1.65,-5,'#396F68','#79988A')
    for _ in range(2): random()
    plate(bank+[(304,300),(233,334),(198,330),(144,331),(82,365),
                (32,403),(-7,447),(-14,600)],4.34,-4,'#82A261','#858474')
    # The road follows way 519262166 past the lake. Join CREEK on the
    # waterfront, not at the inland junction beneath the school stairs.
    road=[(11,561),(43,532),(69,507),(93,484),(119,472.5),(145,461),
          (166,452),(184,444),(203,430),(217,417),(229,389),(257,364)]
    way(road,12.75,4.435,'#C0B7A4')
    way(road,10.5,4.532,'#8A9291')
    _road_detail(m,road)
    way([(x-1,z-1) for x,z in bank],1.57,4.48,'#D2C8B3')
    # Leave the service bridge approach open at the top of the west bank.
    fenced = bank[:-2] + [(340.7,315.3)]
    # Break the railing at the west footbridge, keeping the bank intact.
    runs=[fenced[:8]+[(200.09,457.79)],[(204.19,454.22)]+fenced[9:]]
    for run in runs:
        for (x,z),(X,Z) in zip(run,run[1:]):
            for y in (4.81,5.65):
                m.beam((x-.61,y,z-.64),(X-.61,y,Z-.64),.102,
                       '#475758' if x<180 else '#D3C9B6',4)
            for t in (0,.2,.4,.6,.8):
                box(x+t*(X-x)-.61,5.06,z+t*(Z-z)-.64,.3,1.56,.3,CHALK)
        x,z=run[-1]
        box(x-.61,5.06,z-.64,.3,1.56,.3,CHALK)
    _west_footbridge(m,plate)
    for i in range(30):
        x=91+18*sin(i*2.78)+i*2.24
        z=550-.43*x+17*cos(2.6*i)
        m.tri((x,1.68,z),(x+8,1.68,z-3.3),(x+8,1.68,z-3.8),'#76B4AC')
    # The June 2025 image shows the two arms running towards the water,
    # with a pale return on the uphill side and a gap to the red roofs.
    m.group('14 - West campus / rebuilt dormitory terrace')
    # Chamfer the retaining corner above the low lane. Preserve the original
    # shade draws so this small cut does not move unrelated trees.
    plate([(9,443),(33,416),(63,414),(76,425),(98,430),(121.35,439.34),
           (123.2,443.64),(124,460),(91,477),(67,486),(52,495.4),(36,502.9),(21,502.4),(14,491)],
          11.72,4.2,'#96AF73','#ABA08D',shade_edges=11)
    with m.at(46,11.72,462,pi/2+.31):
        box(0,.11,0,53,.23,46,'#CEC4B1')
        with m.scaled(.81,.91,.82):
            _residence(m)
            west_detail.court(m)
        west_detail.lakeside_return(m)
    west_detail.court_walk(way)
    west_detail.older_blocks(m)
    # Attached small school footprint 593730820, sharing an edge with
    # the older hall. Contemporary height and use are unconfirmed.
    with m.at(87.5,11.72,456.35,.43):
        box(0,3.67,0,9.59,7.36,9.12,'#E9DFC8')
        box(0,7.5,0,10.17,.38,9.71,'#A7664F')
        for side in (-1,1):
            for h in (2.23,5.69):
                box(4.81*side,h,0,.14,1.88,7.51,'#54777B')
                box(0,h,4.57*side,7.86,1.88,.14,'#54777B')
    # A raised pedestrian court (527044127) sits between the old and
    # new blocks. Descend outside its retaining line to the lake road.
    way([(72.3,481),(72,468),(70,455),(75,448),(82,436)],4.24,11.86)
    # The short return reaches the older block's apron. Its exact route
    # beside the facade is inferred, and no doorway position is assumed.
    way([(82,436),(88,448),(87,449.64)],3.53,11.89)
    with m.at(87.5,11.72,456.35,.43):
        box(1.49,.11,-5.53,6.4,.24,2.03,'#CEC4B1')
    way([(75,448),(66,446),(64,453)],3.12,11.88)
    # Square the landing to the treads. The foot should meet the kerb,
    # and the full width of the top step must have a supporting platform.
    with m.at(73.8,4.26,484.15,-.80):
        box(-1.63,3.84,0,3.28,7.68,4.52,'#B6AE9A')
        box(-1.63,7.61,0,3.32,.18,4.52,'#DDD1B9')
    with m.at(78.92,4.33,489.4,-.80):
        box(.93,.115,0,1.98,.32,4.52,'#D4CAB6')
    steps(78.92,489.4,4.60,73.8,484.15,11.88,4.2)
    _west_fence(m)
    # Follow 527044163 and 527044161 up the actual shoulder. The route
    # is mapped as a footway, not one long staircase. Heights are inferred.
    plate([(61,422),(93,402),(103,381),(111,348),(110,317),(141,304),
           (171,327),(145,372),(133,399),(98,432),(76,443)],
          11.54,3.7,'#84A161','#907F6A')
    _incline(m,[(82,436,11.98),(89,432,12.12),(109,407,13.54),
                (120,381,14.95),(131,355,16.48),(148,340,17.13),
                (155,334,17.31)],4.25,11.36,6.3,True,rail_start=2.45)
    m.group('17 - Surrounding buildings')
    _wooded_roofs(m)
    # Low, broken red roofs on the water side. Their function is unknown.
    def roof(x,z,width,depth,n,ang,*,tile=None,y=4.34):
        with m.at(x,y,z,ang):
            top=4.13*n
            box(0,top/2,0,width,top,depth,'#dcc5aa')
            for k in range(n):
                _facade(m,0,4.13*k+.76,depth/2+.04,width-1.42,2.65,'#54636a')
                box(0,4.13*k+.17,depth/2,width+.62,.35,1.51,CHALK)
                _facade(m,0,4.13*k+.87,-depth/2-.05,width-1.57,2.24,GLASS)
                for s in (-1,1):
                    box(s*width/2,k*4.13+2.1,0,.18,2.25,depth*.64,GLASS)
                    box(s*(width/2+.13),k*4.13+2.1,0,.22,2.31,1.22,LINTEL)
            for k in range(7):
                box((k-3)*(width-.62)/6,top/2,depth/2+.16,.47,top,.78,CHALK)
            a,b=width*.5+.61,depth*.5+.61
            x1,x2=-a+b*.75,a-b*.75
            box(0,top,0,a*2,.45,b*2,CHALK)
            for s in (-1,1):
                m.quad((-a,top+.25,b*s),(a,top+.25,b*s),
                       (x2,top+2.48,0),(x1,top+2.48,0),tile or '#c55a42')
                m.tri((a*s,top+.25,-b),(a*s,top+.25,b),(x2*s,top+2.48,0),tile or '#ad4937')
            box(0,top+2.47,0,2*x2,.3,.36,tile or '#d06b50')
    roof(130,427,15,10,2,.68)
    roof(155,405,16,10,2,.44)
    roof(178,393,15,10,2,.62)
    roof(180,408,15,11,3,.72)
    roof(208,392,10,16,2,.56)
    roof(175,352,14,11,2,.71)
    # A cluster of low roofs across the water, outside school grounds.
    roof(206.4,491.6,10.76,8.58,2,.86,tile='#A19381',y=4.37)
    roof(194.9,510.3,13.76,10.78,2,.47,tile='#C28362',y=4.37)
    roof(185.3,531.2,15.32,9.45,1,.41,tile='#9D654D',y=4.37)
    roof(222.2,505.1,13.81,10.37,1,.76,tile='#8E8070',y=4.37)
    # The path passes between the older red block and the retaining wall.
    m.group('01 - Terrain')
    way([(139,463),(127.4,449),(124.9,441),(117,430),(127,417),(141,405),
         (157,393),(170,381),(187,379),(202,358),(225,348),(238,341)],3.13,4.51)
    way([(187,379),(196,403),(209,424)],3.77,4.50)
    m.group('13 - Green terraces')
    # Vary the foot of the wooded bank while preserving the contour at
    # the path. These triangles join the upper bench to the lower lawn.
    rim=[(98,432,103,434),(133,399,136,401),(145,372,153,377),
         (171,327,179,333)]
    for a,b in zip(rim,rim[1:]):
        x,z,u,v=a
        X,Z,U,V=b
        m.quad((x,11.54,z),(X,11.54,Z),(U,4.28,V),(u,4.28,v),'#719451')
    # West shoulder between the raised staff quarters and the bay-side road.
    # Its two levels leave a low skyline in the paired platform view.
    # Continue the substrate under the dormitory bench. The previous two
    # outlines left a triangular hole at the staff court and a long slot
    # beside the hill walk. Preserve the original ten edge colour draws.
    plate([(-89,242),(-29,222),(46,224),(81,259),(79,319),(114,323),
           (115,351),(104,391),(94,405),(81,414),(59,423),(29,426),
           (-62,385),(-89,320)],10.1,-3,'#6C945A','#797E62',shade_edges=10)
    plate([(-45,245),(19,226),(59,249),(66,314),(102,349),(69,394),
           (15,404),(-31,367),(-65,294)],17.34,10,'#6B9357','#697E5C')
    # Cross sections through the wooded shoulder. The high edge disappears
    # into the ridge, the foot into the 11.54 bench beneath the ramp. Leave
    # a shallow hollow before the old dormitory court. Heights are inferred.
    sections=[
        (329, (79,17.25),(94,17.01),(112,16.98),(133,16.95),(155,11.42)),
        (334, (85,17.26),(98,16.85),(112,16.94),(134,16.86),(150,11.44)),
        (339, (90,17.26),(102,16.38),(115,15.52),(132,14.91),(145,11.42)),
        (344, (95,17.26),(103,15.86),(114,13.97),(128,12.66),(139,11.46)),
        (349, (101,17.28),(106,14.73),(112,12.75),(122,11.94),(134,11.43)),
        (356, (96,17.25),(100,15.71),(106,12.51),(112,11.73),(121,11.45)),
        (366, (88,17.24),(94,14.90),(100,11.97),(107,11.59),(115,11.41)),
        (377, (80,17.25),(86,14.79),(94,11.86),(101,11.69),(110,11.42)),
        (389, (71,17.26),(79,14.34),(86,11.72),(95,11.62),(104,11.46)),
        (394, (68,17.24),(76,13.87),(85,11.62),(92,11.56),(102,11.42)),
        (401, (63,10.05),(72,10.85),(80,11.33),(89,11.57),(97,11.47)),
        (409, (57,10.04),(65,10.41),(74,10.94),(82,11.57),(88,11.46)),
        (420, (54,10.03),(57,10.04),(60,10.05),(63,10.08),(67,11.36))]
    tones=('#6F9455','#7F9F58','#86A35D','#7A9D5C')
    for a,b in zip(sections,sections[1:]):
        u=[(x,y,a[0]) for x,y in a[1:]]
        v=[(x,y,b[0]) for x,y in b[1:]]
        for j,colour in enumerate(tones):
            m.quad(u[j],v[j],v[j+1],u[j+1],colour)
    for x,z,y,h in [(24,489,11.72,10),(17,475,11.72,10),(81,474,11.72,9),
                    (12,455,11.72,18),(73,439,11.72,10),(22,434,11.72,10),
                    (80,465,11.72,7),(93.65,445.13,11.72,10),(149.86,452.38,4.34,9),
                    (184.3,435.1,4.34,15),(138,420,4.34,9),(188,399,4.34,9),
                    (220,429,4.34,11),(239,397,4.34,12),(225,369,4.34,13),
                    (262,375,4.34,10),(268,334,4.34,13),(99,396,11.54,17),
                    (155,387,4.34,15),(171,360,4.34,16),(215,366,4.34,18),
                    (230,359,4.34,11),(127,393,11.54,14),(144,363,11.54,14),
                    (196,417,4.34,12),(174.03,441.18,4.34,11.2),(90.12,438,11.72,7)]:
        tree(x,y,z,h)
    # A belt of trees separates the two courtyards in the 2025 pan.
    # Isolate the extra canopy geometry from other seeded scenery.
    state=getstate()
    try:
        seed(612)
        # Trees line both banks, with one opening at each end of the walk.
        for x,z,h in [(220,463,10),(226.7,471,13),(214.5,475.2,9),
                      (211,482.7,9.5),(229,482,14),(228.2,510.1,13),
                      (204.7,522.6,15),(186.2,519.1,10.7),(175,540,9),
                      (181.3,546.4,12.5),(235,454.1,12.4),(237,441.3,14),
                      (191.1,500.8,9.7),(196.7,496.1,8.4),(192.8,521,11.4),
                      (219.0,464.1,7.2),(223.2,458.6,8.7),(234.4,479.1,14),
                      (223.4,493.7,12.4),(231.8,496.8,14),(210.4,511.3,11.3),
                      (233.8,446.7,11.6),(241.2,440.1,15.3),(249.2,434.6,14.3)]:
            tree(x,4.37,z,h)
        seed(1761)
        for x,z,y,h in [
            (96,412,11.54,16),(86,419,11.54,18),(103,388,11.54,15),
            (113,377,11.54,15),(110,363,11.54,16),(120.4,356,11.54,18),
            (131,344,12.28,15),(147,352,11.54,16),(133,386,11.54,17),
            (121,402,11.54,13),(109,422,11.54,12),(118,410,11.54,12),
            (107,401,11.54,11),(116,370,11.54,13),(141,360,11.54,16),
            (90,419,11.54,13),(93,376,11.96,20),(86,356,17.34,18),
            (182,311,17.04,12),(184,320,4,19),(194,314,4,16),
            (206,312,4,17),(198,320,4,13),(178,324,4,20),
            (164,333,11.54,12),(187,337,4.34,12),(168,345,4.34,13),
            (242,363,4.34,16),(255,350,4.34,11),(261,339,4.34,13),
            (279,350,4.34,14),(270,330,4.34,11),(286,339,4.34,13),
            (296,326,4.34,9),(278,322,4.34,9),(266,332,4.34,11),
            (252,342,4.34,10),(234,371,4.34,9),(240,394,4.34,8),
            (213,441,4.34,10),(191.1,455.9,4.34,12),(177,460,4.34,10),
            (165,467,4.34,9),(145,471,4.34,8),(156,466,4.34,9),
            (46,514,4.34,13),(33,526,4.34,9),(27,523,4.34,14),
            (19,528,4.34,13),(17,540,4.34,15),(11,535,4.34,14),
            (6,552,4.34,11),(15,511,4.34,19),(30,509,4.34,15),
            (52,534,4.34,14),(64,522,4.34,16),(77,510,4.34,14),
            (90,498,4.34,15),(101,488,4.34,13),(118,480,4.34,12),
            (132,474,4.34,15),
            (107.5,260.18,17.04,9.4),(122.4,264.22,17.04,9.7),
            (118.89,269.42,17.04,6.8),(92,309,17.04,12.7),(95,316,17.04,17.3),
            (131.06,312.09,17.04,8.6),(131,320,17.04,11.7),
            (122,328.65,17.04,12.1),(153.2,311.24,17.04,9.8),
            (22,479,11.72,12),(22.1,470.9,11.72,9.7),(20.81,463,11.72,13),
            (29.17,497.4,11.72,9.9),(19.72,485.2,11.72,10.7),
            (66.26,466.5,11.72,6.1),(80.32,458.41,11.72,8.1)]:
            tree(x,y,z,h)
    finally:
        setstate(state)


def _quarters(m,block,way,plate,steps,letters,palm):
    """Staff housing, old two-storey colonnade, and the activity centre."""
    box=m.box
    m.group('19 - Staff housing / curved gallery')
    # Carry the lower lawn under both sides of the fork behind the
    # Kelun forecourt. Stop at the older cut slope on the west side.
    plate([(73,251),(136,223),(151.1,219),(151,210),(145.75,195),
           (169.75,199),(186.7,206.25),(203,238),(213.6,302),(158,336),
           (75,330)],17.04,1,'#90AE69','#90866F',shade_edges=9)
    # Splayed shoulders descend from the upper road. Bury each end in
    # the road fill or the lawn without changing the descending lane.
    bank=[((147.9,19.64,195.2),(149.5,16.98,207.26)),
          ((156.8,20.41,197.49),(155.65,17.68,208.61)),
          ((165.4,21.1,199.5),(164.98,18.94,209.36)),
          ((170.3,21.4,200.85),(169.4,16.98,210.3)),
          ((177.1,21.38,203.79),(174.62,16.98,209.73)),
          ((184.1,21.3,206.46),(180.93,16.98,210.64))]
    for i,((a,b),(c,d)) in enumerate(zip(bank,bank[1:])):
        m.quad(a,b,d,c,('#86A461','#809D5C','#8DA866')[i%3])
    # Mapped footways 527044159/161 run round the projecting staff flats.
    # The service road is below these terraces, near the tunnel mouth.
    steps(124,239,17.23,134,237,17.99,3.5,False)
    way([(124,239),(121,257),(139,276),(161,309),(157,324),(155,334)],3.52,17.21)
    way([(121,257),(105,253),(97,259),(85,256),(78,280),(78.2,286.93),(85.5,301.4),
         (85,317),(90,324)],3.52,17.23)
    # Continue the loop around the old colonnade to the student centre
    # (527767763). Keep the short side leg clear of the entrance apron.
    # Run the return parallel to the arcade, outside both stone steps.
    way([(195,249),(165,258),(176,296),(203.4,288.6),(204.12,285.6),(195,249)],3.38,17.25)
    way([(165,258),(168.5,251.6)],3.7,17.22)
    way([(203.4,288.6),(203.28,291.35),(211,298)],3.42,17.23)
    # East side of the U-shaped route (527767765) joins the foot of
    # the main climb, not an unsupported ribbon above the entrance.
    way([(157,324),(180,303),(211,298)],3.56,17.24)
    steps(229,292,4.29,222,294.26,10.29,3.7)
    with m.at(221.1,4.0,294.55,.31):
        box(0,3.12,0,2,6.34,3.79,'#BEAF92')
    with m.at(216.85,4,295.92,.31):
        box(0,3.10,0,7.21,6.3,3.65,'#A5A086')
    with m.at(212.57,4,297.27,.31):
        box(-.235,6.63,0,2.44,13.30,3.79,'#9F977E')
    steps(220.2,294.84,10.29,213.5,297,17.29,3.7)
    # The double arcade is visible in the older named photograph. The
    # rear, hipped roof, and window count are simplified study geometry.
    m.group('27 - September Third building')
    with m.at(186.5,17.04,274,pi/2+.255):
        box(0,.19,0,29.9,.44,22.8,'#CFC6B5')
        box(0,6.06,-1.32,28.43,11.52,17.06,'#F1E9D5')
        for level in (0,1):
            y=.45+level*5.67
            box(0,y+.09,8.85,29.64,.36,4.27,LINTEL)
            for i in range(6):
                u=(i-2.5)*4.64
                box(u,y+2.47,7.21,2.16,3.71,.24,'#71878A')
                box(u,y+2.56,-9.91,2.7,3.39,.28,'#637979')
                if level: box(u,y+.91,10.68,4.57,1.49,.47,CHALK)
            for i in range(7):
                x=(i-3)*4.66
                box(x,y+2.88,10.74,.82,5.81,.91,'#F7F2E5')
                for h in (.63,5.3):box(x,y+h,10.74,.96,.63,1.03,CHALK)
                for dx in (-.18,.18):box(x+dx,y+3.04,11.211,.061,3.57,.037,'#DAD6C9')
        # Two narrow landing steps, recessed reveals, and the incised
        # heads of the piers in the dated school-history photograph.
        for i in range(2):
            box(0,.13+.17*i,12.18-.53*i,30.17,.25,1.27,'#C5C2B4')
        for i in range(7):
            x=(i-3)*4.66
            for y in (3.71,9.38):
                for k in (-1,0,1):
                    box(x+.225*k,y+.67,11.23,.061,1.82,.055,'#A2A79C')
            box(x,.72,10.84,1.08,.52,1.07,'#B0ACA0')
        box(0,11.96,.5,30.68,.61,23.2,CHALK)
        for s in (-1,1):
            for k in range(2):
                for z in (-7,-2.5,2.1,5.15):
                    box(14.22*s,3.22+k*5.71,z,.16,3.5,2.09,GLASS)
            m.quad((-15.36,12.28,.5+11.6*s),(15.36,12.28,.5+11.6*s),
                   (7.6,15.04,.5),(-7.6,15.04,.5),'#818D8C')
            m.tri((s*15.36,12.28,-11.1),(s*15.36,12.28,12.1),(s*7.6,15.04,.5),'#707D7F')
    # 527044116: stepped U. The left return stops before the footpath,
    # and the opposite one continues a little farther towards the pavilion.
    m.group('37 - Kelun / former student activity centre')
    with m.at(161,17.04,238,.655):
        block(-8,-3.93,0,34.5,14.98,3,0,'#B88C6F','#F2E8D1',False)
        box(-.43,.1,9.34,18.52,.27,11.66,'#D6CDBE')
        # The high court-facing wing and its arch are now modelled separately.
        x,z,length,width=-17.61,9.38,11.35,15.02
        block(x,z,0,length,width,3,pi/2,'#B88C6F','#F2E8D1',False)
        with m.at(x-(width/2+.1),0,z,-pi/2):
            for k in range(3):
                for j in (-1,0,1):
                    box(length*j/3,2.75+k*5.15,.28,.12,2.87,.46,CHALK)
                    box(length*j/3,2.75+k*5.15,.36,length*.27,.105,.19,CHALK)
                box(0,.28+k*5.15,.18,length,.46,.52,CHALK)
        # Shallow reveals on the gable end of the shorter wing.
        for k in range(3):
            y=2.9+5.15*k
            edge=z+length/2
            for sign in (-1,1):
                bx=x+sign*width*.212
                box(bx,y,edge+.206,1.18,2.44,.138,'#486772')
                box(bx,y+.53,edge+.31,1.19,.095,.105,CHALK)
                box(bx,y-1.25,edge+.30,1.43,.119,.48,LINTEL)
                box(bx,y,edge+.293,.082,2.44,.086,LINTEL)
            box(x,y+1.44,edge+.22,width*.77,.121,.72,CHALK)
            box(x,y+.61,edge+.244,2.93,.11,.061,CHALK)
        # Recessed vertical stair window and sill on the courtyard ends.
        for k in range(3):
            box(x,2.72+5.15*k,z+length/2+.119,2.91,3.42,.18,GLASS)
            box(x,2.72+5.15*k,z+length/2+.21,.16,3.49,.16,CHALK)
            box(x,.96+5.15*k,z+length/2+.17,3.38,.18,.61,LINTEL)
        import kelun
        kelun.build(m,letters,palm)
        # Keep the covered entry inside the court and off the approach.
        for i in range(-2,3):
            box(i*4,1.73,7.46,.42,3.52,.47,CHALK)
        box(0,3.54,5.91,18,.31,4.29,CHALK)
        # The secondary lobby and galleries open onto the lower court.
        box(0,3.69,8.02,18.12,.28,.27,'#B47954')
        box(0,1.79,4.06,7.72,3.16,.20,'#345963')
        for i in range(-3,4):
            box(i*1.25,1.78,4.214,.089,3.25,.079,'#CBD1C6')
        box(0,2.96,4.22,7.68,.11,.064,'#CBD1C6')
        for level in (1,2):
            y=5.15*level
            box(0,y+.16,4.67,19.35,.36,2.21,CHALK)
            box(0,y+1.12,5.69,19.2,1.52,.27,'#E6DEC9')
            box(0,y+1.03,5.846,19.22,.27,.063,'#B98268')
            box(0,y+1.93,5.69,19.32,.13,.4,CHALK)
            for i in range(-2,3):
                box(i*4,y+2.64,5.38,.39,5.12,.38,CHALK)
        for side in (-1,1):
            x=side*7.84
            box(x,.49,11.88,1.54,.67,4.12,'#D7C7B4')
            for k in range(4):
                m.beam((x,.79,10.44+.96*k),(x,1.56,10.44+.96*k),
                       .75,('#698B44','#80A450')[k%2],7,.57)
            for j in range(3):
                box(side*4.49,.255,8.8+2.18*j,.072,.04,2.16,'#AC9881')
    # 527044114: the arc faces the Kelun fork, not the back court.
    m.group('19 - Staff housing / curved gallery')
    import shaotang
    shaotang.build(m,plate,way)


def _landscape(m, blob):
    """Continuous coast with low foreground shoulders and a rising eastern ridge."""
    m.group('15 - Queshi / wooded slopes')
    rng = Random(1877)
    rnd, pick = rng.uniform, rng.choice

    def ease(v):
        t=max(0,min(1,v))
        return t*t*(3-2*t)

    # The school drawing points roughly south along +x and west along +z.
    # A headland projects into the channel beyond the sports hall, with a
    # much longer wooded flank behind the track. Compress both outer shores.
    state=getstate()
    shore=[(-690,1310),(-572,868),(-528,554),(-506,300),(-482,140),
           (-478,-118),(-444,-232),(-376,-329),(-277,-393),(-165,-447),
           (-81,-461),(9,-493),(121,-556),(321,-635),(625,-837),
           (962,-938),(1340,-956),(1620,-1020)]
    def coast(x):
        for (a,b),(c,d) in zip(shore,shore[1:]):
            if x<=c:return b+(x-a)*(d-b)/(c-a)
        return shore[-1][1]
    def setback(x,z):
        gap=1e6
        for (a,b),(c,d) in zip(shore,shore[1:]):
            t=max(0,min(1,((x-a)*(c-a)+(z-b)*(d-b))/((c-a)**2+(d-b)**2)))
            gap=min(gap,hypot(x-a-t*(c-a),z-b-t*(d-b)))
        return gap

    def hill(x,z):
        def peak(px,pz,rx,rz,h):
            return h*exp(-((x-px)/rx)**2-((z-pz)/rz)**2)
        # Clearance against both lobes of the site, including the rotated stadium.
        dist=max(-x+27,z-328,-z+16,x-473,x-z-382)
        u=(x-z-276)*.7071
        track=hypot(u-max(-57,min(57,u)),(x+z-770)*.7071)-78
        west=min(max(-x-90,x-202,193-z,z-493),
                 max(-x-127,x-85,80-z,z-230),
                 max(-x-45,x-96,18-z,z-205),
                 max(-x-9,x-186,448-z,z-623),
                 max(-x+155,x-360,317-z,z-518))
        gap=setback(x,z)
        mask=ease(min(dist,track,west)/92)*ease((gap-51)/117)
        base=(peak(667,-32,260,190,134)+peak(916,210,260,300,118)
              +peak(1140,-240,310,270,104)+peak(394,-141,120,87,63)
              +peak(109,-73,129,95,45)+peak(-209,151,184,93,57)
              +peak(-410,341,224,221,112)+peak(-83,505,125,115,56)
              +peak(560,550,174,135,29)+peak(820,688,302,221,78)
              +peak(263,-304,194,148,82)+peak(6,-238,107,108,42)
              +peak(225,721,245,167,47)+peak(-427,865,307,245,106))
        texture=(.97+.071*cos(x*.062-z*.024)+.081*sin(x*.029+z*.044)
                 +.093*cos(z*.015+x*.034)+.04*sin(z*.091-x*.126))
        height=-.76+mask*(base*texture+5.6)+.26*sin(x*.092)*cos(z*.12)+3.4*(1-ease((gap-61)/92))
        # The stream above the running track lies in a wooded hollow. Leave
        # room for the narrow dam, island and north-bank path in upstream.py.
        edge=max(455-x,x-791,-36-z,z-159)
        return min(height,1.36+ease(edge/126)*212)

    xs=sorted(set([a for a,_ in shore]+[-405,-352,-312,-245,-205,-114]+list(range(-75,786,24))+[810,862,925,1000,1090,1210,1480]))
    zs=[-911,-771,-640,-560,-504,-458,-409,-364,-314,-265,-218,-180,-141,-107,-79,-55]+list(range(-34,515,23))+[561,627,714,809,956,1145,1360]
    boundary=[(x,-1.31,coast(x)) for x in xs]
    row=boundary
    woods=['#608c5f','#669361','#629265','#729a63','#679267','#799e69']
    deep=['#447659','#518360','#4a8059','#5c8a5b','#639267','#538756']
    # Vary the samples as well as the seams to avoid a visible square grid.
    for j,z0 in enumerate(zs):
        nxt=[]
        for i,x0 in enumerate(xs):
            x=x0+(rnd(-6,6) if 0<i<len(xs)-1 else 0)
            z=max(coast(x)+5+j*2,z0+rnd(-6,6))
            if x0<=-444:
                z=coast(x)+6+(1470-coast(x)-6)*j/(len(zs)-1)
            y=hill(x,z)
            nxt.append((x,y,z))
            if not i:
                continue
            a,b,c,d=row[i-1],nxt[i-1],nxt[i],row[i]
            tint=deep if y>42 else woods
            if rng.random()<.5:
                m.tri(a,b,c,pick(tint));m.tri(c,d,a,pick(tint))
            else:
                m.tri(b,c,d,pick(tint));m.tri(d,a,b,pick(tint))
            if -220<x<872 and -157<z<566 and y>3 and rng.random()<.64:
                r=rnd(10,23)
                blob(x,y+1,z,r,r*.79,r*.95,pick(deep+woods),5,.18,.78)
                if rng.random()<.16:
                    blob(x-1,y+6,z-2,9,rnd(8,15),10,pick(['#abac93','#999e8e','#b6b094']),6,.16)
        row=nxt

    # Fill the foreground ridge with broad clumps. Keep a low saddle in
    # front of the running track rather than raising individual high trees.
    for _ in range(119):
        x,z=rnd(-165,758),rnd(511,780)
        r=rnd(15,42)
        if 0<x<206 and z<654: continue
        blob(x,hill(x,z)-4,z,r,r*.69,r*.9,pick(deep+woods),6,.14,.76)
    # Low wooded shoulder along the path to the west. Retain a view
    # of the single court and keep the pond below the foreground ridge.
    for j in range(113):
        x=rnd(-59,81)
        z=rnd(237,400)
        if (x>54 and z<333) or (x>62 and z>365):continue
        r=rnd(9,24)
        y=(13 if x<-32 or z<262 else 19)+max(0,1-hypot(x-4,z-320)/92)*13
        # Leave the mapped path along the staff apartments outside the canopy.
        if 232<z<344:
            x=min(x,73-r*1.16)
        blob(x,y-6,z,r,r*.91,r*.95,pick(woods+deep),7,.18,.72)
    for x,z in [(-74,344),(-28,414),(1,411),(34,403),(67,381),
                (90,358),(200,330),(218,320),(374,399),(532,373),(595,328)]:
        blob(x,hill(x,z)+1,z,17,11,15,pick(woods),6,.12,.8)
    # Alternating canopy clusters behind the low roofs along the far bank.
    # The flat walks above the dam pass under gaps in this wooded shoulder.
    for j in range(220):
        x=rnd(151,414)
        z=rnd(382,560)
        if x+.96*z<707 or (x<320 and z<412) or (x>385 and z<395):
            continue
        # Preserve the spacing of the random draws, but leave the little
        # court at the footbridge clear of the large hillside crowns.
        if 168<x<250 and 466<z<560:
            x=max(x,747-.96*z)
        r=rnd(7,19)
        y=hill(x,z)
        blob(x,y+r*.31,z,r,r*rnd(.64,.94),r*.91,pick(woods+deep),6,.21,.7)
        if j%4==0:
            blob(x+r*.6,y+r*.74,z-2,r*.59,r*.52,r*.61,pick(woods),5,.17,.7)
    m.group('16 - Inner bay / opposite skyline')
    _channel(m,shore,hill)
    setstate(state)


def _channel(m,shore,hill):
    """Distant north shore, arc of the waterfront road and the ferry lane."""
    rng=Random(2042)
    rnd,pick=rng.uniform,rng.choice
    # Near and far contours share a longitudinal parameter. The quay follows
    # the bend while the northern bank smooths out towards the urban skyline.
    def lerp(a,b,t):
        return tuple(u+(v-u)*t for u,v in zip(a,b))
    near=[(x,-1.31,z) for x,z in shore]
    far=[(x-383+168*sin(x*.002),-1.31,z-388+53*cos(z*.004)) for x,z in shore]
    # Move out of the high-curvature bend on the opposite bank.
    for i in range(4,len(far)):
        far[i]=lerp(far[i],(near[i][0]-261,-1.31,near[i][2]-441),.52)
    def offset(line,f):
        def point(i,v):
            x,y,z=v
            a,_,b=line[max(i-1,0)]
            c,_,d=line[min(i+1,len(line)-1)]
            u=hypot(a-c,b-d)
            return x+f*(b-d)/u,y,z+f*(c-a)/u
        return [point(i,v) for i,v in enumerate(line)]
    def band(a,b,shade):
        for A,B,C,D in zip(a,a[1:],b,b[1:]):m.quad(A,B,D,C,shade)
    prev=near
    for t,col in ((.055,'#529b95'),(.22,'#5fa7a9'),(.54,'#68a7b2'),
                  (.88,'#74acb7'),(1,'#75a6ad')):
        row=[lerp(a,b,t) for a,b in zip(near,far)]
        band(prev,row,col)
        prev=row
    # Low stone seawalls, tree belt, boulevard and broken median.
    def ribbon(line,d0,d1,h0,h1,col):
        a=[(x,h0,z) for x,_,z in offset(line,d0)]
        b=[(x,h1,z) for x,_,z in offset(line,d1)]
        band(a,b,col)
    for line,sign in [(near,1),(far,-1)]:
        for a,b,c,d,color in [(0,0,-1.31,3.2,'#9A9E92'),(0,6,3.2,3.3,'#D0CAB2'),
                (6,13,3.3,3.3,'#769356'),(13,32,3.3,3.3,'#808E90'),
                (32,36,3.3,3.15,'#C9C4AE'),(36,52,3.15,2.16,'#819D68')]:
            ribbon(line,a*sign,b*sign,c,d,color)
        ribbon(line,22*sign,23*sign,3.41,3.41,'#E0D8AE')
        trees=offset(line,sign*9.5)
        for a,b in zip(trees,trees[1:]):
            n=max(1,int(hypot(a[0]-b[0],a[2]-b[2])/27))
            for j in range(n):
                x,_,z=lerp(a,b,(j+rnd(.24,.76))/n)
                m.beam((x,3,z),(x,rnd(9,16),z),rnd(4,7),
                       pick(['#508760','#608e62','#52805A']),4,2.72)
    ribbon(far,-38,-256,2.03,1.15,'#90ADA1')
    # Low mixed rooflines below the higher wooded belt, kept behind the road.
    houses=offset(near,48)
    for i in range(2,11):
        a,b=houses[i:i+2]
        length=hypot(a[0]-b[0],a[2]-b[2])
        angle=atan2(a[2]-b[2],b[0]-a[0])
        for j in range(int(length/31)):
            if rng.random()<.25:continue
            x,_,z=lerp(a,b,(j+.5)/int(length/31))
            w,h,d=rnd(14,24),rnd(8,22),rnd(12,18)
            depth=pick((0,0,4,14))
            with m.at(x+depth*sin(angle),0,z+depth*cos(angle),angle+rnd(-.135,.135)):
                m.box(0,h/2,0,w,h,d,pick(['#CBB9A0','#DED7BC','#D3C2A7']))
                m.box(0,h+.55,0,w+1,1.2,d+1,pick(['#A46647','#AB7156','#A5B0A5']))
        # The second line of roofs breaks up into small neighbourhoods
        # below the ridge. Root the blocks in the compressed hill profile.
        for j in range(int(length/38)):
            x,_,z=lerp(a,b,rnd(.04,.96))
            depth=rnd(26,79)
            x+=depth*sin(angle)
            z+=depth*cos(angle)
            y=hill(x,z)
            with m.at(x,y,z,angle+rnd(-.47,.47)):
                h=rnd(9,21)
                m.box(0,h*.5-6,0,22,h+12,14,pick(['#D8D3C3','#C6BDAB','#C2BDA7']))
                m.box(0,h+.41,0,23,1.3,15,pick(['#9E6746','#A37552','#999F91']))
    # Broadleaf crowns hide the backs of the waterfront houses. Use small
    # polygonal rings here, so the far slope retains its colour in the haze.
    for i in range(2,13):
        a,b=houses[i:i+2]
        angle=atan2(a[2]-b[2],b[0]-a[0])
        for j in range(13):
            x,_,z=lerp(a,b,rnd(0,1))
            depth=rnd(23,127)
            x+=depth*sin(angle)
            z+=depth*cos(angle)
            r=rnd(13,27)
            y=hill(x,z)
            col=pick(['#467759','#5C8855','#4A8250','#688F59'])
            turn=rnd(0,pi)
            top=(x+r*.11,y+r*.94,z-r*.15)
            base=(x,min(-.2,y-r*.66),z)
            def pt(k):
                t=turn+k*pi*.4
                return (x+r*cos(t),y+r*.22,z+r*.86*sin(t))
            for k in range(5):
                m.tri(pt(k+1),pt(k),top,col)
                m.tri(pt(k),pt(k+1),base,'#3F7051')
    # Pair of T-shaped landing stages visible on the north-facing point.
    for z in (-80,69):
        with m.at(-478+.017*z,0,z):
            m.box(-46,1.96,0,100,2.16,6.4,'#ACB1A4')
            m.box(-96,1.45,0,11,3.34,111,'#9FA89D')
            for u in (-42,-19,19,42):
                m.box(-96,-.76,u,6,4.36,5,'#696F69')
    # Two small white passenger boats with spreading wakes. The sailing
    # positions are illustrative, not a surveyed route or a timetable.
    for x,z,ang in [(-328,-621,.66),(187,-827,-2.56)]:
        with m.at(x,0,z,ang):
            m.box(0,.07,0,33,2.93,10,'#F4F0D9')
            m.box(-1,2.51,0,25,2.45,8.69,'#345863')
            m.box(-1,4,0,26,.89,9.48,'#EDEDD7')
            m.box(4,5.38,0,9,2,5.3,'#E2E7DB')
            m.box(4,7.81,0,.58,3.1,.71,'#E0E1D7')
            for sign in (-1,1):
                m.tri((-15,-.88,4*sign),(-94,-.88,17*sign),(-41,-.88,5*sign),'#D9E9DD')
    for i in range(215):
        j=rng.randrange(len(near)-1)
        t=rng.random()
        x,y,z=lerp(lerp(near[j],near[j+1],t),lerp(far[j],far[j+1],t),rnd(.06,.94))
        w=rnd(4,26)
        m.tri((x,-.89,z),(x+w,-.89,z-.3*w+1.1),(x+w,-.89,z-.3*w-1.1),
              pick(['#83C4C4','#A4D0CA','#88BCC2']))
    for tier in range(3):
        line=offset(far,-66-58*tier)
        for i,(a,b) in enumerate(zip(line,line[1:])):
            n=max(1,int(hypot(a[0]-b[0],a[2]-b[2])/42))
            for j in range(n):
                x,_,z=lerp(a,b,(j+rnd(.24,.76))/n)
                h=rnd(11,32)+tier*9
                if tier==1 and i in (5,10,12,14):h+=rnd(12,37)
                if (i in (2,7,8,12,14) and tier>0):h+=rnd(16,63)
                h*=.77
                w=rnd(20,35)
                with m.at(x+rnd(-4,4),0,z+rnd(-5,5),atan2(a[2]-b[2],b[0]-a[0])):
                    m.box(0,h/2,0,w,h,rnd(14,29),pick(['#ADBFC0','#CBD4CD','#8DABB5','#9EB6B5']))
                    if h>57:
                        m.box(0,h+2,0,w*.58,4.4,11,'#A7BEBC')


def build(m, tree, block, blob, plate, way, steps, letters, palm):
    _west(m, tree, plate, way, steps)
    _landscape(m, blob)
    _quarters(m, block, way, plate, steps, letters, palm)
