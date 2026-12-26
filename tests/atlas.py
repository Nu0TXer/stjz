"""Exercise the static location index and its links, including file:// mode."""
from playwright.sync_api import sync_playwright
from common import ROOT, browser, listen

with sync_playwright() as pw:
    engine=browser(pw)
    tab=engine.new_page(offline=True)
    errors=listen(tab)
    tab.goto((ROOT/'previews'/'locations.html').as_uri())
    for w,h in ((1440,900),(900,760),(390,844),(320,568)):
        tab.set_viewport_size({'width':w,'height':h})
        assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        sites=tab.locator('nav button')
        assert sites.count()==tab.locator('figure button').count()==37
        for i in range(sites.count()):
            sites.nth(i).click()
            tab.evaluate("el('#view').decode()")
            assert tab.locator('figure button').nth(i).get_attribute('aria-pressed')=='true'
            assert tab.locator('h2').inner_text()==sites.nth(i).get_attribute('title')
            assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        print(w,h,'all index entries, posters and widths passed')
        if w in (1440,390):
            tab.evaluate('window.scrollTo(0,0)')
            tab.screenshot(path=ROOT/'work'/f'atlas-{w}.png')
    tab.set_viewport_size({'width':1440,'height':900})
    for i,b in enumerate(tab.locator('figure button').all()):
        b.click(timeout=1700)
        assert tab.locator('nav button').nth(i).get_attribute('aria-pressed')=='true'
        assert tab.locator('#open').get_attribute('href').startswith('../dist/index.html#v3/')
        assert tab.evaluate('''()=>{
            const [i,t,x,y,z,a,e,w,h]=el('#open').hash.slice(4).split(',').map(Number)
            return i>=0 && i<35 && t===1 && Math.abs(x)<=98 && Math.abs(z)<=88 &&
                   Math.abs(y)<=32 && Math.abs(a)<200 && e>=.11 && e<=1.571 &&
                   w>=3.25 && w<=231 && h>=2 && h<=200
        }''')
    tab.locator('#open').click()
    tab.wait_for_url('**/dist/index.html#v3/14,*',timeout=9000)
    tab.wait_for_function('!!g && !flat && loc===14')
    assert not errors,errors
    engine.close()
    print('37 hotspot targets and offline West view link passed.')
