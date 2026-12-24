"""Vertical-ray regression on the exported walking surfaces, not a survey.

Run python tests/terrain.py [path/to/stjz.glb] from the repository.
Plan references © OpenStreetMap contributors, ODbL 1.0. Coordinates are
local (x, z, height). Only the centreline is tested, not the full road width.
"""
import argparse
from math import ceil, hypot
from pathlib import Path
import sys

import numpy as np

from landmarks import meshes

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import relief


# Keep intermediate landings and the two ends of each connecting path.
# The fourth field counts modelled treads on the incoming segment.
BRIDGE = [
    (410.8, 204, 24.6, 0), (424, 203.3, 24.6, 0), (432, 202.5, 24.6, 0),
    (440.8, 200.3, 19.49, 13), (444.6, 199, 19.49, 0),
    (453.8, 190.55, 14.41, 13), (458, 189.8, 14.41, 0), (461.4, 191.7, 14.41, 0),
    (466.9, 198.1, 8.47, 15), (469.6, 201.1, 8.47, 0),
    (475.2, 207.9, 3.57, 13), (476.6, 209.33, 3.57, 0),
    (479.0, 211.73, 3.57, 0),
]
BAIBU = [
    (47.2, 152.4, 18.2, 0), (53.65, 150.85, 20, 17),
    (55.31, 150.45, 20, 0), (61.4, 148.99, 21.8, 17),
    (63.15, 148.57, 21.8, 0), (69.05, 147.15, 23.6, 17),
    (72.55, 146.3, 23.6, 0), (77.4, 145.18, 25.95, 17),
    (79.05, 144.8, 25.95, 0), (83.68, 143.72, 28.30, 16),
    (85.5, 143.3, 28.30, 0),
]
WEST = [
    (82, 436, 11.98), (89, 432, 12.12), (109, 407, 13.54),
    (120, 381, 14.95), (131, 355, 16.48), (148, 340, 17.13), (155, 334, 17.31),
]
STAFF = [
    (134, 237, 17.99), (124, 239, 17.23), (121, 257, 17.30),
    (139, 276, 17.30), (161, 309, 17.30), (157, 324, 17.30), (155, 334, 17.31),
]
ROUTES = {name: (1, getattr(relief, name)) for name in
          ('GATE', 'LIBRARY', 'SPINE', 'QIYI', 'HALL', 'UPPER', 'ACTIVITY')}
ROUTES.update(
    GATE_STEPS=(12, [(335,285,4.54),(335,271,13.91,15),(335,268.2,14.02)]),
    DRIVE=(12, [(312,302,4.65),(305.13,285.6,7.34),(306.99,275.8,10.1),
                (314.9,271.3,11.99),(320.6,268.8,13.22),(325.4,267.9,14.01),(335,268.2,14.02)]),
    APRON=(1, [(396, 207, 24.58), (403, 205, 24.59), (411, 204, 24.6)]),
    BRIDGE=(7, BRIDGE),
    TRACK=(2, [(479.03,211.76,3.64),(479.6,212.33,3.82),(481,213.73,3.82)]),
    BAIBU=(33, BAIBU),
    LAB=(33, [(70.8, 146.72, 23.71), (71.67, 150.63, 23.71), (76.4, 170.2, 23.71)]),
    LAB_STEPS=(33, [(64.3,164,18.25),(72.55,162.32,23.62,9),(74.24,161.93,23.71)]),
    GARDEN=(1, [(85.5,143.3,28.30),(93.2,139.4,28.30),(93.4,132.92,28.30)]),
    LOOKOUT_STEPS=(1, [(89.7,121,33.38),(88.87,121.34,33.22),(81.2,113.1,34.20,10)]),
    LOOKOUT=(21, [(81.2,113.1,34.20),(79.8,108,34.23),(78,105,34.23)]),
    GARDEN_UP=(1, [(93.4,132.92,28.28),(97.84,123.73,33.21,9),(97.8,121,33.39)]),
    GYM=(1, [(31.7,114.6,18.19),(33.7,129.7,18.19),(39.6,154.2,18.19),(47.2,152.4,18.2)]),
    GYM_LOWER=(1, [(37.41,168.08,18.19),(55.5,164.3,18.21),(64.3,164,18.21)]),
    LOWER=(1, [(137,190,20.24),(135,193.2,20.1),(126,192.4,19.05),
               (117.3,194.9,18.24),(118,203,18.20)]),
    COURT=(1, [(-31.1,133.5,18.16),(-25.7,160.7,18.16),(-17.8,194,18.16),
               (31.3,184.5,18.16),(52,185.4,18.16),(61,195.2,18.16),
               (68,195.4,18.16),(101,204.5,18.16),(125.5,202.4,18.16),
               (148,208.4,18.18),(154,209.3,19.13),(167,210,21.18)]),
    LINK=(1, [(268,193,22.55),(273,197,22.54),(277,198.5,22.51)]),
    LIB_SOUTH=(1, [(321,248,19.64),(313,252.2,19.58),(304,256,19.51)]),
    PLAZA=(1, [(352,194,22.57),(352.55,175,22.41)]),
    THIRD=(1, [(381.52,147.45,22.40),(385,147.5,22.38),(388,149,22.4),(393,152,22.42),(397.2,155,22.47)]),
    EAST=(1, [(388,149,22.4),(388.9,131,22.41),(389,111,22.48),(401,109,22.48)]),
    EAST_LINK=(1, [(389,131,22.45),(400.7,134.8,22.31),(405.41,137.2,19.72),(408,138.5,19.58)]),
    NORTH=(1, [(355,99,32.2),(351,85,35.3),(351,76,35.28)]),
    UPPER_LINK=(1, [(223,136,33.45),(227,135.8,33.47),(227.4,143.6,33.46)]),
    STAIRS=(1, [(227,162.4,22.49),(228,157.78,27.53,8),
                (228,154.24,27.56),(227.4,143.6,33.41,9)]),
    LOWER_LINK=(1, [(227,162.4,22.46),(225.6,187,22.48),(225.7,206,22.48),(226,222,22.6)]),
    CROSS=(1, [(227,156,27.6),(242,155.5,27.56),(282,154,27.58),
               (291.8,144,28.71),(300.4,145.35,29.59)]),
    STAFF=(19, STAFF), WEST=(14, WEST),
    WEST_STEPS=(14,[(78.92,489.4,4.60),(73.8,484.15,11.88,12),(72.3,481,11.95),
                  (72,468,11.95),(70,455,11.95),(75,448,11.95),(82,436,11.98)]),
    LAKE_ROAD=(1,[(43,532,4.66),(69,507,4.66),(93,484,4.66),(119,472.5,4.66),
       (145,461,4.66),(166,452,4.66),(184,444,4.66),(203,430,4.66),(217,417,4.66),
       (229,389,4.66),(257,364,4.66),(278,336,4.66),(300,305,4.66)]),
    SIDE_WALK=(1,[(139,463,4.60),(127.4,449,4.60),(124.9,441,4.60),
        (117,430,4.60),(127,417,4.60),(141,405,4.60),(157,393,4.60),(170,381,4.60),
        (187,379,4.60),(202,358,4.60),(225,348,4.60),(238,341,4.60)]),
    COURT_WALK=(1,[(226.93,163.9,22.46),(231.5,163.75,22.44),(244,161.9,22.42),(282,160.6,22.43),
                   (292,161,22.42),(295,163.84,22.42),(299.1,164.16,22.40)]),
    LOW_PATH=(1,[(238,341,4.64),(241,309,4.34),(231.45,291.21,4.33),(229,283,4.32)]),
    LOWER_ASCENT=(18,[(229,283,4.26),(229,271,9.46,11),(229,263,9.46),
                       (233,254,13.4,9),(233,250,13.4),(228.5,250,13.4),
                       (216,244,17.26,13),(212,244,17.26)]),
    RETURN=(18,[(212,244,17.26),(212.4,250.2,17.28),(214,254,17.32)]),
    SHOUSU=(23,[(214,254,17.34),(214,255,17.34),(206,255.1,17.34)]),
    SAPLING=(18,[(206,255.1,17.31),(201,254.9,17.30),(195,249,17.27)]),
    LAKE_LINK=(1,[(238,341,4.64),(257,364,4.64)]),
)


class Surface:
    """Barycentric heights over non-vertical triangles in the drawing plane."""
    def __init__(self, model, groups=(1, 2, 6, 7, 9, 12, 14, 15, 18, 19, 21, 23, 32, 33, 34, 35)):
        # Earlier exports have fewer groups. An absent surface must appear as
        # missing in the report instead of raising a KeyError.
        parts = [model.get(g, np.empty((0, 3))).reshape(-1, 3, 3) for g in groups]
        faces = np.concatenate(parts)
        self.groups = np.repeat(groups, [len(p) for p in parts])
        self.a, b, c = faces.transpose(1, 0, 2)
        self.u, self.v = b - self.a, c - self.a
        self.det = self.u[:, 0]*self.v[:, 2] - self.v[:, 0]*self.u[:, 2]
        self.lo, self.hi = faces.min(1) - .0001, faces.max(1) + .0001

    def hits(self, points):
        x, z = points[:, :2].T
        mask = ((abs(self.det) > 1e-7)
                & (self.lo[:, 0] <= x.max()) & (self.hi[:, 0] >= x.min())
                & (self.lo[:, 2] <= z.max()) & (self.hi[:, 2] >= z.min()))
        ax, ay, az = self.a[mask].T
        ux, uy, uz = self.u[mask].T
        vx, vy, vz = self.v[mask].T
        dx, dz = x[:, None] - ax, z[:, None] - az
        p = (dx*vz - dz*vx) / self.det[mask]
        q = (dz*ux - dx*uz) / self.det[mask]
        inside = (p >= -.00005) & (q >= -.00005) & (p+q <= 1.00005)
        return self.groups[mask], np.where(inside, ay+p*uy+q*vy, -np.inf)


def sample(a, b, nosing=.04):
    """Use interior samples so a shared riser cannot mask an absent tread."""
    start, end = np.asarray(a[:3]), np.asarray(b[:3])
    count = b[3] if len(b) == 4 else 0
    if count:
        # Three independent probes per tread. The bridge descends, while
        # Baibu climbs and its granite nosing stands .053 above the rise.
        t = (np.arange(3*count)+.5)/(3*count)
        points = start + t[:, None]*(end-start)
        rising = end[2] > start[2]
        index = np.arange(3*count)//3 + int(rising)
        points[:, 2] = start[2] + index*(end[2]-start[2])/count + (nosing if rising else 0)
        return points, .025
    n = max(1, ceil(hypot(*(end-start)[:2])/.2))
    return np.linspace(start, end, n+1), .15


def intervals(name, points, label, bad, delta):
    cuts = np.flatnonzero(np.diff(np.r_[0, bad, 0])).reshape(-1, 2)
    for i, j in cuts:
        x, z = points[i, :2]
        u, v = points[j-1, :2]
        worst = delta[i:j][np.argmax(abs(delta[i:j]))]
        print(f'  {name} {label} ({x:.2f}, {z:.2f}) -> ({u:.2f}, {v:.2f}) '
              f'height difference {worst:+.3f}, {j-i} samples')
    return len(cuts)


def check_grades(surface):
    # Fixed plan landmarks independently check rise from street to gate and
    # from library to the hall, even if a generator control point changes.
    # A curb can sit slightly above the sloping carriageway at a junction.
    for name, key, points, rise in (
        ('side drive', 12, [(312,302),(305.13,285.6),(306.99,275.8),
                            (314.9,271.3),(320.6,268.8),(325.4,267.9),(335,268.2)], 8),
        ('library to hall', 1, [(304,256),(313,252.2),(321,248),(327,250),
                                (333.5,252),(339,254),(344,240),(349,228),
                                (353,216),(362,216.1),(371.5,216.3),(378,216.4),
                                (386,216.5),(396,207)], 4),
    ):
        samples = np.vstack([np.linspace(a,b,22,endpoint=False)
                             for a,b in zip(points,points[1:])] + [points[-1]])
        groups, hits = surface.hits(samples)
        levels = hits[:, groups == key].max(axis=1, initial=-np.inf)
        assert np.isfinite(levels).all(), name
        assert np.all(np.diff(levels[::22]) >= -.005), name
        assert levels[-1]-levels[0] >= rise, name
        assert np.max(np.maximum.accumulate(levels)-levels) < .1, name
        if key == 1:
            assert np.ptp(levels[-45:]) < .12, 'level apron at the hall'
        print(name, 'grade profile:', levels[::22].round(2))


def check(model, vegetation=False):
    surface = Surface(model)
    plants = Surface(model, (13,)) if vegetation else None
    failed = total = 0
    # A ray exactly at an uphill stair foot can touch both the approach
    # and the first tread. Its interior is checked separately, three times.
    first_tread = {a[:2]: a[2] + (b[2]-a[2])/b[3] + .07
                   for _, path in ROUTES.values() for a, b in zip(path, path[1:])
                   if len(b) == 4 and b[3] and b[2] > a[2]}
    # Stone treads on the lower hill have flush centres. Baibu and
    # the general stair builder place the tread above the target datum.
    nosing = {'BAIBU': .053, 'LOWER_ASCENT': 0.0}
    for name, (group, path) in ROUTES.items():
        count = 0
        for a, b in zip(path, path[1:]):
            points, tolerance = sample(a, b, nosing.get(name, .04))
            count += len(points)
            groups, hits = surface.hits(points)
            target = points[:, 2, None]
            # Require a surface in the expected group, even if an unrelated
            # platform has filled the gap. Crossings can have small raised curbs.
            error = hits[:, groups == group] - target
            if error.shape[1]:
                offset = error[np.arange(len(points)), abs(error).argmin(1)]
            else:
                offset = np.full(len(points), -np.inf)
            top = hits.max(axis=1, initial=-np.inf) - points[:, 2]
            # Up to .4 for a curb at a junction or a single shared stair edge.
            buried = top > .4
            for i in (0, -1):
                limit = first_tread.get(tuple(points[i, :2]), -np.inf)
                if top[i] + points[i, 2] <= limit:
                    buried[i] = False
            failed += intervals(name, points, 'buried', buried, top)
            failed += intervals(name, points, 'missing', ~buried & (abs(offset) > tolerance), offset)
            if plants:
                # Foliage and low lamps are separate from the walking surface.
                # Report possible intrusions for visual inspection only.
                above = plants.hits(points)[1] - target
                near = np.where(above < 2.2, above, -np.inf).max(1, initial=-np.inf)
                intervals(name, points, 'planting?', near > .5, near)
        total += count
        print(f'{name:10s} {count:4d} rays')
    print(f'{len(ROUTES)} routes, {total} samples, {failed} failed intervals')
    assert not failed, 'See the drawing-coordinate intervals above'
    check_grades(surface)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path, nargs='?', default=ROOT/'stjz.glb')
    parser.add_argument('--vegetation', action='store_true',
                        help='also report low planting near the centreline, without failing')
    args = parser.parse_args()
    check(meshes(args.model), args.vegetation)
