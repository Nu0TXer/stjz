// Check the render set and the before/after catalogue without a browser.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const src=fs.readFileSync('src/renderer.js','utf8')
const {scenes,route,tags}=vm.runInNewContext(src+'\nModelViewer')
assert.ok(scenes.length>=46)
assert.equal(scenes[6].name,'仲和堂')
assert.equal(scenes[34].name,'仲和堂前坡道')
assert.equal(scenes[35].name,'硕洞')
assert.equal(scenes[36].name,'克伦科教楼')
for(const [index,name,id] of [
 [37,'饶园',38],[38,'翘苑',39],[39,'游泳馆',40],[40,'体艺馆二楼',41],
 [41,'学术报告厅',42],[42,'梦之谷',-6],[43,'日晷',-7],
 [44,'绍唐楼',19],[45,'西区临湖楼',-8]
]){
 assert.equal(scenes[index].name,name)
 assert.equal(scenes[index].id,id)
 assert.equal(tags.some(([k])=>k===index),index<=38)
 assert.ok(!route.includes(index))
}
assert.equal(new Set(route).size,36)
assert.equal(route.length,36)
assert.equal(route.at(-1),0)
assert.ok(route.every(i=>i!==10 && scenes[i]))
assert.ok(tags.every(([i])=>scenes[i].id>0))
assert.equal(new Set(scenes.map(s=>s.id)).size,scenes.length)
const cameras=JSON.parse(fs.readFileSync('previews/cameras.json','utf8'))
assert.equal(JSON.stringify(cameras),JSON.stringify(scenes),'Run tests/capture.py again')
const image=f=>{
 const b=fs.readFileSync('previews/'+f)
 assert.equal(b.toString('ascii',8,12),'WEBP',f)
 assert(b.length>5000,f)
 return b
}
const courtNotes=fs.readFileSync('docs/公告栏与单双杠.md','utf8')
const closeUps=Array.from(courtNotes.matchAll(/previews\/exercise\/(\d{2})\.webp\)\]\(\.\.\/dist\/index\.html#v3\/([^)]*)\)/g))
assert.equal(closeUps.length,13,'Close-up gallery links')
for(const [i,[,id,hash]] of closeUps.entries()){
 assert.equal(id,String(i+1).padStart(2,'0'))
 const fields=hash.split(',').map(Number)
 assert.equal(fields.length,9)
 assert.ok(fields.every(Number.isFinite))
 image('exercise/'+id+'.webp')
}
for(const side of ['court','lane','hill','door'])image('exercise/third-'+side+'.webp')
const {catalogue,rewrite,fullGallery,cover}=require('../src/readme_images.cjs')
const source=fs.readFileSync('README.md','utf8')
const items=catalogue(source)
const collection=fullGallery()
const screenshots=collection.map(item=>item.file)
assert.equal(screenshots.length,60)
assert.ok(items.length>=9)
assert.equal(items[0].file,cover)
assert.ok(!source.includes('\x60\x60\x60') && !source.includes('修订对照'))
for(const link of ['LICENSE','LICENSES/CC-BY-NC-SA-4.0.txt','mailto:3851388433@qq.com','docs/开发与维护.md']){
 assert.ok(source.includes(']('+link+')'),link)
}
assert.ok(source===rewrite(source,items,false),'Refresh screenshot URLs with node src/readme_images.cjs --update')
assert.ok(source.includes('](https://nu0txer.github.io/stjz/previews/)'))
// Test the relative paths in the offline archive and their matching camera links.
const offline=rewrite(source,items,true)
const readme=fs.readFileSync('docs/校园图集.md','utf8').replaceAll('](../previews/','](previews/')
for(const item of items){
 const link=source.split(']('+item.src+')](')[1]?.split(')')[0]
 assert.ok(link && link.startsWith('https://nu0txer.github.io/stjz/'),item.file)
 if(item.file===cover)assert.equal(link,'https://nu0txer.github.io/stjz/')
 else assert.ok(readme.includes('('+item.file+')]('+link+')'),item.file+' bookmark')
 assert.ok(offline.includes('('+item.file+')]('+link.replace('https://nu0txer.github.io/stjz/','dist/index.html')+')'))
}
for(const angle of ['third-hill','third-court','08','09']){
 const file='previews/exercise/'+angle+'.webp'
 const link=courtNotes.split('(../'+file+')](')[1]?.split(')')[0]
 assert.ok(link?.startsWith('../dist/index.html#v3/'),file)
 const url=link.replace('../dist/index.html','https://nu0txer.github.io/stjz/')
 assert.ok(screenshots.includes(file) && readme.includes('('+file+')]('+url+')'),file)
}
for(const id of ['33','34','06','07'])assert.ok(screenshots.includes('previews/tour-'+id+'.jpg'))
for(const file of screenshots)assert.ok(fs.statSync(file).size>0,file)
const tracking=fs.readFileSync('previews/track/index.html','utf8')
for(const id of ['05','07','09'])assert.ok(tracking.includes("['"+id+"','"))
for(const folder of ['grade','track','gym']){
 const html=fs.readFileSync('previews/'+folder+'/index.html','utf8')
 const views=JSON.parse(html.split('id="views">')[1].split('</script>')[0])
 for(const [id,[x,y,z,a,e,w,h]] of Object.entries(views)){
  const file='previews/'+folder+'/after-'+id.padStart(2,'0')+'.webp'
  const params=[(x-320)/4.8,y/4.8,(z-185)/4.8,a,e,w,h].map(n=>+n.toFixed(6))
  const url='https://nu0txer.github.io/stjz/#v3/0,1,'+params.join(',')
  if(folder==='gym' && Number(id)>3)continue
  assert.ok(readme.includes(']('+url+')'),folder+' view '+id)
  assert.ok(screenshots.includes(file) && readme.includes('('+file+')]('+url+')'),file)
 }
}
// Every recent gallery link must open its exact camera and section.
for(let id=35;id<scenes.length;id++){
 const view=scenes[id]
 const fields=['x','y','z','a','e','w','h'].map(k=>+view[k].toFixed(6))
 const href='https://nu0txer.github.io/stjz/#v3/'+[id,1,...fields].join(',')
 assert.ok(readme.includes('(previews/'+id+'.webp)]('+href+')'),view.name+' camera bookmark')
}
const gallery=fs.readFileSync('previews/compare/index.html','utf8')
const ids=Array.from(gallery.matchAll(/\['(\d\d)','/g),m=>m[1])
assert.equal(new Set(ids).size,32)
for(const id of ids){
 for(const sign of ['before','after'])image('compare/'+sign+'-'+id+'.webp')
}
const sets={terrain:4,access:10,coast:10,grade:6,track:9,gym:5,hillside:5,west:5,paths:7,links:9,terrace:9,steps:9,approach:9}
for(const [folder,count] of Object.entries(sets)){
 if(folder!=='terrain'){
  const html=fs.readFileSync('previews/'+folder+'/index.html','utf8')
  const numbers=Array.from(html.matchAll(/\['(\d\d)','/g),m=>Number(m[1]))
  assert.deepEqual(numbers,Array.from({length:count},(_,i)=>i+1),folder)
  if(folder==='hillside'){
   assert(html.includes('/commit/7df0934347575e25f184feab147e46326776aee2'))
   const views=JSON.parse(html.split('id="views">')[1].split('</script>')[0])
   for(const index of [9,12])assert.ok(html.includes('../../dist/index.html#v3/'+closeUps[index][2]),'hillside profile')
   for(const [key,index] of [[1,7],[4,8]]){
    const [x,y,z,...rest]=views[key]
    const pose=[(x-320)/4.8,y/4.8,(z-185)/4.8,...rest].map(k=>+k.toFixed(6))
    assert.equal(closeUps[index][2],'0,1,'+pose.join(','))
   }
  }
  if(folder==='approach')assert(html.includes('/commit/e5fa7c8ea6cd6d79bf9ad2c37f0c56103d89ea9c'))
  if(folder==='steps')assert(html.includes('/commit/116ab2b858e575d9278e05125f073b2f7cd86814'))
  if(folder==='terrace')assert(html.includes('/commit/420888f70ea98b0e6d541e744c832b3d34f02875'))
  if(folder==='links')assert(html.includes('/commit/79f7440a9e0e33564dcbff6c98b0d3a69402f616'))
  if(folder==='paths')assert(html.includes('/commit/23dfb7484694499953c3031c9803c015584af601'))
  if(folder==='west')assert(html.includes('/commit/93a6dc8887d9d20dd131c006e66706156224aadf'))
  if(folder==='gym')assert(html.includes('/commit/e3e78c51a08e0c86ac537e60103a0dbf176dc433'))
  if(folder==='track')assert(html.includes('/commit/f650c79c90642e64ecbb6006f4975e29f82b5951'))
  if(folder==='coast')assert(html.includes('/commit/e7e549ccc802b15f480b33d64913a2c660ca647c'))
 }
 for(let i=1;i<=count;i++){
  const suffix='-'+String(i).padStart(2,'0')+'.webp'
  const [before,after]=['before','after'].map(side=>image(folder+'/'+side+suffix))
  assert(!before.equals(after),`Identical comparison images in ${folder}, view ${i}`)
 }
}
for(let i=0;i<scenes.length;i++){
 const name=String(i).padStart(2,'0')+'.webp'
 image(name);image('fallback/'+name)
}
for(let i=0;i<4;i++)image('light-'+i+'.webp')
console.log(`Checked ${scenes.length} view pairs, 13 court and hillside views, 4 light studies, ${ids.length} gallery pairs, ${sets.terrain} terrain pairs, ${sets.access} access pairs, ${sets.coast} coast pairs, ${sets.track} track pairs, ${sets.gym} gym pairs, ${sets.hillside} hillside pairs, ${sets.west} west pairs, ${sets.paths} path pairs, ${sets.links} junction pairs, ${sets.terrace} terrace pairs, ${sets.steps} steps pairs, ${sets.approach} approach pairs and ${sets.grade} grade pairs.`)
