"""Capture the thirteen court and hillside bookmarks, then exercise them offline at phone width."""
import base64
import re
from playwright.sync_api import sync_playwright
from common import ROOT, browser, listen

images=ROOT/'previews'/'exercise'
images.mkdir(exist_ok=True)
checks=ROOT/'work'/'court-views'
checks.mkdir(exist_ok=True,parents=True)
with sync_playwright() as p:
    b=browser(p)
    t=b.new_page(offline=True,reduced_motion='reduce')
    errors=listen(t)
    uri=(ROOT/'dist'/'index.html').as_uri()
    t.goto(uri)
    t.wait_for_function('!!g && !flat')
    links=t.locator('#courtViews a')
    assert links.count()==13
    notes=(ROOT/'docs'/'公告栏与单双杠.md').read_text('utf8')
    for width,height in [(1440,900),(390,844),(320,568),(844,390)]:
        t.set_viewport_size(dict(width=width,height=height))
        t.locator('#all').click()
        if not t.locator('#courts').evaluate('d=>d.open'):
            t.locator('#courts summary').click()
        t.locator('#menu').evaluate('m=>m.scrollTop=0')
        assert t.evaluate("""()=>[el('menu'),...el('courtViews').children].every(
            n=>n.scrollWidth<=n.clientWidth+1)""")
        t.screenshot(path=checks/f'menu-{width}.jpg')
        for i,a in enumerate(links.all(),1):
            if i>1:
                t.locator('#all').click()
            name=a.inner_text()
            href=a.get_attribute('href')
            assert href.startswith('#v3/0,1,')
            a.click()
            t.wait_for_function("name=>closeUp?.name===name && !travel && !overlay",arg=name)
            assert t.locator('#caption').inner_text()==name
            assert t.locator('#menu').is_hidden()
            if width==1440:
                data=t.evaluate("""()=>{g.draw(o,1120,700,1)
                    return land.toDataURL('image/webp',.91).split(',')[1]}""")
                (images/f'{i:02}.webp').write_bytes(base64.b64decode(data))
                assert f'previews/exercise/{i:02}.webp)](../dist/index.html{href})' in notes, name
                print(i,name,href,flush=True)
            if width==390:
                t.screenshot(path=checks/f'phone-{i}.jpg')
                saved=t.evaluate('shareCode()')
                t.goto(uri+saved)
                t.wait_for_function("name=>closeUp?.name===name",arg=name)
            before=t.evaluate('[o.x,o.z]')
            t.keyboard.press('d')
            t.wait_for_function("p=>!closeUp && Math.hypot(o.x-p[0],o.z-p[1])>.001",arg=before)
        t.locator('#home').click()
        t.wait_for_function('loc===0&&!travel&&!closeUp')
    # Supplementary angles show the entrance, hill walk, two branches,
    # court and sail pool. Read the poses from the actual offline guide.
    for name in ('third-court','third-lane','third-hill','third-door'):
        fragment=re.search(rf'/{name}\.webp\)\]\(\.\./dist/index\.html(#v3/[^)]+)\)',notes)[1]
        pose=list(map(float,fragment[4:].split(',')))[2:]
        t.goto(uri+fragment)
        t.wait_for_function("v=>!travel && fields.every((k,i)=>Math.abs(o[k]-v[i])<.00001)",arg=pose)
        data=t.evaluate("""()=>{g.draw(o,1120,700,1)
            return land.toDataURL('image/webp',.91).split(',')[1]}""")
        (images/f'{name}.webp').write_bytes(base64.b64decode(data))
    # The illustrated walk shares the four stored poses. Catch stale
    # links, swapped views and clipped controls on a small offline screen.
    t.goto((images/'index.html').as_uri())
    for w,h in ((320,568),(390,844),(1280,824)):
        t.set_viewport_size(dict(width=w,height=h))
        for i,name in enumerate(('hill','court','lane','door')):
            t.locator('nav button').nth(i).click()
            t.locator('img').evaluate('el=>el.decode()')
            assert t.locator('img').get_attribute('src')==f'third-{name}.webp'
            link=t.locator('#visit').get_attribute('href')
            assert f'third-{name}.webp)]({link[3:]})' in notes
            assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
            t.locator('.point').last.click()
            assert t.locator('.pin').last.get_attribute('aria-pressed')=='true'
            t.locator('#toggle').click()
            assert not t.locator('.pin').first.is_visible()
            t.locator('#toggle').click()
            t.locator('.pin').first.click()
            assert t.locator('.point').first.get_attribute('aria-pressed')=='true'
            if w!=320:
                t.evaluate('window.scrollTo(0,0)')
                t.screenshot(path=checks/f'walk-{w}-{name}.jpg',full_page=True)
    assert not errors,errors
    # Both profile links should land on their matching close-up in the
    # local file, even when the comparison panel is in its narrow layout.
    for width,height in ((320,568),(1200,830)):
        t.set_viewport_size(dict(width=width,height=height))
        for i,name in enumerate(('七一楼 · 二楼横路','一二九楼 · 楼前路')):
            t.goto((images.parent/'hillside'/'index.html').as_uri()+'#04')
            assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
            if i==0:
                t.locator('.profile').screenshot(path=checks/f'profile-{width}.png')
            t.locator('.profile a').nth(i).click()
            t.wait_for_url(uri+'#v3/**',timeout=6500)
            t.wait_for_function('name=>typeof closeUp!=="undefined" && closeUp?.name===name',arg=name,timeout=8000)
    assert not errors,errors
    print('All 13 bookmarks, 4 viewport sizes, offline links, pan and illustrated walk passed')
    b.close()
