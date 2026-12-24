"""Layout, visibility, object IDs and scene-link round-trips on the static build."""
from playwright.sync_api import sync_playwright
from common import browser,serve,listen

with serve() as url, sync_playwright() as p:
    b=browser(p)
    tab=b.new_page(reduced_motion='reduce')
    errors=listen(tab)
    tab.goto(url)
    tab.wait_for_function('!!g && !flat')
    for w,h in [(320,568),(350,732),(360,740),(375,812),(390,844),(414,896),
                (600,820),(768,1024),(844,390),(1024,768),(1440,900)]:
        tab.set_viewport_size(dict(width=w,height=h))
        tab.wait_for_timeout(140)
        tab.locator('#all').click()
        issues=tab.evaluate("""()=>{
          const time=el('time').getBoundingClientRect(),tools=el('tools').getBoundingClientRect()
          const menu=el('menu'), r=menu.getBoundingClientRect()
          return [time.left<0, time.right>tools.left, tools.right>innerWidth,
            r.left<-.5, r.right>innerWidth+.5, r.top<0, r.bottom>innerHeight,
            menu.scrollWidth>menu.clientWidth+1, [...menu.querySelectorAll('button')].some(v=>v.scrollWidth>v.clientWidth+1)]
        }""")
        print('menu',w,h,issues if any(issues) else 'ok',flush=True)
        assert not any(issues), (w,h,issues)
        tab.locator('#all').click()
    for k in range(30):
        tab.locator('#all').click()
        tab.locator('#menu button',has_text=tab.evaluate('i=>scenes[i].name',k)).click()
        tab.wait_for_function('i=>loc===i&&!travel',arg=k)
        key=tab.evaluate("""()=>{
          const vals=[loc,mode,...['x','y','z','a','e','w','h'].map(k=>o[k].toFixed(5))]
          return '#v3/'+vals.join(',')
        }""")
        assert tab.evaluate("""hash=>{
          history.replaceState(null,'',hash)
          const ok=readView()
          history.replaceState(null,'',location.pathname)
          return ok
        }""",key), k
        if k not in (3,4,11,12,13,14,16,17,18,19,20,22,23,24,26,27,28,29):continue
        ids=tab.evaluate("""()=>{
          const wanted=scenes[loc].id, ids=[]
          for(const [u,v] of [[.5,.5],[.46,.47],[.56,.54],[.52,.61],[.4,.4],[.6,.6]]){
            const id=g.draw(o,land.width,land.height,mode,false,[Math.floor(u*land.width),Math.floor(v*land.height)])
            ids.push(id)
            if(id===wanted)break
          }
          draw()
          return [wanted,...ids]
        }""")
        print('pick',k,ids,flush=True)
        assert ids[0] in ids[1:],(k,ids)
    assert not errors,errors
    b.close()
