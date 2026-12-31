"""Check both intersections from the September Third steps to the tunnel approach.

Probe the exported mesh. These are heights in the drawing, not measured grades.
"""
import argparse
from pathlib import Path

import numpy as np

from terrain import ROOT, Surface, meshes
from relief import cross_sections


# Centerlines plus clear widths, avoiding the riser nosings and the tunnel face.
ROUTES = [
    ('lower branch', 1, 1.77, [(229.45,291.85,4.32),(231.45,291.21,4.32),
                              (248,280,4.35),(266,272.63,4.38),(276.15,271.77,4.48)]),
    ('hill foot', 1, 2.23, [(241,309,4.34),(231.45,291.21,4.33),(229.33,284.1,4.32)]),
    ('tunnel approach', 18, 3.68, [(300,305,4.63),(293,293,4.55),(280,277,4.51),
                                  (266,258,4.49),(260.4,251.1,4.46)]),
]


def check(model):
    ground = Surface(model, (1, 8, 12, 13, 17, 18, 19))
    problems = []
    for name, group, half_width, path in ROUTES:
        sections = cross_sections(path)
        total = 0
        blocked = 0
        for a, b in zip(sections, sections[1:]):
            for off in np.linspace(-half_width, half_width, 17):
                def station(section):
                    x, y, z, nx, nz = section
                    return x + off*nx, z + off*nz, y
                p = np.linspace(station(a), station(b), 241)
                groups, hits = ground.hits(p)
                delta = hits - p[:, 2, None]
                missing = ~(np.abs(delta[:, groups == group]) < .09).any(1)
                # On paving, catch even a kerb that cuts across the junction.
                limit = np.where(np.isin(groups, [1, 18]), .057, .115)
                obstruction = (delta > limit) & (delta < 3.2)
                bad = missing | obstruction.any(1)
                if bad.any():
                    i = bad.argmax()
                    problems.append((name, round(off, 2), p[i].round(2),
                                     groups[obstruction[i]][:3]))
                blocked += int(bad.sum())
                total += len(p)
        print(f'{name}: {total} probes, {blocked} conflicts')
    assert not problems, problems[:7]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', nargs='?', type=Path, default=ROOT / 'stjz.glb')
    check(meshes(parser.parse_args().model))
