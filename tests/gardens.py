"""Check the garden landings, memorials and the passage from the hall on the exported GLB."""
import numpy as np
from terrain import ROOT, Surface, meshes

data = meshes(ROOT/'stjz.glb')
surface = Surface(data, (1,5,8,13,38,39))


def library(u,v):
    return np.column_stack(np.broadcast_arrays(295.5+(u+v)/np.sqrt(2),
                                                236.5+(v-u)/np.sqrt(2)))


def check(points,low,high,ceiling=3.1):
    groups,hits = surface.hits(points)
    y = np.where(hits < low+ceiling, hits, -np.inf).max(axis=1)
    bad = np.where((y < low) | (y > high))[0]
    if len(bad):
        i = bad[0]
        raise AssertionError((points[i],y[i],low,high,groups[hits[i]==y[i]]))
    assert np.max(np.abs(np.diff(y))) < .16
    return len(y)


count=0
for offset in np.linspace(-.66,.66,7):
    # The old seated placeholder must have left the shared forecourt.
    count += check(library(np.linspace(19.1,29.6,264),9.15+offset),19.13,19.19)
    count += check(library(np.linspace(27,37,251),11.95+offset),19.13,19.19)
    # Walk across the main road to the wooden deck, then along its front.
    count += check(np.column_stack((np.full(181,375+offset),np.linspace(215,221.52,181))),
                   24.38,24.61)
    count += check(np.column_stack((np.linspace(372,393.6,541),np.full(541,221.157+offset))),
                   24.39,24.52)
print(count,'clear points on library paving and the deck approach')

# Plinths, low tablets and inscription stones stay on their own garden surfaces.
for i,points,y in [(38,library(34.5,8.3),19.178),
                   (38,library(np.array([21.5,25.2,30.2]),18.5),19.13),
                   (39,np.array([[375,223.293]]),24.50),
                   (39,np.array([[367.389,220.736]]),23.846)]:
    vals=Surface(data,(i,)).hits(points)[1]
    assert np.all(np.min(abs(vals-y),axis=1)<.065), (i,y)
    assert np.all(vals.max(axis=1)>y+.18)

# Aim at the two heads (the seated figure leans forward) and the booth roof.
for group,point,minimum,maximum in (
    (38,library(34.24,8.51),23.53,24.1),
    (39,np.array([[375,223.293]]),28.72,28.93),
    (39,np.array([[392.367,223.703]]),28.51,28.67),
):
    hits=Surface(data,(group,)).hits(point)[1]
    high=hits[hits<31].max()  # separate the figure from the canopy
    assert minimum<high<maximum,(point,high)
for x in (384,386,388):
    grid=np.column_stack((np.full(91,x),np.linspace(222.8,225.55,91)))
    hits=Surface(data,(39,)).hits(grid)[1]
    y=np.where(hits<27.6,hits,-np.inf).max(axis=1)
    assert (np.diff(y)>.18).sum()==3 and .63<y[-1]-y[0]<.72

# Slice just the vertical timber screen. A solid board with a painted circle
# would fail the centre and off-centre rays through the aperture.
screen=data[39].reshape(-1,3,3)
screen=screen[(np.abs(screen[:,:,2]-225.15)<.262).all(axis=1)]
section=Surface({39:screen[:,:,[0,2,1]]},(39,))
for y in [26.28,27,27.75]:
    x=np.array([372.95,374,375,376,377.05])
    _,hits=section.hits(np.column_stack((x,np.full_like(x,y))))
    assert np.isfinite(hits).any(1).tolist()==[True,False,False,False,True]
print('Two plinths, both stones, two tablets and the open timber screen passed')
