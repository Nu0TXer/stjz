"""Check the two low roofs and their contact with the west woodland slope.

Positions and clearances are in drawing units. The red and pale roofs are
separate from the dormitory group. Their floor heights are illustrative.
"""
import argparse
from math import cos, sin
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


def check(model):
    houses = Surface(model, (17,))
    hillside = Surface(model, (1, 13, 14))
    c, s = cos(.58), sin(.58)
    count = 0
    for name, centre, w, d in [('red', (74.6, 415.3), 12.4, 10.4),
                               ('pale', (88.4, 407.6), 13, 10)]:
        offsets = [(x,z) for x in np.linspace(-w/2-.2, w/2+.2, 41)
                   for z in np.linspace(-d/2-.2, d/2+.2, 33)]
        points = centre + np.array(offsets) @ np.array([[c, -s], [s, c]])
        _, walls = houses.hits(points)
        _, bank = hillside.hits(points)
        top = walls.max(axis=1)
        base = np.where(np.isfinite(walls), walls, np.inf).min(axis=1)
        ground = np.where(bank < 11.8, bank, -np.inf).max(axis=1)
        assert ((base < ground) & (ground > 10)).all(), (name, 'floating foundation')
        assert ((top > 15.7) & (top < 18)).all(), (name, 'roof extent')
        assert not ((bank > 11.9) & (bank < top[:, None]+.25)).any(), (name, 'canopy')
        if name == 'red':
            assert top[len(top)//2] > top[0]+1.1, 'red ridge'
        else:
            assert np.ptp(top) < .5, 'low pale roof'
        count += len(points)

    # Keep the break between the roofs, including both projecting eaves.
    gap = np.linspace([78.96, 405.9], [83.98, 416.3], 81)
    _, hits = houses.hits(gap)
    assert not np.isfinite(hits).any(), 'joined western roofs'
    print(f'West woodland: {count} foundation/roof probes, open gap and canopy clearance passed')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT/'stjz.glb')
    check(meshes(parser.parse_args().model))
