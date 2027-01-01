"""Vertical-ray regression on the exported walking surfaces, not a survey.

Run python tests/terrain.py [path/to/stjz.glb] from the repository.
Plan references © OpenStreetMap contributors, ODbL 1.0. Coordinates are
local (x, z, height). Centreline profiles plus cross-checks at the court and water edges.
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
import high_walk
import upstream
import waterfront


# Keep intermediate landings and the two ends of each connecting path.
# The fourth field counts modelled treads on the incoming segment.
BRIDGE = [
    (410.8,204,24.6), (424.55,205.45,24.6), (427.475,203.975,24.6),
    (435.12,200.12,19.45,17), (438.85,198.25,19.45),
    (446.725,194.675,14.45,17), (449.44,193.44,14.45),
    (450.87,190.63,14.45), (454.98,191.07,14.45),
    (464.47,192.08,8.38,20), (468.68,192.53,8.38),
    (469.375,196.895,8.38), (470.84,206.10,3.54,16), (471.13,207.93,3.54),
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
    SERVICE_BRIDGE=(1,waterfront.CROSSING), TRACK_LINK=(1,waterfront.TRACK_LINK),
    FAR_WALK=(1,waterfront.FAR_WALK), LOWER_LANE=(1,waterfront.LOWER),
    PORCH_WALK=(1,[(307.87,240.38,19.14),(312.75,245.26,19.4),(315.7,248.47,19.49),(321,248,19.64)]),
    PORCH_SIDE=(1,[(304,256,19.51),(303.1,252,19.36),(302.3,250.6,19.29)]),
    UPSTREAM=(1,upstream.ROAD), POND_PATH=(1,upstream.PATH),
    LIB_SLOPE=(1,[(240,212,22.54),(241.7,213.7,22.565),(245,217,22.31),
                  (246.1,219.75,22.21),(246.4,222.85,22.11),(247.9,225.35,21.67),
                  (255.1,232.55,19.34),(256.5,233.95,19.17),(257.6,235.05,19.11)]),
    GYM_RING=(1,[(18.5,94.1,17.23),(-9.8,89.4,17.23),(-24.1,73.5,17.23),(-26.5,51.3,17.23),
                 (-18.8,36.7,17.23),(-5.2,31.4,17.23),(15.2,30.9,17.23),(39.4,37.6,17.23),
                 (49.3,54,17.23),(50.1,71.5,17.23),(40.5,86,17.23),(18.5,94.1,17.23)]),
    GATE_STEPS=(12, [(335,285,4.54),(335,271,13.91,15),(335,268.2,14.02)]),
    DRIVE=(12, [(312,302,4.65),(305.13,285.6,7.34),(306.99,275.8,10.1),
                (314.9,271.3,11.99),(320.6,268.8,13.22),(323.25,268.29,13.96),(325.4,267.9,14.01),(335,268.2,14.02)]),
    APRON=(1, [(396, 207, 24.58), (403, 205, 24.59), BRIDGE[0]]),
    BRIDGE=(7, BRIDGE),
    APRON_TRACK=(1,[(471.13,207.93,3.54),(473.1,209.9,3.54),(476.965,213.765,3.63)]),
    TRACK=(2, [(476.965,213.765,3.63),(477.5,214.3,3.82),(479,215.8,3.82)]),
    PROMENADE=(1,[(374,316,3.12),(383,303,3.21),(403,280,3.29),
                  (425,258,3.39),(453,230,3.52),(473.1,209.9,3.54),
                  (485,198,3.41),(498,184,3.19)]),
    BAIBU=(33, BAIBU),
    LAB=(33, [(70.8, 146.72, 23.71), (71.67, 150.63, 23.71), (76.4, 170.2, 23.71)]),
    LAB_STEPS=(33, [(64.3,164,18.25),(72.55,162.32,23.62,9),(74.24,161.93,23.71)]),
    GARDEN=(1, [(85.5,143.3,28.30),(93.2,139.4,28.30),(93.4,132.92,28.30)]),
    LOOKOUT_STEPS=(1, [(89.7,121,33.38),(88.87,121.34,33.22),(81.2,113.1,34.20,10)]),
    LOOKOUT=(21, [(81.2,113.1,34.20),(81.37,108.69,34.23),(78,105,34.23),(73.22,101.07,34.23)]),
    GARDEN_UP=(1, [(93.4,132.92,28.28),(97.12,125.28,33.33,9),(97.12,123.61,33.37),(97.8,121,33.39)]),
    GYM=(1, [(31.7,114.6,18.19),(33.7,129.7,18.19),(39.6,154.2,18.19),(47.2,152.4,18.2)]),
    GYM_LOWER=(1, [(37.41,168.08,18.19),(55.5,164.3,18.21),(64.3,164,18.21)]),
    LOWER=(1, [(137,190,20.22),(135.46,192.27,20.195),(130.3,191.91,19.56),(126,192.4,19.05),
               (117.3,194.9,18.24),(118,203,18.20)]),
    COURT=(1, [(-31.1,133.5,18.16),(-25.7,160.7,18.16),(-17.8,194,18.16),
               (31.3,184.5,18.16),(52,185.4,18.16),(59.96,196.15,18.16),
               (68,195.4,18.16),(101,204.5,18.16),(125.5,202.4,18.16),
               (148,208.4,18.18),(154,209.3,19.13),(160.3,209.22,20.34),(165.45,209,21.115),(167,210,21.14)]),
    LINK=(1, [(277.85,198.56,22.51),(276.3,199.3,22.52),(270.95,197.22,24.8,5),
             (270.1,196.86,24.84),(270.1,195.1,24.81)]),
    AISLE=(1,relief.AISLE),
    TRACK_PATH=(1,upstream.TRACK_PATH), BANK_PATH=(1,upstream.BANK_PATH),
    LIB_SOUTH=(1, [(321,248,19.64),(313,252.2,19.58),(304,256,19.51)]),
    PLAZA=(1, [(352,194,22.57),(352.55,175,22.41)]),
    THIRD=(1, [(381.52,147.45,22.40),(385,147.5,22.38),(388,149,22.4),(391.56,151.14,22.416),
               (394.48,154.28,22.415),(397.2,155,22.44)]),
    EAST=(1, [(388,149,22.4),(388.9,131,22.41),(389,111,22.48),
              (397.1,111.4,22.48),(408.1,99.9,22.47)]),
    EAST_LINK=(1,[(408,138.5,19.54),(405.93,136.70,19.515),(403.32,132.416,19.62),
                  (401,129.4,19.65),(409.4,120.8,19.44)]),
    EAST_STEPS=(1,[(401,129.4,19.65),(399.31,131.06,19.65),
                   (393.22,137,22.42,7),(392.3,137.9,22.46),(388.76,134.3,22.44)]),
    NORTH=(1,[(357.27,97.276,38.14),(355.39,93.974,38.16),(352.1,88.15,43.22,8),(351,86.2,43.26)]),
    NORTH_WALK=(1,[(351,86.2,43.26),(354.5,79.6,42.21),(358.7,69.9,40.91),
                   (366.8,58,39.23)]),
    DORM_EAST=(1,[(351,86.2,43.26),(346,87.5,43.22),(337,86.6,48.85,13),
                  (333,86.2,48.85),(324,85.3,54.48,13),(320,84.9,54.48),
                  (311,84,60.12,13),(309.25,83.82,60.16),(309.6,79.58,60.16),
                  (310.9,76.1,60.16)]),
    DORM_WEST=(1,[(305.69,105.42,44.55),(305.31,99.88,44.52),(304.881,94.16,48.96,11),
                  (304.7145,91.94,48.96),(304.2945,86.34,53.405,11),
                  (304.044,83,53.405),(303.432,74.84,60.12,17),
                  (303.2655,72.62,60.16),(310.9,76.1,60.16)]),
    QIYI_REAR=(1,[(x,z,53.445) for x,z in high_walk.BRANCH]),
    DORM_FRONT=(1,[(x,z,60.16) for x,z in high_walk.FRONT]),
    DORM_YARD=(1,[(343.17,58.17,60.14),(348,58.68,60.15),(348,61,60.16)]),
    DORM_LOOP=(1,[(x,z,60.16) for x,z in [(310.9,76.1),(315.25,69),(317.6,51),
                 (320.1,32.78),(343,32.7),(351,38),(348,61)]]),
    MAY_ENTRY=(1,[(103.64,116.42,33.29),(103.64,119.04,33.39),(105.7,121,33.39),
                  (110,120,33.29),(113.8,120,33.29),(114.61,120,33.21),(114.65,110.93,33.21),(116.12,108.88,33.21),
                  (116.9,108.71,33.13),(116.9,105.3,33.13),
                  (128.6,105.3,33.13),(128.6,102.97,33.16),(128.6,102.52,33.31),(128.6,101.51,33.33)]),
    DORM_TURN=(1,[(179.7,98,38.22),(178.86,94.26,38.18),(177.12,93.49,38.16),
                  (170.6,92.02,42.32,10),(167.52,90.88,42.32),(157.7,85.8,44.31,10)]),
    GUOYING_WALK=(1,[(158.06,101.51,38.16),(157.93,102.8,38.13),(157.24,103.85,37.94),
                     (156.63,104.56,37.94),(162.26,145.4,37.94)]),
    COURT_ASCENT=(1,[(128.6,97.35,33.33),(128.6,101.51,33.33),(144.25,101.51,33.30),
                     (156.9,101.51,38.12,12),(166.6,101.51,38.16),(171,97.4,38.18)]),
    UPPER_LINK=(1, [(223,136,38.25),(227,135.8,38.27),(227.4,143.6,38.26)]),
    STAIRS=(1, [(227,162.4,22.49),(228,157.78,27.53,8),
                (228,154.24,27.56),(227.4,143.6,38.21,21)]),
    LOWER_LINK=(1, [(227,162.4,22.46),(225.6,187,22.48),(225.7,206,22.48),(226,222,22.6)]),
    CROSS=(1, [(227,156,27.6),(242,155.5,27.56),(282,154,27.58),
               (291.8,144,28.71),(297.06,144.83,29.51),(300.4,145.35,29.59)]),
    STAFF=(19, STAFF), WEST=(14, WEST),
    WEST_STEPS=(14,[(78.92,489.4,4.60),(73.8,484.15,11.88,12),(72.3,481,11.95),
                  (72,468,11.95),(70,455,11.95),(75,448,11.95),(82,436,11.98)]),
    LAKE_ROAD=(1,[(43,532,4.66),(69,507,4.66),(93,484,4.66),(119,472.5,4.66),
       (145,461,4.66),(166,452,4.66),(184,444,4.66),(203,430,4.66),(217,417,4.66),
       (229,389,4.66),(257,364,4.66),(278,336,4.66),(300,305,4.66)]),
    SIDE_WALK=(1,[(139,463,4.60),(127.4,449,4.60),(124.9,441,4.60),
        (117,430,4.60),(127,417,4.60),(141,405,4.60),(157,393,4.60),(170,381,4.60),
        (187,379,4.60),(202,358,4.60),(225,348,4.60),(238,341,4.60)]),
    COURT_WALK=(1,[(226.93,163.9,22.46),(229.56,164.07,22.45),(231.5,163.75,22.44),(244,161.9,22.42),(282,160.6,22.43),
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
    def __init__(self, model, groups=(1, 2, 6, 7, 9, 12, 14, 15, 18, 19, 21, 23, 32, 33, 34, 35, 36, 37, 38, 39)):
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


def check_court_and_pond(surface):
    # Keep these probes independent of the model generator. Follow the fall
    # from the bench towards Zhonghe Hall along the centre and both margins.
    for z in [191.8,194.,196.2]:
        grid=np.column_stack((np.linspace(294,352,581),np.full(581,z)))
        _,hits=surface.hits(grid)
        y=hits.max(axis=1)
        assert np.isfinite(y).all() and 4.2 < y[0]-y[-1] < 4.55
        assert np.abs(np.diff(y)).max()<.11, 'Broken court ramp'
        # Ignore paving joints, but reject a level run along the wall.
        assert (np.diff(y[100:481:20])<-.12).all(), 'Court incline lost'
        print(f'Court at z={z:.1f}: {y[0]:.2f} to {y[-1]:.2f}')
    # Across the road from the upper pond, the track-side verge is dry.
    # Reject a hidden water face as well as a visible strip of the old cove.
    for x in np.linspace(500,505,21):
        z=np.r_[121.,np.linspace(130,164,341)]
        _,hits=surface.hits(np.column_stack((np.full(len(z),x),z)))
        y=hits.max(axis=1)
        assert np.isclose(y[0],2.28,atol=.005), 'Upper pond lost'
        assert y[1:].min()>2.62, f'Dry bank gap at x={x}'
        for h in (1.96,2.04,2.085,2.28):
            assert not np.isclose(hits[1:],h,atol=.0001).any(), 'Water under road'
    print('Upper pond, road and dry garage side checked on 21 sections')


def check_garage(model):
    # Follow the traffic in the same direction as the user's track-side view.
    # Compare with the *export*, including the bridge, base terrain and planting.
    ground=Surface(model,tuple(model))
    path=[(201,634,4.69),(204.6,640.7,4.66),(211.5,645.8,4.59),
          (219,647.4,4.49),(228,648.2,4.17),(240,649.7,3.45),(252,651,2.55),
          (268,651,1.31),(282,651,.34),(294,651,-.18),(302,651,-.32),
          (314,651,-.32),(323,651,-.32)]
    route=[((a+b)/2,(b-a)/2,h) for a,b,h in path]
    frames=relief.cross_sections(route)
    count=0
    for r in np.linspace(-3.6,3.6,13):
        def shift(x,h,z,nx,nz):
            return x+nx*r,z+nz*r,h
        for a,b in zip(frames,frames[1:]):
            p=np.linspace(shift(*a),shift(*b),61)
            gr,h=ground.hits(p)
            delta=h-p[:,2,None]
            # A triangulated bend differs slightly from linear interpolation across a mitre.
            assert (np.abs(delta[:,gr==1]).min(axis=1)<.025).all(), ('pavement',r,a)
            # Include traffic markings but allow no mesh inside the driveable gap.
            bad=(delta>.12)&(delta<2.86)
            if bad.any():
                j,k=np.argwhere(bad)[0]
                raise AssertionError(('obstruction',r,p[j],gr[k],h[j,k]))
            count+=len(p)
    # A physical entrance has a roof beyond the mouth and a road below it.
    _,h=ground.hits(np.array([[(t+u)/2,(u-t)/2] for t in (303,306,314,322)
                              for u in (647,651,655)]))
    assert np.isclose(h,2.9,atol=.01).any(axis=1).all(), 'Missing garage ceiling'
    # No legacy water plane, even underneath the carriageway.
    for u in range(639,670,2):
        _,h=ground.hits(np.array([[(t+u)/2,(u-t)/2] for t in range(239,329)]))
        for level in (1.96,1.974,2.085):
            assert not np.isclose(h,level,atol=.0001).any(), ('old creek',u,level)
    print(f'Garage: 13 profiles, {count} probes, fall 4.69 to -0.32, clear through portal')


def check_kelun(model):
    # Three routes from the upper apron through the arch, stopping just
    # before the recessed doors. Include the trees on the court side.
    ground=Surface(model,(1,9,13,23,36,37))
    angle=.655+np.pi/2
    c,s=np.cos(angle),np.sin(angle)
    for x in (3.63,5.63,7.63):
        # Begin on the road centre, at its intersection with each aisle.
        d=np.linspace(24.4012-.5858*x,.75,466)
        p=np.column_stack((161+x*c+(21.4+d)*s,238-x*s+(21.4+d)*c))
        _,h=ground.hits(p)
        y=np.where(h<27,h,-np.inf).max(1)
        assert np.isfinite(y).all() and abs(y[0]-22.49)<.04
        assert abs(y[-1]-23.61)<.02
        rise=np.diff(y)
        assert (rise>.12).sum()==5 and rise.max()<.32 and rise.min()>-.12
        assert not ((h>y[:,None]+.08)&(h<y[:,None]+3.4)).any(), 'Kelun entry blocked'
    print('Kelun entrance: 3 cross-checks, 1398 samples, five clear rises')

    # At the bend by the short white wall the support used to end at
    # (175,208), leaving a slot down to y=4 on both sides of the lane.
    soil=Surface(model,(1,19))
    count=0
    for x,z,X,Z in ((170.4,204.2,180.9,210.61),(148.4,197.1,167.1,207.56),
                    (153,211.97,160,215.1)):
        for u in np.linspace(x,X,51):
            line=np.column_stack((np.full(43,u),np.linspace(z,Z,43)))
            y=soil.hits(line)[1].max(axis=1)
            assert y.min()>16.9, ('Kelun exposed subgrade',line[y.argmin()],y.min())
            count+=len(line)
    # Sample the new grass alone. Keep it clear of the existing road
    # crown and of its shoulders, even at the off-axis lower junction.
    bank=Surface(model,(19,))
    fork=relief.cross_sections(relief.ACTIVITY)[:4]
    n=0
    for a,b in zip(fork,fork[1:]):
        for d in np.linspace(-1.74,1.74,13):
            p=np.linspace(*[(x+nx*d,z+nz*d,h) for x,h,z,nx,nz in (a,b)],71)
            _,hits=bank.hits(p)
            assert (hits<p[:,2,None]-.18).all(), 'Kelun fill above road'
            n+=len(p)
    print(f'Kelun bank: {count} ground probes, {n} road clearance probes')


def check_pools(model):
    court=Surface(model,(11,))
    lookout=Surface(model,(21,))
    def level(s,pts,y,tol=.008):
        _,hits=s.hits(np.asarray(pts))
        ok=(np.abs(hits-y)<tol).any(axis=1)
        assert ok.all(), (y,np.asarray(pts)[~ok][:3])
    # Independent probes in the finished mesh. The garden pool is beside the
    # left tree. Keep the former basin and the approach to the sculpture dry.
    def pond(x,z):
        return 75.617+.54869*x+.83603*z,111.448-.83603*x+.54869*z
    t=np.linspace(0,2*np.pi,32,endpoint=False)
    wet=[pond(r*np.cos(a),.75*r*np.sin(a)) for r in (.8,1.7) for a in t]
    level(lookout,wet,34.36)
    _,water=lookout.hits(np.asarray(wet))
    assert not ((water>34.38)&(water<36)).any(), 'Blocked lookout water'
    # The tree is taller than the rockery. Probe only below its canopy.
    # The main summit stands apart from the lower bank and central stone.
    crest=[pond(x,z) for x in (-3.82,-3.72,-3.62) for z in (-.74,-.64,-.54)]
    _,hill=lookout.hits(np.array(crest))
    assert np.all(((hill>40.1)&(hill<40.5)).any(axis=1)), 'Missing tree-side rockery'
    # Sample the leaves higher up across a wider patch, not at each tip.
    canopy=[pond(-3.72+x,-.64+z) for x in np.linspace(-.55,.55,11)
            for z in np.linspace(-.55,.55,11)]
    _,leaves=lookout.hits(np.array(canopy))
    assert ((leaves>40.6)&(leaves<41.9)).any(axis=1).sum()>=65, 'Bare rockery summit'
    _,stone=lookout.hits(np.array([pond(0,0)]))
    assert 34.84<stone.max()<35.12, 'Missing small emergent stone'
    rim=[pond(2.89,0),pond(-3.12,0),pond(0,2.38),pond(0,-2.13)]
    _,bank=lookout.hits(np.asarray(rim))
    assert ((bank>34.66)&(bank<35.7)).any(axis=1).all(), 'Missing stone bank'
    dry=[(80.59,107.42)]+[(80.59+r*np.cos(a),107.42+r*np.sin(a))
                         for r in (1.3,2.5) for a in t]
    level(lookout,dry,34.2)
    _,path=lookout.hits(np.asarray(dry))
    assert path.max()<34.24, 'Old central basin still obstructs the paving'
    # Check the return curve as well as the four extrema. The old rectangular
    # coping left masonry at the corners and no water fore and aft.
    def ring(r):
        return [(352+4.68*r*np.cos(a),135.33+4.23*r*np.sin(a)) for a in t]
    level(court,ring(.81),35.66)
    level(court,ring(.951),35.8975)
    outside=ring(1.10)+[(352+x,135.33+z) for x in (-4.89,4.89) for z in (-2.1,2.1)]
    level(court,outside,35.395)
    _,heights=court.hits(np.asarray(outside))
    assert not ((heights>35.41)&(heights<36.3)).any(), 'Old rectangular coping remains'
    # Travel from inside the gallery across the old parapet line to the new rail.
    for x in (345,350,354,359):
        pts=[(x,z) for z in np.linspace(123.4,130.45,71)]
        level(court,pts,41.989)
        _,h=court.hits(np.asarray(pts))
        assert not ((h>42.05)&(h<44.55)).any(), ('gallery blocked',x)
        level(court,[(x,130.86)],43.379)
    print('Two pools, coping, paving and four unobstructed second-floor crossings')


def check_crossing(surface):
    # A continuous road also needs free space under its span. Check the full
    # midstream section against the exported meshes, including the shoulders.
    a,b=np.array(waterfront.CROSSING[2][:2]),np.array(waterfront.CROSSING[4][:2])
    u=b-a
    normal=np.array([-u[1],u[0]]) / np.linalg.norm(u)
    samples=np.array([a+t*u+s*normal for t in np.linspace(.39,.61,13)
                      for s in np.linspace(-4,4,17)])
    _,hits=surface.hits(samples)
    water=np.where(hits<3,hits,-np.inf).max(axis=1)
    soffit=np.where(hits>=3,hits,np.inf).min(axis=1)
    assert np.allclose(water,1.974,atol=.015), 'Surface interrupts the bridge channel'
    assert np.isfinite(soffit).all() and (soffit-water).min()>2.3
    print(f'Bridge clearance {(soffit-water).min():.3f} on {len(samples)} samples')


def check_ridge_links(model):
    """Probe both margins of the Qiyi return, court path and laboratory bridge."""
    surface = Surface(model, (1, 9, 13, 17, 22, 28, 33, 34))
    count = 0

    def clear(name, path, level, tolerance=.04, headroom=3.5):
        nonlocal count
        groups, hits = surface.hits(path)
        dy = hits - np.asarray(level).reshape(-1, 1)
        missing = np.abs(dy).min(1) > tolerance
        blocked = (dy > .12) & (dy < headroom)
        assert not missing.any(), (name, 'missing', path[missing][:2])
        assert not blocked.any(), (name, 'obstruction', path[blocked.any(1)][:2],
                                   np.unique(groups[blocked.any(0)]))
        count += len(path)

    # At the old C block the last tread, the oblique apron and the dorm
    # path must all meet. The path-side rail used to project into the bend.
    foot, head = np.array([220.,98.]), np.array([222.,91.48])
    axis = (head-foot) / np.linalg.norm(head-foot)
    normal = np.array([-axis[1],axis[0]])
    t = (np.arange(21)+.5)/21
    for d in np.linspace(-1.2, 1.2, 9):
        clear('dorm stair', foot+(head-foot)*t[:,None]+normal*d,
              38.13+np.ceil(t*7)*4.26/7)
        clear('dorm landing', np.linspace(head-.6*axis, head+1.89*axis, 51)+normal*d, 42.39)
    for d in np.linspace(-1, 1, 11):
        clear('dorm turn', np.linspace([222.32,90.43],[220.7,90.36],38)+[0,d], 42.39)
        clear('dorm walk', np.linspace([220.7,90.36],[213.54,91.55],111)+[0,d], 42.39)
    groups, hits = surface.hits(np.linspace([219.4,91.68],[219.93,91.56],21))
    assert (np.abs(hits[:,groups == 1]-42.24) < .01).any(1).all(), 'unsupported dorm turn'

    # The lower approach passes the trees and stops before the stair cheeks.
    for z in np.linspace(100.42, 102.59, 11):
        clear('May approach', np.linspace([128.6,z],[143.87,z],151), 33.335)

    # Trace the true bridge axis through the side-stair junction up to
    # the glazed door. Check the sill itself, beyond the end of the deck.
    axis = np.array([np.sin(.212),np.cos(.212)])
    normal = np.array([axis[1],-axis[0]])
    for d in np.linspace(-1.3, 1.3, 11):
        path = [71.67,150.63] + np.linspace(0,24.96,501)[:,None]*axis + d*normal
        clear('lab bridge', path, 23.711, .014, 2.8)
        groups, hits = surface.hits(path[-1:])
        assert np.any(abs(hits[:, groups == 22] - 23.71) < .014), ('lab sill', path[-1])
    print('Qiyi stairs, May approach and laboratory threshold:', count, 'rays')


def check_walk_edges(model):
    """Check the estimated path widths in drawing units on the final mesh."""
    # Leave room for stair rails. Use the same three probes per tread as the
    # centreline profile, including the change in grade on the upper turn.
    plants = Surface(model, (13,))
    count = 0
    for name, width in [('THIRD', 1.55), ('EAST', 1.63), ('EAST_LINK', 1.56),
                        ('EAST_STEPS', 1.05)]:
        _, path = ROUTES[name]
        for a, b in zip(path, path[1:]):
            dx, dz = np.subtract(a[:2], b[:2])
            normal = np.array([-dz, dx]) / hypot(dx, dz)
            pts, _ = sample(a, b)
            for offset in np.linspace(-width, width, 11):
                p = pts[:, :2] + normal * offset
                _, hits = plants.hits(p)
                dy = hits - pts[:, 2, None]
                bad = ((dy > .10) & (dy < 3.5)).any(1)
                assert not bad.any(), ('planting on dining walk', name, p[bad][:2])
                count += len(p)
    print('Dining paths:', count, 'planting clearance checks')

    # Reach to within 0.02 of the edges of the 3.56-wide path. Both the
    # pavement and its supporting bench must exist around the rear corner.
    loop = Surface(model, (1, 13, 26))
    group, path = ROUTES['DORM_LOOP']
    count = 0
    for a, b in zip(path, path[1:]):
        dx, dz = np.subtract(a[:2], b[:2])
        length = hypot(dx, dz)
        normal = np.array([-dz, dx]) / length
        p = np.linspace(a[:2], b[:2], 1 + int(length * 25))
        for offset in np.linspace(-1.76, 1.76, 19):
            probes = p + normal * offset
            groups, hits = loop.hits(probes)
            ground = hits[:, groups == group]
            for level in (relief.DECEMBER, a[2]):
                solid = np.isclose(ground, level, atol=.04).any(1)
                assert solid.all(), ('December Ninth lane', level, probes[~solid][:2])
            dy = hits[:, groups != group] - a[2]
            bad = ((dy > .16) & (dy < 3.5)).any(1)
            assert not bad.any(), ('December Ninth corner', probes[bad][:2])
            count += len(p)
    print('December Ninth lane:', count, 'terrace and clearance checks')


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
            if name=='HALL':
                # The palms belong to the memorial group, even where the
                # fronds arch high over the road. Check all lower faces too.
                height = hits-target
                canopy = (groups==39) & (height>7)
                buried = ((height>.4) & ~canopy).any(axis=1)
            if name=='LOWER_LANE':
                # The outside footpath passes through the central opening of
                # the scenic-area gate. Its lintel is overhead. Require a
                # clear passage as well as a walkable surface under the gate.
                t=points[:,0]-points[:,1]
                u=points[:,0]+points[:,1]
                opening=(abs(t-39.5)<2.5)&(abs(u-721.5)<2.7)
                buried[opening]=((hits-target>.4)&(hits-target<7)).any(1)[opening]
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
    check_walk_edges(model)
    check_ridge_links(model)
    check_grades(surface)
    check_crossing(surface)
    check_court_and_pond(surface)
    check_garage(model)
    check_pools(model)
    check_kelun(model)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path, nargs='?', default=ROOT/'stjz.glb')
    parser.add_argument('--vegetation', action='store_true',
                        help='also report low planting near the centreline, without failing')
    args = parser.parse_args()
    check(meshes(args.model), args.vegetation)
