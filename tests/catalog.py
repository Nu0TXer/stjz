"""Check the offline comparison slider and assemble previews from QA captures."""
import json
import shutil

from playwright.sync_api import sync_playwright
from common import ROOT, browser, listen

out = ROOT/'work'/'qa'
preview = ROOT/'previews'
tour=json.loads((out/'tour.json').read_text('utf8'))
assert len(tour['route'])==36 and tour['route'][-1]==0 and not tour['errors']
with sync_playwright() as p:
    b=browser(p)
    tab=b.new_page(offline=True,viewport={'width':390,'height':844})
    errors=listen(tab)
    start_links=[]
    series=[('compare',32),('access',10),('coast',10),('track',9),('gym',5),('hillside',5),('west',5),('paths',7),('links',9),('terrace',9),('steps',9),('approach',9)]
    for folder,count in series:
        tab.goto((preview/folder/'index.html').as_uri())
        choices=tab.locator('nav button')
        assert choices.count()==count
        for idx,button in enumerate(choices.all(),1):
            button.click()
            if folder in ('access','coast','track','gym','hillside','west','paths','links','terrace','steps','approach'):
                assert tab.url.endswith(f'#{idx:02}'), (folder,idx,tab.url)
                assert tab.locator('h2').inner_text()==button.inner_text()
                if folder in ('coast','track','gym','hillside','west','paths','links','terrace','steps','approach'):
                    start_links.append(tab.locator('#explore').evaluate('a=>a.href'))
                for side,selector in [('before','#left'),('after','#right')]:
                    assert tab.locator(selector).get_attribute('src')==f'{side}-{idx:02}.webp'
            tab.evaluate('Promise.all([...document.images].map(img=>img.decode()))')
            assert tab.evaluate('Array.from(document.images).every(i=>i.naturalWidth===1120 && i.naturalHeight===700)')
            assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        slider=tab.locator('input[type=range]')
        slider.press('End')
        assert slider.input_value()=='100'
        slider.press('Home')
        assert slider.input_value()=='0'
        if folder in ('track','gym','hillside','west','paths','links','terrace','steps','approach'):
            for w,h in ((320,568),(390,844),(1440,900)):
                tab.set_viewport_size({'width':w,'height':h})
                assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
                tab.locator('#next').click()
                assert tab.url.endswith('#01')
                for key in (100,50,0):
                    tab.locator(f'[data-split="{key}"]').click()
                    assert slider.input_value()==str(key)
                tab.locator('#prev').click()
                assert tab.url.endswith(f'#{count:02}')
        if folder=='track':
            tab.goto((preview/'track'/'index.html').as_uri()+'#06')
            tab.wait_for_function("document.querySelector('h2').textContent==='转角平台'")
            assert tab.locator('#right').get_attribute('src')=='after-06.webp'
        assert not errors,errors
    # The five walk studies are paired directly inside the field notes.
    pairs=[preview/'terraces'/f'{side}-{i:02}.webp' for i in range(1,6)
           for side in ('before','after')]
    tab.goto((preview/'compare'/'index.html').as_uri())
    assert tab.evaluate("""urls => Promise.all(urls.map(async url => {
        const image=new Image()
        image.src=url
        await image.decode()
        return image.naturalWidth===1120 && image.naturalHeight===700
    })).then(values=>values.every(Boolean))""", [file.as_uri() for file in pairs])
    assert all(a.read_bytes()!=b.read_bytes() for a,b in zip(pairs[::2],pairs[1::2]))
    grade_count=6
    tab.goto((preview/'grade'/'index.html').as_uri())
    for w,h in ((1440,900),(320,568),(390,844)):
        tab.set_viewport_size({'width':w,'height':h})
        assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        cards=tab.locator('main article')
        assert cards.count()==grade_count
        for i,card in enumerate(cards.all(),1):
            for side in ['after','before']:
                image=card.locator('img')
                assert image.get_attribute('src')==f'{side}-{i:02}.webp'
                image.evaluate('el=>el.decode()')
                assert image.evaluate('el=>el.naturalWidth===1120 && el.naturalHeight===700')
                card.locator('button').click()
            if w==390:
                start_links.append(card.locator('a').evaluate('a=>a.href'))
    # The comparison images also act as bookmarks into the free camera.
    assert len(set(start_links))==sum(n for name,n in series if name not in ('compare','access'))+grade_count
    for link in start_links:
        tab.goto(link)
        tab.wait_for_function('!!g && !flat && loc===0')
        expect=[float(x) for x in link.split('#v3/')[1].split(',')[2:]]
        tab.wait_for_function('v=>fields.every((k,i)=>Math.abs(o[k]-v[i])<.00001)',arg=expect)
        tab.keyboard.press('d')
        assert tab.evaluate('v=>Math.hypot(o.x-v[0],o.z-v[2])>.001 && !travel',expect)
    assert not errors,errors
    print(f'{len(start_links)} offline free camera bookmarks opened and panned.')
    # Close-ups in the field notes must decode and open offline at the
    # documented position, including the custom camera for the mural.
    notes=(ROOT/'docs'/'校门与东区.md').read_text('utf8')
    views=notes.split('](../dist/index.html#v3/')[1:]
    assert len(views)==2
    for view in views:
        code=view.split(')',1)[0]
        preset,lighting,*pose=map(float,code.split(','))
        tab.goto((ROOT/'dist/index.html').as_uri()+'#v3/'+code)
        tab.wait_for_function('v=>!!g&&!flat&&loc===v[0]&&!travel&&fields.every((k,i)=>Math.abs(o[k]-v[i+1])<.00001)',
                              arg=[preset,*pose],timeout=4500)
    assert tab.evaluate("""async url=>{
        const im = new Image()
        im.src = url
        await im.decode()
        return im.naturalWidth===1120 && im.naturalHeight===700
    }""",(preview/'court-mural.webp').as_uri())
    assert not errors,errors
    cells=''.join(f'<img src="stop{i:02}.jpg">' for i in range(len(tour['route'])))
    sheet=out/'tour.html'
    sheet.write_text('<style>body{display:grid;grid-template-columns:repeat(6,480px);'
                     'background:#153632;gap:4px;margin:0}img{width:480px;height:300px}</style>'+cells,'utf8')
    tab.set_viewport_size({'width':2900,'height':1820})
    tab.goto(sheet.as_uri())
    tab.evaluate('Promise.all([...document.images].map(img=>img.decode()))')
    tab.screenshot(path=preview/'tour.jpg',quality=89)
    assert not errors,errors
    b.close()
for src,dst in [('desktop-plan.jpg','plan.jpg'),('phone-plan.jpg','mobile-plan.jpg'),
                ('fallback.png','fallback.png')]:
    shutil.copyfile(out/src,preview/dst)
# README uses the actual tour captions. Locate stops by camera ID, not play order.
for scene in (33,34,6,7):
    stop=tour['route'].index(scene)
    shutil.copyfile(out/f'stop{stop:02}.jpg',preview/f'tour-{scene:02}.jpg')
for name in ('stats.json','tour.json'):
    shutil.copyfile(out/name,ROOT/'docs'/name)
print(f'{len(pairs)//2+grade_count+sum(n for _,n in series)} comparison pairs decoded, mobile slider and tour sheet checked.')
