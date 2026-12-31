"""Check the five roof returns in the exported east dormitory group.

Coordinates are model units. These checks preserve the layout inferred from
the dated imagery, not surveyed elevations or a particular use of the roofs.
"""
import argparse
from math import hypot
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


# Short edges in the original drawing frame. © OpenStreetMap contributors.
# Each tuple records two edge endpoints, then the nominal unadorned roof.
COURT = {
    95: (106.8,71.6,120.2,76.2,71.84),
    96: (134.4,81.5,147.4,85.7,71.84),
    97: (169.6,84.4,181.2,88.6,69.9),
    98: (170.7,44,181.3,47.8,65.28),
    99: (207.3,84.3,220.4,88.9,69.9),
}
WOODS = {
    95: (138.5,37.1,118.5,29.7,71.84),
    96: (164.7,44.6,150.5,40.5,71.84),
}


def check(model):
    roofs = Surface(model, (28,))

    def sample(edge, u, v):
        x,z,X,Z,top = edge
        length = hypot(X-x,Z-z)
        c,s = (X-x)/length,(z-Z)/length
        points = np.column_stack(((x+X)*.5+c*u+s*v, (z+Z)*.5-s*u+c*v))
        return roofs.hits(points)[1].max(axis=1)-top

    count = 0
    for key,edge in WOODS.items():
        # Transverse gaps must remain visible through the bars. Checking
        # three strips rejects both a solid replacement and a lone ridge.
        for u in (-4,0,4):
            h = sample(edge,u,np.linspace(-.23,-5.95,161))
            high = h>2
            assert h.min()>-.01 and h.max()<2.5, (key,u,h.min(),h.max())
            assert np.count_nonzero(high[1:] & ~high[:-1]) == 7, (key,u)
            assert h.min()<.1 and sample(edge,u,-8)[0]>2, (key,u)
            count += len(h)+1
        h = sample(COURT[key],np.array([-3.6,2.5,2.5]),np.array([-4,-4,-.65]))
        assert 2.45<h[0]<2.7 and .3<h[1]<.45 and 1<h[2]<1.45, (key,h)
        count += len(h)
    for key in (97,99):
        h = sample(COURT[key],0,np.linspace(-.33,-4.78,121))
        high = h>2
        assert np.count_nonzero(high[1:] & ~high[:-1]) == 4, key
        # The inset stops short of the outer parapet.
        assert h.min()>-.01 and .3<h[22:-10].min()<.4, (key,h.min())
        count += len(h)
    assert 2.18<sample(COURT[98],0,-5.6)[0]<2.36
    assert .27<sample(COURT[99],21,-26)[0]<.33
    assert .29<sample(COURT[97],7,-39.2)[0]<.4
    print(f'Five east roofs: {count+3} probes, court returns and open grilles passed')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model',nargs='?',type=Path,default=ROOT/'stjz.glb')
    check(meshes(parser.parse_args().model))
