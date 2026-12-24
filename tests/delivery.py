from pathlib import Path
import json,hashlib,zipfile,tempfile
from playwright.sync_api import sync_playwright
from common import ROOT,browser,listen
delivery=ROOT/'delivery'
(ROOT/'work').mkdir(exist_ok=True)
targets=(delivery/'SHA256SUMS.txt').read_text().splitlines()
assert len(targets)==2
for line in targets:
 digest,name=line.split()
 assert hashlib.sha256((delivery/name).read_bytes()).hexdigest()==digest
 with zipfile.ZipFile(delivery/name) as z:
  assert z.testzip() is None
  assert not any(f.startswith(('work/','private/','.git/','delivery/')) for f in z.namelist())
  if name=='stjz-project.zip':
   for required in ('stjz.glb','stjz.blend','tests/views.py','tests/catalog.py','docs/实拍复核.md','docs/空间复核.md','docs/天梯复核.md','src/heritage.py','src/residences.py','src/guoying.py','docs/建筑清单.md','tests/buildings.py','tests/footprints.py','docs/footprints.json','previews/buildings.html','previews/buildings.jpg','previews/plan-zoom.webp','previews/inscription.webp','previews/compare/after-30.webp','previews/locations.html','previews/staff.webp','previews/activity.webp','src/atlas.py','tests/atlas.py','previews/compare/after-26.webp','docs/近期航拍.md','src/ridge.py','dist/index.html','docs/tour.json','tests/landmarks.py','.github/workflows/pages.yml'):
    assert required in z.namelist()
   assert len(json.loads(z.read('docs/tour.json'))['route'])==29
   assert not any('evidence/' in f or f.endswith(('.htm','.mp4','.jpeg')) for f in z.namelist())
   print('project',len(z.namelist()),'members, SHA-256 ok')
  else:
   assert set(z.namelist())=={'index.html','sw.js'}
   with tempfile.TemporaryDirectory(dir=ROOT/'work') as temp:
    for f in z.namelist():(Path(temp)/f).write_bytes(z.read(f))
    with sync_playwright() as p:
     b=browser(p); t=b.new_page(offline=True,reduced_motion='reduce')
     errors=listen(t)
     t.goto((Path(temp)/'index.html').as_uri()); t.wait_for_function('!!g && !flat')
     t.locator('#all').click();t.locator('#menu button',has_text='观海平台').click()
     t.wait_for_function('loc===17 && !travel && !queued')
     stats=json.loads((ROOT/'docs'/'stats.json').read_text('utf8'))
     assert t.evaluate('scenes.length===30 && g.stats.triangles')==stats['runs'][0]['initial']['triangles']
     assert not errors,errors
     print('pages archive SHA-256, offline WebGL and lookout scene passed')
     b.close()
