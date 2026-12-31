// Sample the real viewer path. Check that the eye never touches scene
// geometry using the conservative lower bound from each triangle's bounds.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const src=fs.readFileSync('src/renderer.js','utf8')
const {flight,camera,route,scenes}=vm.runInNewContext(src+'\nModelViewer')
const file=fs.readFileSync('stjz.glb'),l=file.readUInt32LE(12)
const doc=JSON.parse(file.subarray(20,20+l))
const parts=doc.meshes.map(m=>{
 const a=doc.accessors[m.primitives[0].attributes.POSITION]
 const b=doc.bufferViews[a.bufferView]
 const pos=new Float32Array(file.buffer,file.byteOffset+28+l+b.byteOffset,a.count*3)
 return {name:m.name,a,pos}
})
const fields=['x','y','z','a','e','w','h']
const run=(w,h)=>{
 const home=w<h?{...scenes[0],x:-7,z:11,a:1.29,e:.92,w:117}:scenes[0]
 let prior=home,least=Infinity,nearest='',samples=0
 // Keep the 36-stop tour intact, then traverse all six direct west-campus links.
 for(const k of [...route,14,45,44,14,44,45,14]){
  const end=k===0?home:scenes[k]
  for(let i=0;i<=100;i++){
   const o=flight(prior,end,fields,i/100)
   const cam=camera(o,w,h)
   const eye=cam.t.map((x,j)=>x+cam.b[2][j]/cam.inv)
   assert(eye.every(Number.isFinite)&&eye[1]>0)
   samples++
   const [x,y,z]=eye
   for(const {name,a,pos:p} of parts){
    if(eye.some((t,j)=>t>a.max[j]+2||t<a.min[j]-2))continue
    for(let q=0;q<p.length;q+=9){
     let dy=Math.max(0,y-Math.max(p[q+1],p[q+4],p[q+7]),Math.min(p[q+1],p[q+4],p[q+7])-y)
     if(dy>2)continue
     let dx=Math.max(0,x-Math.max(p[q],p[q+3],p[q+6]),Math.min(p[q],p[q+3],p[q+6])-x)
     if(dx>2)continue
     let dz=Math.max(0,z-Math.max(p[q+2],p[q+5],p[q+8]),Math.min(p[q+2],p[q+5],p[q+8])-z)
     const r=dx*dx+dy*dy+dz*dz
     if(r<least){least=r;nearest=[name,k,i]}
    }
   }
  }
  prior=end
 }
 console.log(w,h,samples,'eye samples, minimum box clearance (capped at 2):',Math.min(2,Math.sqrt(least)),nearest)
 assert(least>.01,'Inspect camera path near '+nearest)
}
run(1440,900);run(390,844)
run(1920,1080);run(844,390)
