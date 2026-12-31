"""Regression checks on the exported campus model, in drawing units.

Historical footprint centres © OpenStreetMap contributors (ODbL 1.0).
See https://www.openstreetmap.org/copyright and docs/建筑清单.md.
Passing this test does not establish current use, height, or site completeness.
"""
import json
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
    (527044116, 37, 162, 241, 25),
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


def inside_ring(ring, x, z):
    """Even-odd test in drawing coordinates. Rings need not repeat vertex 0."""
    inside = np.zeros(np.broadcast(x, z).shape, dtype=bool)
    for (a,b),(c,d) in zip(ring, ring[1:]+ring[:1]):
        if b != d:
            inside ^= ((b > z) != (d > z)) & (x < a+(z-b)*(c-a)/(d-b))
    return inside


def check_rings(model):
    """Check the projection inside each old outline, including off-centre wings.

    The outlines predate several rebuilds. Intersection is evidence of
    representation, not a measurement of architectural accuracy.
    """
    path = Path(__file__).resolve().parents[1] / 'docs' / 'footprints.json'
    rings = {r['way']: r['ring'] for r in json.loads(path.read_text('utf8'))['features']}
    assert set(rings) == {row[0] for row in SITES}
    count = 0
    for way, group, _, _, level in SITES:
        ring = rings[way]
        xs, zs = (np.arange(v.min()+.5,v.max(),1.) for v in np.asarray(ring).T)
        interior = inside_ring(ring, *np.meshgrid(xs,zs))
        count += int(interior.sum())
        for idx in ([10,30] if way == 527044092 else [group]):
            faces = model[idx].reshape(-1,3,3)
            take = faces[:,:,1].min(1) >= (47 if idx == 30 else level)
            if way in (527767803,593730820):
                take &= faces[:,:,1].max(1) < 20
            occupied = np.zeros_like(interior)
            for k in range(0,len(zs),5):
                occupied[k:k+5] = raster(faces[take][:,:,[0,2]],xs,zs[k:k+5])
            assert (occupied & interior).sum() >= 10, ('no mapped body', way, idx)

    # OSM node 11508491986 in the same seven-anchor frame. Neither the
    # point nor a roof intersection establishes the floor of the collection.
    x, z = 66.717, 168.011
    assert inside_ring(rings[527044104], x, z)
    assert not inside_ring(rings[1238839944], x, z)
    lab = model[22].reshape(-1,3,3)
    assert raster(lab[lab[:,:,1].min(1)>=38][:,:,[0,2]], np.array([x]), np.array([z])).item()
    print(f'32 rings, {count} interior samples. Geology point intersects laboratory projection.')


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


def check_shuodong(model):
    # Look at the inscription from the court. Invert the local stone frame,
    # then sample strokes and counters, independently of the chosen view.
    tri = model[36].reshape(-1, 3, 3) - [216.1,22.37,190.08]
    c,s = np.cos(1.72),np.sin(1.72)
    x,y,z = tri.transpose(2,0,1)
    face = np.stack([x*c-z*s,y],axis=2)[(np.abs(x*s+z*c-1.267)<.001).all(1)]
    grid = np.arange(-16,17)*.041
    probes = {
        '洞': ([(7,4),(13,7),(4,11),(23,22),(26,29)], [(21,7),(17,11),(20,18),(18,27)]),
        '碩': ([(21,6),(7,8),(6,10),(18,26)], [(8,3),(14,7),(11,10),(23,21),(29,25)])
    }
    assert ''.join(probes)[::-1] == '碩洞'
    for i,(glyph,(ink,space)) in enumerate(probes.items()):
        mask = raster(face,-.21+(i-.5)*1.5222+grid,5.57-grid)
        assert all(mask[v,u] for u,v in ink), (glyph,'missing strokes')
        assert not any(mask[v,u] for u,v in space), (glyph,'unexpected strokes')
    # Tree crown above and behind the lettered face.
    canopy = model[36][model[36][:,1]>40]
    assert len(canopy)>100 and np.ptp(canopy[:,2])>18 and canopy[:,0].mean()<216
    # Both nets run along X, on the lower terrace, apart from the track.
    pts = model[6]
    for x in (235.6,248.4):
        net = pts[(np.abs(pts[:,0]-x)<6)&(np.abs(pts[:,2]-177)<.04)]
        band = net[np.abs(net[:,1]-25.448)<.001]
        assert len(band) and abs(np.ptp(band[:,0])-11.92)<.005
        for z in (166.2,173.4,177,180.6,187.8):
            paint = pts[(np.abs(pts[:,0]-x)<5.4)&(np.abs(pts[:,2]-z)<.05)
                        &(np.abs(pts[:,1]-22.66)<.001)]
            assert len(paint) and np.ptp(paint[:,0])>10.6
    print('Shuodong inscription, tree crown and two lower volleyball courts passed.')


def check_valley(model):
    """Read the three recessed glyphs on the tilted face in the exported GLB."""
    tri = model[21].reshape(-1,3,3) - [74.297218,37.51,114.552709]
    x,y,z = tri.transpose(2,0,1)
    u = x*np.cos(1.71)-z*np.sin(1.71)
    w = x*np.sin(1.71)+z*np.cos(1.71)
    v = y*np.cos(.18)-w*np.sin(.18)
    depth = y*np.sin(.18)+w*np.cos(.18)
    projected = np.stack([u,v],axis=2)
    stone = projected[(np.abs(depth)<.00008).all(1)]
    recess = projected[(np.abs(depth+.016)<.00008).all(1)]
    front = projected[(depth.max(1)>.001)&(depth.max(1)<1.8)]
    probes = {
        '梦': ([(10,24),(17,18),(13,6),(4,19),(4,22),(12,19)],
               [(16,4),(25,13),(16,2),(1,10),(2,23),(21,23)]),
        '之': ([(16,11),(23,2),(21,7),(6,13),(6,20),(21,4)],
               [(14,2),(25,7),(14,0),(1,15),(3,0),(19,5)]),
        '谷': ([(13,21),(19,19),(15,10),(4,22),(5,5),(15,8)],
               [(14,15),(25,5),(14,14),(1,12),(2,25),(20,23)])
    }
    grid = np.linspace(-.56,.56,27)
    for i,ch in enumerate('梦之谷'):
        xs = (i-1)*1.286625+grid
        ink,space = probes[ch]
        letters = raster(recess,xs,-grid)
        rock = raster(stone,xs,-grid)
        assert all(letters[r,c] and not rock[r,c] for r,c in ink), (ch,'missing cut')
        assert all(rock[r,c] and not letters[r,c] for r,c in space), (ch,'unexpected cut')
        assert not (raster(front,xs,-grid)&letters).any(), (ch,'obstructed')
    print('Valley inscription: horizontal recessed strokes and clear sightlines passed.')


def check_photo_details(model):
    # Unrotate the finished mesh. Use the front plane, excluding the drop
    # shadow and plaque. Triples are ordered as observed in each photograph.
    def plane(group, origin, angle, depth):
        tri = model[group].reshape(-1,3,3) - origin
        x,y,z = tri.transpose(2,0,1)
        c,s = np.cos(angle),np.sin(angle)
        pts = np.stack([x*c-z*s,y],axis=2)
        return pts[(np.abs(x*s+z*c-depth)<.001).all(1)]

    def glyphs(face, name, centers, size, probes):
        grid = np.arange(-14,15)*size*.033
        for ch,(x,y),(ink,space) in zip(name,centers,probes,strict=True):
            mask = raster(face,x+grid,y-grid)
            assert all(mask[v,u] for u,v in ink), (ch,'missing strokes')
            assert not any(mask[v,u] for u,v in space), (ch,'unexpected strokes')

    # The pillars have the width scaling of the facade, the characters
    # retain their intrinsic aspect ratio. Read the inscription right to left.
    qiyi = [254.4,46.8,104.8]
    piers = plane(4,qiyi,-1.386,16.735*.783)
    check = raster(piers,np.array([-3.99,-3.22,-2.49,0,2.49,3.22,3.99])*1.47,
                   np.array([2.2,3.8,5.6]))
    assert check[:,::2].all() and not check[:,1::2].any(), 'Qiyi portico'
    gold = plane(4,qiyi,-1.386,14.595*.783)
    glyphs(gold,'樓公辦',[(j*.583*1.48,5.585) for j in (-1,0,1)],.583,[
        ([(4,6),(23,8),(19,14),(20,16),(14,21)],[(7,9),(23,11),(15,13)]),
        ([(5,9),(4,12),(8,20),(24,22),(13,24)],[(4,5),(24,7),(8,11)]),
        ([(3,5),(2,9),(2,12),(22,15),(11,20)],[(10,6),(24,13),(6,23)])])

    library = plane(8,[295.5,19.12,236.5],np.pi/4,2.55)
    glyphs(library,'圖書館',[(22.61,18.435-3.85*j) for j in range(3)],3.14,[
        ([(21,10),(19,5),(14,20),(25,25),(7,14)],[(23,16),(17,16),(15,7)]),
        ([(23,23),(22,20),(6,22),(20,4),(7,25)],[(25,9),(24,10),(9,22)]),
        ([(17,23),(10,11),(15,16),(15,6),(11,4)],[(20,22),(19,19),(8,16)])])
    plaque = plane(23,[196,26.4,232],.355+np.pi/2,4.329*.81)
    plaque[:,:,0] /= .81
    glyphs(plaque,'守素亭',[(j*1.0296,6.08) for j in (-1,0,1)],.936,[
        ([(23,11),(7,17),(17,23),(8,5),(11,21)],[(24,18),(9,15),(14,23)]),
        ([(24,19),(18,13),(14,9),(5,25),(10,12)],[(20,8),(10,18),(16,4)]),
        ([(22,8),(6,11),(15,19),(15,11),(8,9)],[(22,5),(18,19),(9,13)])])

    # The distant arch was once mistaken for a gate on the path to the
    # left of Shuodong. No masonry should be present on that short strip.
    x,y,z = (model[36]-[221.45,22.17,196.94]).T
    c,s = np.cos(1.72),np.sin(1.72)
    old = (np.abs(x*c-z*s)<3.22)&(np.abs(x*s+z*c)<.61)&(y>.15)&(y<5.83)
    assert not old.any(), 'Freestanding arch at Shuodong'

    # Read the five characters at the upper right of the stonework on
    # group 37. The front of the sign sits .006 proud of the moulding.
    angle = .655+np.pi/2
    name = plane(37,[161,22.17,238],angle,21.4+4.356)
    glyphs(name,'克伦科教楼',[(7.75+j*1.024*1.07,10.56) for j in range(-2,3)],1.024,[
        ([(18,20),(11,21),(11,20),(9,19),(10,22)],[(20,6),(17,5),(5,6)]),
        ([(12,23),(14,17),(14,14),(13,15),(13,19)],[(23,17),(22,10),(18,6)]),
        ([(24,5),(21,24),(8,19),(17,14),(23,6)],[(20,15),(7,11),(15,22)]),
        ([(19,23),(19,20),(9,8),(11,12),(11,7)],[(21,25),(6,15),(15,11)]),
        ([(24,18),(9,6),(19,10),(25,7),(19,12)],[(24,8),(21,17),(17,4)])])

    x,y,z = (model[37].reshape(-1,3,3)-[161,22.17,238]).transpose(2,0,1)
    c,s = np.cos(angle),np.sin(angle)
    depth = x*s+z*c-21.4
    # Project the jambs and lintel. Exclude the doors recessed behind them.
    wall = np.stack([x*c-z*s-5.63,y],axis=2)[(depth>3.14).all(1)]
    mask = raster(wall,np.array([-5,-3.2,0,3.2,5]),np.array([2.1,5.5,7.78,9.53]))
    assert mask[:,[0,-1]].all() and mask[-1].all()
    assert not mask[:2,1:-1].any() and not mask[2,2] and mask[2,1] and mask[2,3]
    print('Qiyi piers and plaque, library, pavilion and Kelun signs, Kelun arch and clear Shuodong path passed.')


if __name__ == '__main__':
    model = meshes(Path(__file__).resolve().parents[1] / 'stjz.glb')
    check_sites(model)
    check_rings(model)
    check_gate(model)
    check_garden(model)
    check_shuodong(model)
    check_valley(model)
    check_photo_details(model)
