"""Cross-sections from the upper garden to the street below both halls.

The numerical limits are in the model frame, never a claim of surveyed
elevations. Ray-cast the delivered triangles, including the tree groups.
"""
from pathlib import Path
import sys
import numpy as np
from terrain import ROOT, Surface, meshes, relief
from east_bend import FOOT, TOP, offset, advance
import trackside
import upstream


def check_hall_doors(ground):
    # The two mapped footways terminate on different faces of the same
    # building. Use independent anchors for the finished jambs and lanes.
    count = 0
    for start, door, y, normal, angle in [
        ((408.1,99.9), (408.70307,98.23993), 22.47, (.72264,.69122), -.805),
        ((409.4,120.8), (410.57232,119.47377), 19.44, (.71538,.69874), -.547),
    ]:
        tangent = np.array([np.cos(angle),-np.sin(angle)])
        outward = np.array([np.sin(angle),np.cos(angle)])
        for d in np.linspace(-1.4, 1.4, 15):
            line = np.linspace(start + np.array(normal)*d,
                               door + outward*.222 + d*tangent, 65)
            _, h = ground.hits(line)
            # Stay below the low balcony while checking for blocked walks.
            top = np.where(h < y+2.31, h, -np.inf).max(1)
            k = np.argmax(abs(top-y))
            assert abs(top[k]-y) < .054, ('hall door', line[k], top[k], y)
            count += len(line)

    # The narrow triangular verge at the first downhill rail used to
    # expose the root plane through both banks.
    patch = np.array([(x,z) for x in np.linspace(437.2,441.94,61)
                      for z in np.linspace(110.3,115.35,75)])
    for line in np.array_split(patch, 61):
        groups, h = ground.hits(line)
        soil = h[:,groups == 1].max(1)
        assert 17.1 < soil.min() <= soil.max() < 18.6, ('inner verge', line[soil.argmin()])
    print(f'Dining approaches: {count} threshold and {len(patch)} verge points')


def check(model):
    ground = Surface(model, (1, 11, 13, 15, 18, 24, 31, 39))
    check_hall_doors(ground)
    count = 0

    def clear(name, points, tol=.105):
        nonlocal count
        points = np.asarray(points)
        for start in range(0, len(points), 180):
            pts = points[start:start+180]
            _, hits = ground.hits(pts)
            dh = hits - pts[:, 2, None]
            delta = np.where(dh < 3.55, dh, -np.inf).max(1)
            k = np.argmax(abs(delta))
            assert abs(delta[k]) < tol, (name, pts[k], delta[k])
        count += len(points)

    def line(name, a, b):
        # Geometry utilities use x, y, z. Surface takes x, z, height.
        clear(name, np.linspace(a, b, 111)[:, [0, 2, 1]])

    upper = relief.cross_sections(relief.UPPER[:-1])
    lower = relief.cross_sections(relief.HALL[:-1])
    for name, sections in [('rear bend', upper[5:]), ('hall road', lower[10:])]:
        for a, b in zip(sections, sections[1:]):
            for d in np.linspace(-2.28, 2.28, 9):
                line(name, offset(a, d), offset(b, d))

    def mouth(name, end, width, front, radius, left, right):
        a, b, c = [offset(n, radius, -.025) for n in front]
        for t in np.linspace(-.84, .84, 11):
            far = advance(b, a if t < 0 else c, abs(t)*(left if t < 0 else right))
            line(name, offset(end, -t*width), far)
    mouth('upper intersection', upper[-1], 2.595, lower[10:13], -2.74, 3.20, 4.82)
    street = trackside.street_sections(upstream.ROAD)
    mouth('lower intersection', lower[-1], 2.74, street[-4:-1], -5.45, 4.62, 4.62)
    for d in np.linspace(-1.32, 1.32, 7):
        a, b = relief.cross_sections(upstream.PATH)[:2]
        line('pond path', offset(a, d), offset(b, d))

    # The first and last samples sit inside each nosing. The level rest,
    # stair head and approach are independently sampled across their width.
    step = np.subtract(TOP, FOOT)
    normal = np.array([-step[1], step[0]]) / np.linalg.norm(step)
    for d in np.linspace(-1.10, 1.10, 9):
        def pt(t, h):
            x, z = FOOT + t*step + d*normal
            return x, z, h
        for t, u, lo, hi in [(0, .45, 34.085, 38.01), (.59, 1, 38.01, 41.935)]:
            clear('pavilion treads', [pt(t+(u-t)*(j+s)/8, lo+(hi-lo)*(j+1)/8)
                                      for j in range(8) for s in (.14, .50, .83)], .04)
        for t, u, y in [(.458, .58, 38.01), (1.008, 1.112, 41.935)]:
            clear('pavilion landing', [pt(v, y) for v in np.linspace(t, u, 39)])
        a, b, c = [offset(n, -2.595, -.025) for n in upper[14:17]]
        x, z, h = pt(0, 34.085)
        target = advance(b, a if d < 0 else c, abs(d)*2.54/1.81)
        clear('stair toe', np.linspace((x,z,h), np.array(target)[[0,2,1]], 55)[5:])

    # The exposed base stratum in the old bend was at y=4.
    patch = np.array([(x, z) for x in np.linspace(433.4, 437.35, 33)
                      for z in np.linspace(97.9, 103.45, 40)])
    soil = Surface(model, (1,)).hits(patch)[1].max(1)
    assert 17.94 < soil.min() <= soil.max() < 22.5, (soil.min(), soil.max())

    def roofs(group, points):
        return Surface(model, (group,)).hits(np.array(points))[1].max(1)
    # The taller rooftop return must move with its windows.
    assert np.allclose(roofs(24, [(404.46,71.96), (406.5,66.3)]), [43.63,41.49], atol=.06)
    assert np.allclose(roofs(15, [(460.15,64.12), (495.11,39.15)]), [25.18,17.59], atol=.08)
    print(f'Dining hillslope: {count} path rays, {len(patch)} ground rays, four roof checks')


if __name__ == '__main__':
    check(meshes(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/'stjz.glb'))
