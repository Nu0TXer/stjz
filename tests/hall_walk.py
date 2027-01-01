"""Sample both sides of the hall bend, dining junctions and bridge mouth.

Coordinates are independent regression anchors in the drawing frame. The
grade allowances describe the exported camber, not real elevation accuracy.
"""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes, relief


def check_gable(model):
    # The low return should remain between the lane and the pitched roof.
    surface = Surface(model, (5,))
    probe = np.array([(x,z) for x in np.linspace(371.3,390.7,111)
                      for z in np.linspace(155.5,156.78,19)])
    _, h = surface.hits(probe)
    # Gable trim projects above the flat roof at its last two rows.
    assert ((h>36.31)&(h<36.54)).any(axis=1).all(), 'rear parapet'
    # Daylight between the new projecting wing and the street below it.
    approach = np.array([(x,z) for x in np.linspace(372,390,73)
                         for z in np.linspace(150.5,154.8,21)])
    _, h = surface.hits(approach)
    assert not np.isfinite(h).any(), 'hall projects into rear lane'
    # Guard against clipping foliage through the court-side aisle roof.
    walk = np.array([(x,z) for x in np.linspace(366.69,370.9,19)
                     for z in np.linspace(158.2,202.9,145)])
    _, h = Surface(model,(13,)).hits(walk)
    assert not ((h>33.31)&(h<33.72)).any(), 'tree in aisle roof'
    print(f'Hall return: {len(probe)} roof probes, {len(approach)} rear gap, {len(walk)} aisle')


def check(model):
    check_gable(model)
    surface = Surface(model, (1, 5, 7, 13, 24, 39))
    # Include the points on either side of a bend to reproduce its normal.
    lane = [(378, 216.4, 24.57), (386, 216.5, 24.57), (396, 207, 24.59),
            (396.4, 181, 23.57), (397.2, 155, 22.44), (402, 146, 21.01),
            (408, 138.5, 19.54), (423, 122.5, 18.54)]
    bridge = [(396, 207, 24.58), (403, 205, 24.59), (410.8, 204, 24.6),
              (424.55, 205.45, 24.6)]
    failures = 0
    for label, path, width in [('hall', lane, 2.36), ('bridge', bridge, 2.03)]:
        nodes = relief.cross_sections(path)
        if label == 'hall':
            nodes = nodes[1:]
        else:
            # The abutment matches the first, straight cross section of the
            # deck. The descending road makes the left side of the fan lower.
            nodes = nodes[:2] + relief.cross_sections(bridge[2:])[:1]
        count = bad = 0
        for a, b in zip(nodes, nodes[1:]):
            for off in np.linspace(-width, width, 15):
                def station(node):
                    x, h, z, nx, nz = node
                    return x + nx*off, z + nz*off, h
                p = np.linspace(station(a), station(b), 191)
                groups, heights = surface.hits(p)
                delta = heights - p[:, 2, None]
                hits = delta[:, np.isin(groups, [1, 7] if label == 'bridge' else [1])]
                missing = ~(np.abs(hits) < (.225 if label == 'bridge' else .12)).any(1)
                blocked = ((delta > .18) & (delta < 3.5)).any(1)
                bad += int((blocked | missing).sum())
                count += len(p)
        print(f'{label}: {count} probes, {bad} conflicts')
        failures += bad
    assert failures == 0, ('blocked or missing paths', failures)

    # Approach each seam from the side street. An unbroken centreline on
    # the main road would not detect a lip dropping off the side of a fork.
    for name, a, b in [
        ('Third', (391.3, 151.0), (397.2, 155.0)),
        ('dining', (403.0, 132.0), (408.0, 138.5)),
        ('abutment', (405., 204.75), (414., 204.34)),
    ]:
        v = np.subtract(b, a)
        norm = np.array([-v[1], v[0]]) / np.linalg.norm(v)
        worst = 0.
        for off in np.linspace(-1.18, 1.18, 9):
            p = np.linspace(a, b, 301) + off*norm
            g, h = surface.hits(p)
            top = h[:, np.isin(g, [1, 7])].max(1)
            assert np.isfinite(top).all()
            worst = max(worst, np.abs(np.diff(top)).max())
        print(f'{name}: 9 profiles, maximum adjacent change {worst:.3f}')
        assert worst < .055, (name, worst)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT/'stjz.glb')
    check(meshes(parser.parse_args().model))
