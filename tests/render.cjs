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
 assert.equal(b.toString('ascii',8,12),'WEBP')
 assert(b.length>5000)
}
const readme=fs.readFileSync('README.md','utf8')
const screenshots=Array.from(readme.matchAll(/!\[[^\]]*\]\((previews\/[^)]+)\)/g),m=>m[1])
for(const id of ['33','34','06','07'])assert.ok(screenshots.includes('previews/tour-'+id+'.jpg'))
for(const file of screenshots)assert.ok(fs.statSync(file).size>0,file)
const gallery=fs.readFileSync('previews/compare/index.html','utf8')
const ids=Array.from(gallery.matchAll(/\['(\d\d)','/g),m=>m[1])
assert.equal(new Set(ids).size,32)
for(const id of ids){
 for(const sign of ['before','after'])image('compare/'+sign+'-'+id+'.webp')
}
for(const i of [1,2,3,4])for(const side of ['before','after'])image('terrain/'+side+'-0'+i+'.webp')
for(let i=0;i<scenes.length;i++){
 const name=String(i).padStart(2,'0')+'.webp'
 image(name);image('fallback/'+name)
}
for(let i=0;i<4;i++)image('light-'+i+'.webp')
console.log(`${scenes.length} view pairs, 4 light studies, ${ids.length} comparison pairs checked.`)
