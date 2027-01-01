from pathlib import Path
from base64 import b64decode
import json,hashlib,zipfile,tempfile,re
from playwright.sync_api import sync_playwright
from common import ROOT,browser,listen
delivery=ROOT/'delivery'
cameras=json.loads((ROOT/'previews/cameras.json').read_text(encoding='utf8'))
assert len(cameras)>=46
(ROOT/'work').mkdir(exist_ok=True)

def check_comparison(b):
    tab=b.new_page(offline=True,reduced_motion='reduce')
    errors=listen(tab)
    tab.set_default_timeout(7000)
    urls=[]
    for gallery in (ROOT/'previews/approach/index.html', delivery/'compare.html'):
        tab.goto(gallery.as_uri()+'#05')
        assert tab.locator('#count').inner_text()=='05 / 09'
        assert (ROOT/'previews/steps/index.html').as_uri() in tab.locator('a').evaluate_all(
            'links=>links.map(a=>a.href)')
        for width,height in ((1280,910),(390,844),(320,568)):
            tab.set_viewport_size(dict(width=width,height=height))
            for i in range(9):
                tab.locator('nav button').nth(i).click()
                tab.evaluate('Promise.all([...document.images].map(i=>i.decode()))')
                assert tab.url.endswith(f'#{i+1:02}')
                assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
                assert tab.evaluate('[...document.images].every(i=>i.naturalWidth===1120 && i.naturalHeight===700)')
                link=tab.locator('#explore').evaluate("a=>a.href")
                if len(urls)<=i:
                    urls.append(link)
                assert link==urls[i]
            for key,val in [('End','100'),('Home','0'),('ArrowRight','1')]:
                tab.locator('input').press(key)
                assert tab.locator('input').input_value()==val
    assert len(set(urls))==9
    for url in urls:
        target=list(map(float,url.split('#v3/')[1].split(',')[2:]))
        tab.goto(url)
        tab.wait_for_function("""v=>typeof g!=='undefined' && !!g && !flat && !travel &&
            fields.every((key,i)=>Math.abs(o[key]-v[i])<.00001)""",arg=target)
    assert not errors,errors
    tab.close()
    print('Nine gallery pairs, standalone file, keyboard, three widths and nine camera links passed')

# Compare each embedded image to the local renders, with no network request.
portable=(delivery/'compare.html').read_text('utf8')
photos=json.loads(portable.split('id="embedded">',1)[1].split('</script>',1)[0])
assert len(photos)==18
for i in range(1,10):
 for side in ('before','after'):
  file=f'{side}-{i:02}.webp'
  assert b64decode(photos[file].split(',',1)[1],validate=True)==(ROOT/'previews'/'approach'/file).read_bytes()
targets=(delivery/'SHA256SUMS.txt').read_text().splitlines()
assert len(targets)==2
for line in targets:
 digest,name=line.split()
 assert hashlib.sha256((delivery/name).read_bytes()).hexdigest()==digest
 with zipfile.ZipFile(delivery/name) as z:
  assert z.testzip() is None
  assert not any(f.startswith(('work/','private/','.git/','delivery/')) for f in z.namelist())
  if name=='stjz-project.zip':
   for required in ('LICENSE','LICENSES/CC-BY-NC-SA-4.0.txt','CREDITS.md','docs/校园图集.md','docs/开发与维护.md',
                    'src/exercise.py','src/third_hill.py','previews/exercise/index.html','src/third_terrace.py','previews/exercise/third-court.webp',
                    'previews/exercise/third-lane.webp','previews/exercise/third-door.webp',
                    'src/shaotang.py','previews/west/index.html','src/square_hill.py','src/high_walk.py','src/motto_bank.py','previews/hillside/index.html','previews/exercise/third-hill.webp','tests/exercise.py','tests/court_views.py','docs/公告栏与单双杠.md',
                    'tests/court_wall.py','tests/east_roofs.py','docs/校门与东区.md','previews/court-mural.webp',
                    'tests/upper_clearance.py','tests/hall_walk.py','tests/lower_walk.py','docs/坡路与门廊.md',
                    'previews/approach/index.html','docs/从体艺馆到西区内院.md','previews/approach/after-09.webp',
                    'previews/steps/index.html','docs/从校门到白帆台阶.md','previews/steps/after-09.webp',
                    'previews/terrace/index.html','tests/west_roofs.py','docs/沿山路到看台.md','previews/terrace/after-09.webp',
                    'previews/links/index.html','previews/links/after-09.webp','previews/links/before-01.webp',
                    'src/east_bend.py','tests/court_links.py','tests/dining_walk.py','docs/食堂与后山.md',
                    'previews/paths/index.html','previews/paths/after-07.webp','previews/paths/before-01.webp',
                    'src/gym_court.py','src/main_gate.py','docs/一教与体艺馆.md','previews/gym/index.html',
                    'tests/gym_walk.py','tests/gate_walk.py','tests/west_walk.py','src/forecourt.py','tests/forecourt.py','tests/library_walk.py',
                    'docs/球场到守素亭.md','docs/观海平台近景.md',
                    'stjz.glb','stjz.blend','docs/山海与水岸.md','src/upstream.py','src/waterfront.py',
                    'src/trackside.py','tests/trackside.py','docs/运动场与影像.md','previews/track/index.html',
                    'previews/track/before-01.webp','previews/track/after-09.webp',
                    'src/garage.py','docs/水池与车库.md','previews/grade/after-06.webp',
                    'previews/grade/index.html','previews/grade/after-01.webp','previews/grade/after-02.webp','previews/coast/index.html','previews/coast/after-01.webp','previews/coast/after-10.webp','tests/views.py','tests/catalog.py','docs/实拍复核.md','docs/空间复核.md','docs/天梯复核.md','src/heritage.py','src/residences.py','src/guoying.py','docs/建筑清单.md','tests/buildings.py','tests/footprints.py','docs/footprints.json','previews/buildings.html','previews/buildings.jpg','previews/plan-zoom.webp','previews/inscription.webp','previews/compare/after-30.webp','previews/locations.html','previews/staff.webp','previews/35.webp','previews/36.webp','src/gardens.py','src/rao_court.py','src/west_detail.py','tests/gardens.py','docs/两座纪念园.md','previews/rao-garden.webp','previews/qiao-garden.webp','previews/west-bend.webp','previews/west-court.webp','previews/37.webp','previews/38.webp','src/shuodong.py','docs/硕洞与克伦科教楼.md','src/atlas.py','tests/atlas.py','previews/compare/after-26.webp','docs/近期航拍.md','src/ridge.py','src/chuntao.py','src/flags.py','previews/31.webp','previews/32.webp','previews/33.webp','previews/34.webp','previews/terrain/after-03.webp','src/relief.py','tests/terrain.py','tests/entrances.py','previews/access/index.html','previews/access/after-10.webp','docs/台阶与入口.md','docs/山路与高差.md','previews/30.webp','previews/compare/after-31.webp','dist/index.html','docs/tour.json','tests/landmarks.py','.github/workflows/pages.yml'):
    assert required in z.namelist()
   for name in ('src/readme_images.cjs','src/readme_gallery.html','tests/readme.py',
                'previews/deck-axis.webp','previews/deck-stage.webp','previews/pond-tree.webp','previews/pond-edge.webp','previews/pond-name.webp',
                'src/garden_marks.py','src/dining_detail.py','src/interiors.py','tests/nearby.py','tests/sections.py',
                'docs/室内场馆.md','docs/食堂复核.md',
                'src/library_entry.py','src/library_court.py','src/kelun.py','docs/公众号实拍复核.md'):
    assert name in z.namelist()
   offline=z.read('README.offline.md').decode('utf8')
   paths=re.findall(r'!\[[^\]]+\]\(([^)]+)\)',offline)
   expected=re.findall(r'!\[[^\]]+\]\(([^)]+)\)', (ROOT/'README.md').read_text(encoding='utf8'))
   assert len(paths)==len(set(paths))==len(expected)>=9
   assert paths==[url.split('/stjz/')[1].split('?')[0] for url in expected]
   assert '](dist/index.html#v3/' in offline and '](docs/校园图集.md)' in offline
   for name in ('LICENSE','LICENSES/CC-BY-NC-SA-4.0.txt','CREDITS.md'):
    assert z.read(name)==(ROOT/name).read_bytes()
   for path in paths:
    assert path.startswith('previews/') and z.read(path)==(ROOT/path).read_bytes(),path
   assert json.loads(z.read('previews/cameras.json'))==cameras
   for idx in range(len(cameras)):
    for folder in ('previews','previews/fallback'):
     path=f'{folder}/{idx:02}.webp'
     assert z.read(path)==(ROOT/path).read_bytes(),path
   for idx in range(1,14):
    file=f'previews/exercise/{idx:02}.webp'
    assert z.read(file)==(ROOT/file).read_bytes()
   for idx in range(1,6):
    for side in ('before','after'):
     for gallery in ('gym','terraces','hillside','west'):
      filename=f'previews/{gallery}/{side}-{idx:02}.webp'
      assert z.read(filename)==(ROOT/filename).read_bytes(),filename
   for idx in range(1,10):
    for side in ('before','after'):
     for gallery in ('track','links','terrace','steps','approach'):
      filename=f'previews/{gallery}/{side}-{idx:02}.webp'
      assert z.read(filename)==(ROOT/filename).read_bytes(),filename
   assert len(json.loads(z.read('docs/tour.json'))['route'])==36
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
     t.locator('#all').click()
     t.locator('#courts summary').click()
     t.locator('#courtViews a').nth(3).click()
     assert t.locator('#caption').inner_text()=='三教 · 二楼平台'
     assert t.title()=='海关顶41号 · 汕头市金山中学'
     checks=[(4, '第一教学楼'), (16, '体艺馆'), (6, '仲和堂'), (7, '景观天桥'), (8, '运动场'),
             (25, '百步梯'), (30, '春涛园'), (17, '观海平台'),
             (31, '书锐天象厅'), (32, '旗杆'), (33, '校门侧坡'), (34, '仲和堂前坡道'),
             (35, '硕洞'), (36, '克伦科教楼'), (37, '饶园'), (38, '翘苑'),
             (39, '游泳馆'), (40, '体艺馆二楼'), (41, '学术报告厅'), (42, '梦之谷'), (43, '日晷'),
             (44, '绍唐楼'), (45, '西区临湖楼')]
     for scene,label in checks:
      t.locator('#all').click()
      t.locator('#menu').get_by_role('button',name=label,exact=True).click()
      t.wait_for_function('i=>loc===i && !travel && !queued',arg=scene)
      assert t.locator('#caption').inner_text()==label
     stats=json.loads((ROOT/'docs'/'stats.json').read_text('utf8'))
     assert t.evaluate('scenes')==cameras
     assert t.evaluate('g.stats.triangles')==stats['runs'][0]['initial']['triangles']
     assert not errors,errors
     check_comparison(b)
     b.close()
     # Only the fallback path instantiates the poster array.
     b=browser(p,disable=True)
     t=b.new_page(offline=True,reduced_motion='reduce')
     errors=listen(t)
     t.goto((Path(temp)/'index.html').as_uri())
     t.wait_for_function('flat && !!images')
     assert t.evaluate('images.length')==len(cameras)
     for scene,label in checks[-2:]:
      t.locator('#all').click()
      t.locator('#menu').get_by_role('button',name=label,exact=True).click()
      t.wait_for_function("i=>loc===i && el('flat').src===images[i] && el('flat').complete && el('flat').naturalWidth===960",arg=scene)
     assert not errors,errors
     b.close()
     print('pages archive SHA-256, offline WebGL, west posters and',len(checks),'campus views passed')
