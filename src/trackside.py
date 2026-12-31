"""The high crossing, street and waterside promenade by the athletics field.

The plan uses the school drawing frame. Along the track t = x - z runs
from the gate to the far bend, u = x + z from the hill to the field.
Divide either by sqrt(2) for drawing lengths. Neither that frame nor the
heights are a survey. See docs/运动场与影像.md for observations and limits.
"""
from math import ceil, hypot, pi, sqrt
from random import Random
from relief import CREEK, cross_sections

ROOT2=sqrt(2)


def xy(t,u):
    return ((u+t)*.5,(u-t)*.5)


def pt(t,u,y):
    x,z=xy(t,u)
    return x,y,z


def mix(a,b,f):
    return tuple(x+(y-x)*f for x,y in zip(a,b))


def lift(p,h):
    return (p[0],p[1]+h,p[2])


def _post_rail(m,a,b,color,spacing,heights=(.59,1.19),radius=.057,end=False):
    for h in heights:
        m.beam(lift(a,h),lift(b,h),radius,color,4)
    n=ceil(hypot(a[0]-b[0],a[2]-b[2])/spacing)
    for k in range(n+int(end)):
        p=mix(a,b,k/n)
        m.box(*lift(p,heights[-1]/2),radius*2.15,heights[-1]+.04,radius*2.15,color)


# The final flight turns on the lower landing. Its direction is inferred
# from the light diagonal under the trees, not measured on the ground.
# The turns are level. Only the fourth value on an arriving run adds steps.
BRIDGE=[
    (206.8,614.8,24.60,0),(219.1,630.0,24.60,0),(223.5,631.45,24.60,0),
    (235.0,635.24,19.45,17),(240.6,637.1,19.45,0),(252.05,641.40,14.45,17),
    (256.0,642.88,14.45,0),(260.24,641.50,14.45,0),(263.91,646.05,14.45,0),
    (272.39,656.55,8.38,20),(276.15,661.21,8.38,0),(272.48,666.27,8.38,0),
    (264.74,676.94,3.54,16),(263.2,679.06,3.54,0),
]


def bridge(m):
    """Jointed granite treads, rough stone spandrels and light metal rails."""
    rng=Random(3453)
    colors=('#79756E','#888278','#817E77','#999487','#797970','#726F69')
    pale,dark,metal='#D4CCB9','#635E53','#879897'
    path=[(*xy(t,u),y,n) for t,u,y,n in BRIDGE]
    frames=cross_sections(path)
    half=2.53
    for k,(start,end) in enumerate(zip(path,path[1:])):
        x,z,y,_=start
        x1,z1,y1,count=end
        def at(f,d=0,h=0):
            def pt_at(idx):
                a,b,c,nx,nz=frames[idx]
                return (a+nx*d,b+h,c+nz*d)
            return mix(pt_at(k),pt_at(k+1),f)
        # Flights have parallel sides. Mitres are confined to the level
        # landings so a single riser never changes depth around a bend.
        n=count or 1
        rise=(y-y1)/n
        for i in range(n):
            a,b=i/n,(i+1)/n
            m.quad(at(a,-half),at(b,-half,rise),at(b,half,rise),at(a,half),
                   pale if count else '#C4BCA7')
            if count:
                m.quad(at(b,half,rise),at(b,-half,rise),
                       at(b,-half),at(b,half),'#837F76')
                # Thin, pale nosing catches the sun in a view from the oval.
                m.quad(at(b-.14/n,-half+.2,.86*rise+.012),
                       at(b,-half+.2,rise+.012),at(b,half-.2,rise+.012),
                       at(b-.14/n,half-.2,.86*rise+.012),'#E9E0C8')
        m.quad(at(0,-half,-1.28),at(0,half,-1.28),
               at(1,half,-1.28),at(1,-half,-1.28),dark)
        for s in (-1,1):
            width=s*half
            m.quad(at(0,width,-1.28),at(1,width,-1.28),
                   at(1,width,.54),at(0,width,.54),dark)
            segs=ceil(hypot(z1-z,x1-x)/1.59)
            a=at(0,width,-1.28)
            b=at(0,width+.21*s,-.34)
            c=at(0,width,.54)
            for j in range(1,segs+1):
                t=j/segs
                d=at(t,width,-1.28)
                e=at(t,width+s*(.21 if j==segs else rng.uniform(.14,.41)),
                     -.34 if j==segs else rng.uniform(-.84,-.03))
                f=at(t,width,.54)
                for p,q,r in ((a,d,b),(b,d,e),(b,e,f),(c,b,f)):
                    m.tri(p,q,r,rng.choice(colors))
                a,b,c=d,e,f
            w=width-.28*s
            m.quad(at(0,w,.54),at(1,w,.54),at(1,width,.54),at(0,width,.54),'#BAAF97')
            m.quad(at(0,w,.54),at(1,w,.54),at(1,w,-.16),at(0,w,-.16),'#928C82')
            _post_rail(m,at(0,w,.54),at(1,w,.54),metal,1.48,(.36,1.00),.054,end==path[-1])
            if end==path[-1]:
                m.quad(at(1,width,.54),at(1,w,.54),
                       at(1,w,-.44),at(1,width,-.44),'#ADA692')

    # The shafts stand on the narrow dry strips between traffic lanes and
    # behind the lower landing. The poured caps pick up the offset above.
    for t,u,deck,overhang in ((236.6,638.23,19.45,-2.48),
                              (257.1,639.7,14.45,2.55),
                              (274.35,662.77,8.38,0)):
        x,z=xy(t,u)
        with m.at(x,0,z,pi/4):
            prev=None
            m.box(0,deck-1.63,overhang/(2*ROOT2),4.32,1.05,4.29+abs(overhang)/ROOT2,colors[1])
            m.box(0,3.13,0,4.47,.62,2.78,'#8E8B7C')
            for h,w,d in ((1.12,2.11,1.18),(deck*.49+1.6,1.81,.97),
                          (deck-2.65,1.94,1.07),(deck-1.59,2.18,1.45)):
                ring=[(p*w,h,q*d) for p,q in
                      ((-1,-.75),(-.8,-1),(.8,-1),(1,-.75),(1,.75),(.8,1),(-.8,1),(-1,.75))]
                if prev:
                    for i,v in enumerate(ring):
                        m.quad(prev[i-1],prev[i],v,ring[i-1],rng.choice(colors))
                prev=ring


def street_sections(dam):
    heights=[4.52,4.52,4.55,4.56,4.59,4.59,4.59,4.59,4.59,4.60,4.61,4.62,4.72,4.87,4.78,4.62]
    path=[(*p,h) for p,h in zip(CREEK,heights,strict=True)]
    # Carry the mitre into the next mesh, exactly matching the dam's end.
    return cross_sections(path+[dam[1]])


def road(m,dam):
    """Continuous crowned street, with a break in the railing at the turnout."""
    from east_bend import STREET_GAP
    frames=street_sections(dam)
    for k in range(len(CREEK)-1):
        def at(i,d,dh):
            x,y,z,nx,nz=frames[i]
            return (x+nx*d,y+dh,z+nz*d)
        def point(f,d,dh):
            return mix(at(k,d,dh),at(k+1,d,dh),f)
        def strip(a,da,b,db,col,lo=0,hi=1):
            m.quad(point(lo,a,da),point(hi,a,da),
                   point(hi,b,db),point(lo,b,db),col)
        if -7<=k-len(CREEK)<=-4:
            # Retaining wall on the hill side. Bed the street into the
            # uneven hillside rather than leaving a trench behind its kerb.
            strip(-13.62,-.72,-6.84,-.54,'#7D9F54')
            strip(-6.81,-2.77,-6.81,1.06,'#969589')
            strip(-6.82,1.06,-7.58,1.06,'#D4CDBA')
            strip(-7.58,1.06,-7.58,-.77,'#758164')
            strip(-6.80,.89,-6.80,1.08,'#D4CDBA')
            strip(-6.79,.52,-6.79,.57,'#817E75')
            n=ceil(hypot(CREEK[k][0]-CREEK[k+1][0],CREEK[k][1]-CREEK[k+1][1])/3.27)
            for j in range(n):
                f=j/n
                m.beam(point(f,-6.78,-.06),point(f,-6.78,.88),.025,'#817F79',4)
        # The dining lane opens at the bend. End the sidewalk and stripe
        # at its two verges rather than drawing them through the mouth.
        start,stop=0,1
        if k in (13,14):
            a,b=at(k,-5.45,0),at(k+1,-5.45,0)
            gap=STREET_GAP/hypot(a[0]-b[0],a[2]-b[2])
            start,stop=(0,1-gap) if k==13 else (gap,1)
        strip(-7,-3.64,-7,.03,'#8C8976',start,stop)
        strip(-7,.03,-5.45,.03,'#D1CABA',start,stop)
        strip(-5.45,.03,-5.45,-.03,'#E5DEC9',start,stop)
        strip(-5.45,-.03,0,0,'#8A9291')
        strip(0,0,5.35,-.03,'#8A9291')
        # A pale stone cap, masonry wall and red pedestrian strip.
        strip(5.35,-.03,5.35,.015,'#EADDCF')
        strip(5.35,.015,6.67,.015,'#BC7961')
        strip(6.67,.015,6.67,-.31,'#DACFBD')
        strip(6.67,-.31,6.67,-3.63,'#A9A390')
        strip(-4.828,.025,-4.672,.025,'#D0B373',start,stop)
        strip(-.078,.025,.078,.025,'#D0B373')
        # The break is dimensioned at the outside edge, away from the crest.
        index=k-len(CREEK)
        lo,hi={-6:(0,.836),-5:(.205,1)}.get(index,(0,1))
        strip(4.68,.025,4.82,.025,'#D0B373',lo,hi)
        if index in (-6,-5):
            strip(5.35,.028,6.67,.028,'#898F8D',hi if index==-6 else 0,1 if index==-6 else lo)
        if 4<=k and index<=-4:
            a,b=point(lo,6.48,.024),point(hi,6.48,.024)
            _post_rail(m,a,b,'#DAD5C4',3.57,(.57,1.39),.075,index in (-6,-4))
            if index<=-6:
                # Horizontal stone courses and widely spaced joints show the
                # height of the road above the water even in the long view.
                for h in (-.81,-1.37,-1.98,-2.56):
                    strip(6.69,h,6.69,h+.044,'#878579',lo,hi)
                n=ceil(hypot(a[0]-b[0],a[2]-b[2])/5)
                for j in range(n):
                    f=lo+(hi-lo)*j/n
                    m.beam(point(f,6.71,-2.67),point(f,6.71,-.32),.043,'#837F72',4)


# Water is bounded by the granite wall on the field side and by the rising
# edge of the turnout. The first cut coincides with waterfront.py's last cut.
WATER=1.974
SHORE=[(64,650.18,644.0,675.6),(82.5,650.35,642,674.5),
       (98.23,645.19,639,674.36),(107.29,641.55,636,674.3),
       (137,644.9,640,674),(158,647.0,642,675.1),(177,644,638,674.6),
       (194,641.1,636,674.6),(199,645.2,639,674.4),(209,652.1,647,672.8),
       (219,654.3,650,675.6),(228,655.15,651,676),(237.5,656.49,651,673.6)]


def promenade(m):
    """Water with a single level, a near-vertical bank and a sloped apron."""
    rng=Random(22217)
    # A shoulder beneath the turnout and the street closes the wet side down
    # to the base. No water face runs under the garage or across its portal.
    for start,finish in zip(SHORE,SHORE[1:]):
        def row(t,near,back,far):
            return [pt(t,back,1.21),pt(t,back,3.01),pt(t,near,2.84),
                    pt(t,near,WATER),pt(t,near+2,WATER),
                    pt(t,far-1.45,WATER),pt(t,far,WATER)]
        a,b=row(*start),row(*finish)
        for k,c in enumerate(('#8D9378','#91A967','#848574','#336E65','#397C70','#39786A')):
            m.quad(a[k],b[k],b[k+1],a[k+1],c)
        def patch(f,r,h):
            t,near,_,far=mix(start,finish,f)
            return pt(t,near+r*(far-near),WATER+h)
        for j in range(ceil((finish[0]-start[0])*.48)):
            f=rng.uniform(.05,.65)
            r=rng.uniform(.12,.89)
            g=f+rng.uniform(.12,.32)
            m.quad(patch(f,r,.016),patch(g,r+.024,.016),
                   patch(g,r+.034,.016),patch(f,r+.010,.016),
                   rng.choice(('#559585','#5B9A8C','#44897F')))
    # A squared retaining wall returns from the walk to the ramp. The low
    # fence ends here, clear of the stair landing under the trees.
    with m.at(*pt(237.8,665.55,0),pi/4):
        m.box(0,2.30,0,1.04,2.31,12.85,'#989A88')
        m.box(0,3.45,0,1.24,.24,13.10,'#E1D9C3')
        _post_rail(m,(0,3.57,-6.12),(0,3.57,6.40),'#446B5E',2.74,(.51,1.26),.064,True)
    # The concourse starts at the footpath from the lower crossing, meets
    # the descending stairs and tapers into the walk towards the hillside.
    # (t, inner edge, outer edge, walking surface, height at the track kerb)
    walk=[(54,685.6,693.4,3.12,3.14),(58,684.6,694.4,3.12,3.14)]
    for t,_,_,far in SHORE:
        walk.append((t,far,690.77+max(0,192-t)**2*.00066,
                     3.16+min((t-64)/166,1)*.38,
                     3.18+min((t-64)/127,1)*.45))
    walk.extend([(254,674.45,690.73,3.54,3.63),(269,674.2,690.73,3.54,3.63),
                 (287,675.8,690.73,3.41,3.63),(303,676.9,690.73,3.26,3.63),
                 (314,678.4,690.73,3.19,3.63)])
    for a,b in zip(walk,walk[1:]):
        def row(t,u,edge,y,rim):
            return [pt(t,u,1.34),pt(t,u,y-.22),pt(t,u,y),pt(t,u+1.20,y),
                    pt(t,edge-3.04,y),pt(t,edge-.5,rim),pt(t,edge,rim),
                    pt(t,edge,1.35)]
        A,B=row(*a),row(*b)
        for i,c in enumerate(('#998F7A','#B5A98E','#E2D6BD','#D1C6AF',
                              '#D5C9AE','#E2D7BE','#A1977D')):
            m.quad(A[i],B[i],B[i+1],A[i+1],c)
        if 64<=a[0]<237.5:
            # The old panorama shows a green mesh fence, not another
            # waterside embankment between the walk and the oval.
            left,right=mix(A[2],A[3],.45),mix(B[2],B[3],.45)
            _post_rail(m,left,right,'#315D50',3.45,(.24,1.32,2.46),.057,b[0]==237.5)
            for h in (.62,.97,1.70,2.08):
                m.beam(lift(left,h),lift(right,h),.019,'#527D68',4)
            panels=ceil(hypot(left[0]-right[0],left[2]-right[2])/.92)
            for k in range(1,panels):
                p=mix(left,right,k/panels)
                m.box(*lift(p,1.33),.038,2.15,.038,'#55775D')
        if a[0]==54:
            end=A
            for i in range(2,6):
                p,q=end[i],end[i+1]
                m.quad(p,q,lift(q,-2.16),lift(p,-2.16),'#A1977D')


def field_end(m,plate):
    """The low service rooms, pale curved return and three bare flag masts.

    The 2026 relay photograph supplies the colour and arrangement of the
    visible elements. No labels or programme are inferred for these rooms.
    """
    white,cap,side='#E2E6E1','#F6F4E7','#BDC7C2'
    # Match the inner lawn to the outside hardscape. In the old base mesh
    # an unfilled strip dropped to the underlying shelf beside this end.
    plate([xy(t,u) for t,u in [(30,696),(61,693),(118,689),(142,695),
           (148,800),(126,832),(94,836),(51,805),(32,749)]],
          3.045,1.21,'#8BA960','#898A71',shade_edges=0)
    # Gate-side straight mesh and the opaque base at the ends. Thin
    # vertical bars and Y-shaped posts catch the light across the grass.
    with m.at(*pt(98,767,3.04),pi/4):
        m.box(0,.32,0,.48,.8,71,'#AFAF98')
        m.box(0,.75,0,.62,.18,71,'#DBD9C6')
        for z in range(-35,36,5):
            m.box(0,2.77,z,.113,4.54,.109,'#2F584B')
            for d in (-1,1):
                m.beam((0,4.77,z),(0,5.55,z+.56*d),.061,'#446654',4)
        for h in (.92,2.72,4.78,5.52):
            m.box(0,h,0,.068,.064,70,'#396955')
        for z in range(-35,36):
            if z%5:
                m.box(0,2.83,z,.033,3.81,.036,'#527862')
        for z in (-9.5,0,9.5):
            height=13.7 if z==0 else 12.54
            m.box(3.25,.16,z*.31,1.13,.42,1.08,side)
            m.beam((3.25,.32,z*.31),(3.25,height,z*.31),.091,'#D7DCCC',8,.06)
            m.box(3.25,height,z*.31,.18,.22,.18,'#E9D5A6')
    # Keep the inside face and doors well outside the innermost lane.
    for u,length in ((736,22.6),(795,20.4)):
        with m.at(*pt(108.2,u,3.05),pi/4):
            m.box(0,1.92,0,6.21,3.94,length,white)
            m.box(0,3.95,0,6.67,.23,length+.42,cap)
            m.box(0,4.10,0,5.86,.14,length-.67,'#ADC4C2')
            m.box(3.16,.23,0,.18,.45,length,side)
            for k in (-1,1):
                m.box(3.19,1.42,k*(length/2-2.14),.15,2.84,2.04,'#425960')
                m.box(3.60,3.1,k*(length/2-2.14),1.15,.21,3.47,cap)
            for k in range(-2,3):
                m.box(3.12,2.43,k*2.04,.07,.58,1.27,'#87A5A7')
            for k in (-1,1):
                m.box(-3.12,2.6,k*3.72,.08,.78,5.28,'#709497')
    # Low crescent following the bend, open on the planted side.
    lip=[(112.4,724.8),(112.4,717),(113.4,710.4),(116.7,704.4),
         (122.5,700.24),(128,698.3),(138.6,696.64),(147,696.31)]
    sections=cross_sections([(*xy(t,u),3.035) for t,u in lip])
    for k,(x,y,z,nx,nz) in enumerate(sections):
        def at(w,h):
            return (x+nx*w,y+h,z+nz*w)
        row=[at(-.21,-.07),at(-.21,2.72),at(.22,2.72),at(.22,-.07)]
        if k:
            for j,c in enumerate((white,cap,side)):
                m.quad(prev[j],prev[j+1],row[j+1],row[j],c)
        if k in (0,len(lip)-1):
            m.quad(*row,white)
        prev=row
    # Slim walk in front of the rooms. The wider paved strip between
    # the gate and the palms lies on a slight fall from the bridge.
    m.quad(pt(112.2,724.2,3.118),pt(119,724.2,3.118),
           pt(119,804.8,3.118),pt(112.2,804.8,3.118),'#D3C8AD')


def track_return(m):
    """Feather the two edges of the concourse into the oval and the fork."""
    # The curb follows the actual radius. A narrow road branches inland
    # towards the dam at t=314. End the outer strip on the track terrace.
    stations=[(314,678.4,3.19),(323,680.6,3.19),(333,681.6,3.20),
              (345,682.0,3.20),(356,682.8,3.19),(367,684.2,3.16),
              (378,687.43,3.14),(391,694.52,3.12),(401,702.13,3.085)]
    for k,(t,u,y) in enumerate(stations):
        r=770-sqrt(79.27**2-max(0,t-355.8)**2)+(.085 if t>356 else 0)
        row=[pt(t,u,2.22),pt(t,u,y),pt(t,u+1.2,y),pt(t,r-3.04,y),
             pt(t,r-.50,3.63),pt(t,r,3.63),pt(t,r,2.48)]
        if k:
            for j,c in enumerate(('#B6AC90','#E2D6BD','#D1C6AF','#D5C9AE','#E2D7BE','#A1977D')):
                m.quad(prev[j],prev[j+1],row[j+1],row[j],c)
        prev=row
    m.quad(row[3],row[5],lift(row[5],-1.01),lift(row[3],-1.01),'#A19883')
