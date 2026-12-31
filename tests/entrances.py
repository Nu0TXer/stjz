"""Check the short links between paths, stairs and doors on the exported GLB.

    python tests/entrances.py [path/to/stjz.glb]

Coordinates are drawing units (x, z), not metres. The building alignments
follow docs/建筑清单.md and docs/空间复核.md. Profiles and step counts describe
the model only. See docs/山路与高差.md for the limits of the visual evidence.
"""
from argparse import ArgumentParser
from math import ceil, cos, sin
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes


# Ground includes the library terrace and plaza. Include the actual entrance
# meshes as well, otherwise a ray only sees the grass under the steps.
GROUPS = (1, 4, 5, 8, 9, 10, 11, 12, 14, 18, 19, 23, 31)


def library(u, v):
    """Project local library paving coordinates onto the drawing plane."""
    return (295.5 + (u+v)/2**.5, 236.5 + (v-u)/2**.5)


def profiles():
    # name, foot, head, transverse offsets, ceiling, start/end elevation,
    # largest adjacent rise and minimum visible risers. A horizontal ceiling
    # removes the canopy/roof but leaves the entire flight below it.
    for z in (168.02, 192.98):
        yield (f'Hall side z={z}', (360.35 if z<180 else 352, z), (366.92, z), (-1., 0., 1.),
               27., 22.45, 24.95, .65, 3)
    yield ('Third main stair', (352.55, 175.63), (352.55, 147.5), (-4.75, -2., 0., 2., 4.75),
           36.5, 22.41, 35.395, .36, 45)
    yield ('Third side stair', (382.2,147.45), (358.7,147.45), (-1.,0.,1.),
           36.5, 22.4, 35.395, .54, 30)
    yield ('Court to third', (300.56,145.35), (317.15,145.35), (-1.,0.,1.),
           36.5, 29.59, 35.395, .38, 18)
    yield ('Hall front', (381, 216.43), (381, 207.65), (-3.61, 0., 3.61),
           27., 24.56, 24.95, .34, 3)

    for side,angle in [('west',-.46),('east',.41)]:
        def radial(r):
            return (295.5-13/2**.5+sin(angle)*r,236.5+13/2**.5-cos(angle)*r)
        yield ('Library '+side, radial(47.4), radial(37.6), (-1.,0.,1.),
               27., 22.26, 25.6, .68, 6)
    # Down the low apron and across the unstepped forecourt. The short
    # flights at the timber platforms do not lie on this route.
    yield ('Library porch', library(6., 15.61), library(6., 7.54), (-7., 0., 7.),
           23., 19.26, 19.18, .07, 0)

    # Outer probes remain inside the wide stair, well beyond its centre.
    yield ('Library fork', (277.10,199.61), (270.25,196.95), (-.8,0.,.8),
           25.35,22.52,24.84,.51,5)
    yield ('Qiyi entrance', (221.84, 110.89), (240.79, 107.34),
           (-7.5, -4., 0., 4., 7.5), 49.00, 38.14, 48.59, .66, 16)
    yield ('Lower court stair', (299.1,164.16), (299.1,146.6), (-1.,0.,1.),
           31., 22.40, 29.51, .56, 15)
    yield ('Staff switchback', (231.45,291.21), (212.55,297.31), (-1.,0.,1.),
           19., 4.33, 17.29, .72, 21)
    yield ('Lakeside stair', (79.45,489.94), (73.2,483.53), (-1.2,0.,1.2),
           14., 4.60, 11.90, .68, 12)
    yield ('Shousu stair', (206,255.1), (206,237.5), (-1.,0.,1.),
           24., 17.32, 22.49, .60, 13)
    yield ('Second stair', (200.746,183.362), (185.926,183.229), (-1.1,-.8,0.,.8,1.1), 29.26,22.17,27.69,.49,13)
    yield ('Dining stair',(401.,129.4),(392.3,137.9),(-1.,0.,1.),24.,19.65,22.46,.51,7)
    yield ('Rear walk stair',(357.35,97.42),(351.,86.2),(-1.,0.,1.),44.4,38.14,43.26,.73,8)
    yield ('Pavilion', (366.70, 58.25), (378.29, 48.76), (-1., 0., 1.),
           46., 39.05, 41.98, .34, 12)


def levels(surface, points, ceiling):
    _, h = surface.hits(points)
    h[h > ceiling] = -np.inf
    return h.max(axis=1, initial=-np.inf)


def check(model):
    surface = Surface(model, GROUPS)
    problems = []
    total = 0
    for name, a, b, offsets, cap, low, high, rise, min_steps in profiles():
        delta = np.subtract(b, a)
        length = np.linalg.norm(delta)
        normal = np.array([-delta[1], delta[0]]) / length
        line = np.linspace(a, b, ceil(length/.045)+1)
        paths = np.stack([line+offset*normal for offset in offsets])
        h = levels(surface, paths.reshape(-1, 2), cap).reshape(paths.shape[:2])
        total += h.size
        peak, loss, steps = 0., 0., len(line)
        for offset, path, y in zip(offsets, paths, h):
            def report(i, detail):
                x, z = path[i]
                problems.append(f'{name} offset {offset:+g} at ({x:.2f},{z:.2f}) {detail}')
            if not np.isfinite(y).all():
                report(np.flatnonzero(~np.isfinite(y))[0], 'missing surface')
                continue
            if abs(y[0]-low) > .30:
                report(0, f'foot at {y[0]:.3f}, expected near {low:.2f}')
            if abs(y[-1]-high) > .30:
                report(-1, f'head at {y[-1]:.3f}, expected near {high:.2f}')
            dy = np.diff(y)
            i = dy.argmax()
            if dy[i] > rise:
                report(i+1, f'jump {y[i]:.3f} to {y[i+1]:.3f}')
            reverse = np.maximum.accumulate(y)-y
            j = reverse.argmax()
            # Permit a shallow curb where paving meets an existing road.
            if reverse[j] > .34:
                report(j, f'uphill profile drops {reverse[j]:.3f}')
            visible = int((dy > .12).sum())
            if visible < min_steps:
                report(-1, f'only {visible} distinct rises, expected at least {min_steps}')
            peak, loss, steps = max(peak, dy[i]), max(loss, reverse[j]), min(steps, visible)
        print(f'{name:20s} {len(offsets)} lines  max rise {peak:.3f}  drop {loss:.3f}  '
              f'min visible rises {steps}')

    # Exclude group 08. Probe both sides of the seam between the terrace
    # and the flared apron leading down from the two gate-side paths.
    ground = Surface(model, (1, 9, 12))
    points = np.array([library(u, v) for u in np.linspace(-6.4, 18.4, 101)
                       for v in (13.15, 13.48)])
    y = levels(ground, points, 20.0)
    total += len(y)
    bad = np.flatnonzero((y < 19.15) | (y > 19.21))
    if len(bad):
        i = bad[np.argmin(y[bad])]
        x, z = points[i]
        problems.append(f'Library porch support ({x:.2f},{z:.2f}) is {y[i]:.3f} '
                        f'({len(bad)} samples outside terrace)')
    print(f'Library brickwork and apron {y.min():.3f} to {y.max():.3f}')
    print(f'{total} samples, {len(problems)} issues')
    if problems:
        raise AssertionError('\n' + '\n'.join(problems))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT/'stjz.glb')
    check(meshes(parser.parse_args().model))
