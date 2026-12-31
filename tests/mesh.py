"""Numerical QA on the packaged self-contained GLB."""
import numpy as np
import struct,json
from pathlib import Path
base=Path(__file__).resolve().parents[1]
b=(base/'stjz.glb').read_bytes()
length=struct.unpack_from('<I',b,12)[0]
meta=json.loads(b[20:20+length])
hulls={}
for i,mesh in enumerate(meta['meshes']):
 index=mesh['primitives'][0]['attributes']['POSITION']
 a=meta['bufferViews'][meta['accessors'][index]['bufferView']]
 v=np.frombuffer(b,dtype='<f4',offset=28+length+a['byteOffset'],count=a['byteLength']//4).reshape(-1,3,3)
 assert np.isfinite(v).all()
 n=np.linalg.norm(np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]),axis=1)
 assert np.min(n)>1e-8,mesh['name']
 p=v.reshape(-1,3)*4.8+np.array([320,0,185])
 hulls[int(mesh['name'][:2])]=np.array([p.min(0),p.max(0)])
 if int(mesh['name'][:2])==35:flag_vertices=p
 if int(mesh['name'][:2])==11:
    # Match the upper-storey outline used by landmarks.py. The bounds of
    # the ground works now include the bank beside the exercise terrace.
    upper=p[p[:,1]>=48]
    third_axis=(upper[:,0].min()+upper[:,0].max())*.5
 print(mesh['name'],len(n),'faces')
# Local drawing coordinates, cross-checked against community map landmarks.
# Do not infer metric or compass accuracy from this regression test.
def centre(k):return hulls[k].mean(0)
assert centre(8)[2]>centre(6)[2]>centre(11)[2]
assert centre(4)[0]<centre(6)[0]<centre(5)[0]<centre(2)[0]
assert centre(8)[0]<centre(12)[0] and centre(8)[2]<centre(12)[2]
assert centre(5)[0]<centre(7)[0]<centre(2)[0]
assert centre(4)[1]>centre(6)[1]>centre(2)[1]
assert hulls[6][1,1]>29 and hulls[6][0,1]<23
# Read the upper ridge from the sports hall to the platform and the courts.
assert centre(20)[0]<centre(21)[0]<centre(22)[0]<centre(4)[0]
assert centre(20)[2]<centre(21)[2]<centre(22)[2]
assert centre(3)[0]<centre(22)[0]<centre(10)[0]<centre(11)[0]
assert centre(3)[2]>centre(20)[2] and centre(6)[0]<centre(11)[0]<centre(5)[0]
assert hulls[20][1,1]<hulls[21][1,1]
assert centre(23)[0]<centre(8)[0] and centre(23)[2]<centre(18)[2]
assert centre(11)[0]<centre(24)[0] and centre(24)[2]<centre(5)[2]
assert centre(14)[2]>centre(19)[2]>centre(10)[2]
assert centre(21)[0]<centre(25)[0]<centre(10)[0]
assert centre(26)[2]<centre(11)[2] and centre(26)[0]<centre(11)[0]
assert centre(19)[0]<centre(27)[0]<centre(23)[0] and centre(27)[2]>centre(23)[2]
# Garden stone and the stair sit between the lookout and the lecture hall.
assert centre(21)[2]<centre(32)[2]<centre(33)[2]<centre(22)[2]
assert centre(3)[0]<centre(33)[0]<centre(32)[0]<centre(25)[0]
# Round shell between upper walkway and the laboratory, and three poles
# above the retaining wall next to the third block, with the centre taller.
assert centre(33)[0]<centre(34)[0]<centre(25)[0]
assert centre(32)[2]<centre(34)[2]<centre(22)[2]
assert hulls[34][1,1]>33 and hulls[34][0,1]<18.3
# Highest trees grow above the dormitory terrace. Swapped Y/Z in a planting
# tuple would silently put a canopy high above the entire campus.
assert hulls[13][1,1] < 100, ('tree height', hulls[13])
assert abs(third_axis-352)<1.0
assert centre(6)[0]<centre(35)[0]<third_axis
assert hulls[35][1,0]<third_axis-3
heights=[]
for z in (166.42,169.8,173.18):
    pole=flag_vertices[(abs(flag_vertices[:,0]-345.34)<.23)&(abs(flag_vertices[:,2]-z)<.23)]
    assert np.min(pole[:,1]) < 30 and np.max(pole[:,1]) > 44
    heights.append(np.max(pole[:,1]))
assert heights[1]>max(heights[0],heights[2])+.65
print('Area, finiteness and campus layout regression checks passed.')

