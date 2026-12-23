  function depthPass(g,c,w,h,idxs,buf){
   const v=g.bounds,X=c.b[0],Y=c.b[1],Z=c.b[2],k=c.k
   const xx=X[0]*k,zz=X[2]*k,yx=Y[0]*k,yy=Y[1]*k,yz=Y[2]*k,zx=Z[0],zy=Z[1],zZ=Z[2],cx=c.cx-dot(c.t,X)*k,cy=c.cy-dot(c.t,Y)*k
   const p=g.p
   for(let i=0;i<v.length;i+=3){
    let x=p[i],y=p[i+1],z=p[i+2]
    v[i]=cx+x*xx+z*zz;v[i+1]=cy+x*yx+y*yy+z*yz;v[i+2]=zx*x+zy*y+zZ*z
   }
   const zbuf=buf||new Float32Array(w*h);zbuf.fill(-200)
   for(let j=0;j<v.length;j+=9){
    let x0=v[j],y0=v[j+1],z0=v[j+2],x1=v[j+3],y1=v[j+4],z1=v[j+5],x2=v[j+6],y2=v[j+7],z2=v[j+8]
    if(y0>y1){let x=x1,y=y1,z=z1;x1=x0;y1=y0;z1=z0;x0=x;y0=y;z0=z}
    if(y1>y2){let x=x1,y=y1,z=z1;x1=x2;y1=y2;z1=z2;x2=x;y2=y;z2=z}
    if(y0>y1){let x=x1,y=y1,z=z1;x1=x0;y1=y0;z1=z0;x0=x;y0=y;z0=z}
    const lo=Math.max(0,Math.ceil(y0)),hi=Math.min(h,Math.ceil(y2))
    if(lo>=hi||Math.max(x0,x1,x2)<0||Math.min(x0,x1,x2)>=w)continue
    const dy=y2-y0,dx=x2-x0,dz=z2-z0,s=dx/dy,t=dz/dy
    const det=x1-x0-(y1-y0)*s
    if(Math.abs(det)<1e-7)continue
    const step=((z1-z0)-(y1-y0)*t)/det,id=j/9
    const a=y0==y1?0:(x1-x0)/(y1-y0),b=y1==y2?0:(x2-x1)/(y2-y1)
    for(let y=lo;y<hi;y++){
     const l=x0+(y-y0)*s,r=y<y1?x0+(y-y0)*a:x1+(y-y1)*b
     const left=Math.max(Math.ceil(Math.min(l,r)),0),right=Math.min(w,Math.ceil(Math.max(l,r)))
     let z=z0+t*(y-y0)+(left-l)*step
     for(let i=left+w*y,end=right+w*y;i<end;i++,z+=step)if(z>zbuf[i]){zbuf[i]=z;if(idxs)idxs[i]=id}
    }
   }
   return zbuf
  }
// Offline sky visibility. The GLB stays unmodified and the viewer receives
// one quantised value per vertex. No scene depth buffers survive the build.
const fs=require('node:fs')
const bytes=fs.readFileSync(process.argv[2]),l=bytes.readUInt32LE(12)
const doc=JSON.parse(bytes.subarray(20,20+l))
const n=doc.meshes.reduce((s,m)=>s+doc.accessors[m.primitives[0].attributes.POSITION].count,0)
const p=new Float32Array(3*n),v=new Float32Array(3*n),occlusion=new Float32Array(n)
let count=0
for(const m of doc.meshes){
 const a=doc.accessors[m.primitives[0].attributes.POSITION]
 const data=doc.bufferViews[a.bufferView]
 p.set(new Float32Array(bytes.buffer,bytes.byteOffset+28+l+data.byteOffset,3*a.count),count)
 count+=3*a.count
}
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
const size=1664,map=new Float32Array(size*size)
for(let i=0;i<16;i++){
 const a=i*2.399963,e=Math.asin(.2+.8*(i+.5)/16),s=Math.sin(a),c=Math.cos(a),u=Math.sin(e),w=Math.cos(e)
 const b=[[c,0,-s],[s*u,-w,c*u],[s*w,u,c*w]]
 depthPass({p,bounds:v},{b,k:size/180,cx:size/2,cy:size/2,t:[-5,5,0]},size,size,null,map)
 for(let j=0;j<n;j++){
  const x=Math.round(v[j*3]),y=Math.round(v[j*3+1])
  if(x<0||x>=size||y<0||y>=size)continue
  const dz=map[x+y*size]-v[j*3+2]
  if(dz>.084&&dz<4.8)occlusion[j]+=Math.min(1,1.8/dz)
 }
}
const result=Buffer.alloc(n)
for(let i=0;i<n;i++)result[i]=Math.min(16,Math.round(occlusion[i]))
process.stdout.write(result)
