"""Regression checks on the exported campus model, in drawing units.

Historical footprint centres © OpenStreetMap contributors (ODbL 1.0).
See https://www.openstreetmap.org/copyright and docs/建筑清单.md.
Passing this test does not establish current use, height, or site completeness.
"""
from pathlib import Path

import numpy as np

from landmarks import meshes


# Historical way, model group, plan x,z, lower clipping plane. The plane
# rejects paths, foundations and terraced ground, not a measured elevation.
SITES = [
    (524896183, 8, 286, 232, 38),
    (524896526, 11, 351, 109, 52),
    (527044088, 5, 379, 182, 30),
    (527044089, 4, 258, 104, 48),
    (527044092, 10, 181, 147, 42),
    (527044094, 25, 104, 106, 42),
    (527044095, 28, 122, 53, 62),
    (527044096, 28, 150, 63, 62),
    (527044097, 28, 191, 67, 62),
    (527044098, 28, 188, 36, 62),
    (527044099, 28, 230, 69, 62),
    (527044100, 26, 332, 60, 46),
    (527044101, 24, 430, 144, 35),
    (527044102, 24, 411, 89, 35),
    (527044104, 22, 86, 180, 38),
    (527044105, 3, 5, 156, 38),
    (527044106, 20, 12, 59, 32),
    (527044107, 28, 70, 50, 44),
    (527044109, 29, -73, 192, 37),
    (527044110, 29, -49, 175, 37),
    (527044111, 29, -91, 145, 37),
    (527044112, 29, -65, 135, 37),
    (527044114, 19, 118, 298, 32),
    (527044115, 27, 186, 274, 25),
    (527044116, 17, 162, 241, 25),
    (527044122, 14, 104, 462, 28),
    (527044123, 14, 153, 438, 24),
    (527044125, 14, 46, 462, 33),  # West replacement near the old (46, 448) outline.
    (527767797, 2, 566, 300, 13),
    (527767803, 12, 344, 263, 18),
    (593730820, 14, 88, 457, 18),
    (1238839944, 34, 84, 157, 26),
]


def raster(tri, xs, ys):
    """Union of triangle projections sampled on a regular grid."""
    keep = np.ones(len(tri), dtype=bool)
    for dim, axis in enumerate([xs, ys]):
        keep &= tri[:, :, dim].min(1) <= axis.max()
        keep &= tri[:, :, dim].max(1) >= axis.min()
    (a, b, c), (p, q, r) = tri[keep].T
    area = (b-a)*(r-p) - (q-p)*(c-a)
    inside = np.abs(area) > 1e-7
    x, y = (axis.reshape(-1, 1) for axis in np.meshgrid(xs, ys))
    for x0, y0, x1, y1 in [(a, p, b, q), (b, q, c, r), (c, r, a, p)]:
        cross = (x1-x0)*(y-y0) - (y1-y0)*(x-x0)
        inside = inside & (cross*area >= 0)
    return inside.any(1).reshape(len(ys), len(xs))


def check_sites(model):
    assert len(SITES) == len({way for way, *_ in SITES}) == 32
    sampled = {}
    # Guoying is an extra check inside the 092 outline, not a 33rd way.
    for way, group, x, z, level in SITES + [(527044092, 30, 168, 126, 47)]:
        small = way in (527767803, 593730820)
        tri = model[group].reshape(-1, 3, 3)
        keep = tri[:, :, 1].min(1) >= level
        if small:
            # Exclude the taller neighbouring block and overhanging trees.
            keep &= tri[:, :, 1].max(1) < 20
        axis = np.arange(-3, 4) if small else np.arange(-9, 10)
        mask = raster(tri[keep][:, :, [0, 2]], axis+x, axis+z)
        # A courtyard occupies the centre of the first teaching block.
        minimum = 32 if small else 40 if way == 527044105 else 85
        assert mask.sum() >= minimum, (way, group, 'under-covered', mask.sum())
        rows, cols = mask.nonzero()
        occupied = set(zip(axis[cols]+x, axis[rows]+z))
        used = sampled.setdefault(group, set())
        assert used.isdisjoint(occupied), (way, group, 'reused samples')
        used.update(occupied)
    print('32 historical footprints: 31 represented + 1 West replacement. Guoying wing passed.')


def check_gate(model):
    # Read the front face of the stone straight from the file. Sample both
    # strokes and open spaces on a 33x33 grid for each glyph, left to right.
    # These probes target the shipped Noto Serif SC outlines, not OCR.
    tri = model[12].reshape(-1, 3, 3)
    face = tri[(np.abs(tri[:, :, 2]-(287.3+.235*.66)) < .001).all(1), :, :2]
    probes = {
        '中': ([(4, 13), (16, 26), (28, 13)], [(10, 13), (22, 13), (9, 25)]),
        '金': ([(12, 7), (23, 9), (10, 25), (23, 24)], [(16, 9), (5, 23)]),
        '東': ([(8, 12), (8, 17), (25, 12), (25, 17), (16, 28)], [(12, 12), (21, 17)]),
        '廣': ([(5, 11), (14, 11), (21, 11), (11, 22), (19, 22), (25, 22)],
              [(29, 7), (15, 22), (22, 22)]),
    }
    assert ''.join(probes)[::-1] == '廣東金中'
    grid = np.arange(-16, 17)*.1
    for i, (glyph, (ink, space)) in enumerate(probes.items()):
        centre = 316.63 + (i-1.5)*3.29*1.123*.64
        mask = raster(face, centre+.64*grid, 5.88+.64*(4.69-grid))
        assert all(mask[y, x] for x, y in ink), (glyph, 'missing strokes')
        assert not any(mask[y, x] for x, y in space), (glyph, 'unexpected strokes')
    print('Four traditional gate glyphs: right-to-left stroke probes passed.')


def check_garden(model):
    # Return the oblique rock face to its lettering plane. The front is
    # 1.208 units from the local origin, slightly proud of the granite.
    c, s = np.cos(1.18), np.sin(1.18)
    tri = model[32].reshape(-1, 3, 3) - [80.83, 28.13, 130.37]
    x, y, z = tri.transpose(2, 0, 1)
    local = np.stack((x*c - z*s, y), axis=2)
    face = local[(np.abs(x*s + z*c - 1.208) < .001).all(1)]
    grid = np.arange(-16, 17)*.05
    probes = {
        '春': ([(14, 5), (6, 14), (25, 14), (16, 23), (11, 26)], [(6, 5), (17, 26), (26, 29)]),
        '濤': ([(7, 5), (14, 8), (20, 11), (6, 26), (25, 29)], [(5, 14), (18, 20), (9, 29)]),
        '園': ([(5, 11), (27, 8), (14, 14), (16, 26), (5, 29)], [(8, 14), (16, 17), (25, 26)]),
    }
    assert ''.join(probes) == '春濤園'
    for i, (glyph, (ink, space)) in enumerate(probes.items()):
        mask = raster(face, .05+grid, 6.04-1.86*i-grid)
        assert all(mask[y, x] for x, y in ink), (glyph, 'missing strokes')
        assert not any(mask[y, x] for x, y in space), (glyph, 'unexpected strokes')
    print('Three traditional garden glyphs: top-to-bottom stroke probes passed.')


if __name__ == '__main__':
    model = meshes(Path(__file__).resolve().parents[1] / 'stjz.glb')
    check_sites(model)
    check_gate(model)
    check_garden(model)
