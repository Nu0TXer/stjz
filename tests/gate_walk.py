"""Check the inner gate, drive and landing independently of the outer stair treads."""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


def check(model):
    ground = Surface(model, (1, 12, 13))
    routes = [
        ('drive', 1., [(325.4, 267.9, 14.02), (335, 268.2, 14.02)]),
        ('stair landing', 2.4, [(335, 270.8, 14.02), (335, 268.2, 14.05)]),
        ('gate', 2.4, [(335, 268.2, 14.05), (335, 266.3, 14.06),
                       (335.26, 264, 15.15), (338.1, 256.55, 19.53),
                       (339, 254, 19.75), (344, 240, 20.77)]),
    ]
    total = 0
    for label, width, path in routes:
        for a, b in zip(path, path[1:]):
            dx, dz, _ = np.subtract(b, a)
            length = np.hypot(dx, dz)
            normal = np.array([-dz, dx]) / length
            centre = np.linspace(a, b, int(np.ceil(length/.04)) + 1)
            for offset in np.linspace(-width, width, 7):
                points = centre[:, :2] + normal*offset
                groups, h = ground.hits(points)
                above = h - centre[:, 2, None]
                # The library junction includes a raised kerb. The gate
                # itself and the side drive must both stay nearly level.
                limit = .29 if a[1] <= 256.55 else .19
                road = above[:, groups != 13]
                bad = (abs(road).min(axis=1) > limit) | (
                    (above > limit) & (above < 2.55)).any(axis=1)
                assert not bad.any(), (label, offset, points[bad.argmax()])
                total += len(points)
    # Distinct glazed finials above the two restored piers.
    piers = Surface(model, (12,))
    _, h = piers.hits(np.array([(330.07, 265.55), (339.93, 265.55)]))
    assert np.allclose(h.max(axis=1), 19.95, atol=.03), 'gate finials'
    print(f'Inner gate: two piers and {total} clear drive, stair landing and ramp probes')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT / 'stjz.glb')
    check(meshes(parser.parse_args().model))
