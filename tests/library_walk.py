"""Check the Kelun junction and the path around the library's west corner.

Run python tests/library_walk.py [path/to/stjz.glb]. Heights and control
points describe the model in local drawing units, not survey coordinates.
"""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


# Independent reference in (x, z, height). Continue beyond the last paving
# edge onto the lower lawn to catch a drop at the end of an otherwise good path.
ROUTE = np.array([
    (240, 212, 22.54), (241.7, 213.7, 22.565), (245, 217, 22.31),
    (246.1, 219.75, 22.21), (246.4, 222.85, 22.11), (247.9, 225.35, 21.67),
    (255.1, 232.55, 19.34), (256.5, 233.95, 19.17), (257.6, 235.05, 19.11),
    (258.4, 235.85, 19.10),
])


def profile(offset):
    # Intersect the two parallel offsets at each turn to keep the probe
    # the same distance from both segments, even on the inside of the bend.
    direction = np.diff(ROUTE[:, :2], axis=0)
    normals = np.column_stack((-direction[:, 1], direction[:, 0]))
    normals /= np.linalg.norm(normals, axis=1, keepdims=True)
    corner = normals[:-1] + normals[1:]
    corner /= np.sum(corner * normals[1:], axis=1, keepdims=True)
    path = ROUTE.copy()
    path[:, :2] += offset * np.vstack([normals[0], corner, normals[-1]])
    samples = []
    for a, b in zip(path, path[1:]):
        n = int(np.ceil(np.linalg.norm(b[:2] - a[:2]) / .04))
        samples.append(np.linspace(a, b, n, endpoint=False))
    return np.vstack([*samples, path[-1]])


def check_kelun_junction(model):
    # The wall cap used to clip the building side of the lane without
    # touching its centre. Include the masonry as well as the road surface.
    surface = Surface(model, (1, 9, 37))
    start = (170, 199)
    failures = []
    for label, end, offsets in (
        ('Kelun wall cap', (202, 212), (0, 1.25, 1.5, 2)),
        ('Kelun downhill fork', (167, 210), (-1, 0, 1)),
    ):
        dx, dz = np.subtract(end, start)
        length = np.hypot(dx, dz)
        normal = np.array([-dz, dx]) / length
        centre = np.linspace(start, end, int(np.ceil(length / .025)) + 1)
        peak = 0
        for offset in offsets:
            points = centre + offset * normal
            _, hits = surface.hits(points)
            y = hits.max(axis=1)
            assert np.isfinite(y).all(), ('missing paving', label, offset)
            step = np.abs(np.diff(y))
            i = step.argmax()
            peak = max(peak, step[i])
            if step[i] > .1:
                failures.append((label, offset, points[i].round(3), y[i:i+2].round(3)))
        print(f'{label}: {len(offsets)} profiles, {len(offsets)*len(centre)} rays, '
              f'max adjacent rise/fall {peak:.3f}')
    assert not failures, failures


def check(model):
    check_kelun_junction(model)
    surface = Surface(model, (1, 8, 13))
    total, peak = 0, 0
    for offset in np.linspace(-2.2, 2.2, 9):
        points = profile(offset)
        groups, hits = surface.hits(points)
        y = hits[:, groups == 1].max(axis=1)
        error = np.abs(y - points[:, 2])
        assert error.max() < .06, ('path height', offset, points[error.argmax()], error.max())
        step = np.abs(np.diff(y))
        assert step.max() < .05, ('broken paving', offset, points[step.argmax()], step.max())
        assert abs(y[-1] - 19.10) < .01, ('lower lawn', offset, y[-1])
        # Also reject the footprint of the library corner. A ray inside
        # the solid wing could otherwise miss its vertical walls entirely.
        assert not np.isfinite(hits[:, groups == 8]).any(), ('library wall', offset)
        cover = hits[:, groups == 13] - y[:, None]
        assert not ((cover > .05) & (cover < 3)).any(), ('planting in path', offset)
        total += len(y)
        peak = max(peak, step.max())
    print(f'West library walk: 9 profiles, {total} rays, max adjacent rise/fall {peak:.3f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT / 'stjz.glb')
    check(meshes(parser.parse_args().model))
