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
def touch(page):
    client=page.context.new_cdp_session(page)
    def point(x,y,i=0):
        return dict(x=x,y=y,id=i)
    def send(t,*pts):
        client.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':list(pts)})
    send('touchStart',point(122,375))
    send('touchMove',point(160,397))
    send('touchEnd')
    settle(page)
    prev=state(page)['o']
    send('touchStart',point(90,440),point(248,440,1))
    send('touchMove',point(73,421),point(296,421,1))
    send('touchEnd')
    settle(page)
    now=state(page)['o']
    assert now['w']<prev['w'] and now['x']!=prev['x']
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
    tab.locator('#marks').click()
    assert tab.locator('.pin:visible').count()==0
    if mobile: touch(tab)
    else:
        tab.mouse.move(500,455)
        tab.mouse.down();tab.mouse.move(622,475,steps=7);tab.mouse.up()
        tab.mouse.wheel(0,-95);settle(tab)
        old=state(tab)['o']
        tab.mouse.down(button='right');tab.mouse.move(675,502,steps=3);tab.mouse.up(button='right');settle(tab)
        assert state(tab)['o']['x']!=old['x']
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
    assert tab.locator('#menu button').count()==35
    for k in (6,*range(16,35)):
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
    if mobile:touch(tab)
    else:
        tab.mouse.move(420,362);tab.mouse.down();tab.mouse.move(489,384,steps=3);tab.mouse.up()
    settle(tab)
    assert state(tab)['station']==-1 and not state(tab)['playing']
    tab.locator('#plan').click();settle(tab);tab.locator('#trace').click()
    assert state(tab)['overlay'] and tab.is_visible('#outline')
    tab.screenshot(path=out/(label+'-plan.png'))
    tab.screenshot(path=out/(label+'-plan.jpg'),quality=87)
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
    for i in (6,*range(16,35)):
        tab.locator('#all').click()
        tab.locator('#menu').get_by_role('button',name=tab.evaluate('i=>scenes[i].name',i),exact=True).click()
        tab.wait_for_function("i=>loc===i&&el('flat').src===images[i]&&el('flat').complete&&el('flat').naturalWidth===960",arg=i)
    assert not errors,errors
    print('No WebGL fallback passed')
    stats.update(offlineFile=True,noWebGL=True)
    (out/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),'utf8')
    b.close()

