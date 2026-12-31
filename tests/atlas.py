"""Exercise the static location index and its links, including file:// mode."""
import json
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
        assert sites.count()==tab.locator('figure button').count()==40
        for i in range(sites.count()):
            sites.nth(i).click()
            tab.evaluate("el('#view').decode()")
            assert tab.locator('figure button').nth(i).get_attribute('aria-pressed')=='true'
            assert tab.locator('h2').inner_text()==sites.nth(i).get_attribute('title')
            assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        for name,number in [('日月之歌',9),('硕洞',35),('饶园',37),('翘苑',38),('克伦科教楼',36)]:
            tab.locator(f'figure button[title="{name}"]').click(timeout=1700)
            assert tab.locator('#view').get_attribute('src')==f'{number:02}.webp'
            assert tab.locator('#open').get_attribute('href').startswith(f'../dist/index.html#v3/{number},1,')
            if number in (37,38):
                assert tab.locator('#ref').is_hidden() and not tab.locator('#ref').get_attribute('href')
                assert ('饶宗颐' if number==37 else '蔡翘') in tab.locator('aside p').inner_text()
            if name=='硕洞':
                assert tab.locator('#ref').is_hidden() and not tab.locator('#ref').get_attribute('href')
                assert '碩洞' in tab.locator('aside p').inner_text()
                assert '拱门' not in tab.locator('aside p').inner_text()
        assert '学生活动中心' in tab.locator('aside p').inner_text()
        assert '白边拱门' in tab.locator('aside p').inner_text()
        assert tab.locator('#ref').get_attribute('href').endswith('/way/527044116')
        sites.last.click()
        tab.evaluate("el('#view').decode()")
        print(w,h,'all index entries, posters and widths passed')
        if w in (1440,390):
            tab.evaluate('window.scrollTo(0,0)')
            tab.screenshot(path=ROOT/'work'/f'atlas-{w}.png')
    tab.set_viewport_size({'width':1440,'height':900})
    presets=json.loads((ROOT/'previews'/'cameras.json').read_text('utf8'))
    assert presets[44]['name']=='绍唐楼'
    for i,b in enumerate(tab.locator('figure button').all()):
        b.click(timeout=1700)
        assert tab.locator('nav button').nth(i).get_attribute('aria-pressed')=='true'
        assert tab.locator('#open').get_attribute('href').startswith('../dist/index.html#v3/')
        assert tab.evaluate('''count=>{
            const [i,t,x,y,z,a,e,w,h]=el('#open').hash.slice(4).split(',').map(Number)
            return Number.isInteger(i) && i>=0 && i<count && t===1 && Math.abs(x)<=98 && Math.abs(z)<=88 &&
                   Math.abs(y)<=32 && Math.abs(a)<200 && e>=.11 && e<=1.571 &&
                   w>=3.25 && w<=231 && h>=2 && h<=200
        }''',len(presets))
    tab.locator('#open').click()
    tab.wait_for_url('**/dist/index.html#v3/14,*',timeout=9000)
    tab.wait_for_function('!!g && !flat && loc===14')
    assert not errors,errors
    engine.close()
    print('40 hotspot targets and offline West view link passed.')
