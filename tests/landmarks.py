"""Upper outlines in the packaged GLB versus local map outlines.

Map data © OpenStreetMap contributors, ODbL 1.0. See
https://www.openstreetmap.org/copyright and docs/空间复核.md.
Run with --baseline <older.glb> for a like-for-like comparison.
"""
import argparse
import json
import struct
from pathlib import Path

import numpy as np


# Seven fixed anchors. The first pair is the centre of the unrotated map
# bounds (east, north) relative to the lookout. The second pair is drawn x,z.
# Buildings that also serve as anchors are not independent validation points.
controls = np.array([
    (-96.998, -175.051, 286, 233),   # library 524896183
    (-54.232, -250.644, 379, 183),   # hall 527044088
    (6.699, -149.869, 252, 109),     # administration 527044089
    (-12.693, -48.480, 125, 124),    # upper courts 527044093
    (-109.047, -366.389, 523, 247),  # field 527044175
    (-44.702, -206.014, 326, 175),   # main courts 527767748
    (.102, .432, 83, 100),           # lookout garden 527767781
])


def calibration():
    east, north, x, z = controls.T
    # The illustration's z runs down the page. After this change of axes,
    # a single complex multiplier permits rotation and uniform scale only.
    a = np.column_stack((-north - 1j*east, np.ones(len(x))))
    b = x + 1j*z
    coeff, _, rank, _ = np.linalg.lstsq(a, b, rcond=None)
    assert rank == 2
    rms = np.sqrt(np.mean(np.abs(a @ coeff - b)**2))
    print(f'Control RMS {rms:.2f} drawing units')
    return coeff


# Mesh, name, minimum height, maximum centre drift, OSM way/node, east/north.
# Keep only the vertices attaining the four extrema AFTER projection under
# the fixed calibration above. Re-extract them if changing the seven anchors.
# The lookout is a park whose deck occupies only part of the site.
checks = [
    (3, 'First', 34, 5, 527044105,
     [(-67.81, 66.67), (-46.02, 28.03), (-13.79, 35.52), (-25.10, 82.77)]),
    (4, 'Qiyi', 48, 6, 527044089,
     [(-13.26, -142.74), (-8.04, -167.42), (26.65, -160.16), (9.62, -132.31)]),
    (5, 'Zhonghe Hall', 30, 4, 527044088,
     [(-74.26, -240.32), (-74.07, -261.33), (-34.21, -260.96), (-34.40, -239.96)]),
    (8, 'Library', 34, 9, 524896183,
     [(-88.42, -144.76), (-72.72, -164.05), (-101.57, -205.34), (-121.28, -179.24)]),
    (9, 'Sun and Moon', 23.2, 5, 5130269786,
     [(-50.62, -115.77)]),
    (10, 'Second', 37, 6, 527044092,
     [(-54.97, -56.61), (-65.12, -97.66), (-28.25, -120.43), (5.74, -80.06)]),
    (11, 'Third', 48, 5, 524896526,
     [(-20.10, -253.47), (3.72, -253.49), (29.97, -246.46), (-19.39, -199.50)]),
    (20, 'Sports hall', 27, 5, 527044106,
     [(18.70, 44.00), (34.88, 23.55), (57.91, 60.38), (46.11, 80.01)]),
    (21, 'Lookout', 34.2, 11, 527767781,
     [(-27.47, 4.82), (-5.38, 18.52), (27.68, -6.32), (26.02, -17.66)]),
    (22, 'Laboratory', 35, 6, 527044104,
     [(-76.58, -24.40), (-73.42, -37.22), (-41.81, 0.93), (-45.14, 14.40)]),
    (23, 'Pavilion', 30, 4, 527767759,
     [(-101.78, -102.11), (-99.23, -99.54), (-95.89, -102.34), (-98.97, -105.41)]),
    (24, 'Dining I', 30, 4, 527044101,
     [(-49.09, -277.42), (-9.61, -313.97), (4.92, -298.42), (-40.31, -268.42)]),
    (24, 'Dining II', 30, 6, 527044102,
     [(-8.51, -278.78), (26.14, -296.74), (53.74, -267.30), (35.91, -251.02)]),
    (25, 'May First', 42, 4, 527044094,
     [(-4.44, -17.02), (-4.34, -31.32), (7.45, -31.25), (7.35, -16.95)]),
    (26, 'Dec Ninth', 46, 4, 527044100,
     [(27.50, -197.55), (25.42, -217.95), (60.13, -221.46), (62.22, -201.07)]),
    (27, 'Sep Third', 24, 5, 527044115,
     [(-125.08,-82.86), (-141.84,-107.18), (-119.64,-100.33), (-147.28,-89.72)]),
    (19, 'Staff', 24, 8, 527044114,
     [(-137.91,-11.12), (-160.68,-67.72), (-126.85,-13.61), (-183.61,-35.96)]),
    (17, 'Activity', 24, 6, 527044116,
     [(-110.72,-51.41), (-105.60,-97.36), (-85.95,-81.16), (-127.64,-65.36)]),
]


def centre(points):
    return (points.min(0) + points.max(0)) / 2


def meshes(path):
    data = path.read_bytes()
    length, = struct.unpack_from('<I', data, 12)
    assert data[16:20] == b'JSON' and data[24+length:28+length] == b'BIN\0'
    doc = json.loads(data[20:20+length])
    out = {}
    for mesh in doc['meshes']:
        primitive, = mesh['primitives']
        assert 'indices' not in primitive and primitive.get('mode', 4) == 4
        index = primitive['attributes']['POSITION']
        attr = doc['accessors'][index]
        view = doc['bufferViews'][attr['bufferView']]
        assert attr['componentType'] == 5126 and attr['type'] == 'VEC3'
        assert view.get('byteStride', 12) == 12
        start = 28 + length + view.get('byteOffset', 0) + attr.get('byteOffset', 0)
        pos = np.frombuffer(data, '<f4', attr['count'] * 3, start).reshape(-1, 3)
        out[int(mesh['name'][:2])] = pos * 4.8 + [320, 0, 185]
    return out


def outline(vertices, key, name, height):
    if key == 21:
        # Measure the deck slab at the fixed elevation. The trees and lattice
        # above it are deliberately offset and must not bias its centre.
        deck = vertices[np.abs(vertices[:, 1]-height) < .004][:, [0, 2]]
        assert len(deck)>25 and np.ptp(deck, axis=0).min()>20, name
        return deck
    if key == 9:
        # The sculpture shares its group with plazas, rails and stairs.
        # Isolate the small, oblique facets of the two spheres by shape,
        # independently of x,z, so moving them across the square is visible.
        tri = vertices.reshape(-1, 3, 3)
        normal = np.cross(tri[:, 1]-tri[:, 0], tri[:, 2]-tri[:, 0])
        area2 = np.linalg.norm(normal, axis=1)
        sphere = ((area2 > .1) & (area2 < 1.5)
                  & (np.abs(normal).min(1) > .05*area2)
                  & (tri[:, :, 1].min(1) > height)
                  & (tri[:, :, 1].max(1) < 30.5))
        vertices = tri[sphere].reshape(-1, 3)
    points = vertices[vertices[:, 1] > height][:, [0, 2]]
    if key == 17:
        # The activity centre is the only block on this terrace in group 17.
        points = points[(points[:,0] > 123) & (points[:,1] > 205) & (points[:,1] < 272)]
    if key == 24:
        # Diagonal lane between the halls. Neither outline may be clipped.
        sides = (vertices[:, 0] + vertices[:, 2] > 548).reshape(-1, 3)
        assert np.all(sides == sides[:, :1]), 'Dining separator cuts a triangle'
        first = points.sum(1) > 548
        points = points[first if name == 'Dining I' else ~first]
    assert len(points) and np.isfinite(points).all(), name
    return points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path)
    args = parser.parse_args()
    scale, shift = calibration()
    current = meshes(Path(__file__).resolve().parents[1] / 'stjz.glb')
    # 527044092 covers both portions of a contiguous historical footprint.
    # Keep the original outline comparison after splitting the gallery out.
    current[10] = np.concatenate([current[10], current[30]])
    previous = meshes(args.baseline) if args.baseline else {}
    failed, errors, common, old = [], [], [], []
    print('Landmark        map x,z       upper x,z     offset' + ('   before' if previous else ''))
    for key, name, height, limit, osm, samples in checks:
        e, n = np.asarray(samples).T
        mapped = scale * (-n - 1j*e) + shift
        xy = np.column_stack((mapped.real, mapped.imag))
        target = centre(xy)
        points = outline(current[key], key, name, height)
        mid = centre(points)
        error = np.linalg.norm(mid - target)
        errors.append(error)
        before = ''
        # The old model bundled different structures in the staff and
        # peripheral groups. Only compare the 13 unchanged identities.
        if key in previous and key not in (17, 19, 25, 26, 27):
            prior = outline(previous[key], key, name, 39.6 if key == 21 else height)
            old.append(np.linalg.norm(centre(prior) - target))
            common.append(error)
            before = f'{old[-1]:9.2f}'
        print(f'{name:14s} {target[0]:5.1f},{target[1]:5.1f}   '
              f'{mid[0]:5.1f},{mid[1]:5.1f}   {error:6.2f}{before}')
        # Approximate regression limits in drawing units, not survey errors.
        if error >= limit:
            failed.append((name, osm, 'centre drift', round(error, 2)))
        # Exclude the sculpture node, park and pavilion roof overhang.
        # The laboratory's low side wings and the lower, wide base
        # of the staff terrace also fall below the height cut.
        if key not in (9, 19, 21, 22, 23):
            ratio = np.ptp(points, axis=0) / np.ptp(xy, axis=0)
            if not ((ratio > .70) & (ratio < 1.32)).all():
                failed.append((name, osm, 'width/depth ratios', ratio.round(2)))
    print(f'{len(errors)} checks, mean {np.mean(errors):.2f}, max {max(errors):.2f}')
    if old:
        print(f'{len(old)} shared landmarks, mean {np.mean(old):.2f} -> {np.mean(common):.2f}, '
              f'median {np.median(old):.2f} -> {np.median(common):.2f}')
    assert not failed, failed


if __name__ == '__main__':
    main()
