"""Generate one portable offline HTML and a scoped Pages service worker."""
import base64
import gzip
import hashlib
from html import escape
import json
from pathlib import Path
import struct
import subprocess

folder = Path(__file__).resolve().parent
root = folder.parent
model = root / 'stjz.glb'
target = root / 'dist'
target.mkdir(exist_ok=True)
data = model.read_bytes()
assert data[:4] == b'glTF' and len(data) == struct.unpack_from('<I',data,8)[0]
shade = subprocess.check_output(['node', str(folder/'shade.cjs'), str(model)])
pack = lambda b: base64.b64encode(b).decode('ascii')
out = (folder/'template.html').read_text(encoding='utf8')
social = subprocess.check_output(['node', str(folder/'readme_images.cjs'), '--social'])
out = out.replace('<!--SOCIAL-->', social.decode('utf8'))
for key, filename in [('CSS','site.css'),('RENDERER','renderer.js'),('CONTROL','control.js')]:
    out = out.replace('/*'+key+'*/',(folder/filename).read_text(encoding='utf8'))
for key, filename in [('GPL_TEXT','LICENSE'), ('CC_TEXT','LICENSES/CC-BY-NC-SA-4.0.txt')]:
    out = out.replace('/*'+key+'*/', escape((root/filename).read_text(encoding='utf8')))
images = []
count = (folder/'renderer.js').read_text(encoding='utf8').count("scene('")
for i in range(count):
    path = root/'previews'/'fallback'/f'{i:02}.webp'
    if path.exists():
        images.append('data:image/webp;base64,'+pack(path.read_bytes()))
if len(images) != count:
    print('Preview bootstrap only. Run tests/capture.py then rebuild.')
out = out.replace('/*FALLBACK*/',json.dumps(images,separators=(',',':')))
out = out.replace('/*PAYLOAD*/',pack(gzip.compress(data+shade,compresslevel=6,mtime=0)))
payload = out.encode('utf8')
(target/'index.html').write_bytes(payload)
version = hashlib.sha256(payload).hexdigest()[:14]
sw = (folder/'worker.js').read_text(encoding='utf8').replace('BUILD_ID',version)
(target/'sw.js').write_bytes(sw.encode('utf8'))
print('dist/index.html', len(payload), 'bytes, version', version)
