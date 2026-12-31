"""Check the user-facing README bookmarks and the portable license panel."""
import re
from playwright.sync_api import sync_playwright
from common import ROOT,browser,listen

base = (ROOT/'dist/index.html').as_uri()
source = (ROOT/'README.md').read_text('utf8')
links = re.findall(r'\[!\[[^\]]+\]\([^)]+\)\]\(https://nu0txer.github.io/stjz/(#v3/[^)]*)?\)',source)
assert len(links) == 9 and links[0] == ''
with sync_playwright() as pw:
    b = browser(pw)
    t = b.new_page(offline=True,reduced_motion='reduce')
    errors = listen(t)
    t.set_default_timeout(6000)
    t.goto(base)
    t.wait_for_function("!!g && !flat")
    for fragment in links[1:]:
        expected = list(map(float,fragment[4:].split(',')))
        t.goto(base+fragment)
        t.wait_for_function("""v=>!travel && loc===v[0] && mode===v[1] &&
          fields.every((key,i)=>Math.abs(o[key]-v[i+2])<.00001)""",arg=expected)
    for w,h in [(1440,900),(390,844),(320,568)]:
        t.set_viewport_size({'width':w,'height':h})
        t.locator('#help').click()
        panel = t.locator('#licenses')
        if not panel.evaluate('e=>e.open'):
            panel.locator(':scope > summary').click()
        assert panel.locator('[href="mailto:3851388433@qq.com"]').is_visible()
        for i,filename in enumerate(['LICENSE','LICENSES/CC-BY-NC-SA-4.0.txt']):
            text = panel.locator('details').nth(i)
            text.locator('summary').click()
            assert text.locator('pre').text_content() == (ROOT/filename).read_text('utf8')
            assert t.locator('#info').evaluate('e=>e.scrollWidth<=e.clientWidth+1')
            text.locator('summary').click()
        t.keyboard.press('Escape')
        assert not t.locator('#info').is_visible()
    assert not errors,errors
    b.close()
print('9 README views, both license texts and the contact link passed offline at three widths')
