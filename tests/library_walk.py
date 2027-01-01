"""Check the Kelun junction, west corner and library entrance paths.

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


def check_reading_court(model):
    # Local drawing frame, independent of the geometry generator. Looking
    # at the door from the road, negative x is towards the noticeboard.
    surface = Surface(model, (1, 8, 13, 38))
    lines = [
        ('main approach', (6., 6.85), (6., 19.87), 2.15, 0),
        ('side approach', (-4.8, 8.), (-5.95, 17.28), 1.35, 0),
        ('behind board', (-20.5, 5.71), (-6.8, 5.71), 1.31, 0),
        ('Rao forecourt', (-2.3, 8.93), (30.45, 8.93), 1.06, 0),
        ('across brickwork', (1., 11.5), (30.45, 11.5), 1.26, 0),
        ('noticeboard steps', (-18.03, 13.23), (-18.03, 10.81), 1.1, 3),
        ('garden steps', (37.85, 9.2), (39.57, 9.2), 1.3, 3),
    ]
    total = 0
    for label, a, b, half, steps in lines:
        direction = np.subtract(b, a)
        normal = np.array([-direction[1], direction[0]]) / np.linalg.norm(direction)
        for off in np.linspace(-half, half, 7):
            u, v = (np.linspace(a, b, 321) + normal*off).T
            points = np.column_stack([295.5+(u+v)/np.sqrt(2), 236.5+(v-u)/np.sqrt(2)])
            _, hits = surface.hits(points)
            y = np.where(hits < 22.12, hits, -np.inf).max(axis=1)
            assert np.isfinite(y).all() and y.min() > 19.14, (label, off, y.min())
            dy = np.diff(y)
            assert np.count_nonzero(dy > .125) == steps, (label, off, dy.max())
            if steps:
                assert 19.76 < y[-1] < 19.85 and dy.max() < .27 and dy.min() > -.08
            else:
                assert np.max(np.abs(dy)) < .073, (label, off, dy.max(), dy.min())
                assert y.max() < (19.44 if 'approach' in label else 19.20), (label, y.max())
            total += len(y)
    print(f'Library court: {total} samples on two approaches, three crossings and two decks')


def check_court_steps(model):
    """Include tree crowns, trunks and braces above the full stair width."""
    surface=Surface(model,(1,8,9,13))
    count=0
    for angle,steps in ((.41,12),(-.46,13)):
        for offset in np.linspace(-2.28,2.28,13):
            r=np.linspace(48.56,39.91,173)
            x=295.5-13/2**.5+np.sin(angle)*r+np.cos(angle)*offset
            z=236.5+13/2**.5-np.cos(angle)*r+np.sin(angle)*offset
            groups,hits=surface.hits(np.column_stack((x,z)))
            y=np.where((groups!=13)&(hits<25.8),hits,-np.inf).max(1)
            assert np.isfinite(y).all() and y.min()>22.1, ('missing apron',angle,offset)
            delta=np.diff(y)
            assert delta.min()>-.1 and delta.max()<.41, ('stair lip',angle,offset,delta.min(),delta.max())
            assert (delta>.13).sum()>=steps-2, ('missing step',angle,offset)
            gap=hits-y[:,None]
            assert not ((gap>.08)&(gap<3.34)).any(), ('stair obstruction',angle,offset)
            count+=len(r)
    print('Library court stairs: 26 profiles,',count,'probes, both flights clear')


def check_service_end(model):
    # Resolve the two short-window bands, the pair of returns around
    # the corner and both fan hoods in the exported library mesh.
    x,y,z=(model[8]-[295.5,19.12,236.5]).T
    u,v=(x-z)/2**.5,(x+z)/2**.5
    for h in (13.74,19.22):
        pane=(abs(v+42.3425)<.002)&(abs(y-h)<.46)&(abs(u+18.75)<2.13)
        assert len(np.unique(u[pane].round(2)))==8, ('ribbon',h)
    for h in (8.55,14.03):
        for mask in [(abs(v+42.69)<.002)&(abs(u+14.435)<1.03),
                     (abs(u+12.522)<.002)&(abs(v+40.89)<1.08)]:
            blades=y[mask&(abs(y-h)<1.33)]
            assert len(np.unique(blades.round(2)))==10, ('corner louvres',h)
    for center in (-17.638,-15.202):
        assert np.any((abs(u-center)<.23)&(abs(v+39.28)<.24)&(abs(y-27.54)<.002))
    print('Library: 2 ribbon windows, 4 banks of louvres, 2 roof fans')


def check(model):
    check_service_end(model)
    check_court_steps(model)
    check_kelun_junction(model)
    check_reading_court(model)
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
