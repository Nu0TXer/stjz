"""Exercise real mouse, touch, picking, sharing, tour and document caches."""
import json, time, platform, base64
from playwright.sync_api import sync_playwright
from common import ROOT, browser, serve, listen

out=ROOT/'work'/'qa'
out.mkdir(exist_ok=True,parents=True)
stats={'system':platform.platform(),'runs':[]}
def state(tab):
    return tab.evaluate('({loc,mode,o,station,playing,overlay,flat})')
def settle(tab):
    tab.wait_for_function('!travel&&!queued')
    tab.wait_for_timeout(210)
def loaded(tab):
    tab.wait_for_function("document.querySelector('#start').hidden")
def touch(page,*frames):
    """Dispatch one gesture with stable touch IDs, including intermediate moves."""
    client=page.context.new_cdp_session(page)
    def send(kind,points):
        client.send('Input.dispatchTouchEvent',dict(type=kind,touchPoints=[
            dict(x=x,y=y,id=i+1) for i,(x,y) in enumerate(points)]))
    try:
        send('touchStart',frames[0])
        for frame in frames[1:]:
            send('touchMove',frame)
        send('touchEnd',[])
    finally:
        client.detach()
    settle(page)
    return state(page)['o']

def drag(page,mobile,button='left',shift=False):
    if mobile:
        return touch(page,[(122,375)],[(144,385)],[(166,395)],[(188,405)])
    if shift:page.keyboard.down('Shift')
    try:
        page.mouse.move(500,455)
        page.mouse.down(button=button)
        page.mouse.move(622,493,steps=7)
        page.mouse.up(button=button)
    finally:
        if shift:page.keyboard.up('Shift')
    settle(page)
    return state(page)['o']

def check_pan(before,after):
    for key in ('x','z'):
        assert abs(after[key]-before[key])>.0001, ('pan',key,before,after)
    for key in ('a','e','w','h'):
        assert abs(after[key]-before[key])<.00001, ('pan',key,before,after)

def check_orbit(before,after):
    for key in ('a','e'):
        assert abs(after[key]-before[key])>.001, ('orbit',key,before,after)

def navigation(page,mobile):
    before=state(page)['o']
    panned=drag(page,mobile)
    check_pan(before,panned)
    if mobile:
        # A second swipe continues from the released position.
        again=drag(page,True)
        check_pan(panned,again)
        for k in ('x','z'):
            assert (again[k]-panned[k])*(panned[k]-before[k])>0
        # Translate, pinch and twist independently so one cannot mask another.
        shifted=touch(page,[(90,440),(248,440)],[(106,429),(264,429)])
        assert all(abs(shifted[k]-again[k])>.001 for k in ('x','z'))
        pinched=touch(page,[(90,440),(248,440)],[(59,440),(279,440)])
        assert pinched['w']<shifted['w'] and pinched['h']<shifted['h']
        turned=touch(page,[(90,440),(248,440)],[(98,405),(240,475)])
        assert abs(turned['a']-pinched['a'])>.05
    else:
        page.mouse.wheel(0,-95)
        settle(page)
        zoomed=state(page)['o']
        assert zoomed['w']<panned['w'] and zoomed['h']<panned['h']
        turned=drag(page,False,button='right')
        check_orbit(zoomed,turned)
        shifted=drag(page,False,shift=True)
        check_orbit(turned,shifted)
    # The visible mode switch affects the primary gesture, then restores pan.
    toggle=page.locator('#orbit')
    for orbit in (True,False):
        if mobile:toggle.tap()
        else:toggle.click()
        assert toggle.get_attribute('aria-pressed')==str(orbit).lower()
        before=state(page)['o']
        after=drag(page,mobile)
        if orbit:check_orbit(before,after)
        else:check_pan(before,after)

def exercise(b,url,mobile):
    label='phone' if mobile else 'desktop'
    ctx=b.new_context(viewport={'width':390,'height':844} if mobile else {'width':1440,'height':900},
       device_scale_factor=2 if mobile else 1,is_mobile=mobile,has_touch=mobile,locale='zh-CN')
    tab=ctx.new_page()
    tab.add_init_script('Object.defineProperty(navigator, "clipboard", {value:{writeText:async(value)=>{window.copied=value}}})')
    tab.set_default_timeout(20000)
    log=[];errors=listen(tab)
    ctx.on('request',lambda r: log.append(r.url))
    tab.goto(url)
    loaded(tab)
    assert tab.title()=='海关顶41号 · 汕头市金山中学'
    assert not state(tab)['flat'],errors
    tab.evaluate('navigator.serviceWorker.ready.then(()=>true)')
    tab.wait_for_function('navigator.serviceWorker.controller!==null')
    metrics=tab.evaluate("""()=>{
     const gl=g.gl,d=gl.getExtension('WEBGL_debug_renderer_info')
     const nav=performance.getEntriesByType('navigation')[0]
     return {renderer:d?gl.getParameter(d.UNMASKED_RENDERER_WEBGL):'unknown',initial:{...g.stats},
       bodyBytes:nav.encodedBodySize,transfer:nav.transferSize,screen:[innerWidth,innerHeight,devicePixelRatio],
       error:gl.getError(),canvas:[land.width,land.height]}
    }""")
    assert metrics['error']==0
    print(label,'loaded',metrics,flush=True)
    tab.screenshot(path=out/(label+'.png'))
    assert tab.evaluate("""()=>{
      const time=document.querySelector('#time').getBoundingClientRect()
      const tools=document.querySelector('#tools').getBoundingClientRect()
      return time.left>=0 && time.right<tools.left && tools.right<=innerWidth
        && Math.abs(time.top-tools.top)<=2 && document.querySelector('header').childElementCount===2
    }"""),'The lighting and utility controls should share one row'
    original=state(tab)['o']
    # A swipe beginning on an interactive map pin must move the view without
    # triggering the pin, even if it disappears during a fast frame.
    pin=tab.locator('.pin:visible').first.bounding_box()
    x,y=pin['x']+pin['width']/2,pin['y']+pin['height']/2
    d=1 if x<tab.viewport_size['width']/2 else -1
    if mobile:
        touch(tab,[(x,y)],[(x+25*d,y+13)],[(x+61*d,y+41)])
    else:
        tab.mouse.move(x,y)
        tab.mouse.down()
        tab.mouse.move(x+61*d,y+41,steps=5)
        tab.mouse.up()
        settle(tab)
    assert state(tab)['loc']==0
    check_pan(original,state(tab)['o'])
    tab.keyboard.press('0');settle(tab)
    tab.locator('#marks').click()
    assert tab.locator('.pin:visible').count()==0
    navigation(tab,mobile)
    current=state(tab)['o']
    assert current['a']!=original['a'] and current['w']<original['w']
    tab.locator('#home').click();settle(tab)
    assert state(tab)['o']==original
    # Pick a visible triangle on the running field with the pins hidden.
    pt=tab.evaluate('viewer.project(viewer.camera(o,innerWidth,innerHeight),viewer.vec(523,4,247)).slice(0,2)')
    print('pick',pt,flush=True)
    if mobile:tab.touchscreen.tap(*pt)
    else:tab.mouse.click(*pt)
    settle(tab)
    assert state(tab)['loc']==8,state(tab)
    # A picked scene must not constrain subsequent motion to the building.
    focused=state(tab)['o']
    check_pan(focused,drag(tab,mobile))
    assert state(tab)['loc']==0, 'Dragging should release the picked scene'
    tab.keyboard.press('0');settle(tab)
    assert state(tab)['loc']==0 and state(tab)['o']==original
    count=tab.evaluate('scenes.length')
    assert tab.locator('#menu button').count()==count>=46
    for k in (6,*range(16,count)):
        name=tab.evaluate('i=>scenes[i].name',k)
        tab.locator('#all').click()
        assert tab.evaluate("el('menu').scrollWidth<=el('menu').clientWidth")
        tab.locator('#menu').get_by_role('button',name=name,exact=True).click()
        settle(tab)
        assert state(tab)['loc']==k and tab.locator('#caption').inner_text()==name
        if k==18:assert '推定' in tab.locator('#credit').inner_text()
    for name in ['第二教学楼','第三教学楼','图书馆']:
        tab.locator('#all').click()
        tab.locator('#menu').get_by_role('button',name=name,exact=True).click()
    settle(tab)
    assert state(tab)['loc']==2
    tab.keyboard.press('0');settle(tab)
    assert state(tab)['loc']==0 and state(tab)['o']==original
    tab.locator('#tour').click();tab.wait_for_timeout(440)
    assert state(tab)['playing']
    tab.locator('#tour').click();a=state(tab);tab.wait_for_timeout(190)
    assert not a['playing'] and a['o']==state(tab)['o']
    tab.locator('#next').click();assert state(tab)['station']==1
    tab.locator('#prev').click();tab.locator('#tour').click()
    tab.wait_for_timeout(320)
    drag(tab,mobile)
    assert state(tab)['station']==-1 and not state(tab)['playing']
    tab.locator('#plan').click();settle(tab);tab.locator('#trace').click()
    assert state(tab)['overlay'] and tab.is_visible('#outline')
    tab.screenshot(path=out/(label+'-plan.png'))
    tab.screenshot(path=out/(label+'-plan.jpg'),quality=87)
    plan=state(tab)['o']
    shifted=drag(tab,mobile)
    check_pan(plan,shifted)
    for visible in (False,True):
        tab.locator('#trace').click();settle(tab)
        now=state(tab)
        assert now['loc']==10 and now['overlay']==visible
        assert tab.is_visible('#outline')==visible
        assert now['o']==shifted, ('overlay reset camera',shifted,now['o'])
    tab.locator('#home').click();settle(tab)
    diffs=set()
    for m in [0,1,3,2]:
        tab.locator('#time button').nth(m).click()
        assert state(tab)['mode']==m
        diffs.add(tab.evaluate("""()=>{draw();return land.toDataURL('image/jpeg',.5).length}"""))
    assert len(diffs)==4
    tab.locator('#plus').click();settle(tab)
    if mobile:
        tab.locator('#save').tap()
        assert tab.locator('#photo').get_attribute('src').startswith('data:image/png')
        tab.locator('#export .close').click()
    else:
        with tab.expect_download() as pending:
            tab.locator('#save').click()
        assert pending.value.suggested_filename.startswith('海关顶41号_')
        pending.value.save_as(out/'photo.png')
        raw=(out/'photo.png').read_bytes()
        assert raw[:4]==b'\x89PNG' and int.from_bytes(raw[16:20],'big')==2048
    # The shared link should also carry an arbitrary panned target.
    check_pan(state(tab)['o'],drag(tab,mobile))
    prior=state(tab)
    tab.locator('#share').click()
    tab.wait_for_function("document.getElementById('export').open||!document.getElementById('toast').hidden")
    if tab.locator('#export').is_visible():
        share=tab.locator('#linkbox').input_value()
        tab.locator('#export .close').click()
    else:
        # The clipboard belongs to the user. Reuse the exact serialized camera instead.
        share=tab.evaluate("window.copied")
    assert share.startswith(url+'#v3/')
    tab.goto(share)
    tab.reload()
    loaded(tab)
    now=state(tab)
    assert now['loc']==prior['loc'] and now['mode']==prior['mode']
    for k in ['x','y','z','a','e','w','h']:assert abs(now['o'][k]-prior['o'][k])<.00012
    ctx.set_offline(True);tab.reload();loaded(tab)
    assert tab.evaluate('!!g && !flat && performance.getEntriesByType("navigation")[0].workerStart>0')
    ctx.set_offline(False)
    tab.locator('#home').click();settle(tab)
    idle=tab.evaluate('g.stats.frames')
    tab.wait_for_timeout(380)
    assert idle==tab.evaluate('g.stats.frames')
    metrics['perf']=tab.evaluate("""async()=>{
     let ticks=[],t0=performance.now()
     for(let i=0;i<62;i++){
      const ts=await new Promise(requestAnimationFrame)
      if(i>=5)ticks.push(ts)
      o.a+=.01;draw(true)
     }
     let elapsed=ticks.at(-1)-ticks[0]
     return {fps:+(1000*(ticks.length-1)/elapsed).toFixed(1),intervals:ticks.length-1,elapsedMs:Math.round(elapsed),
        moving:[land.width,land.height],movingDraws:g.stats.draws,coarse:g.stats.coarse,glError:g.gl.getError()}
    }""")
    print('perf',metrics['perf'],flush=True)
    assert not metrics['perf']['glError']
    assert all(u.startswith(url) or u.startswith('data:') for u in log)
    assert not errors,errors
    metrics['requests']=[u[len(url):] for u in log if u.startswith(url)]
    metrics['errors']=errors
    stats['runs'].append(metrics)
    (out/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),'utf8')
    ctx.close()
with serve() as url,sync_playwright() as p:
    b=browser(p)
    stats['chrome']=b.version
    for mobile in [False,True]: exercise(b,url,mobile)
    ctx=b.new_context(offline=True)
    tab=ctx.new_page();errors=listen(tab)
    tab.goto((ROOT/'dist/index.html').as_uri());loaded(tab)
    assert tab.evaluate('!!g&&!flat') and not errors,errors
    tab.locator('#share').click()
    assert tab.locator('#linkbox').input_value().startswith('#v3/')
    print('file preview and offline code passed')
    b.close()
    b=browser(p,disable=True)
    tab=b.new_page(reduced_motion='reduce')
    errors=listen(tab)
    tab.goto(url);loaded(tab)
    assert state(tab)['flat'] and tab.is_visible('#notice')
    tab.locator('#all').click()
    tab.locator('#menu').get_by_role('button',name='人行天梯',exact=True).click()
    tab.wait_for_function("document.getElementById('flat').naturalWidth>0&&loc===13")
    assert not errors,errors
    tab.screenshot(path=out/'fallback.png')
    count=tab.evaluate('scenes.length')
    assert tab.evaluate('images.length')==count>=46
    for i in (6,*range(16,count)):
        tab.locator('#all').click()
        tab.locator('#menu').get_by_role('button',name=tab.evaluate('i=>scenes[i].name',i),exact=True).click()
        tab.wait_for_function("i=>loc===i&&el('flat').src===images[i]&&el('flat').complete&&el('flat').naturalWidth===960",arg=i)
    assert not errors,errors
    print('No WebGL fallback passed')
    stats.update(offlineFile=True,noWebGL=True)
    (out/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),'utf8')
    b.close()

