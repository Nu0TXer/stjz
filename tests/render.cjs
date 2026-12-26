// Check the render set and the before/after catalogue without a browser.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const src=fs.readFileSync('src/renderer.js','utf8')
const {scenes,route,tags}=vm.runInNewContext(src+'\nModelViewer')
assert.equal(scenes.length,35)
assert.equal(scenes[6].name,'仲和堂')
assert.equal(scenes[34].name,'仲和堂前坡道')
assert.equal(new Set(route).size,34)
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
const readme=fs.readFileSync('README.md','utf8')
const screenshots=Array.from(readme.matchAll(/!\[[^\]]*\]\((previews\/[^)]+)\)/g),m=>m[1])
for(const id of ['33','34','06','07'])assert.ok(screenshots.includes('previews/tour-'+id+'.jpg'))
for(const file of screenshots)assert.ok(fs.statSync(file).size>0,file)
const grade=fs.readFileSync('previews/grade/index.html','utf8')
const views=JSON.parse(grade.split('id="views">')[1].split('</script>')[0])
for(const [id,[x,y,z,a,e,w,h]] of Object.entries(views)){
 const file='previews/grade/after-'+id.padStart(2,'0')+'.webp'
 const params=[(x-320)/4.8,y/4.8,(z-185)/4.8,a,e,w,h].map(n=>+n.toFixed(6))
 assert.ok(screenshots.includes(file) && readme.includes('('+file+')](https://nu0txer.github.io/stjz/#v3/0,1,'+params.join(',')+')'),file)
}
const gallery=fs.readFileSync('previews/compare/index.html','utf8')
const ids=Array.from(gallery.matchAll(/\['(\d\d)','/g),m=>m[1])
assert.equal(new Set(ids).size,32)
for(const id of ids){
 for(const sign of ['before','after'])image('compare/'+sign+'-'+id+'.webp')
}
const sets={terrain:4,access:10,coast:10,grade:2}
for(const [folder,count] of Object.entries(sets)){
 if(folder!=='terrain'){
  const html=fs.readFileSync('previews/'+folder+'/index.html','utf8')
  const numbers=Array.from(html.matchAll(/\['(\d\d)','/g),m=>Number(m[1]))
  assert.deepEqual(numbers,Array.from({length:count},(_,i)=>i+1),folder)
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
console.log(`Checked ${scenes.length} view pairs, 4 light studies, ${ids.length} gallery pairs, ${sets.terrain} terrain pairs, ${sets.access} access pairs, ${sets.coast} coast pairs and ${sets.grade} grade pairs.`)
