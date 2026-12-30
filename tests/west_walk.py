"""Check the west campus routes on the exported mesh.

Run python tests/west_walk.py [path/to/stjz.glb]. Coordinates and heights
are drawing units. The lakeside stair is checked separately in terrain.py.
"""
import argparse
from math import cos, sin
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


def flat(y, *points):
    return [(x, z, y) for x, z in points]


def apron(v):
    # Probe the paving up to the eave, clear of the actual building.
    return (87.5 + 2.34*cos(.43) + v*sin(.43), 456.35 - 2.34*sin(.43) + v*cos(.43))


# (label, paving group, lateral limit, stations). Preserve the main alignment
# of the hill walk while leaving the opening at the old block unobstructed.
ROUTES = [
    ('low lane', 1, 1.44, flat(4.60, (127.4, 449), (124.9, 441), (117, 430), (127, 417))),
    ('court fork', 14, 1.5, flat(11.98, (82, 436), (88, 448), (87, 449.64))),
    ('lake turn', 1, 1.45, flat(4.60, (139, 463), (127.4, 449))),
    ('residence court', 14, .76, flat(11.98, (72.3, 481), (68.76, 482.86),
                                        (59.1, 486.61), (53.54, 484.85), (51.08, 477.71),
                                        (45.01, 458.95), (43.72, 454.96))),
    ('old block', 14, 1.5, flat(11.96, apron(-6.3), apron(-5.1))),
    ('hill walk', 14, 1.5, [(82, 436, 11.98), (89, 432, 12.12), (109, 407, 13.54),
                            (120, 381, 14.95), (131, 355, 16.48), (148, 340, 17.13),
                            (155, 334, 17.31)]),
    ('staff link', 19, 1.5, flat(17.30, (155, 334), (157, 324), (161, 309))),
    ('arcade', 19, 1.48, flat(17.34, (165, 258), (176, 296), (203.4, 288.6),
                             (204.12, 285.6), (195, 249))),
    ('arcade turn', 19, 1.48, flat(17.32, (203.4, 288.6), (203.28, 291.35), (211, 298))),
]


def check(model):
    surface = Surface(model, (1, 13, 14, 17, 18, 19, 27))
    failures = []
    for label, paving, width, route in ROUTES:
        count, peak = 0, 0
        for a, b in zip(route, route[1:]):
            dx, dz, _ = np.subtract(b, a)
            length = np.hypot(dx, dz)
            normal = np.array([-dz, dx]) / length
            centre = np.linspace(a, b, int(np.ceil(length / .04)) + 1)
            for offset in np.linspace(-width, width, 9):
                points = centre[:, :2] + normal * offset
                groups, hits = surface.hits(points)
                surface_hits = hits[:, groups == paving]
                if label == 'residence court':
                    # The last station is beneath the entrance canopy.
                    # Only ignore overhead faces above the full clearance.
                    surface_hits = np.where(surface_hits < centre[:, 2, None] + 3.2,
                                            surface_hits, -np.inf)
                y = surface_hits.max(axis=1)
                # The low path must stay entirely outside the high terrace.
                # Roof overhangs at the other side are well above headroom.
                if paving == 1:
                    terrace = hits[:, groups == 14]
                    y = np.maximum(y, np.where(terrace < 12, terrace, -np.inf).max(
                        axis=1, initial=-np.inf))
                count += len(points)
                step = np.abs(np.diff(y))
                peak = max(peak, step.max())
                above = hits - centre[:, 2, None]
                blocked = ((above > .10) & (above < 3.2)).any(axis=1)
                bad = (np.abs(y - centre[:, 2]) > .10) | blocked
                if bad.any() or step.max() > .10:
                    i = bad.argmax() if bad.any() else step.argmax()
                    failures.append((label, round(float(offset), 2), points[i].round(3)))
        print(f'{label}: {count} rays, max adjacent rise/fall {peak:.3f}')
    assert not failures, failures


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT / 'stjz.glb')
    check(meshes(parser.parse_args().model))
