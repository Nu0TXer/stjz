from common import ROOT,browser,serve,listen
from playwright.sync_api import sync_playwright
import json
from time import monotonic
out=ROOT/'work'/'qa'
out.mkdir(exist_ok=True,parents=True)
with serve() as url,sync_playwright() as p:
    b=browser(p)
    tab=b.new_page(viewport={'width':1280,'height':800})
    errors=listen(tab)
    tab.goto(url)
    tab.wait_for_function('!!g')
    order=tab.evaluate('viewer.route')
    start=monotonic()
    tab.locator('#tour').click()
    for n,loc in enumerate(order):
        tab.wait_for_function('i=>!travel && loc===i',arg=loc,timeout=14500)
        tab.screenshot(path=out/f'stop{n:02}.jpg',quality=78)
        print(n+1,loc,flush=True)
    assert tab.evaluate('station===-1 && !playing && loc===0')
    assert not errors,errors
    (out/'tour.json').write_text(json.dumps(dict(route=order,elapsed=round(monotonic()-start,2),errors=errors)),'utf8')
    b.close()
