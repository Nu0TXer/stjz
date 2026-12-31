'use strict'
const el=id=>document.getElementById(id),viewer=ModelViewer,{themes,scenes}=viewer
const land=el('land'),outline=el('outline'),ctx=outline.getContext('2d')
const limit=(v,l,h)=>Math.min(h,Math.max(l,v))
const reduced=matchMedia('(prefers-reduced-motion: reduce)').matches
const low=matchMedia('(pointer:coarse)').matches||innerWidth<750
const fields=['x','y','z','a','e','w','h']
const route=viewer.route
// Long axis of the campus runs diagonally down a portrait screen.
function preset(i){
 return i===0 && innerWidth<.8*innerHeight?{...scenes[0],x:-7,z:11,a:1.29,e:.92,w:117}:scenes[i]
}
let g,o={...preset(0)},loc=0,mode=1,markers=true,overlay=false,move=0,queued=false,tid=0,note=0,flier=0
let rotateDrag=false,freeView=false
let station=-1,playing=false,flat=false,images,travel=false
const msg=(s,time=1900)=>{clearTimeout(note);el('toast').textContent=s;el('toast').hidden=false;note=setTimeout(()=>el('toast').hidden=true,time)}
const paths={
 pool:'M7 13V5a2 2 0 0 1 4 0m3 8V5a2 2 0 0 1 4 0M7 7h7M7 11h7M2 15q2 3 5 0 2 3 5 0 2 3 5 0 2 3 5 0M2 19q2 3 5 0 2 3 5 0 2 3 5 0 2 3 5 0',
 orbit:'M4 9c-1.3.8-2 1.8-2 3 0 3 4.5 5 10 5s10-2 10-5-4.5-5-10-5H8m3-3L8 7l3 3M9 12a3 3 0 1 0 6 0a3 3 0 1 0-6 0',
 morning:'M2 18h20M5 21h14M6 15a6 6 0 0 1 12 0M3 11 1 10m5-4L5 4m16 7 2-1M18 6l1-2M12 4V1',
 sun:'M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l1.5 1.5M18.5 18.5 20 20M4 20l1.5-1.5M18 6l2-2',
 sunset:'M2 17h20M5 21h14M6 17a6 6 0 0 1 12 0M3 11 1 10m5-3L4 5m17 6 2-1M18 7l2-2M12 1v6m-3-3 3 3 3-3',
 moon:'M21 15a9 9 0 1 1-12-12 9 9 0 0 0 12 12Z',
 photo:'M3 7h4l2-3h6l2 3h4q1 0 1 2v9q0 2-2 2H4q-2 0-2-2V9q0-2 1-2M16 13a4 4 0 1 1-8 0 4 4 0 1 1 8 0',
 share:'M8 12a3 3 0 1 1-6 0 3 3 0 1 1 6 0M21 5a3 3 0 1 1-6 0 3 3 0 1 1 6 0M21 19a3 3 0 1 1-6 0 3 3 0 1 1 6 0M8 11l7-5M8 13l7 5',
 help:'M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M9 9a3 3 0 1 1 5 2.2q-2 1-2 3M12 17h.01',
 bust:'M5 21h14M7 18h10v-3l-4-2v-2a4 4 0 1 0-2 0v2l-4 2Z',
 mark:'M12 22S4 14 4 9a8 8 0 1 1 16 0c0 5-8 13-8 13M15 9a3 3 0 1 1-6 0 3 3 0 1 1 6 0',
 home:'M3 10a9 9 0 1 1 1 6M3 4v6h6',
 plus:'M3 12h18M12 3v18',minus:'M3 12h18',
 map:'M3 5l6-2 6 2 6-2v16l-6 2-6-2-6 2zM9 3v16M15 5v16',
 play:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M10 8l6 4-6 4Z',
 pause:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M10 8v8M14 8v8',
 list:'M9 5h12M9 12h12M9 19h12M3 5h1M3 12h1M3 19h1',
 hill:'M1 20L10 5l6 10 2-4 5 9ZM7 10l3 2 2-2M20 5a2 2 0 1 1-4 0 2 2 0 1 1 4 0',
 gate:'M2 20h20M3 20v-6l2-3h7l2 3v6m0-9h8M15 11V8l3-3 3 3v12m-15-5h5',
 book:'M2 5q5-2 10 1 5-3 10-1v14q-5-2-10 1-5-3-10-1ZM12 6v14',
 school:'M3 21h18M5 21V8h14v13M3 8l9-5 9 5M8 12h1m6 0h1M10 21v-5h4v5',
 track:'M8 5h8a7 7 0 0 1 0 14H8A7 7 0 0 1 8 5ZM8 8h8a4 4 0 0 1 0 8H8a4 4 0 0 1 0-8Z',
 prev:'M15 6l-6 6 6 6',next:'M9 6l6 6-6 6',end:'M6 6l12 12M6 18 18 6'
}
const icon=k=>'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="'+paths[k]+'"/></svg>'
function button(id,label,act,symbol,key){
 const b=document.createElement('button')
 b.title=label;b.setAttribute('aria-label',label)
 if(key)b.id=key
 if(symbol)b.innerHTML=icon(symbol)
 if(!key)b.append(label)
 b.onclick=act;el(id).appendChild(b);return b
}
const times=themes.map((t,k)=>button('time',t.name,()=>{mode=k;sync();draw()},['morning','sun','sunset','moon'][k]))
button('tools','保存画面',save,'photo','save')
button('tools','分享视角',share,'share','share')
button('tools','漫游指南',()=>{pause();el('info').showModal()},'help','help')
button('zoom','回到全景',()=>go(0),'home','home')
button('zoom','俯视与旧图对照',()=>go(loc===10?0:10),'map','plan')
button('zoom','地标名称',()=>{markers=!markers;sync();draw()},'mark','marks')
const toggleOrbit=button('zoom','环绕模式',()=>{
 rotateDrag=!rotateDrag
 sync();msg(rotateDrag?'拖动环绕 · 再点一次恢复平移':'拖动平移 · 双指或滚轮缩放',1500)
},'orbit','orbit')
// Some touch browsers omit the compatibility click immediately after a swipe.
// Handle a short touch on the mode switch once, keeping keyboard/mouse click.
let orbitTouch=null
toggleOrbit.addEventListener('touchstart',e=>{
 orbitTouch=e.touches.length===1?e.touches[0]:null
},{passive:true})
toggleOrbit.addEventListener('touchcancel',()=>{orbitTouch=null})
toggleOrbit.addEventListener('touchend',e=>{
 const start=orbitTouch,end=e.changedTouches[0]
 orbitTouch=null
 if(!e.cancelable)return
 e.preventDefault()
 if(start&&start.identifier===end.identifier&&Math.hypot(start.clientX-end.clientX,start.clientY-end.clientY)<10)toggleOrbit.click()
},{passive:false})
button('zoom','放大',()=>{cancel();zoom(.79)},'plus','plus')
button('zoom','缩小',()=>{cancel();zoom(1.2658)},'minus','minus')
const symbols=['hill','gate','book','school','school','track','school','map','track','mark','map','school','school','hill','school','sun','school','sun','school','gate','school','hill','school','school','school','hill','school','school','school','gate','hill','sun','mark','gate','hill','hill','school','bust','bust','pool','track','book','hill','sun','school','school']
// Extra close-ups are free-camera bookmarks, independent of the 36-stop tour.
// Keep them shareable without renumbering legacy links or fallback posters.
const courtViews=[
 ['一教 · 树下公告栏',-21.9,19.89,119,1.66,.22,5.47],
 ['一教 · 排球场下坡',-30.52,18.75,78.37,1,.43,5],
 ['二教 · 高处篮球场',152.8,34,123,-1.13,.35,6.37],
 ['三教 · 二楼平台',315.8,43.65,124.27,-2.78,0.485,5.23],
 ['三教 · 食堂路口',394.7,23.7,119.9,.97,.85,5.6],
 ['操场 · 山路弯道',518.6,4.65,159.6,1.16,.355,6.77],
 ['操场 · 篮球场端',509,4,347,-1.92,.49,7.25],
 ['五一楼到七一广场',181,43,115,-0.36,1.02,45.5],
 ['山路到一二九楼',317,54,71,0.21,0.83,29],
 ['七一楼 · 二楼横路',288.7,53.8,85.1,0.52,0.587,10.95],
 ['球场上方的校训',259,36.4,144,0.134,0.29,13.86],
 ['五一楼 · 门前弯路',100,37,111,-0.49,0.46,9.5],
 ['一二九楼 · 楼前路',327,57.4,74,0.47,0.76,15]
].map(([name,x,y,z,a,e,w])=>{
 const link=document.createElement('a')
 link.textContent=name
 el('courtViews').append(link)
 return {name,link,pose:{x:(x-320)/4.8,y:y/4.8,z:(z-185)/4.8,a,e,w,h:w*.625}}
})
let closeUp=null
function frameName(){return closeUp?.name||scenes[loc].name}
function enterCloseUp(item){
 cancel()
 loc=0;overlay=false;closeUp=item;freeView=true
 o={...item.pose}
 sync();draw()
 el('all').focus({preventScroll:true})
}
for(const item of courtViews)item.link.onclick=e=>{
 if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey||e.button!==0)return
 e.preventDefault();enterCloseUp(item)
}
const choices=[]
for(const k of [0,1,2,4,8,14]){
 const label=({0:'全景',1:'校门',4:'一教'})[k]||scenes[k].name
 choices.push([k,button('locs',label,()=>go(k),symbols[k])])
}
for(const k of [0,1,33,13,19,36,29,2,41,37,34,9,35,3,26,22,23,24,4,11,12,18,31,20,27,28,5,32,6,38,7,8,16,39,40,25,30,43,17,42,14,45,44,21,15,10])
 choices.push([k,button('menu',scenes[k].name,()=>go(k),symbols[k])])
const nearby=[
 [[16,'馆外'],[39,'一楼 · 游泳馆'],[40,'二楼 · 球场']],
 [[2,'图书馆'],[41,'学术报告厅']],
 [[17,'观海平台'],[42,'梦之谷']],
 [[30,'春涛园'],[43,'日晷']],
 [[14,'西校区'],[45,'临湖楼'],[44,'绍唐楼']]
].map(group=>group.map(([k,label])=>[k,button('levels',label,()=>go(k))]))
const pins=viewer.tags.map(([k])=>{const b=button('pins',scenes[k].name,()=>go(k));b.className='pin';return b})
function menu(show=false){
 el('menu').hidden=!show;el('all').setAttribute('aria-expanded',String(show))
}
el('all').innerHTML=icon('list')+'全部机位'
el('all').onclick=()=>{if(playing){pause();draw()}menu(el('menu').hidden)}
el('flat').onclick=()=>menu()
for(const k of ['prev','next','end'])el(k).innerHTML=icon(k)
el('prev').onclick=()=>jump(-1);el('next').onclick=()=>jump(1);el('end').onclick=()=>{cancel();draw()}
el('tour').onclick=()=>{
 if(playing){pause();draw();return}
 if(station<0)station=0
 playing=true;go(route[station],true)
}
function sync(){
 const check=(b,v)=>{b.classList.toggle('sel',v);b.setAttribute('aria-pressed',String(v))}
 times.forEach((b,i)=>check(b,i===mode));choices.forEach(([k,b])=>check(b,k===loc&&!closeUp))
 for(const item of courtViews){
  item.link.href='#v3/0,'+mode+','+fields.map(k=>+item.pose[k].toFixed(6)).join(',')
  item.link.setAttribute('aria-current',String(item===closeUp))
 }
 const group=nearby.find(items=>items.some(([k])=>k===loc))
 el('levels').hidden=!group||station>=0
 for(const items of nearby)for(const [k,b] of items){
  b.hidden=items!==group
  check(b,loc===k)
 }
 document.body.classList.toggle('night',mode===3)
 el('compare').hidden=loc!==10||flat
 el('caption').hidden=(!loc&&!closeUp)||loc===10
 el('caption').textContent=frameName()
 const note=({4:'楼高推定',7:'高差推定',11:'楼高推定',12:'侧翼推定',13:'路径推定',14:'楼间距推定',16:'轮廓推定',17:'雕塑为意绘',18:'立面推定',19:'亭址与树位推定',20:'分界推定',22:'门廊朝向推定',23:'背面推定',24:'屋顶推定',25:'梯段与名称推定',26:'楼翼对应推定',27:'层数推定',28:'层数推定',29:'亭名对应推定',30:'园址推定',31:'入口朝向推定',32:'杆高与间距推定',33:'坡度推定',34:'高差推定',35:'石形与树位推定',36:'原学生活动中心 · 入口朝向推定',37:'饶宗颐坐像 · 塑像为意绘',38:'蔡翘半身像 · 塑像为意绘',39:'体艺馆一楼 · 泳道推绘',40:'左侧舞台 · 右侧两片羽球场',41:'图书馆内 · 座席推绘',42:'石形与植被推绘',43:'日晷形制推定',44:'教师公寓 · 位置推定',45:'K 栋候选 · 楼号待核'})[loc]
 el('credit').textContent='校园艺术示意'+(closeUp?' · 位置与细节推定':note?' · '+note:'')
 el('route').hidden=station<0;el('prev').disabled=station<=0
 el('step').textContent=String(station+1).padStart(2,'0')+' / '+route.length
 el('tour').innerHTML=icon(playing?'pause':'play')+(playing?'暂停导览':station>=0?'继续导览':'上山导览')
 el('marks').hidden=!!closeUp||![0,10,15,21].includes(loc)||overlay
 document.body.classList.toggle('touring',station>=0)
 check(el('orbit'),rotateDrag)
 el('orbit').title=rotateDrag?'切回拖动平移':'切换为拖动环绕'
 check(el('marks'),markers);check(el('plan'),loc===10);check(el('trace'),overlay)
 el('trace').textContent=overlay?'隐藏旧图轮廓':'叠合旧图轮廓'
}

// 2017 map. The control points were read independently of the model footprints.
const oldPlan=[
 [[231,94],[263,86],[273,123],[244,131],[240,122],[235,123]],
 [[307,142],[307,114],[319,110],[321,103],[365,103],[366,94],[381,93],[380,142],[367,143],[367,117],[326,117],[326,142]],
 [[304,151],[346,151],[346,195],[303,195]],
 [[364,158],[389,153],[394,209],[369,211]],
 [[246,230],[264,219],[280,213],[304,209],[326,210],[320,251],[273,262]],
 [[403,160],[446,114],[460,129],[413,175]],
 [[132,158],[213,154],[213,166],[181,166],[181,196],[171,196],[170,171],[144,171],[143,185],[132,185]],
 [[353,320],[346,313],[348,298],[405,241],[442,208],[461,211],[459,223],[369,314]],
 [[130,165],[151,163],[151,112],[164,110],[173,159],[187,160],[180,170],[140,171]]
]
const oval=[]
for(const s of [1,-1])for(let j=0;j<=36;j++){
 const theta=Math.PI*(.5-j/36),x=s*(64+55*Math.cos(theta)),z=s*55*Math.sin(theta)
 oval.push([524+(x+z)*.7071,247+(z-x)*.7071])
}
oldPlan.push(oval)
function plotPlan(cam,ratio){
 ctx.save();ctx.lineJoin='round'
 for(const pts of oldPlan){
  ctx.beginPath()
  pts.forEach(([x,z],i)=>{let p=viewer.project(cam,[(x-320)/4.8,0,(z-185)/4.8]);i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1])})
  ctx.closePath();ctx.fillStyle='rgba(251,142,55,.22)';ctx.fill()
  ctx.lineWidth=3.5*ratio;ctx.strokeStyle='#fff5e2d9';ctx.stroke()
  ctx.lineWidth=1.9*ratio;ctx.strokeStyle='#b73618';ctx.setLineDash([5*ratio,3*ratio]);ctx.stroke();ctx.setLineDash([])
 }
 ctx.restore()
}

el('trace').onclick=()=>{
 cancel();overlay=!overlay;sync();draw()
}
function paintPins(cam,fast){
 const W=innerWidth,H=innerHeight,small=W<750,occupied=[]
 const topClearance=small?(loc===10?146:100):126
 let count=0
 pins.forEach((b,i)=>{
  const [k,p]=viewer.tags[i], [x,y0,d]=viewer.project(cam,p), y=y0-15
  b.hidden=!!(closeUp||fast||!markers||overlay||![0,10,15,21].includes(loc)||x<44||x>W-(small?60:82)||d<.2||y<topClearance||y>H-(small?138:113)||count>=(small?3:loc===10?20:loc===21?7:5)||occupied.some(([u,v])=>Math.abs(u-x)<(small?78:96)&&Math.abs(v-y)<52))
  if(!b.hidden){b.style.left=x+'px';b.style.top=y+'px';occupied.push([x,y]);count++}
 })
}
function draw(fast=false){
 if(flat){el('flat').src=images[loc]||'';return}
 if(!g)return
 const W=innerWidth,H=innerHeight
 const r=fast?Math.min(1,Math.sqrt((low?280000:680000)/(W*H))):Math.min(low?1.6:2.15,Math.max(devicePixelRatio,1.42),Math.sqrt((low?1300000:3300000)/(W*H)))
 g.draw(o,Math.round(W*r),Math.round(H*r),mode,fast)
 outline.hidden=!overlay||fast
 if(!outline.hidden){
  outline.width=land.width;outline.height=land.height
  plotPlan(viewer.camera(o,land.width,land.height),r)
 }
 paintPins(viewer.camera(o,W,H),fast)
}
function request(){
 if(queued||!g)return
 queued=requestAnimationFrame(()=>{queued=0;draw(true);clearTimeout(tid);tid=setTimeout(()=>draw(),140)})
}
function pause(){
 cancelAnimationFrame(move);clearTimeout(flier);clearTimeout(tid);cancelAnimationFrame(queued)
 queued=0;playing=false;travel=false;sync()
}
function cancel(){station=-1;pause();menu()}
function jump(step){
 station=limit(station+step,0,route.length-1)
 go(route[station],true)
}
function go(n,auto=false){
 if(!auto)cancel()
 clearTimeout(flier);cancelAnimationFrame(move);clearTimeout(tid);menu()
 closeUp=null;overlay=false;freeView=false
 if(n===0)rotateDrag=false
 const prev={...o},dest=preset(n),start=performance.now(),dur=(reduced||flat||prev.id>=40||dest.id>=40)?0:auto?3100:1030
 loc=n;travel=true;sync()
 function frame(time){
  let f=dur?limit((time-start)/dur,0,1):1
  o=viewer.flight(prev,dest,fields,f)
  if(f<1){draw(true);move=requestAnimationFrame(frame)}
  else{
   o={...dest};travel=false;sync();draw()
   if(auto&&playing){
    if(station===route.length-1)cancel()
    else flier=setTimeout(()=>jump(1),3100)
   }
  }
 }
 if(dur)move=requestAnimationFrame(frame);else frame(start)
}
// Unproject the gesture into a plane through the current focus. At low
// angles tilt the plane toward the viewer so a swipe near the skyline
// cannot shoot the camera to the edge of the scene.
function offsetAt(px,py){
 const c=viewer.camera(o,innerWidth,innerHeight)
 const u=(px-c.cx)/c.k,v=(py-c.cy)/c.k
 const slope=Math.max(.54,o.e)
 const depth=v/Math.tan(slope)
 const weight=1/limit(1+c.inv*depth,.55,2.4)
 return c.b[0].map((x,i)=>(x*u-c.b[1][i]*v+c.b[2][i]*depth)*weight)
}
function shiftFocus(before,after){
 if(o.id>=40){
  const center=scenes[loc],radius=center.w*.37
  for(const [i,key] of ['x','y','z'].entries()){
   const r=i===0?radius:i===1?.81:radius*.66
   o[key]=limit(o[key]+before[i]-after[i],center[key]-r,center[key]+r)
  }
  return
 }
 o.x=limit(o.x+before[0]-after[0],-194,122)
 o.y=limit(o.y+before[1]-after[1],.7,21)
 o.z=limit(o.z+before[2]-after[2],-145,115)
}
function releasePreset(){
 freeView=true
 if(o.id>=40)return
 if(closeUp||loc!==0&&loc!==10){closeUp=null;loc=0;sync()}
}
function scaleView(f){
 const wide=limit(o.w*f,1.85,o.id>=40?scenes[loc].w*1.75:250)
 o.h*=wide/o.w;o.w=wide
}
function zoom(f,x,y){
 freeView=true
 const fixed=x==null?null:offsetAt(x,y)
 scaleView(f)
 if(fixed)shiftFocus(fixed,offsetAt(x,y))
 request()
}
function pan(x,y,X,Y){
 releasePreset()
 shiftFocus(offsetAt(x,y),offsetAt(X,Y))
 request()
}
function orbit(dx,dy){
 freeView=true
 if(loc===10){loc=0;overlay=false;sync()}
 o.a-=dx*.007;o.e=limit(o.e+dy*.005,.09,1.549)
 request()
}
function pick(x,y){
 if(!g)return
 const px=[Math.floor(x*land.width/innerWidth),land.height-1-Math.floor(y*land.height/innerHeight)]
 const id=g.draw(o,land.width,land.height,mode,false,px)
 const k=scenes.findIndex(s=>s.id===id)
 draw()
 // The rockery and lakeside block each share their parent mesh. Keep their close-ups on tap.
 if((loc===42 && id===scenes[17].id)||(loc===45 && id===scenes[14].id))return
 if(k>0)go(k)
}
const fingers=new Map()
let tap=null
function pair(){
 const [a,b]=[...fingers.values()]
 return [(a.x+b.x)*.5,(a.y+b.y)*.5,Math.max(1,Math.hypot(a.x-b.x,a.y-b.y)),Math.atan2(b.y-a.y,b.x-a.x)]
}
land.oncontextmenu=e=>e.preventDefault()
// Capture pin gestures on the canvas too, so dragging across a label never
// turns into a click or pins the view to that building.
el('pins').onpointerdown=land.onpointerdown=e=>{
 if(fingers.size>=2)return
 const pin=pins.indexOf(e.target.closest('.pin'))
 const dismiss=!el('menu').hidden||station>=0
 cancel();land.setPointerCapture(e.pointerId);fingers.set(e.pointerId,{x:e.clientX,y:e.clientY})
 tap=!dismiss&&fingers.size===1&&e.button===0?[e.clientX,e.clientY,pin]:null
}
land.onpointermove=e=>{
 const last=fingers.get(e.pointerId)
 if(!last)return
 if(tap&&Math.hypot(e.clientX-tap[0],e.clientY-tap[1])<=4)return
 tap=null
 const before=fingers.size===2?pair():null
 fingers.set(e.pointerId,{x:e.clientX,y:e.clientY})
 if(before){
  const after=pair(),anchor=offsetAt(...before)
  releasePreset()
  if(loc!==10&&Math.min(before[2],after[2])>24){
   const turn=after[3]-before[3]
   o.a+=Math.atan2(Math.sin(turn),Math.cos(turn))
  }
  scaleView(before[2]/after[2])
  shiftFocus(anchor,offsetAt(...after))
  request()
 }else if(fingers.size===1){
  if(rotateDrag||e.shiftKey||e.buttons===2)orbit(e.clientX-last.x,e.clientY-last.y)
  else pan(last.x,last.y,e.clientX,e.clientY)
 }
}
land.onpointerup=land.onpointercancel=land.onlostpointercapture=e=>{
 if(!fingers.delete(e.pointerId))return
 if(tap&&e.type==='pointerup'){
  if(tap[2]>=0)go(viewer.tags[tap[2]][0])
  else pick(tap[0],tap[1])
 }
 else if(!fingers.size)request()
 tap=null
}
land.addEventListener('wheel',e=>{e.preventDefault();cancel();zoom(Math.exp(limit(e.deltaY,-170,170)*.00165),e.clientX,e.clientY)},{passive:false})
addEventListener('keydown',e=>{
 if(document.querySelector('dialog[open]')||e.metaKey||e.ctrlKey||e.altKey)return
 if(/^[0-9]$/.test(e.key))go(+e.key)
 else if(e.key.toLowerCase()==='m')go(loc===10?0:10)
 else if(e.key==='Escape'&&!el('menu').hidden)menu()
 else if(e.key==='Home'||e.key==='Escape')go(0)
 else if(e.key===' '&&!flat&&!e.target.closest('button,summary,a')){e.preventDefault();el('tour').click()}
 else if(!flat&&'wasd'.includes(e.key.toLowerCase())&&e.key.length===1){
  e.preventDefault();cancel()
  const [dx,dy]=({w:[0,50],a:[50,0],s:[0,-50],d:[-50,0]})[e.key.toLowerCase()]
  pan(innerWidth/2,innerHeight/2,innerWidth/2+dx,innerHeight/2+dy)
 }
 else if(e.key.startsWith('Arrow')){
  e.preventDefault();cancel()
  if(flat)go((loc+(e.key==='ArrowLeft'?-1:1)+scenes.length)%scenes.length)
  else orbit(({ArrowLeft:13,ArrowRight:-13})[e.key]||0,({ArrowUp:15,ArrowDown:-15})[e.key]||0)
 }else if(e.key==='+'||e.key==='=')el('plus').click()
 else if(e.key==='-')el('minus').click()
})
let pending,wasPortrait=innerWidth<.8*innerHeight
addEventListener('resize',()=>{clearTimeout(pending);pending=setTimeout(()=>{
 const portrait=innerWidth<.8*innerHeight
 if(portrait!==wasPortrait&&loc===0&&!travel&&!location.hash&&!freeView)o={...preset(0)}
 wasPortrait=portrait;draw()
},90)})
addEventListener('visibilitychange',()=>{if(document.hidden&&playing)pause()})
function shareCode(){
 const vals=[loc,mode,...fields.map(f=>+(f==='a'?Math.atan2(Math.sin(o.a),Math.cos(o.a)):o[f]).toFixed(4))]
 return '#v3/'+vals.join(',')
}
function readView(){
 closeUp=null
 if(!/^#v[23]\//.test(location.hash))return false
 const values=location.hash.slice(4).split(',').map(Number)
 const [i,t,x,y,z,a,e,w,h]=values
 if(values.length!==9||!values.every(Number.isFinite)||!scenes[i]||!themes[t]||Math.abs(x)>200||Math.abs(y)>32||Math.abs(z)>160||Math.abs(a)>200||e<.08||e>1.571||w<1.84||w>261||h<.9||h>360)return false
 loc=i;mode=t;o={x,y,z,a,e,w,h,id:scenes[i].id}
 if(i===0)closeUp=courtViews.find(v=>fields.every(k=>Math.abs(v.pose[k]-o[k])<.00011))||null
 return true
}
addEventListener('hashchange',()=>{cancel();overlay=false;if(!readView()){loc=0;o={...preset(0)}}sync();draw()})
const offline=location.protocol==='file:'
function popup(photo,v){
 el('et').textContent=photo?'保存这一景':'分享这个角度'
 el('em').textContent=photo?'长按或右键保存图片。':offline?'把这段视角代码粘贴到同一份 HTML 文件的网址末尾，再按回车。':'复制链接，分享这里的光线和视角。'
 el('photo').hidden=!photo;el('linkbox').hidden=photo;el('copy').hidden=photo
 if(photo)el('photo').src=v
 else el('linkbox').value=v
 el('export').showModal()
 if(!photo)el('linkbox').select()
}
el('copy').onclick=()=>{el('linkbox').select();if(document.execCommand('copy')){el('export').close();msg('已复制')}}
async function share(){
 pause();draw()
 const code=shareCode(),url=location.href.split('#')[0]+code
 if(offline){popup(false,code);return}
 try{await navigator.clipboard.writeText(url);msg('已复制当前视角链接')}catch{popup(false,url)}
}
function save(){
 if(!flat&&!g)return msg('模型正在载入')
 pause()
 let url
 if(flat)url=images[loc]
 else{
  const r=2048/Math.max(innerWidth,innerHeight)
  g.draw(o,Math.round(innerWidth*r),Math.round(innerHeight*r),mode)
  url=land.toDataURL('image/png');draw()
 }
 if(navigator.maxTouchPoints>0)popup(true,url)
 else{
  const a=document.createElement('a');a.href=url;a.download=document.title.split(' · ')[0]+'_'+frameName()+'_'+themes[flat?1:mode].name+(flat?'.webp':'.png');a.click()
  msg('已生成无控件画面')
 }
}
function fallback(){
 closeUp=null;cancel();flat=true;g=null
 document.body.classList.add('off')
 el('flat').hidden=el('notice').hidden=false
 land.hidden=outline.hidden=el('start').hidden=true
 images=JSON.parse(el('fallback').textContent)
 sync();draw()
}
async function boot(){
 readView();sync()
 if(!window.DecompressionStream||!land.getContext('webgl2',{antialias:true,alpha:false})){
  if(!window.DecompressionStream)el('notice').textContent='此浏览器缺少解压支持，正在浏览预渲染图片'
  fallback();return
 }
 const binary=Uint8Array.from(atob(el('data').textContent.trim()),x=>x.charCodeAt(0))
 const model=await new Response(new Blob([binary]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
 el('data').remove()
 g=viewer.create(land,model,low)
 land.addEventListener('webglcontextlost',fallback,{once:true})
 draw()
 el('start').hidden=true
}
boot().catch(e=>{console.error(e);fallback()})

if(!offline&&'serviceWorker' in navigator)
 addEventListener('load',()=>navigator.serviceWorker.register('./sw.js').catch(()=>msg('本次未能缓存，离线时可直接打开下载的 HTML 文件。')))

