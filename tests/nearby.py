"""Exercise the in-scene switchers on the standalone HTML, with and without WebGL."""
import base64
import re
from playwright.sync_api import sync_playwright
from common import ROOT,browser,listen

url = (ROOT/'dist/index.html').as_uri()
with sync_playwright() as pw:
    for disabled in (False,True):
        app = browser(pw,disable=disabled)
        page = app.new_page(offline=True,reduced_motion='reduce')
        errors = listen(page)
        page.goto(url)
        page.wait_for_function("flat||!!g")
        assert page.evaluate('flat')==disabled
        for w,h in [(1440,900),(390,844),(320,568),(844,390),(900,600)]:
            page.set_viewport_size(dict(width=w,height=h))
            page.wait_for_timeout(120)
            for parent,detail in [(16,39),(16,40),(2,41),(17,42),(30,43),(14,45),(14,44)]:
                page.evaluate("i=>go(i)",parent)
                group = page.locator('#levels')
                assert group.is_visible()
                index = 2 if detail in (40,44) else 1
                if parent==14:
                    assert group.locator('button:visible').all_text_contents()==['西校区','临湖楼','绍唐楼']
                group.locator('button:visible').nth(index).click(timeout=3500)
                assert page.evaluate("""k=>{
                    const rect=el('levels').getBoundingClientRect()
                    const clear=['tools','time','notice','zoom'].every(id=>{
                        const r=el(id).getBoundingClientRect()
                        return rect.left>=r.right||rect.right<=r.left||rect.top>=r.bottom||rect.bottom<=r.top
                    })
                    return clear && rect.left>=0 && rect.right<=innerWidth && loc===k &&
                      el('levels').querySelectorAll('[aria-pressed=true]').length===1
                }""",detail),(disabled,w,h,detail)
                if disabled:
                    page.evaluate("el('flat').decode()")
                    assert page.evaluate("el('flat').src===images[loc]")
                elif detail in (44,45):
                    assert page.evaluate("""k=>{
                        const key=shareCode()
                        history.replaceState(null,'',key)
                        go(0)
                        const restored=readView()
                        sync();draw()
                        return restored && loc===k && o.id===scenes[k].id &&
                          shareCode()===key && !g.gl.getError()
                    }""",detail)
                elif detail==42:
                    if w==1440:
                        # The rock inscription shares the parent terrace mesh.
                        # A tap on it must not reset the detail view.
                        bookmark=page.evaluate('shareCode()')
                        page.mouse.click(w*.36,h*.49)
                        page.wait_for_function('!queued')
                        assert page.evaluate('shareCode()')==bookmark, 'tapping the name left the pond'
                    before=page.evaluate('o.w')
                    page.locator('#plus').click()
                    page.wait_for_function('!queued')
                    assert page.evaluate('o.w')<before, 'zoom in must not jump away from the pond'
                    assert page.evaluate("""()=>{
                        const key=shareCode()
                        history.replaceState(null,'',key)
                        go(0)
                        const restored=readView()
                        sync();draw()
                        return restored && loc===42 && shareCode()===key && !g.gl.getError()
                    }""")
                elif detail<42:
                    page.mouse.move(w*.46,h*.5)
                    page.mouse.down()
                    page.mouse.move(w*.54,h*.52,steps=3)
                    page.mouse.up()
                    assert page.evaluate("""k=>o.id===scenes[k].id && loc===k &&
                         Math.abs(o.x-scenes[k].x)+Math.abs(o.z-scenes[k].z)>.005""",detail)
                    code = page.evaluate("shareCode()")
                    page.evaluate("key=>{location.hash=key}",code)
                    page.wait_for_function("key=>shareCode()===key",arg=code)
                    assert page.evaluate("o.id===scenes[loc].id && !g.gl.getError()")
                if parent==14:
                    group.locator('button:visible').nth(3-index).click(timeout=3500)
                    assert page.evaluate('loc')==(44 if detail==45 else 45)
                    if disabled:
                        page.evaluate("el('flat').decode()")
                        assert page.evaluate("el('flat').src===images[loc]")
                group.locator('button:visible').first.click(timeout=3500)
                assert page.evaluate("k=>loc===k&&o.id===scenes[k].id",parent)
            print(w,h,'posters' if disabled else 'WebGL','passed',flush=True)
        if not disabled:
            # Exercise the actual offline links alongside both photo studies.
            # Recreate the five illustrations from their bookmark parameters.
            page.set_viewport_size(dict(width=1440,height=900))
            for doc,index,files in [('室内场馆',40,('deck-axis','deck-stage')),
                                    ('观海平台近景',42,('pond-tree','pond-edge','pond-name'))]:
                text=(ROOT/'docs'/f'{doc}.md').read_text(encoding='utf8')
                for name in files:
                    match=re.search(rf'{name}\.webp\)\]\(\.\./dist/index\.html(#v3/[^)]+)\)',text)
                    assert match,name
                    page.goto(url+match[1])
                    page.wait_for_function("""key=>loc===key[0] && o.id===scenes[loc].id &&
                        fields.every((k,i)=>Math.abs(o[k]-key[i+2])<.000005)""",
                        arg=[float(n) for n in match[1][4:].split(',')])
                    assert page.evaluate("loc") == index
                    data=page.evaluate("""()=>{
                        g.draw(o,1440,900,mode)
                        return land.toDataURL('image/webp',.9).split(',')[1]
                    }""")
                    assert not page.evaluate("g.gl.getError()")
                    (ROOT/'previews'/f'{name}.webp').write_bytes(base64.b64decode(data))
            print('Five local detail links restored and rendered')
        assert not errors,errors
        app.close()
