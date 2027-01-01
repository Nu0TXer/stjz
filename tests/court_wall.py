"""Check the finished wall and two flights below the third teaching block."""
import argparse
from pathlib import Path

import numpy as np

from landmarks import meshes


def check(model):
    third = model[11].reshape(-1,3,3)

    def inscription(z, y, n, pitch, height):
        # Each run must face the courts and fit on its own painted surface.
        line = third[(abs(third[:,:,2]-z)<.0002).all(1)
                     & (abs(third[:,:,1]-y)<height*.55).all(1)]
        assert len(line) > n*10, ('missing inscription',z)
        facing = np.cross(line[:,1]-line[:,0],line[:,2]-line[:,0])[:,2]
        assert (facing>0).all(), ('inverted strokes',z)
        x = line[:,:,0].mean(1)
        for centre in 328.78+(np.arange(n)-(n-1)/2)*pitch:
            glyph = line[abs(x-centre)<pitch/2]
            assert len(glyph) and abs(glyph[:,:,0]-centre).max()<pitch/2, centre
            assert np.ptp(glyph[:,:,0])>.55*height, ('narrow character',centre)
        return len(line)

    lettering = (inscription(148.82,32.26,5,1.69*1.12,1.69)
                 + inscription(148.649,36.07,24,.747*1.235,.747))
    assert lettering < 5000, ('unmerged inscription strips',lettering)
    # The fascia is above the retaining wall and in front of the upper rail.
    fascia = third[(abs(third[:,:,2]-148.63)<.0002).all(1)
                   & (abs(third[:,:,1]-36.07)<.63).all(1)]
    assert len(fascia)==2 and np.ptp(fascia[:,:,0])>23

    # Each gold centre is a pair of triangles. Find them by shape and
    # offset, so this test does not depend on material or vertex ordering.
    width, height, depth = np.ptp(third,axis=1).T
    centres = third[(abs(width-.39916)<.001) & (abs(height-.81)<.001)
                    & (abs(depth-.06852)<.001)]
    assert len(centres)==16, 'expected four pairs of red diamond markers'
    flags = model[35].reshape(-1,3,3)

    # The rail and planting strip face the relief along the lower flight.
    # Use their horizontal envelopes below the flags, including the foot.
    def lower_side(faces):
        x,y,z = faces.reshape(-1,3).T
        return x[(x>344)&(x<347)&(z>164.45)&(z<176.25)&(y>21.9)&(y<30)]

    edge = lower_side(third).min()
    relief = lower_side(flags).max()
    assert .04 < edge-relief < .10, ('hedge to flag relief', edge-relief)
    print(f'Lower stair and flag relief: {edge-relief:.4f} clear')
    for side in (-1,1):
        row = centres[(centres[:,0,0]-352.55)*side>0]
        assert len(row)==8
        for z in (160.609,157.969,155.329,152.689):
            pair = row[abs(row[:,:,2].mean(1)-z)<.05]
            assert len(pair)==2
            x,y,_ = pair.mean((0,1))
            assert abs(x-352.55)>.60+5.965+.086, 'marker overlaps stair rail'
            lo,hi = np.array((x,y,z))+np.array([[-.60,-.98,-.17],[.60,.58,.11]])
            assert not ((flags.max(1)>lo)&(flags.min(1)<hi)).all(1).any(), (
                'marker touches flag platform',side,z)
    print(f'Third teaching block: {lettering} text triangles and 8 clear markers')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model',type=Path,nargs='?',
                        default=Path(__file__).resolve().parents[1]/'stjz.glb')
    check(meshes(parser.parse_args().model))
