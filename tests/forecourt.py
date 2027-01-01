"""Exercise both levels of the west library entrance and the court paths.
All samples come from the exported GLB, including planting and railing meshes.
"""
from pathlib import Path
import argparse
import numpy as np
from terrain import ROOT, Surface, meshes


def transform(origin, angle, x, z):
    c,s=np.cos(angle),np.sin(angle)
    return np.array(origin)+[x*c+z*s, -x*s+z*c]


def pavilion(x,z):
    return transform((196,232),.655+np.pi/2,x,z)


def library(x,z):
    return transform((286.3076,245.6924),.46,x,z)


def check_garden(ground):
    """Read the cross-section from the stone to the clear walk in front."""
    def heights(points):
        _,hits=ground.hits(np.array(points))
        return hits.max(axis=1)-22.17

    crest=heights([pavilion(*transform((-6.87,4.16),-.209,x,0))
                   for x in np.linspace(-1.88,1.88,21)])
    assert 2.0<crest.min()<crest.max()<2.68, ('Pavilion stone',crest)
    assert crest[10]>max(crest[0],crest[-1])+.15, ('Stone profile',crest)
    lawn=heights([pavilion(-6.3,z) for z in np.linspace(4.6,5.97,13)])
    assert .32<lawn[-1]<lawn[0]<.66 and np.all(np.diff(lawn)<0), ('Lawn slope',lawn)
    print(f'Pavilion garden: stone crest {crest.max():.2f}, lawn falls {lawn[0]-lawn[-1]:.2f}')


def check(model):
    ground=Surface(model,(1,6,8,9,10,13,18,23,36,37))
    check_garden(ground)
    total=0

    def check_run(label,start,end,levels,width=1,steps=0):
        nonlocal total
        dx,dz=np.subtract(end,start)
        length=np.hypot(dx,dz)
        normal=np.array([-dz,dx])/length
        peak=0
        for d in (-width,0,width):
            pts=np.linspace(start,end,int(np.ceil(length/.04))+1)+d*normal
            total+=len(pts)
            _,h=ground.hits(pts)
            # Restrict the vertical search to just above the highest tread,
            # then check the head clearance separately under the galleries.
            y=np.where(h<max(levels)+.69,h,-np.inf).max(1)
            assert np.isfinite(y).all() and np.max(np.abs(y[[0,-1]]-levels))<.09, (
                label,d,'endpoint or gap',y[[0,-1]])
            rise=np.diff(y)
            peak=max(peak,abs(rise).max())
            assert np.count_nonzero(rise>.105)==max(steps,0), (label,d,'rises')
            assert np.count_nonzero(rise<-.105)==max(-steps,0), (label,d,'drops')
            assert peak<(.36 if steps else .105), (label,d,'abrupt edge',peak)
            blocked=((h>y[:,None]+.08)&(h<y[:,None]+2.6)).any(1)
            assert not blocked.any(), (label,d,'clearance',pts[blocked][:2])
        print(f'{label}: 3 profiles, {steps:+d} steps, largest change {peak:.3f}')

    check_run('Library up',library(0,-47.4),library(0,-39.195),(22.25,25.47),steps=13)
    check_run('Library down',library(7.36,-46.8),library(7.36,-39.28),(22.27,19.65),.86,-9)
    check_run('Pavilion',pavilion(8.27,19.41),pavilion(8.27,-2),(22.53,26.87),steps=14)
    check_run('Landing',pavilion(8.27,-2),pavilion(.1,-2),(26.87,26.87),.60)
    check_run('Lower return',(206,237.6),(206,220),(22.46,22.37))
    check_run('Beside the stone',(203.43,231.3),(203.43,227.25),(22.42,22.21),.6)
    check_run('Crossing',(191,207.8),(200.63,199.9),(22.49,22.40))
    check_run('Second block',(200.6,199.92),(200.75,183.44),(22.4,22.18))
    check_run('Rock garden',(197.1,203),(225.6,204.89),(22.42,22.48))
    check_run('Volleyball',(225.7,187.67),(234,187.67),(22.48,22.63))
    check_run('Between courts',(251.4,185.96),(263,185.96),(22.63,22.70))
    print(f'33 profiles, {total} samples')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model',type=Path,nargs='?',default=ROOT/'stjz.glb')
    check(meshes(parser.parse_args().model))
