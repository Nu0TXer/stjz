// Check the render set and the before/after catalogue without a browser.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const src=fs.readFileSync('src/renderer.js','utf8')
const {scenes}=vm.runInNewContext(src+'\nModelViewer')
const cameras=JSON.parse(fs.readFileSync('previews/cameras.json','utf8'))
assert.equal(JSON.stringify(cameras),JSON.stringify(scenes),'Run tests/capture.py again')
const image=f=>{
 const b=fs.readFileSync('previews/'+f)
 assert.equal(b.toString('ascii',8,12),'WEBP')
 assert(b.length>5000)
}
const gallery=fs.readFileSync('previews/compare/index.html','utf8')
const ids=Array.from(gallery.matchAll(/\['(\d\d)','/g),m=>m[1])
assert.equal(new Set(ids).size,11)
for(const id of ids){
 for(const sign of ['before','after'])image('compare/'+sign+'-'+id+'.webp')
}
for(let i=0;i<scenes.length;i++){
 const name=String(i).padStart(2,'0')+'.webp'
 image(name);image('fallback/'+name)
}
for(let i=0;i<4;i++)image('light-'+i+'.webp')
console.log('16 view pairs, 4 light studies, 11 comparison pairs checked.')
