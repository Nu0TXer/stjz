"""Reproduce poster views from the actual WebGL renderer. Run build.py again afterwards."""
import base64
import json
from playwright.sync_api import sync_playwright
from common import ROOT, browser, serve, listen

out = ROOT/'previews'
out.mkdir(exist_ok=True)
with serve() as url, sync_playwright() as p:
    b=browser(p)
    tab=b.new_page(viewport={'width':1440,'height':900},reduced_motion='reduce')
    errors=listen(tab)
    tab.goto(url)
    tab.wait_for_function('document.querySelector("#start").hidden',timeout=30000)
    assert not errors,errors
    assert tab.evaluate('!!g && !flat')
    tab.screenshot(path=out/'desktop.png')
    views=tab.evaluate('scenes')
    declared=(ROOT/'src/renderer.js').read_text(encoding='utf8').count("scene('")
    assert len(views)==declared>=46, 'Rebuild the viewer before capturing new cameras'
    (out/'cameras.json').write_text(json.dumps(views,ensure_ascii=False,indent=2),'utf8')
    for k in range(len(views)+4):
        i=k if k<len(views) else 0
        mode=1 if k<len(views) else k-len(views)
        target=out/(f'{k:02}.webp' if k<len(views) else f'light-{mode}.webp')
        data=tab.evaluate("""([i,m])=>{
          g.draw(scenes[i],1440,900,m)
          return land.toDataURL('image/webp',.89).split(',')[1]
        }""",[i,mode])
        target.write_bytes(base64.b64decode(data))
    # Smaller display-only images keep the self-contained HTML light.
    small=out/'fallback'
    small.mkdir(exist_ok=True)
    for i in range(len(views)):
        raw=tab.evaluate('''i=>{g.draw(scenes[i],960,600,1)
          return land.toDataURL('image/webp',.78).split(',')[1]}''',i)
        (small/f'{i:02}.webp').write_bytes(base64.b64decode(raw))
    print(tab.evaluate('g.stats'),errors)
    assert not errors
    tab.close()
    ctx=b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True)
    tab=ctx.new_page()
    errors=listen(tab)
    tab.goto(url)
    tab.wait_for_function('document.querySelector("#start").hidden')
    assert tab.evaluate('!!g && !flat') and not errors,errors
    tab.screenshot(path=out/'mobile.png')
    b.close()
