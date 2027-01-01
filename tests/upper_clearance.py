"""Clearance of the sloping road behind Third and the branch to December Ninth.

The anchors are in model coordinates. They test the exported geometry, not
a survey of the hillside. Run python tests/upper_clearance.py.
"""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes, relief


def check(model):
    # Include the ground, walls, projected window sills, railings and trees.
    surface = Surface(model, (1, 11, 13))
    # The two formerly obstructed spots are on opposite sides of the road.
    # Anchor each section separately, including the bend at the stair mouth.
    path = [(315.7, 101.66, 44.6), (323, 100.3, 43.84),
            (332.1, 98.67, 42.293), (355, 98.60, 38.40),
            (362.2, 94.4, 37.60), (365, 78, 35.6)]
    frames = relief.cross_sections(path)[1:-1]
    n = 0
    for a, b in zip(frames, frames[1:]):
        for offset in np.linspace(-2.30, 2.30, 13):
            ends = [(x+nx*offset, z+nz*offset, h) for x,h,z,nx,nz in (a,b)]
            p = np.linspace(*ends, 151)
            line = p[:, :2]
            groups, hits = surface.hits(line)
            delta = hits - p[:, 2, None]
            missing = np.abs(delta[:, groups == 1]).min(1) > .14
            assert not missing.any(), ('road edge', line[missing][:2])
            blocked = (delta > .15) & (delta < 3.7)
            if blocked.any():
                j, k = np.argwhere(blocked)[0]
                raise AssertionError(('rear road', groups[k], line[j], delta[j, k]))
            n += len(line)
    print('Third rear road:', n, 'clearance samples across 4.60 units')

    # Follow the approach over the dropped curb. The first rise starts
    # behind the carriageway. The last tread and upper fork must be flush.
    start, end = np.array([357.27, 97.276]), np.array([351.15, 86.46])
    dx, dz = end - start
    normal = np.array([-dz, dx]) / np.hypot(dx, dz)
    for offset in np.linspace(-.8, .8, 7):
        line = np.linspace(start, end, 451) + offset * normal
        _, hits = surface.hits(line)
        y = np.where(hits < 46, hits, -np.inf).max(axis=1)
        assert np.isfinite(y).all() and abs(y[0]-38.14) < .15
        assert abs(y[-1]-43.26) < .04
        dy = np.diff(y)
        steps = np.flatnonzero(dy > .20)
        assert len(steps) == 8 and dy.min() > -.045 and dy.max() < .70, offset
        assert 3.63 < np.linalg.norm(line[steps[0]] - line[0]) < 3.93, offset
        assert np.ptp(y[-60:]) < .04, ('upper fork', offset)
    print('December Ninth approach: 7 profiles, 8 clear rises, level fork')

    # Between the fence and the July First footpath, the old crest and
    # terrace diverged by a narrow strip, exposing the y=35 subgrade.
    bank = Surface(model, (1,))
    patch = np.array([(x, z) for x in np.linspace(283.8, 305, 94)
                      for z in np.linspace(73.55, 75.98, 59)])
    for line in np.array_split(patch, 94):
        top = bank.hits(line)[1].max(1)
        assert top.min() > 58.6, ('upper bank', line[top.argmin()], top.min())

    # A centreline check misses both the crown at the east stair turn
    # and the globe on the lower path. Check the inner and outer edges.
    count = 0
    for points, level, width in (
        ([(309.25, 83.82), (309.6, 79.58), (310.9, 76.1)], 60.16, 1.21),
        ([(290, 86.94), (299.6, 84.96), (302.31, 84.79)], 53.445, 1.12),
    ):
        for a, b in zip(points, points[1:]):
            dx, dz = np.subtract(b, a)
            normal = np.array([-dz, dx])/np.hypot(dx, dz)
            for offset in np.linspace(-width, width, 11):
                line = np.linspace(a, b, 101) + offset * normal
                _, heights = surface.hits(line)
                y = np.where(heights < level+3.5, heights, -np.inf).max(1)
                k = np.argmax(abs(y-level))
                assert abs(y[k]-level) < .05, ('turn clearance', line[k], y[k])
                count += len(line)
    print('Upper bank:', len(patch), 'points. East turn and July First walk:', count, 'points')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT/'stjz.glb')
    check(meshes(parser.parse_args().model))
