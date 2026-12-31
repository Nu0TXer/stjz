"""Upper pond, embankment and wooded footpath beyond the track.

Plan adapted from OpenStreetMap contributors (ODbL 1.0) ways 519262166,
572832823 and 654677750. The central green tongue is linked to the bank
at its neck. The inclined path and all vertical dimensions are inferred.
"""
from math import hypot
from random import Random, getstate, random, seed, setstate
from relief import CREEK, cross_sections, lane, slope

# The longitudinal datum at the first bend is shared with relief.CREEK.
ROAD=[(495,140,4.62),(549.1,136.6,4.67),(577.2,129,4.79),
      (610.7,116,4.98),(636.3,111,5.16),(657.9,114.1,5.26),
      (670.7,117.5,5.43),(686.1,112.6,5.67),(719.7,115.9,6.05),
      (756.4,132.6,6.54),(778.1,103.1,7.07)]
PATH=[(478.74,134.38,4.744),(480.1,124.5,4.85),(496.1,96.6,6.13),
      (522.4,78.7,7.85),(539.7,61.3,9.41),(540.3,39.5,11.35),
      (528.2,10,14.92),(534.7,-24.6,18.28)]
POND=[(499.7,122.7),(498,115.1),(504,103.4),(511.8,94),
      (524.3,88.7),(543.2,87.7),(556.7,79.1),(566.9,66.5),
      (570.1,53.8),(567.9,39.6),(558.3,25.5),(560.6,21.2),
      (564.2,15.4),(574.1,11.1),(583,13.7),(590,14.8),
      (597.1,14.6),(603.5,8.1),(610.1,7.8),(616.1,11.7),
      (617.4,18.9),(612.3,29.7),(603.7,36.1),(602.6,40.6),
      (601.6,44.6),(606.1,50.9),(608.7,60.9),(613.2,70.1),
      (619.8,70.3),(627.4,70),(631.4,61.1),(637.6,57.4),
      (643.7,59),(650.3,62.5),(658.1,68.9),(665.2,71.5),
      (673.3,69.3),(683.7,66.7),(697.5,63.3),(707.5,63.5),
      (717.6,63.4),(721.2,63.9),(733.7,71.3),(742.6,75.9),
      (745.3,82.1),(748,87.4),(748.1,98.8),(743.3,104.4),
      (734.8,104.2),(724.8,103.9),(712.2,99.3),(704.3,93.9),
      (696.3,92.2),(686.4,91),(668.9,90.6),(643.3,92.7),
      (613,95.3),(595.8,101.5),(583.3,110.2),(580.2,120.5),
      (558.2,125.3),(523,128.4),(509.6,128.8),(502.1,127.5)]

TRACK_PATH=[(498,184,3.19),(505,174,3.22),(510.3,165.1,3.27),
            (511.2,156.5,3.36),(510,150.2,3.73),(511.8,145.58,4.65)]
BANK_PATH=[(480,145.54,4.66),(484,149.6,3.51),(492.7,150.8,3.42),
           (504.6,150.1,3.44),(510,150.2,3.73)]


def _dry_shore(m,tree,blob,plate):
    """Only the hillside pond reaches the road. Keep the garage side dry."""
    rng=Random(140495)
    plate([(471,142),(520,132),(564,134),(574,143),(549,156),(518,170),
           (510,178),(500,173),(488,160),(478,158.54),(473,157.94)],
          2.98,1.11,'#88A957','#897D66',shade_edges=11)
    # Match the seed position of the previous, more finely divided bank.
    for _ in range(5):random()
    # Anchor the earthfill slightly inside the outer shoulder. The top of
    # the sloping bank itself is shared all the way around the pond.
    lip=[(558.4,127.8),(523,131.2),(509.2,131.5),(501.1,130.26),(497.6,124.1)]
    plate([(496,118)]+list(reversed(lip))
          +[(564,127),(556,135),(492,139)],2.85,1.13,'#83A75B','#859064')
    lane(m,TRACK_PATH,3.16,'#D1C6A9',base=1.8,curb=False)
    lane(m,BANK_PATH,3.14,'#D1C6A9',base=1.86,curb=False)
    # Naturalise both outer shoulders, leaving the path junction clear.
    m.group('13 - Green terraces')
    for x,z,h in [(487.3,154.2,8.6),(515.9,151.3,8.8),(520.4,148.6,6.9),
                  (526.5,151.5,10.6),(541.8,148.7,9.2),(499.1,129,7.7)]:
        tree(x,2.85,z,h)
    for x,z in [(484,154.9),(488,154),(490,153.6),(498.5,153.5),
                (501,153.5),(507.5,156.3),(516,150),(520,151),
                (522,148),(528,147),(532,148),(497,130.6),(503,130.9),
                (513,130.5),(516,130.5),(519,130.1),(540,129.1)]:
        r=rng.uniform(.87,1.51)
        blob(x,3.24,z,r*1.3,r,r,rng.choice(['#629148','#719746','#508555']),6)
    m.group('01 - Terrain')


def _pond_edge(m):
    """A light masonry turn below the hill, then an irregular planted bank.

    Close the vertical edge of the water even between trees. Without this
    lip, parts of the water plane stood proud of the surrounding land.
    Both ends of the dam share the exact sections of the adjoining banks.
    """
    rng=Random(542611)
    crest=(2.79,3.12,3.85,4.94,5.21,5.14,4.94,4.74,4.50,4.06,3.66,3.26)
    # At the road, align the bank behind the crest with the dry fill.
    # Closing the ring also closes both mitres, avoiding separate caps.
    dam={-4:(2.96,4.87),-3:(3.14,3.85),-2:(3.05,3.73),-1:(2.95,3.55)}
    path=[(*p,2.28) for p in POND[-1:]+POND+POND[:1]]
    frames=cross_sections(path)[1:-1]
    for i,(x,y,z,nx,nz) in enumerate(frames):
        h=crest[i] if i<len(crest) else rng.uniform(3.04,3.66)
        dist=min(hypot(x-POND[j][0],z-POND[j][1]) for j in (i-1,(i+1)%len(POND)))
        width=min(4.87,.42*dist)
        if i==0:
            width=3.43
        h,width=dam.get(i-len(POND),(h,width))
        stone=i<=11
        def at(d,level):
            return (x+nx*d,level,z+nz*d)
        # An inward toe buries the edge of each water triangle. The crest
        # is set back further on the natural stretches of shoreline.
        row=[at(.15,1.50),at(.15,2.31),at(-.24 if stone else -.54,h-.18),
             at(-.14 if stone else -.61,h),at(-.84 if stone else -.92,h),
             at(-width,h-.16),at(-width,1.38)]
        if i==0:
            start=row
        if i:
            palette=('#747F69','#9F9C86','#C8C1A8','#D5CBB2','#8CA05D','#7B9251') if stone else (
                    '#6D7868','#7F8B65','#9C9D74','#90A45C','#7C9D55','#6B8952')
            for j,col in enumerate(palette):
                m.quad(prev[j],row[j],row[j+1],prev[j+1],col)
            if stone:
                a,b=prev[3],row[3]
                # Fine vertical joints divide the stone courses at the bend.
                n=max(1,round(hypot(a[0]-b[0],a[2]-b[2])/3.1))
                for j in range(n):
                    f=(j+.45)/n
                    def between(k):
                        return tuple(v*(1-f)+w*f for v,w in zip(prev[k],row[k]))
                    m.beam(between(1),between(2),.028,'#8F8E7C',4)
        prev=row
    for j,col in enumerate(palette):
        m.quad(prev[j],start[j],start[j+1],prev[j+1],col)


def _dam(m):
    # Use continuous segments instead of overlapping box tops at bends.
    prev=None
    # After the last visible bend the old alignment disappears into the
    # forested shoulder. Carry the deck into the cut, beyond the test line.
    road=ROAD+[(810.1,117.3,7.58)]
    for x,y,z,nx,nz in cross_sections([(*CREEK[-2],4.78)]+road)[1:]:
        def pt(w,dy):
            return (x+nx*w,y+dy,z+nz*w)
        row=[pt(-7,-5.8),pt(-7,.03),pt(-5.45,.03),pt(-5.45,-.03),
             pt(0,0),pt(5.35,-.03),pt(5.35,.015),pt(6.67,.015),
             pt(6.67,-.36),pt(8.89,-2.72),pt(8.89,-5.85)]
        if prev:
            for i,col in enumerate(('#8C8976','#D1CABA','#E5DEC9','#8A9291',
                                    '#8A9291','#EADDCF','#BC7961','#A39B87','#779552','#7D8064')):
                m.quad(prev[i],row[i],row[i+1],prev[i+1],col)
            for d in (-4.75,0,4.75):
                def stripe(v,edge):
                    return tuple(t+(u-t)*(d+edge)/5.35+(i==1)*.053
                                 for i,(t,u) in enumerate(zip(v[4],v[5])))
                m.quad(stripe(prev,-.09),stripe(row,-.09),
                       stripe(row,.09),stripe(prev,.09),'#D0B373')
            if x<637:
                a,b=prev[1],row[1]
                for h in (.68,1.46):
                    m.beam((a[0],a[1]+h,a[2]),(b[0],b[1]+h,b[2]),.084,'#D5D5C9',4)
                n=round(hypot(x-a[0],z-a[2])/3.54)
                for i in range(n):
                    u,v,w=[p+(q-p)*i/n for p,q in zip(a,b)]
                    m.box(u,v+.76,w,.19,1.59,.21,'#D5D5C9')
        prev=row


def build(m,tree,blob,plate,way):
    state=getstate()
    seed(519262166)
    rng=Random(572832823)
    m.group('01 - Terrain')
    # Broad foot of the hillside below the isolated upper basin.
    plate([(458,46),(499,-5),(556,-24),(632,-24),(690,17),(765,30),
           (792,84),(798,158),(688,177),(600,160),(555,153),(514,148),
           (476,138)],1.72,-1.73,'#81A35B','#73865D')
    plate(POND,2.28,1.3,'#367E77','#568B66')
    crest=[(597,27),(614,21),(636,31),(649,52),(651,61),(634,55),
           (626,68.8),(614,68.6),(605.5,45.2),(599.5,40.3)]
    plate(crest,3.24,1.61,'#7DA354','#78825B')
    # Recessed forest footpath climbs inland from the road by the first hall.
    _dam(m)
    lane(m,PATH,3.56,'#D5C8AC',base=1.31,side=5.33,
         curb_start={(1,3):1.91,(1,5):1.71})
    # Grade the uphill walk into a broad berm. Extend to the shaded
    # switchback behind the visible shoulder, instead of an exposed stub.
    tip=(542.2,-66.4,23.6)
    path=PATH+[tip]
    lane(m,[PATH[-1],tip],3.56,'#D5C8AC',base=-1.2,side=5.33)
    for side in (-1,1):
        crestline=[]
        foot=[]
        previous=None
        for x,y,z,nx,nz in cross_sections(path):
            width=min(11.7,(y-3.66)*1.2+4)
            if side<0:width*=1.5
            crestline.append((x+side*1.92*nx,z+side*1.92*nz,y-.54))
            foot.append((x+side*width*nx,z+side*width*nz,1.59 if z>10 else .02))
            if previous and side>0 and y>7:
                u,v,w=previous
                to=(x+1.72*nx,y,z+1.72*nz)
                for h in (.64,1.28):
                    m.beam((u,v+h,w),(to[0],to[1]+h,to[2]),.078,'#74867A',4)
                n=max(1,round(hypot(u-to[0],w-to[2])/3.17))
                for j in range(n):
                    a,b,c=[p+(q-p)*j/n for p,q in zip(previous,to)]
                    m.box(a,b+.63,c,.149,1.39,.149,'#506F5E')
            previous=(x+1.72*nx,y,z+1.72*nz)
        slope(m,crestline,foot)
    # No implied channel or grille through this stretch of road.
    _dry_shore(m,tree,blob,plate)
    _pond_edge(m)
    def interior(a,b):
        # Keep even the ends of the small highlights inside the pool.
        inside=False
        for k,(X,Z) in enumerate(POND):
            A,B=POND[k-1]
            if (Z>b)!=(B>b) and a<X+(A-X)*(b-Z)/(B-Z):
                inside=not inside
        return inside
    for i in (3,6,7,20,27,40,53,56):
        x,z=POND[i]
        for j in range(6):
            w=rng.uniform(1.5,4.5)
            u,v=x+rng.uniform(-3,3),z+rng.uniform(-3,3)
            if all(interior(u+q*w,v) for q in (-.5,0,.5)):
                m.box(u,2.342,v,w,.046,.21,'#75AFA2')

    m.group('13 - Green terraces')
    for j,(a,b) in enumerate(zip(POND,POND[1:])):
        if j>57:break
        dx,dz=b[0]-a[0],b[1]-a[1]
        dist=hypot(dx,dz)
        # The vertex list runs with water on the right in the X,Z map.
        for i in range(max(1,round(dist/4))):
            t=rng.random()
            x=a[0]+t*dx+dz/dist
            z=a[1]+t*dz-dx/dist
            r=rng.uniform(1.24,2.82)
            if j<11:
                # The visible light wall on the hillside is not a row of
                # bushes in the water. Keep the shrubs behind its coping.
                x+=dz/dist*1.91
                z-=dx/dist*1.91
                r*=.77
            blob(x,2.87 if j<11 else 2.72,z,r,r*.87,r*.85,rng.choice(
                ['#5A884C','#749553','#659553','#528149']),5)
    for x,z in ((488,117),(509,79),(541,84),(551,72),(556,50),(551,42),
                (551,26),(566,7),(589,5),(615,45),(620,54),(620,63),(628,46),
                (644,41),(651,47),(672,55),(689,46),(716,51),(740,62),
                (762,75),(756,95),(600,109),(646,100),(681,98),(711,105)):
        tree(x,2.6,z,rng.uniform(10,18))
    for x,z in ((485,58),(517,39),(560,-8),(636,19),(669,35),(717,24),
                (761,40),(767,155),(695,159),(650,161)):
        for i in range(5):
            r=rng.uniform(9,16)
            blob(x+rng.uniform(-13,13),5,z+rng.uniform(-9,9),r,rng.uniform(9,19),r*.89,
                 rng.choice(['#417356','#618653','#5F9648','#689658']),6)
    # Group taller crowns on the uphill side of the footpath and
    # against the wooded ridge, leaving both lanes visible at the bend.
    for x,z,h,spread in [(492,74,8,7),(495,18,8,10),(521,41,10,6),(507,5,9,6),
                         (511,-13,11,8),(558,-27,12,5),(559,-45,17,5),(523,-35,14,4),(550,19,7,5),(557,48,7,5),(572,-6,6,11),
                         (607,-8,5,8),(653,18,9,16),(686,12,7,14),(713,37,6,9),
                         (751,34,7,14),(774,53,5,10),(779,149,4,6),(739,145,4,7),
                         (713,139,4,10),(675,137,4,5),(649,133,4,6),(628,134,4,5)]:
        for k in range(5):
            dx,dz=rng.uniform(-spread,spread),rng.uniform(-spread,spread)
            r=rng.uniform(4,10)
            blob(x+dx,h+rng.uniform(-1.1,5.6),z+dz,r,rng.uniform(9,16),r*.89,
                 rng.choice(['#4D8954','#577D4C','#548642','#6FA253','#59875D']),5)
    for x,y,z in ((542,20,-68),(530,18,-64),(553,17,-64),(794,7,98),(799,8,122)):
        blob(x,y,z,13,17,11,'#578348',7)
    setstate(state)
