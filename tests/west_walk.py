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
BRIDGE = [(199.44, 453.39, 4.612), (214.60, 467.39, 4.612)]
ROUTES = [
    ('lake footbridge', 1, 1.39, [(184, 444, 4.62), (188.24, 446.59, 4.58), *BRIDGE]),
    ('far bank bend', 1, 1.21, [BRIDGE[-1], (220.7, 473, 4.59), (220.1, 482.2, 4.58),
                                (216.7, 489.2, 4.57), (213.7, 496.4, 4.56),
                                (207.1, 501.2, 4.55)]),
    ('low lane', 1, 1.44, flat(4.60, (127.4, 449), (124.9, 441), (117, 430), (127, 417))),
    ('court fork', 14, 1.5, flat(11.98, (82, 436), (88, 448), (87, 449.64))),
    ('lake turn', 1, 1.45, flat(4.60, (139, 463), (127.4, 449))),
    ('residence court', 14, .76, flat(11.98, (72.3, 481), (68.76, 482.86),
                                        (59.1, 486.61), (53.54, 484.85), (51.08, 477.71),
                                        (45.01, 458.95), (43.72, 454.96))),
    ('north return', 14, .89, flat(11.98,(51.95,480.57),(48.26,481.75))),
    ('old block', 14, 1.5, flat(11.96, apron(-6.3), apron(-5.1))),
    ('hill walk', 14, 1.5, [(82, 436, 11.98), (89, 432, 12.12), (109, 407, 13.54),
                            (120, 381, 14.95), (131, 355, 16.48), (148, 340, 17.13),
                            (155, 334, 17.31)]),
    ('staff link', 19, 1.5, flat(17.30, (155, 334), (157, 324), (161, 309))),
    ('Shaotang spur', 19, 1.43, flat(17.34, (121,257),(116.14,263.92),
                                        (113.43,271.1),(110.18,279.63))),
    ('staff fork', 19, 1.48, flat(17.31, (121,257),(139,276),(161,309))),
    ('outer walk', 19, 1.48, flat(17.33, (121,257),(105,253),(97,259),(85,256),
                                     (78,280),(78.2,286.93),(85.5,301.4),(85,317),(90,324))),
    ('arcade', 19, 1.48, flat(17.34, (165, 258), (176, 296), (203.4, 288.6),
                             (204.12, 285.6), (195, 249))),
    ('arcade turn', 19, 1.48, flat(17.32, (203.4, 288.6), (203.28, 291.35), (211, 298))),
]


def check_shoulder(model):
    # Ignore crowns overhead. Probe the ground under the staff corner, the
    # former triangular opening, then the old seam between the two benches.
    ground = Surface(model, (13, 14))
    points = np.array([(x,z) for x in range(93,114) for z in range(332,351)] +
                      [(x,z) for z in range(351,410) for x in range(83,111)])
    _,hits = ground.hits(points)
    solid = ((hits >= 10.04) & (hits < 17.5)).any(1)
    assert solid.all(), ('missing wooded shoulder',points[~solid][:3])
    _,support = ground.hits(np.array([(99,336),(111.8,333.8),(112,334)]))
    assert ((support > 15.7) & (support <= 17.1)).any(1).all(), 'unsupported staff corner'

    # The inner edge of the uphill walk and the edge of the lake road
    # previously touched the low foliage outside the centreline tests.
    trees = Surface(model, (13,))
    count = 0
    for a,b,w in [((120,381,14.95),(131,355,16.48),1.8),
                  ((166,452,4.63),(184,444,4.63),5.25)]:
        dx,dz,_ = np.subtract(b,a)
        normal = np.array([-dz,dx])/np.hypot(dx,dz)
        line = np.linspace(a,b,301)
        for offset in np.linspace(-w,w,13):
            probes = line[:,:2]+normal*offset
            _,hits = trees.hits(probes)
            above = hits-line[:,2,None]
            blocked = ((above>.1)&(above<3.55)).any(1)
            assert not blocked.any(), ('low canopy',probes[blocked][:3])
            count += len(probes)
    print(f'Wooded shoulder: {len(points)+3} ground and {count} clearance probes')



def check_roofs(model):
    """Guard relative massing and empty space, not real-world storey heights."""
    def heights(group, frame, local):
        x,z,a=frame
        points=np.array([(x+u*cos(a)+v*sin(a),z-u*sin(a)+v*cos(a)) for u,v in local])
        return Surface(model,(group,)).hits(points)[1].max(axis=1)
    # Lake end, elbow, open court and the two taller rebuilt arms.
    edge, end, court, north, south = heights(14, (46,462,np.pi/2+.31),
        [(-18,-13),(-29,-7),(-14,0),(1,-12),(1,12)])
    assert 11.8 < court < 12.1 and 30 < edge < end < min(north,south)-5, (edge,end,court,north,south)
    # The fork opens toward the drum. A second court opens between the
    # parallel rear wings in the opposite direction.
    left, right, drum, apron = heights(19,(107.2,287.5,2.78),
        [(-19,15),(19,15),(0,0),(0,13)])
    assert 17 < apron < 18 and 38 < min(left,right) <= max(left,right) < drum-2, (left,right,drum,apron)
    west, recess, east = heights(19,(117,299,.53), [(-13,19),(3,10),(19,19)])
    assert 17 < recess < 18 and min(west,east)>38, (west,recess,east)
    print('West roof offsets, open court, paired wings and gallery orientation passed.')


def check_lake_front(model):
    """Walk between the lakeside dormitory, the low lane and the street."""
    def local(u,v):
        return (152+u*cos(.43)+v*sin(.43),433-u*sin(.43)+v*cos(.43))
    surface=Surface(model,(1,13,14,17))
    count=0
    for name,a,b,width,stations,height in [
        ('threshold',local(-5.86,13.973),local(-5.86,19),1.32,251,3.2),
        ('paving',local(-25.9,15.18),local(23.25,15.18),.78,980,3.2),
        ('bend',(184,444),(203,430),5.25,512,3.55),
    ]:
        dx,dz=np.subtract(b,a)
        normal=np.array([-dz,dx])/np.hypot(dx,dz)
        for offset in np.linspace(-width,width,11):
            points=np.linspace(a,b,stations)+normal*offset
            groups,hits=surface.hits(points)
            # Do not let the lawn mask a break in the paving.
            paving=np.where((hits<4.71)&np.isin(groups,(1,14)),hits,-np.inf).max(axis=1)
            clear=~((hits>=4.71)&(hits<4.6+height)).any(axis=1)
            ok=clear & (paving>=4.48)
            assert ok.all(), (name,points[~ok][:3])
            assert np.abs(np.diff(paving)).max()<.10, (name,'abrupt rise')
            count+=len(points)
    print(f'Lakeside block: {count} threshold, lane and bend probes')


def check_court_entrances(model):
    """Continue both court walks past the previous stops to their door leaves."""
    a=np.pi/2+.31
    def local(u,v):
        return np.array([46+u*cos(a)+v*sin(a),462-u*sin(a)+v*cos(a)])
    surface=Surface(model,(13,14))
    count=0
    for name,start,end,half_width in [
        ('court canopy', local(5.1,0), local(10.54*.81,0), 1.12),
        ('lake end', local(-19.49,-.22), local(-19.49,-5.96), 1.38),
    ]:
        dx,dz=end-start
        normal=np.array([-dz,dx])/np.hypot(dx,dz)
        for offset in np.linspace(-half_width,half_width,13):
            points=np.linspace(start,end,201)+normal*offset
            groups,h=surface.hits(points)
            floor=np.where((groups==14)&(h<15.2),h,-np.inf).max(axis=1)
            bad=(floor<11.96)|(floor>12.07)|((h>12.07)&(h<15.2)).any(axis=1)
            assert not bad.any(), (name,points[bad][:3])
            assert np.abs(np.diff(floor)).max()<.05, (name,'threshold')
            count+=len(points)

    # The old tree passed through the first balcony on the path-facing side.
    x,y,z=model[13].T
    u=(x-46)*cos(a)-(z-462)*sin(a)
    v=(x-46)*sin(a)+(z-462)*cos(a)
    assert not ((u>-18.8)&(u<18.8)&(v>6.2)&(v<18.3)&(y>11.75)).any(), 'tree in balcony'
    print(f'West court: {count} approach and threshold probes, clear balconies')


def check_bridge_span(model):
    # Every probe through the central span should reach open water, with no
    # embankment, footing or solid fill between the lake and the deck.
    a, b = np.array(BRIDGE)[:, :2]
    dx, dz = b - a
    normal = np.array([-dz, dx]) / np.hypot(dx, dz)
    centre = a + (b - a) * np.linspace(.24, .77, 61)[:, None]
    points = np.vstack([centre + s * normal for s in np.linspace(-1.4, 1.4, 9)])
    _, hits = Surface(model, (1,)).hits(points)
    lake = (np.abs(hits - 1.65) < .002).any(axis=1)
    # Ripples on the surface are drawn at 1.68.
    soffit = np.where(hits > 1.70, hits, np.inf).min(axis=1)
    clear = lake & (soffit > 3.95) & (soffit < 4.16)
    assert clear.all(), ('blocked bridge span', points[~clear][:3], soffit[~clear][:3])
    print(f'West footbridge: {len(points)} open-water probes, min clearance {soffit.min()-1.65:.3f}')


def check(model):
    check_bridge_span(model)
    check_court_entrances(model)
    check_lake_front(model)
    check_roofs(model)
    check_shoulder(model)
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
                if label in ('residence court', 'north return'):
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
