"""Exercise the historical footprint overlay and cross-check its IDs."""
import json
from playwright.sync_api import sync_playwright

from buildings import SITES
from common import ROOT, browser, listen


records=json.loads((ROOT/'docs'/'footprints.json').read_text('utf8'))['features']
assert [f['way'] for f in records] == [row[0] for row in SITES]
for feature,(way,group,x,z,level) in zip(records,SITES):
    xs,zs=zip(*feature['ring'])
    assert abs((min(xs)+max(xs))/2-x)<1
    assert abs((min(zs)+max(zs))/2-(448 if way==527044125 else z))<1
with sync_playwright() as pw:
    b=browser(pw)
    page=b.new_page(offline=True,reduced_motion='reduce')
    errors=listen(page)
    page.goto((ROOT/'previews'/'buildings.html').as_uri()+'#527044125')
    assert '改建' in page.locator('h2').inner_text()
    assert page.locator('polygon.rebuilt.active').count()==1
    entries=page.locator('nav button')
    assert entries.count()==page.locator('polygon').count()==32
    for w,h in ((1440,900),(900,760),(390,844),(320,568)):
        page.set_viewport_size(dict(width=w,height=h))
        audit = page.locator('#audit')
        links = audit.locator('a[href^="#"]')
        assert links.count()==5
        for link in links.all():
            audit.locator('summary').click()
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            way = int(link.get_attribute('href')[1:])
            link.click()
            assert not audit.evaluate('(d)=>d.open')
            assert page.evaluate('rows[current].way')==way
            assert page.locator('#outlines').is_visible()
            if way==527044104:
                assert '斯忠地质标本馆' in page.locator('#note').inner_text()
        for i,feature in enumerate(records):
            entries.nth(i).click()
            page.evaluate("el('#preview').decode()")
            assert page.locator('h2').inner_text()==feature['name']
            if feature['way']==527044114:
                assert page.locator('#open').get_attribute('href').startswith('../dist/index.html#v3/44,1,')
            if feature['way']==527044116:
                assert feature['name']=='克伦科教楼' and feature['picture']=='36'
                assert '学生活动中心' in page.locator('#note').inner_text()
                assert page.locator('#meta').inner_text().startswith('模型组 37 ·')
                assert page.locator('#open').get_attribute('href').startswith('../dist/index.html#v3/36,1,')
            assert page.evaluate('''i=>{
                const p=paths[i],r=p.getBoundingClientRect(),v=svg.getBoundingClientRect()
                return p.classList.contains('active') && r.width>1 && r.height>1 &&
                 r.x>=v.x && r.y>=v.y && r.right<=v.right+.1 && r.bottom<=v.bottom+.1 &&
                 el('#open').hash.startsWith('#v3/') && el('#source').href.endsWith('/'+rows[i].way) &&
                 el('#preview').naturalWidth>0 && document.documentElement.scrollWidth<=innerWidth
            }''',i)
        page.locator('#next').click()
        assert page.evaluate('current')==0
        page.locator('#prev').click()
        assert page.evaluate('current')==31
        page.keyboard.press('ArrowLeft')
        assert page.evaluate('current')==30
        page.locator('#trace').click()
        assert not page.locator('#outlines').is_visible()
        page.locator('#trace').click()
        entries.nth(27).click()
        page.evaluate('window.scrollTo(0,0)')
        if w==1440:
            page.evaluate("el('#preview').decode()")
            page.mouse.move(0,0)
            page.screenshot(path=ROOT/'work'/'inventory-wide.png')
            page.screenshot(path=ROOT/'previews'/'buildings.jpg',full_page=True,quality=94)
            page.locator('polygon').nth(7).click()
            assert page.evaluate('current')==7
            entries.nth(27).click()
        page.locator('#zoom').click()
        assert page.evaluate("Number(svg.getAttribute('viewBox').split(' ')[2])===480")
        page.evaluate('window.scrollTo(0,0)')
        if w in (1440,390):
            page.screenshot(path=ROOT/'work'/f'inventory-{w}.png')
        page.locator('#zoom').click()
        print(w,h,'all rings, navigation, image decode and zoom ok')
    page.locator('#open').click()
    page.wait_for_url('**/dist/index.html#v3/14,*',timeout=9000)
    page.wait_for_function('!!g && !flat && loc===14')
    assert not errors,errors
    b.close()
