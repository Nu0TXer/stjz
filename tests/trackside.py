"""Checks at the athletics field on the actual exported geometry.

Run python tests/trackside.py [model.glb]. Drawing units only. Compare
the ground with independent sight lines, including planting and structure.
"""
import argparse
from pathlib import Path

import numpy as np

from terrain import BRIDGE, ROOT, Surface, meshes, relief, sample, upstream


def points(t,u):
    a,b=np.broadcast_arrays(t,u)
    return np.column_stack(((a+b)*.5,(b-a)*.5))


def level(surface,coords,y,tol=.006):
    _,hits=surface.hits(coords)
    ok=np.isclose(hits,y,rtol=0,atol=tol).any(1)
    assert ok.all(), ('missing level',y,coords[~ok][0])


def clearance(surface,pts,ground,group,above,limit,tolerance):
    groups,h=surface.hits(pts)
    offsets=h-ground[:,None]
    bad=(offsets>above)&(offsets<limit)
    if bad.any():
        i,j=np.argwhere(bad)[0]
        raise AssertionError(('obstacle',pts[i],groups[j],h[i,j],ground[i]))
    good=np.abs(offsets[:,groups==group]).min(1,initial=np.inf)<tolerance
    assert good.all(), ('missing pavement',group,pts[~good][0])
    return len(pts)


def road(surface):
    # From the junction with the low crossing to the first part of the dam.
    # Independent heights. Include the hill-side branch and the garage lip.
    heights=(4.52,4.52,4.55,4.56,4.59,4.59,4.59,4.59,4.59,
             4.60,4.61,4.62,4.72,4.87,4.78,4.62)
    frames=relief.cross_sections([(*p,h) for p,h in zip(relief.CREEK,heights,strict=True)]
                                 +upstream.ROAD[1:3])
    count=0
    for a,b in zip(frames[3:-2],frames[4:-1]):
        # Bound the memory used by the ray/triangle intersection array.
        for batch in np.array_split(np.linspace(-4.78,4.78,17),4):
            def row(x,y,z,nx,nz):
                return np.column_stack((x+nx*batch,z+nz*batch,np.full_like(batch,y)))
            p=np.linspace(row(*a),row(*b),165).reshape(-1,3)
            count+=clearance(surface,p[:,:2],p[:,2],1,.19,4.10,.094)
    print('Street and bend:',count,'samples across 17 profiles')


def bridge(surface):
    count=steps=0
    frames=relief.cross_sections(BRIDGE)
    for k,(a,b) in enumerate(zip(BRIDGE,BRIDGE[1:])):
        # Test both sides of every riser and of the flat turning platform.
        # Unlike a centre-only test this catches steps that taper to nothing.
        p,tol=sample(a,b)
        n=len(p)
        if len(b)==4:
            t=(np.arange(n)+.5)/n
            steps+=b[3]
        else:
            t=np.linspace(0,1,n)
        normals=np.array([frames[k][-2:],frames[k+1][-2:]])
        normal=(1-t[:,None])*normals[0]+t[:,None]*normals[1]
        for shift in (-1.79,-.91,0,.91,1.79):
            count+=clearance(surface,p[:,:2]+normal*shift,p[:,2],7,.355,2.65,tol)
    assert steps==70
    # At the bottom the first vector runs to the platform, the second
    # returns toward the gate. Neither is a continuation of the other.
    a,b,c,d=np.asarray([BRIDGE[i][:2] for i in (8,9,11,12)])
    assert ((b-a)[0]-(b-a)[1])>5 and ((d-c)[0]-(d-c)[1])<-5
    u=np.linspace(679.24,690.69,76)
    for t in (261.62,263.19,264.28):
        _,y=surface.hits(points(t,u))
        top=y.max(1)
        assert 3.5<=top.min() and top.max()<3.72 and np.abs(np.diff(top)).max()<.05
    print('High bridge:',steps,'treads,',count,'profile samples and 228 at the foot')


def basins(model,surface):
    # Reject even a hidden wet triangle in the dry zone between the return
    # wall and the hill pond. Classify using all three vertex elevations.
    tri=model[1].reshape(-1,3,3)
    x,y,z=tri.transpose(2,0,1)
    t=x-z
    wet=np.any([np.isclose(y,v,atol=.00006,rtol=0).all(1)
                for v in (1.65,1.92,1.96,1.974,2.085,2.28)],axis=0)
    region=wet&((x+z).max(1)>612)&((x+z).min(1)<684)
    assert not ((t[region].max(1)>237.51)&(t[region].min(1)<370)).any(), 'Buried water'
    # Check both sides of the lower bridge and the transverse wall.
    level(surface,points(np.arange(0,19),669),1.65)
    for u in range(659,672,2):
        level(surface,points(np.arange(52,237.5,.5),u),1.974)
    for t in np.arange(239,252,1.5):
        _,h=surface.hits(points(t,np.linspace(659,673,29)))
        assert h.max(1).min()>2.84,'hole in bank'
    print('Lower bridge, water stop, dry verge and upper pond separated')
    pond=tri[np.isclose(y,2.28,atol=.0001,rtol=0).all(1)]
    pond_bank(Surface(model,(1,)),Surface({1:pond},(1,)))


def pond_bank(terrain,water):
    # Sample a band around the entire hill pond, including both junctions
    # of the road embankment and the hillside. Intersect only horizontal
    # water faces: the graded bank can itself cross the water elevation.
    perimeter=np.array(upstream.POND)
    assert len(perimeter)==64
    count=0
    for i,(a,b) in enumerate(zip(perimeter,np.roll(perimeter,-1,axis=0))):
        dx,dz=b-a
        inward=np.array([-dz,dx])/np.linalg.norm(b-a)
        edge=np.linspace(a,b,51)[1:-1]
        for offset,minimum in ((.38,2.279),(.1,2.279),(-.042,2.299),
                               (-.25,2.299),(-.63,2.48),(-.88,2.48)):
            coords=edge+offset*inward
            hits=terrain.hits(coords)[1].max(1,initial=-np.inf)
            wet=np.isfinite(water.hits(coords)[1]).any(1)
            gap=(hits<minimum)|(wet!=(offset>0))
            assert not gap.any(), ('pond bank',i,offset,coords[gap][0],hits[gap][0])
            count+=len(coords)
    print('Hill pond:',len(perimeter),'edges,',count,'wet and dry bank probes')
    # A diagonal slit at a mitre can fit between adjacent normal profiles.
    # Check both wall/grass junctions with fixed, independent drawing bounds.
    holes=[]
    bounds=((497,499.88,122.68,124.08),(557.76,558.83,125.32,126.88))
    for x0,x1,z0,z1 in bounds:
        grid=np.meshgrid(np.linspace(x0,x1,93),np.linspace(z0,z1,69))
        pts=np.stack(grid,axis=-1).reshape(-1,2)
        heights=terrain.hits(pts)[1].max(1,initial=-np.inf)
        holes.append(int(np.count_nonzero(heights<2.279)))
    assert not any(holes), ('open bank seams',holes)
    print('Bank junctions:',len(bounds)*len(pts),'grid points, no exposed subgrade')


def courts(model):
    sport=Surface(model,(2,))
    def at(x,z):
        return points(276-7.3821948*np.asarray(x),770-7.3821948*np.asarray(z))
    # Each purple standard carries two opposed rims. Check all four rings
    # on the gate side and two volleyball net tapes on the opposite side.
    for sign in (-1,1):
        x=3.464*sign
        for rim in (-1,1):
            level(sport,at(15.37,.11-(x+rim*.597+.053)),7.606)
        level(sport,at(15.37+sign*.89,[-.63,.6]),3.934)
        z=-.25+2.35*sign
        level(sport,at([-16.5,-15.77,-15],z),7.062)
        level(sport,at(-15.29,[z-.84,z+.94]),3.942)
    # Track at both bends, including the inner and outer lanes.
    for sign in (-1,1):
        a=np.linspace(-np.pi/2,np.pi/2,151)
        for r in np.linspace(8.37,10.30,8):
            level(sport,at(sign*(10.81+r*np.cos(a)),r*np.sin(a)),3.822)
    print('Gate court, 4 rims, two volleyball nets, both bends and all eight lanes')


def stand(model, ground):
    # Independently trace the opening at each end of the rail, across the
    # apron and up to the last seat. A hidden half-step must fail even if
    # the next full-height row is present.
    def coords(x,z):
        return points(276-7.3821948*x,770-7.3821948*(np.asarray(z)-1.18))

    n=0
    for side in (-1,1):
        for x in side*np.linspace(4.07,4.53,7):
            z=np.r_[np.linspace(-9.36,-9.54,14),
                    -9.55-.19*(np.arange(12*11)+.5)/11, -11.87]
            heights=np.r_[np.full(14,3.822),np.repeat(
                [4.266,4.710,5.202,5.694,6.186,6.678,7.170,7.662,8.154,8.646,9.138,9.630],11),
                9.63]
            n+=clearance(ground,coords(x,z),heights,2,.035,3.4,.012)
    seats=Surface(model,(2,))
    for row in range(6):
        y=4.71+.984*row
        level(seats,coords(np.arange(-18,19)*.214,-9.76-.38*row),y+.228)
    print('Stand: 222 seats, 12 steps per side,',n,'apron and aisle probes')


def run(path):
    model=meshes(path)
    ground=Surface(model,tuple(model))
    courts(model)
    stand(model,ground)
    basins(model,ground)
    bridge(ground)
    road(ground)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model',type=Path,nargs='?',default=ROOT/'stjz.glb')
    run(parser.parse_args().model)
