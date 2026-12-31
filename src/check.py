"""Validate binary ranges, colour material, offline package and service worker."""
from pathlib import Path
from html import escape
import json, struct, base64, re, gzip, math, hashlib
r=Path(__file__).resolve().parents[1]
b=(r/'stjz.glb').read_bytes()
s=(r/'dist/index.html').read_text(encoding='utf8')
sw=(r/'dist/sw.js').read_text(encoding='utf8')
assert hashlib.sha256(s.encode()).hexdigest()[:14] in sw
payload=gzip.decompress(base64.b64decode(s.split('<script id="data" type="text/plain">')[1].split('</script>')[0]))
assert payload[:len(b)]==b
images=json.loads(s.split('<script id="fallback" type="application/json">')[1].split('</script>')[0])
count=(r/'src'/'renderer.js').read_text(encoding='utf8').count("scene('")
assert len(images)==count>=46
for i,im in enumerate(images):
    raw=base64.b64decode(im.split(',')[1])
    assert raw[8:12]==b'WEBP' and raw==(r/'previews'/'fallback'/f'{i:02}.webp').read_bytes()
assert not re.search(r'/\*(CSS|CONTROL|PAYLOAD|RENDERER|FALLBACK)\*/',s)
assert not re.search('<(?:img|script)[^>]* src=',s)
for file in ('LICENSE','LICENSES/CC-BY-NC-SA-4.0.txt'):
    assert escape((r/file).read_text(encoding='utf8')) in s
assert 'mailto:3851388433@qq.com' in s and 'GPL-3.0-only' in sw
assert b[:4]==b'glTF' and len(b)==struct.unpack_from('<I',b,8)[0]
length=struct.unpack_from('<I',b,12)[0]
doc=json.loads(b[20:20+length])
assert doc['asset']['version']=='2.0'
assert 'CC BY-NC-SA 4.0' in doc['asset']['copyright'] and 'OpenStreetMap' in doc['asset']['copyright']
assert len(doc['nodes'])==len(doc['meshes'])==42
assert doc['materials'][0]['doubleSided']
assert len(b)==28+length+doc['buffers'][0]['byteLength']
ids=[int(m['name'][:2]) for m in doc['meshes']]
assert set(ids)==set(range(1,43)) and ids[-3:]==[40,41,42]
n=0
for mesh in doc['meshes']:
    prim=mesh['primitives'][0]
    assert prim['material']==0
    a=prim['attributes']
    P,C=[doc['accessors'][a[k]] for k in ['POSITION','COLOR_0']]
    assert 0<P['count']==C['count'] and P['count']%3==0
    assert P['componentType']==5126 and C['componentType']==5121 and C['normalized']
    for attr,size in ((P,12),(C,4)):
        view=doc['bufferViews'][attr['bufferView']]
        assert view['byteLength']==attr['count']*size
        assert view['byteOffset']%4==0
        assert view['byteOffset']+view['byteLength']<=doc['buffers'][0]['byteLength']
    assert all(math.isfinite(x) for x in P['min']+P['max'])
    n+=P['count']//3
assert len(payload)==len(b)+n*3 and max(payload[len(b):])<=16
print(len(doc['meshes']),'mesh groups,',n,'triangles, embedded model and',len(images),'posters match.')
