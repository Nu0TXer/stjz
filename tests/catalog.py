"""Check the offline comparison slider and assemble previews from QA captures."""
import json
import shutil

from playwright.sync_api import sync_playwright
from common import ROOT, browser, listen

out = ROOT/'work'/'qa'
preview = ROOT/'previews'
tour=json.loads((out/'tour.json').read_text('utf8'))
assert len(tour['route'])==34 and tour['route'][-1]==0 and not tour['errors']
with sync_playwright() as p:
    b=browser(p)
    tab=b.new_page(offline=True,viewport={'width':390,'height':844})
    errors=listen(tab)
    for folder,count in [('compare',32),('access',10)]:
        tab.goto((preview/folder/'index.html').as_uri())
        choices=tab.locator('nav button')
        assert choices.count()==count
        for button in choices.all():
            button.click()
            tab.evaluate('Promise.all([...document.images].map(img=>img.decode()))')
            assert tab.evaluate('Array.from(document.images).every(i=>i.naturalWidth===1120 && i.naturalHeight===700)')
            assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        slider=tab.locator('input[type=range]')
        slider.press('End')
        assert slider.input_value()=='100'
        slider.press('Home')
        assert slider.input_value()=='0'
        assert not errors,errors
    cells=''.join(f'<img src="stop{i:02}.jpg">' for i in range(len(tour['route'])))
    cells+='<img src="../../previews/10.webp">'
    sheet=out/'tour.html'
    sheet.write_text('<style>body{display:grid;grid-template-columns:repeat(5,480px);'
                     'background:#153632;gap:4px;margin:0}img{width:480px;height:300px}</style>'+cells,'utf8')
    tab.set_viewport_size({'width':2416,'height':2124})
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
print('42 comparison pairs decoded, mobile slider and tour sheet checked.')
