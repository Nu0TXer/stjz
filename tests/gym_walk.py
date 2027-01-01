"""Trace the two pitches, sloped forecourt and gym stairs on exported geometry.

+x points right as seen from the gym facing the first classroom block. All
references are drawing units, independent of the model-building functions.
"""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


def plan(x,z,gym=False):
    a = -.22 if gym else -2.93
    c,s = np.cos(a),np.sin(a)
    if gym:
        x,z = 1.055*x,1.14*z
    x0,z0 = (12,59) if gym else (5.5,154.4)
    return np.array([x0+c*x+s*z,z0+c*z-s*x]).T


def check(model):
    surface = Surface(model,(1,3,13,20,28,33))
    probes = 0

    def floor(points,cap=22.4):
        nonlocal probes
        probes += len(points)
        _,heights = surface.hits(points)
        return np.where(heights<cap,heights,-np.inf).max(axis=1)

    # Basketball backboard frames and volleyball posts. The two halves of
    # the net must have a continuous high white tape, clear of any trees.
    sports = Surface(model,(3,))
    def fixture(x,z):
        return sports.hits(plan(np.array(x),np.array(z)))[1].max(axis=1)

    assert np.allclose(fixture([-17.195,9.915],[36.37]*2),23.25,atol=.085), 'backboards'
    assert np.allclose(fixture([7.82,19.92],[61.0]*2),21.92,atol=.04), 'posts'
    assert np.allclose(fixture(np.linspace(8,19.7,45),np.full(45,61.)),21.75,atol=.025), 'net'
    for rows,cols in [((-15.93,8.65),(28.8,43.94)),((8.39,19.34),(50.7,71.3))]:
        # End the unobstructed sample just inside the basket rims.
        for z in np.linspace(*cols,71):
            if abs(z-61)<.1:
                continue
            y = floor(plan(np.linspace(*rows,53),z),25)
            assert np.all((y>18.23)&(y<18.36)), ('playing area',z,y.min(),y.max())

    for x in np.linspace(-25,3,15):
        z = np.linspace(48.45,66.35+.395*x,460)
        y = floor(plan(x,z))
        assert abs(y[0]-18.21)<.04 and abs(y[-1]-17.23)<.045, ('ends',x,y[[0,-1]])
        assert abs(np.diff(y)).max()<.12 and y.min()>17.14, ('grade',x,y.min(),y.max())

    # A lengthwise walk on each side missed an exposed vertical edge
    # between the graded brick apron and the level volleyball surround.
    for z in np.linspace(49.04,66.2,21):
        x = np.linspace(2.6,6.9,121)
        y = floor(plan(x,z))
        assert y.min()>17.17 and abs(y[-1]-18.2)<.03, ('apron edge',z,y[[0,-1]])
        assert abs(np.diff(y)).max()<.06, ('cross slope',z,abs(np.diff(y)).max())

    # Cross the outside lane edge at the bend, including the narrowest
    # part beneath the red corner, then the return to the exercise slope.
    for z in [*np.linspace(66.25,82.45,55),71.54,72.78,77.04]:
        start=1.30765+(z-66.76361)*.57373
        x=np.linspace(start+.8,start+4.35,151)
        y=floor(plan(x,z),20)
        high=18.198-.967*max(0,z-77.04)/5.41
        assert abs(y[0]-17.23)<.03 and y.min()>17.17, ('loop shoulder',z,y.min())
        assert abs(y[-1]-high)<.09, ('court return',z,y[-1],high)
        assert abs(np.diff(y)).max()<.075, ('corner',z,abs(np.diff(y)).max())

    # Walk from the undercroft, past the noticeboard, across the drain and
    # around the bend. A centreline alone missed the old raised corner.
    for offset in np.linspace(-.68,.68,7):
        for a,b in [((offset,10),(offset,26)),((18.83+offset,28),(18.83+offset,48.4)),
                    ((-23,48.11+offset),(20,48.11+offset)),((5.6+offset,50),(5.6+offset,67))]:
            y = floor(plan(*np.linspace(a,b,401).T))
            assert y.min()>18.13 and y.max()<18.39 and abs(np.diff(y)).max()<.14, (a,b,y.min(),y.max())
        a,b = np.array([-9.8,89.4]),np.array([-24.1,73.5])
        normal = np.array([15.9,-14.3])/np.linalg.norm(b-a)
        # Check the same headroom as the gate walk under the tree canopy.
        y = floor(np.linspace(a,b,520)+normal*offset*2.15,17.23+2.55)
        assert np.allclose(y,17.23,atol=.105), ('ring bend',offset,y.min(),y.max())

    for x in np.linspace(-11,11,11):
        # End at the landing for the two lines aligned with the piers.
        # The other nine continue between the piers to the three door bays.
        stop = 20.28 if abs(abs(x)-4.74)<.73 else 19.36
        y = floor(plan(x,np.linspace(30.2,stop,520),gym=True))
        rise = np.diff(y)
        steps = rise[rise>.16]
        assert len(steps)==19 and np.allclose(steps,.231,atol=.023), ('stairs',x,steps)
        assert rise.min()>-.16, ('approach',x,rise.min())
        assert abs(y[-1]-21.5)<.025 and abs(y[0]-17.23)<.15, ('landing',x)
    # At the very ends an oblique road once swallowed the bottom riser.
    # Follow the landing out to the clipped hedges and test the full apron.
    for side in (-1,1):
        for x in np.linspace(11.45,13.39,6):
            z=np.linspace(29.32,20.29,560)
            y=floor(plan(side*x,z,gym=True))
            rises=np.diff(y)
            steps=rises[rises>.09]
            assert len(steps)==19 and np.allclose(steps,.224,atol=.017), ('edge',x,steps)
            assert abs(y[0]-17.24)<.04 and y.min()>17.2, ('stair foot',x,y.min())
        z=np.linspace(27.02,20.34,197)
        cheek=floor(plan(side*13.85,z,gym=True),23)
        hedge=floor(plan(side*14.55,z,gym=True),23)
        assert np.allclose(cheek,17.82+(27.04-z)*4.34/6.72,atol=.015)
        assert np.allclose(hedge-cheek,.41,atol=.047), 'planter top'
    for x in np.linspace(-31.6,-28.8,15):
        y=floor(plan(x,np.linspace(43.11,56.94,393)),19.9)
        assert y[0]>18.17 and y.min()>17.16, ('outer bend',x,y.min())
        assert abs(y[-1]-17.23)<.06 and abs(np.diff(y)).max()<.08, ('outer paving',x)
    # The upper landing runs in front of both inner piers and between
    # the two short railings. Catch low barriers as well as missing paving.
    for z in np.linspace(19.79,20.48,5):
        y = floor(plan(np.linspace(-13.36,13.36,419),z,gym=True),24.05)
        assert np.allclose(y,21.50,atol=.026), ('crosswalk',z,y.min(),y.max())
    hall = Surface(model,(20,))
    for x in (-13.98,13.98):
        rail = hall.hits(plan(x,np.linspace(18.69,20.25,59),gym=True))[1]
        assert np.allclose(np.where(rail<23,rail,-np.inf).max(1),22.6465,atol=.018), ('side guard',x)
    lamps=hall.hits(plan(np.array([-16.34,-15.69,-15.04]),26.07,gym=True))[1]
    tops=np.where(lamps<21.6,lamps,-np.inf).max(1)
    assert np.allclose(tops,[20.414,20.994,20.414],atol=.016), ('globe lamps',tops)
    print(f'Left basketball, right volleyball, 19 rises, {probes} ground probes passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model',nargs='?',type=Path,default=ROOT/'stjz.glb')
    check(meshes(parser.parse_args().model))
