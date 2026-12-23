"""Cross-check the architectural groups against an independent local frame.

Approximate, rounded centre offsets only. Map data © OpenStreetMap contributors
(ODbL 1.0, https://www.openstreetmap.org/copyright). See docs/实拍复核.md.
"""
import json
import struct
from pathlib import Path

import numpy as np


# (east, north) around the lookout, (x, z) on the illustration. Keep these
# control points separate from the school buildings we are checking.
controls = [
    (-97.0, -175.1, 286, 233),   # library 524896183
    (-54.2, -250.6, 379, 183),   # hall 527044088
    (6.7, -149.9, 252, 109),     # administration 527044089
    (-12.7, -48.5, 125, 124),    # upper courts 527044093
    (-109, -366.4, 523, 247),    # field 527044175
    (-44.7, -206, 326, 175),     # main courts 527767748
    (.1, .4, 83, 100),           # lookout garden 527767781
]
a = np.asarray([[e,n,1] for e,n,x,z in controls])
b = np.asarray([[x,z] for e,n,x,z in controls])
transform, _, rank, _ = np.linalg.lstsq(a,b,rcond=None)
assert rank == 3
print('Control RMS in drawing units', round(float(np.sqrt(np.mean(np.sum((a@transform-b)**2, axis=1)))),2))

# Do not mix up the northern U-shaped building and the gallery by the hall.
# The GLB bounds include plinths, stairs, trees and the first block's court.
checks = [
    (3,-40.8,55.4), (10,-29.7,-88.3), (11,4.8,-226.4),
    (20,38.3,51.8), (22,-59.2,-11.4), (23,-98.8,-102.5),
    (24,.25,-282.55),  # mean of both dining blocks
]
glb = Path(__file__).resolve().parents[1]/'stjz.glb'
with glb.open('rb') as f:
    f.seek(12)
    length, = struct.unpack('<I',f.read(4))
    assert f.read(4)==b'JSON'
    doc=json.loads(f.read(length))
mesh_by_id={int(obj['name'][:2]):obj for obj in doc['meshes']}
for key,e,n in checks:
    attr=mesh_by_id[key]['primitives'][0]['attributes']['POSITION']
    bounds=doc['accessors'][attr]
    mid=np.mean([bounds['min'],bounds['max']],axis=0)[[0,2]]*4.8+[320,185]
    expected=np.array([e,n,1])@transform
    diff=float(np.linalg.norm(mid-expected))
    print(key,'map',expected.round(1),'group',mid.round(1),'offset',round(diff,1))
    # A change larger than roughly half a building calls for a human review.
    # This bound is a regression threshold, not a claimed survey precision.
    assert diff<26,(key,mid,expected)
