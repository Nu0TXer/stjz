"""Layout, visibility, object IDs and scene-link round-trips on the static build."""
import json
from playwright.sync_api import sync_playwright
from common import ROOT,browser,serve,listen

# Read vertex ranges from the actual asset, independently of renderer.js.
with (ROOT/'stjz.glb').open('rb') as model:
    header=model.read(20)
    doc=json.loads(model.read(int.from_bytes(header[12:16],'little')))
ranges={}
cursor=0
for mesh in doc['meshes']:
    count=doc['accessors'][mesh['primitives'][0]['attributes']['POSITION']]['count']
    key=int(mesh['name'][:2])
    if key==21:
        lookout=[cursor,count]
    if key>=40:
        ranges[key]=[cursor,count]
    cursor+=count
assert list(ranges)==[40,41,42]
ranges[0]=[0,ranges[40][0]]

with serve() as url, sync_playwright() as p:
    b=browser(p)
    tab=b.new_page(reduced_motion='reduce')
    errors=listen(tab)
    tab.goto(url)
    tab.wait_for_function('!!g && !flat')
    # The reduced outdoor mesh cannot reference vertices of any cutaway.
    assert tab.evaluate('''limit=>{
      const {gl,stats}=g, indices=new Uint32Array(stats.lod*3)
      gl.getBufferSubData(gl.ELEMENT_ARRAY_BUFFER,0,indices)
      return indices.length>0 && indices.every(i=>i<limit) && gl.getError()===gl.NO_ERROR
    }''',ranges[0][1])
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
    for k in range(tab.evaluate('scenes.length')):
        tab.locator('#all').click()
        tab.locator('#menu').get_by_role('button',name=tab.evaluate('i=>scenes[i].name',k),exact=True).click()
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
        if k in (0,39,40,41,42,44,45):
            # A restored room URL must isolate exactly that group. Switching to
            # an exterior view must immediately restore only the campus mesh.
            draws=tab.evaluate('''()=>{
              const {gl}=g, original=gl.drawArrays, calls=[]
              gl.drawArrays=function(primitive,start,count){
                if(count>3)calls.push([start,count])
                return original.call(this,primitive,start,count)
              }
              try{draw()}finally{delete gl.drawArrays}
              return calls
            }''')
            expected=ranges[k+1 if 39<=k<=41 else 0]
            if k==42:
                # One draw of the terrace mesh into the reflection map,
                # then draw the normal outside pass. No interior is visible.
                assert draws==[lookout,ranges[0]],draws
            else:
                assert draws and all(row==expected for row in draws),(k,draws,expected)
            assert tab.evaluate('g.gl.getError()===0'),k
        if k not in (2,3,4,11,12,13,14,16,17,18,19,20,22,23,24,25,26,27,28,29,30,31,32,35,36,37,38,39,40,41,44,45):continue
        ids=tab.evaluate("""()=>{
          const wanted=scenes[loc===45?14:loc].id, ids=[]
          const targets=[[.5,.5],[.46,.47],[.56,.54],[.52,.61],[.4,.4],[.6,.6]]
          if(loc===32){
            // The poles are thinner than the distance between screen probes.
            const cam=viewer.camera(o,land.width,land.height)
            const [x,y]=viewer.project(cam,viewer.vec(345.34,39.5,169.8))
            targets.unshift([x/land.width,1-y/land.height])
          }
          for(const [u,v] of targets){
            const id=g.draw(o,land.width,land.height,mode,false,[Math.floor(u*land.width),Math.floor(v*land.height)])
            ids.push(id)
            if(id===wanted){
              // Inspect a real pixel. The staff building can be picked from
              // free view; the lakeside dorm shares group 14 with the campus.
              if(loc===44||loc===45){
                if(loc===44)releasePreset()
                pick((Math.floor(u*land.width)+.5)*innerWidth/land.width,
                     (land.height-Math.floor(v*land.height)-.5)*innerHeight/land.height)
              }
              break
            }
          }
          draw()
          return [wanted,...ids]
        }""")
        print('pick',k,ids,flush=True)
        assert ids[0] in ids[1:],(k,ids)
        if k in (44,45):
            assert tab.evaluate('loc')==k,('west building pick',k)
    # Keep the new views usable on a narrow portrait display.
    tab.set_viewport_size({'width':390,'height':844})
    for k, name, field in [(25, '百步梯', '梯段与名称推定'), (30, '春涛园', '园址推定'),
                           (31, '书锐天象厅', '入口朝向推定'), (32, '旗杆', '杆高与间距推定'),
                           (33, '校门侧坡', '坡度推定'), (34, '仲和堂前坡道', '高差推定'),
                           (35, '硕洞', '石形与树位推定'), (36, '克伦科教楼', '原学生活动中心 · 入口朝向推定'),
                           (37, '饶园', '塑像为意绘'), (38, '翘苑', '塑像为意绘'),
                           (39, '游泳馆', '泳道推绘'), (40, '体艺馆二楼', '左侧舞台'),
                           (41, '学术报告厅', '座席推绘'), (42, '梦之谷', '石形与植被推绘'),
                           (43, '日晷', '形制推定'), (44, '绍唐楼', '教师公寓 · 位置推定'),
                           (45, '西区临湖楼', 'K 栋候选 · 楼号待核')]:
        tab.locator('#all').click()
        tab.locator('#menu').get_by_role('button',name=name,exact=True).click()
        tab.wait_for_function('i=>loc===i&&!travel&&!queued',arg=k)
        assert tab.locator('#caption').inner_text() == name
        assert field in tab.locator('#credit').text_content()
        if k in (25,30,31,32,35,36,37,38,39,40,41):
            assert tab.evaluate('''()=>{
                const [x,y]=viewer.project(viewer.camera(o,land.width,land.height),
                    loc===32?viewer.vec(345.34,39.5,169.8):[o.x,o.y,o.z])
                return g.draw(o,land.width,land.height,mode,false,
                  [Math.floor(x),land.height-1-Math.floor(y)]) === scenes[loc].id
            }'''), k
        tab.evaluate('draw()')
        tab.screenshot(path=ROOT/'work'/f'portrait-{k}.png')
    assert not errors,errors
    b.close()
