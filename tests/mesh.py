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
 print(mesh['name'],len(n),'faces')
# Check placement against the orientation of the old illustrated map only.
# Do not infer metric or compass accuracy from this regression test.
def centre(k):return hulls[k].mean(0)
assert centre(8)[2]>centre(6)[2]>centre(3)[2]
assert centre(4)[0]<centre(6)[0]<centre(5)[0]<centre(2)[0]
assert centre(8)[0]<centre(12)[0] and centre(8)[2]<centre(12)[2]
assert centre(5)[0]<centre(7)[0]<centre(2)[0]
assert centre(4)[1]>centre(6)[1]>centre(2)[1]
print('Area, finiteness and campus layout regression checks passed.')

