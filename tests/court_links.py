"""Cross-sections at July First, the garden, May First and the laboratory.

All coordinates and thresholds are in the local drawing frame. Compare
profiles in the exported GLB, including the two sides where centreline
probes cannot detect gaps or a planter, trunk or backstop occupying the way.
"""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


def check(model):
    surface = Surface(model, (1, 9, 13, 17, 22, 25))
    count = 0

    def strip(label, a, b, width, low, high, treads=0):
        nonlocal count
        delta = np.subtract(b, a)
        normal = np.array([-delta[1], delta[0]]) / np.linalg.norm(delta)
        worst = 0.
        for offset in np.linspace(-width, width, 9):
            p = np.linspace(a, b, 281) + normal * offset
            _, heights = surface.hits(p)
            count += len(p)
            # Cut above the headroom at the high end to skip overhanging
            # leaves. Keep all solid returns and support frames below it.
            y = np.where(heights < high + 3.45, heights, -np.inf).max(axis=1)
            assert np.isfinite(y).all(), (label, offset, 'missing surface')
            assert abs(y[0] - low) < .12 and abs(y[-1] - high) < .12, (label, offset, y[[0, -1]])
            dy = np.diff(y)
            worst = max(abs(dy).max(), worst)
            if treads:
                assert (dy > .32).sum() == treads, (label, offset, 'riser count')
                assert dy.max() < .71 and dy.min() > -.08, (label, offset, 'uneven rise')
            else:
                # A miter on a sloping road has distinct inside and outside
                # levels. Follow each side through the turn without a step.
                assert y.min() > low - .18 and y.max() < high + .18, (label, offset, 'grade')
                i = np.argmax(abs(dy))
                assert abs(dy[i]) < .13, (label, offset, p[i], dy[i])
        print(f'{label}: 9 profiles, max adjacent change {worst:.3f}')

    # Upper and lower flights meet a common landing from different angles.
    # On the left it extends almost two units beyond the cross path.
    strip('lower flight', (226.85, 163.1), (228.18, 156.94), 1.99, 22.46, 27.57, 8)
    strip('upper flight', (228.04, 154.96), (227.36, 142.9), 2.22, 27.57, 38.25, 21)
    strip('landing', (228, 156.92), (228, 154.69), 2.0, 27.57, 27.57)
    strip('cross path', (226, 156), (234, 155.81), .9, 27.57, 27.58)
    strip('court turn', (226.86, 163.97), (231.49, 163.95), .52, 22.46, 22.44)

    # Follow the oblique garden stair and the short level return onto the road.
    strip('garden stair', (93.20, 133.33), (97.26, 124.99), 1.0, 28.28, 33.37, 9)
    strip('garden landing', (97.12, 124.74), (97.12, 122.63), 1.0, 33.37, 33.38)

    # Pass the May First basket support at z=113.3, and verify that the
    # basket support remains in place.
    strip('May First', (114.65, 119.8), (114.65, 110.98), .49, 33.21, 33.21)
    strip('May bend', (114.65, 110.98), (116.12, 108.88), .41, 33.21, 33.21)
    g, h = surface.hits(np.array([[116., 113.3]]))
    assert np.isclose(h[:, g == 17], 33.427, atol=.002).any()

    strip('lab return', (117.48, 197.15), (117.99, 202.85), 1.36, 18.25, 18.25)
    strip('lab elbow', (56.2, 191.13), (59.9, 196.07), 1.3, 18.25, 18.25)
    strip('lab fork', (130.3, 191.91), (135.53, 192.22), 1.03, 19.56, 20.2)
    strip('activity fork', (160.36, 209.22), (166.23, 209.55), .89, 20.34, 21.15)
    strip('activity head', (168.86, 203.24), (170, 199), 1.21, 22.26, 22.44)
    print('Court and hillside connections:', count, 'probes')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path, nargs='?', default=ROOT / 'stjz.glb')
    check(meshes(parser.parse_args().model))
