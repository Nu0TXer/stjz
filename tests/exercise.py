"""Probe the tree-side noticeboard and six equipment sites on the final GLB.

These anchors protect the agreed layout in the drawing frame. They do not
estimate real-world measurement error. Run with python tests/exercise.py.
"""
from math import pi
import numpy as np

from gym_walk import plan
from terrain import ROOT, Surface, meshes

model=meshes(ROOT/'stjz.glb')
ground=Surface(model,tuple(model))
probes=0


def levels(points,cap,surface=ground):
    global probes
    probes+=len(points)
    _,h=surface.hits(points)
    return np.where(h<cap,h,-np.inf).max(axis=1)


def walk(points,low,high,step=.115):
    y=levels(points,low+3.8)
    assert y.min()>=low and y.max()<=high, (points[0],y.min(),y.max())
    assert abs(np.diff(y)).max()<step, (points[0],abs(np.diff(y)).max())
    return y


# Court-side notices. Span the eaves and sample the gap left by the old
# counter all the way past the hoop. The board must be beyond the path.
block=Surface(model,(3,))
roof=levels(plan(21.81,np.linspace(31.4,47,80)),26,block)
assert np.allclose(roof,21.79,atol=.06), 'noticeboard roof'
for x in np.linspace(14.5,20.12,11):
    walk(plan(x,np.linspace(29.5,47.22,222)),18.16,18.28)

# Follow the actual sides of the tapered ramp, not a vertical cut through
# its diagonal retaining wall. The lower seat is level with the gym loop.
for u in np.linspace(.05,.95,11):
    x0=10.03+11.39*u
    x1=13+9.33*u
    points=plan(np.linspace(x0,x1,185),np.linspace(76.96,82.72,185))
    y=walk(points,17.2,18.24,.055)
    assert y[0]-y[-1]>.94 and np.diff(y).max()<.02
walk(plan(np.linspace(10.61,19,220),82.7),17.17,17.32)

# Imported locations are not used here. Independent control points keep the
# two track ends distinct, and keep the upper pair off the library terrace.
zones=[
    ('First slope',1,-30.84,75.36,17.2355,-2.93,10.22),
    ('Second high courts',1,152.64,122.4,33.1295,pi/2,13.34),
    ('Dining junction',1,394.86,119.61,22.4675,-pi/2,11.52),
    ('Mountain bend',2,518.75,159.75,2.98,-3*pi/4,11.81),
    ('Inside corner',2,509.25,347.25,2.75,pi/4,13.88)
]
for name,group,x,z,y,a,w in zones:
    def world(u,v):
        u,v=np.broadcast_arrays(u,v)
        return np.column_stack((x+u*np.cos(a)+v*np.sin(a),z-u*np.sin(a)+v*np.cos(a)))
    surface=Surface(model,(group,))
    for u,v,h in [(-w/2+2,0,3.53),(-w/2+4.24,0,3.02),
                  (w/2-2.41,-.455,1.865),(w/2-2.41,.455,1.865)]:
        top=levels(world(np.linspace(u-.81,u+.81,17),v),y+4.2,surface)
        assert np.allclose(top,y+h+.07,atol=.026), (name,u,v,top)
    # Clear strip on both sides. Include trees, walls, poles and handrails.
    for v in (-1.16,1.16):
        walk(world(np.linspace(-w/2+.09,w/2-.09,145),v),y+.024,y+.068)
    # Test the middle as well as the edges: one low branch originally
    # crossed the first exercise area without entering the gym loop.
    u,v=np.meshgrid(np.linspace(-w/2+.06,w/2-.06,51),np.linspace(-1.38,1.38,19))
    points=world(u.ravel(),v.ravel())
    ids,h=ground.hits(points)
    blocked=(h>y+.085)&(h<y+4.55)&(ids!=group)
    assert not blocked.any(), (name,'foreign geometry',points[blocked.any(1)][0])
    probes+=len(points)
    print(name,'two bar heights, paired rails and both edges clear')

def line(x,z):
    return np.column_stack(np.broadcast_arrays(x,z))


# Follow the two ways up at the dormitory end of Guoying. Probe the
# finished geometry independently of the generator's route constants.
for offset in (-1.85,0.,1.85):
    p=line(np.linspace(129,166,371),97.35+offset)
    y=levels(p,40.4)
    assert 4.76<y[-1]-y[0]<4.84 and abs(np.diff(y)).max()<.026, ('ramp',offset)
    assert np.diff(y).min()>-.005
for offset in (-.56,0.,.56):
    y=levels(line(np.linspace(143.86,157.3,265),101.51+offset),40)
    assert np.allclose(y[[0,-1]],[33.34,38.16],atol=.04)
    assert (np.diff(y)>.22).sum()==12 and np.diff(y).min()>-.04, ('court steps',offset)
# The square occupies the intermediate shelf below the portico.
y=levels(np.array([[131,115],[200,121],[236.52,108.13]]),47.15)
assert 4.3<y[1]-y[0]<5.4 and 8.4<y[2]-y[1]<9.1, ('terraces',y)

# Third block, level two. The grips run along the wall, with a separate
# pair of foot plates per span. Probe the plates just clear of the posts.
deck=41.989
third=Surface(model,(11,))
for z in (114,119,124,129,134):
    grip=levels(line(312.3,np.linspace(z-1.43,z+1.43,29)),deck+4.5,third)
    assert np.allclose(grip,deck+4.172,atol=.02), ('grip',z,grip)
    for pole in (z-1.56,z+1.56):
        plate=levels(line(312.3,pole+np.array([-.13,.13])),deck+.3,third)
        assert np.allclose(plate,deck+.12,atol=.021), ('foot plate',pole,plate)

# Sample the tiled mat and the space above it in short strips to bound
# memory use. The seam surface sits a little below the individual tiles.
for z in np.arange(111.5,136.5,2.5):
    x,t=np.meshgrid(np.linspace(308.36,316.24,33),np.linspace(z+.05,z+2.45,11))
    points=line(x.ravel(),t.ravel())
    ids,h=ground.hits(points)
    tile=((ids==11)&(h>deck+.03)&(h<deck+.065)).any(axis=1)
    assert tile.all(), ('missing mat',points[~tile][0])
    blocked=(ids!=11)&(h>deck+.085)&(h<deck+4.55)
    assert not blocked.any(), ('third block obstruction',points[blocked.any(1)][0])
    probes+=len(points)
for x in (307.65,307.85,308.05,316.5,316.92,317.35):
    walk(line(x,np.linspace(111,137.9,211)),deck-.015,deck+.025)
# The end by the court is fenced continuously, including the old stair
# mouth. No fragments of a flight may survive in front of the wall.
guard=levels(line(np.linspace(307.53,317.87,144),138.36),deck+2,third)
assert np.allclose(guard,deck+1.65,atol=.09), 'court-facing guardrail'
for z in (139.1,139.85,141.35,142.6):
    y=levels(line(np.linspace(307.6,315.43,95),z),deck+2)
    assert np.all(y<37.15), ('old terrace stair',z,y.max())
# Inspect the threshold and the lintel. Do not accept a drain or a raised
# sill across the level exit, or an ordinary barred window above it.
for z in (112.55,113.07,113.91,114.45):
    walk(line(np.linspace(316.43,318.035,87),z),deck-.02,deck+.02)
lintel=levels(line(318.011,np.linspace(111.99,114.98,45)),deck+5.26,third)
assert np.allclose(lintel,deck+5.03,atol=.02), 'level two door lintel'

# The road forks onto a separate landing, with a level walk to the white
# sail and an independent turn onto the descending basketball stair.
for offset in (-1.,0.,1.):
    approach=line(np.linspace(294.2,298.15,130)+offset*.7,
                  np.linspace(121.17,125.03,130)-offset*.715)
    walk(approach,43.58,43.77,.13)
    # The trees shade the steps. Measure overhead clearance separately
    # rather than interpreting the top of a crown as a walking surface.
    path=line(298.15+offset,np.linspace(125.93,141.85,391))
    tread=levels(path,47.2,Surface(model,(1,)))
    ids,h=ground.hits(path)
    gap=h[:,ids!=1]-tread[:,None]
    assert not ((gap>.08)&(gap<3.2)).any(), ('hill stair clearance',offset)
    assert np.allclose(tread[[0,-1]],[43.66,35.395],atol=.04)
    dy=np.diff(tread)
    assert dy.max()<.04 and dy.min()>-.38 and (dy<-.28).sum()==24, ('hill flight',offset,dy.min(),dy.max(),(dy<-.28).sum())
    walk(line(298.15+offset,np.linspace(132.48,133.99,36)),39.52,39.54)
    walk(line(np.linspace(298.15,336,473),142.19+offset*.76),35.37,35.42)
    walk(line(317.08+offset,np.linspace(142.28,145.35,121)),35.37,35.42)
    y=levels(line(np.linspace(317.1,300.56,413),145.35+offset),39.1)
    assert np.allclose(y[[0,-1]],[35.395,29.59],atol=.05)
    dy=np.diff(y)
    assert dy.max()<.04 and dy.min()>-.36 and (dy<-.27).sum()==18, ('court stair',offset)
    walk(line(np.linspace(308.08,309.71,39),145.35+offset),32.48,32.51)

# Relative constraints independent of the road generator. On the entire
# bend the road must remain higher than the mat, not dip below the door.
for offset in (-2.,-.55,.47,1.1,2.):
    points=line(np.linspace(263.15,286,130),np.linspace(135.27,129.98,130)+offset)
    y=levels(points,46.5)
    assert abs(np.diff(y)).max()<.065 and 1.84<y[-1]-y[0]<2.15
for offset in (-1.52,0.,1.52):
    for a,b in [((294.2,121.17),(308.85,102.18)),((308.85,102.18),(323,100.3))]:
        dx,dz=np.subtract(b,a)
        n=np.hypot(dx,dz)
        p=np.linspace(a,b,193)+offset*np.array([-dz,dx])/n
        y=levels(p,49)
        assert np.all((y>deck+1.2)&(y<deck+2.82)), ('road vs mat',p[y.argmin()],y.min(),p[y.argmax()],y.max())
        assert abs(np.diff(y)).max()<.12, ('bend',offset,p[abs(np.diff(y)).argmax()])

# Sample actual ground at both edges of the formerly hollow bay. The
# continuous seat below the tiles must start at or below the forecourt.
earth=Surface(model,(1,9,11))
for z in np.arange(105,120,.5):
    y=levels(line(np.linspace(301,317.9,86),z),46.7,earth)
    assert y.min()>40, ('missing hill',z,y.min())
for x in (308,311.7,316.7):
    pts=line(x,np.linspace(110.5,137,81))
    ids,h=third.hits(pts)
    assert ((h<35.39)&(h>34.7)).any(axis=1).all(), ('missing seat',x)
    probes+=len(pts)
# Keep the low path clear where the shoulder meets the stair wall.
for offset in (-.79,0.,1.03):
    p=np.linspace((291.8,144),(300.25,145.33),150)+[0,offset]
    y=levels(p,36.8,earth)
    assert y.min()>28.48 and y.max()<29.72 and abs(np.diff(y)).max()<.125, ('cross walk',offset,p[y.argmax()],y.max())
# Additional cross-sections at the dormitory stair, the short rear spur
# and the court entrance. Reject a rail or an isolated step at the turn.
for offset in (-.84,0.,.84):
    p=np.linspace((305.475,102.08),(303.402,74.44),541)+[offset,-.075*offset]
    y=levels(p,62,earth)
    assert np.allclose(y[[0,-1]],[44.56,60.16],atol=.06), (offset,y[0],y[-1])
    dy=np.diff(y)
    assert dy.min()>-.05 and dy.max()<.415 and (dy>.17).sum()==39, (
        'West ascent',offset,p[dy.argmax()],dy.max(),p[dy.argmin()],dy.min(),(dy>.17).sum())
    for z in (93.05,84.67):
        assert np.ptp(y[abs(p[:,1]-z)<.94])<.04, ('landing',offset,z)
    p=np.linspace((346.4,87.54),(310.6,83.96),681)+[-.1*offset,offset]
    y=levels(p,62,earth)
    assert np.allclose(y[[0,-1]],[43.26,60.16],atol=.06)
    dy=np.diff(y)
    assert dy.min()>-.05 and dy.max()<.45 and (dy>.17).sum()==39, ('East ascent',offset)
    for x in (335,322):
        assert np.ptp(y[abs(p[:,0]-x)<1.6])<.04, ('east landing',offset,x)
    walk(np.linspace((303.2655,72.62),(310.9,76.1),101)+[0,offset],60.09,60.2)
    y=levels(np.linspace((321.42,103.56),(321.25,108.68),139)+[offset,0],46,earth)
    assert np.allclose(y[[0,-1]],[44,deck],atol=.075)
    assert np.diff(y).max()<.06 and np.diff(y).min()>-.55
    walk(line(304.11+offset,np.linspace(147.47,152,106)),29.46,29.64)
    walk(line(np.linspace(300.81,304.13,88),148.19+offset*.57),29.46,29.63)
print('Third block: solid slope, elevated road, five grips, door, sealed edge, hill and court landings')

# A visitor should be able to turn off the *upper* intermediate landing
# and reach a genuine second-storey threshold without climbing a riser.
# Fix these points independently of the generated path, including both
# side lanes near the rear door and the joint beside the interrupted rail.
for offset in (-.87,0.,.87):
    for path,level in [
        ([(274.83,88.21),(279.2,87.4),(290,86.94),(299.6,84.96),(304.16,84.67)],53.445),
        ([(309.6,79.58),(313.4,78.6),(321,79.18),(329.3,80.37),
          (339.8,81.12),(344.1,81.25),(346.6,76.8),(348,61)],60.16)]:
        for a,b in zip(path,path[1:]):
            dx,dz=np.subtract(b,a)
            p=np.linspace(a,b,103)+offset*np.array([-dz,dx])/np.hypot(dx,dz)
            y=levels(p,level+3.28)
            assert abs(y-level).max()<.045, ('high walk',offset,p[abs(y-level).argmax()],y.min(),y.max())
    landing=line(np.linspace(274.92,276.57,36),88.04+offset)
    y=levels(landing,56.8,Surface(model,(4,)))
    assert np.allclose(y,53.445,atol=.007), 'missing second-storey threshold'
for x in (275,277,279,280):
    y=levels(line(x,np.linspace(59,112,312)),61,earth)
    assert y.min()>41.5, ('open seam beside Qiyi',x,y.min())
for x in range(233,282,3):
    y=levels(line(x,np.linspace(145,155,151)),44,earth)
    assert y.min()>27.1, ('open seam below motto',x,y.min())
print('Upper landing, second-storey threshold, dormitory walk and terrace infill checked')

# Separate ground-level area towards the dining halls.
for z in (115,119,123):
    walk(np.column_stack((np.linspace(388.94,392,121),np.full(121,z))),22.37,22.56)
for x in (392,394,396):
    walk(np.column_stack((np.full(121,x),np.linspace(111.27,114,121))),22.37,22.56)
print(f'Noticeboard, taper, six sites, side platform and junction: {probes} samples passed')
