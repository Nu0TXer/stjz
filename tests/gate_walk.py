"""Check the inner gate, drive and landing independently of the outer stair treads."""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes
from relief import cross_sections


def drive_edges(ground, gate):
    # Model drawing units only. Probe the actual tapered road on each
    # side of the banyan, including under the tiled wall return.
    drive = [(312,302,4.65),(305.13,285.6,7.34),(306.99,275.8,10.10),
             (314.9,271.3,11.99),(320.6,268.8,13.22),(323.25,268.29,13.96),
             (325.4,267.9,14.01)]
    total = 0
    for path,widths,group in [(drive, [3.31,3.31,3.31,3.31,3.16,1.84,1.90], 12),
                              (gate, [2.75]*len(gate), 1)]:
        sections = cross_sections(path)
        for i,(a,b) in enumerate(zip(sections,sections[1:])):
            x,y,z,l,r = a
            u,h,v,L,R = b
            for f in np.linspace(-1,1,13):
                o,t = f*widths[i], f*widths[i+1]
                q = np.linspace([x+l*o,z+r*o,y],[u+L*t,v+R*t,h],144)
                groups,hits = ground.hits(q)
                d = hits-q[:,2,None]
                # The inner edge of a banked mitre can differ a little
                # from the linear interpolation along its centreline.
                pavement = (abs(d[:,groups==group]) < .24).any(1)
                bad = ~pavement | ((d>.23)&(d<2.55)).any(1)
                assert not bad.any(), ('drive edge', group, i, f, q[bad][0])
                total += len(q)
    print(f'Vehicle approach: {total} edge and surface checks')


def details(model, gate):
    posts = model[12].reshape(-1,3,3)
    for x in (330.07,339.93):
        for lamp in (x-.32,x+.32):
            bulbs = posts[(abs(posts[:,:,0]-lamp)<.28).all(1)
                          & (abs(posts[:,:,1]-17.538)<.28).all(1)
                          & (abs(posts[:,:,2]-266.585)<.28).all(1)]
            assert len(bulbs)>=48, ('globe',lamp)
        text = posts[(abs(posts[:,:,2]-266.488)<.0003).all(1)
                     & (abs(posts[:,:,0]-x)<.54).all(1)
                     & (abs(posts[:,:,1]-15.86)<.29).all(1)]
        assert len(text)>200, ('lower plaque',x)
    for x in (326.64,343.36):
        ribs = posts[(abs(posts[:,:,0]-x)<2.32).all(1)
                     & (abs(posts[:,:,1]-15.502)<.72).all(1)
                     & (abs(posts[:,:,2]-265.37)<.08).all(1)]
        assert len(ribs)>=14*12, ('picket screen',x)
    # Sample above asphalt to count the painted intervals, including
    # segments crossing a grade change. There is no paint in the junction.
    paint = Surface(model,(13,))
    runs = []
    for a,b in zip(gate[1:5],gate[2:6]):
        q = np.linspace(a,b,320,endpoint=False)
        _,hits = paint.hits(q)
        runs.extend((abs(hits-q[:,2,None]-.044)<.002).any(1))
    runs = np.array(runs)
    assert np.count_nonzero(runs[1:] & ~runs[:-1])==6
    assert not runs[-320:].any(), 'dashes enter the library turn'
    print('Four globes, two lower inscriptions, two screens, six dashes')


def threshold(model):
    # Ray-test the full travel of the gate, including under the wheel sets.
    # The apex of a wheel may be higher than the rail so do not use max().
    x = np.linspace(331.16, 338.84, 385)
    sill = Surface(model, (1, 12))
    for z, level in [(266.233,14.117), (266.317,14.0905), (266.399,14.117)]:
        groups, hits = sill.hits(np.column_stack((x, np.full_like(x, z))))
        present = np.any(abs(hits[:, groups == 12]-level) < .002, axis=1)
        asphalt = np.max(hits[:, groups == 1], axis=1)
        assert present.all(), ('broken gate sill or rail', z, x[~present][:3])
        assert asphalt.max() < 14.08, ('buried roller', z, asphalt.max())
    # The two slab edges used to leave a slit all the way to the base.
    points = [(u, v) for u in np.linspace(322.66,324.52,55)
              for v in np.linspace(263.5,264.72,41)]
    _, bank = Surface(model, (1, 12, 13)).hits(np.array(points))
    assert (bank.max(axis=1) >= 13.4).all(), 'gap at gate wall'
    print(f'Inner threshold: {len(x)*3} twin rail and sill probes, {len(points)} bank probes')


def check(model):
    ground = Surface(model, (1, 12, 13))
    routes = [
        ('drive', 1., [(325.4, 267.9, 14.02), (335, 268.2, 14.02)]),
        ('stair landing', 2.4, [(335, 270.8, 14.02), (335, 268.2, 14.05)]),
        ('gate', 2.4, [(335, 268.2, 14.05), (335, 265.68, 14.06),
                       (335.27, 264, 15.06), (336.65, 260.5, 17.19),
                       (338.22, 256.24, 19.69),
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
    drive_edges(ground, routes[-1][2])
    details(model, routes[-1][2])
    threshold(model)
    # Distinct glazed finials above the two restored piers.
    piers = Surface(model, (12,))
    _, h = piers.hits(np.array([(330.07, 265.55), (339.93, 265.55)]))
    assert np.allclose(h.max(axis=1), 19.95, atol=.03), 'gate finials'
    print(f'Inner gate: two piers and {total} clear drive, stair landing and ramp probes')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT / 'stjz.glb')
    check(meshes(parser.parse_args().model))
