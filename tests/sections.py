"""Check the spatial relationships on the exported campus, not the source plans."""
import numpy as np

from gym_walk import plan
from terrain import ROOT, Surface, meshes

model = meshes(ROOT/'stjz.glb')
shell, pool, court, library = (Surface(model,(i,)) for i in (20,40,41,42))


def heights(section,x,z):
    return section.hits(np.atleast_2d(plan(*np.broadcast_arrays(x,z),gym=True)))[1]


# Follow the broad stairs to the second level and across the court. Sample
# below the door headers on the exterior, then again in the isolated section.
xs = np.linspace(-2.1,2.1,19)
for section in (shell,court):
    hits = heights(section,xs,19.46)
    assert np.allclose(np.where(hits<22,hits,-np.inf).max(1),21.50,atol=.026)
# Changing views at the door must not move the top four treads.
# Straddle each tread centre to catch a different run in the cutaway.
for i in range(4):
    z=20.32+(i+np.array([.18,.50,.82]))*6.72/19
    for x in (-12.,0.,12.):
        for section in (shell,court):
            hits=heights(section,x,z)
            top=np.where(hits<22,hits,-np.inf).max(1)
            assert np.allclose(top,21.50-i*.224,atol=.013), ('upper treads',i,x,top)

# Follow each side of the near stanchion, not through the post.
for x in (-1.63,1.63):
    walk=heights(court,x,np.linspace(0,19.46,201)).max(1)
    assert walk.min()>=21.49 and walk.max()<=21.59, 'entrance to centre court'
assert np.allclose(heights(pool,0,np.linspace(-8.6,8.6,120)).max(1),17.17,atol=.13)
assert model[40][:,1].max()<21.5, 'pool above second storey'

# Local -X is on the left as one enters at +Z.
z = np.linspace(-4.3,4.3,31)
assert np.allclose(heights(court,-22.4,z).max(1),28.57,atol=.02), 'stage curtain'
assert heights(court,23,z).max()<24, 'stage mirrored'
for side in (-1,1):
    boards = heights(court,np.linspace(-.91,.91,17),11.766*side).max(1)
    assert np.isclose(boards.max(),26.255,atol=.02) and boards.min()>25.64, 'near and far boards'
    # No badminton net across the front or back approach.
    clear=heights(court,np.linspace(-9,9,181),side*9.18).max(1)
    assert clear.min()>21.49 and clear.max()<21.60, 'unexpected net in approach'
for x in (12.64,20.65):
    tape=heights(court,x+np.linspace(-2.9,2.9,37),0).max(1)
    assert np.allclose(tape,23.204,atol=.01), 'two right-hand badminton nets'
    assert heights(court,-x,0).max()<23, 'unexpected left-hand net'
# Count actual runs of elevated net tape in the sports area.
tape=heights(court,np.arange(-17,26,.05),0).max(1)
segments=np.diff(np.r_[0,np.isclose(tape,23.204,atol=.01),0])
assert (segments==1).sum()==2

# Relative checks only. No real floor number implied.
def hall(x,z):
    return library.hits(np.array(np.broadcast_arrays(286.3-x,206.4-z)).reshape(2,-1).T)[1].max(1)


rows = hall(.362,-1.38+1.22*np.arange(9))
assert np.allclose(np.diff(rows),.19,atol=.005), 'raked seating'
assert np.allclose(hall(-5.32,-5.55)-hall(0,-5.55),1.35,atol=.02), 'lectern'
assert np.allclose(hall(6.59,-7.18)-hall(0,-7.18),1.51,atol=.02), 'piano'
print('Pool below broad landing, left stage, near/far baskets, two right-hand nets and auditorium passed')
