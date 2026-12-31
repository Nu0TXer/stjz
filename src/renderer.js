// Map coordinates are a tracing frame, not metres. The azimuth starts at +Z.
const ModelViewer=(()=>{
 const themes=[
  {name:'清晨',a:-1.38,e:.45,sky:[.63,.812,.89],air:[1,.903,.754],light:[1.19,1.03,.84],fill:[.58,.71,.81]},
  {name:'午后',a:-.86,e:.91,sky:[.416,.739,.903],air:[.94,.967,.917],light:[1.105,1.057,.961],fill:[.58,.724,.794]},
  {name:'黄昏',a:1.18,e:.33,sky:[.655,.643,.76],air:[1,.749,.543],light:[1.32,.88,.53],fill:[.59,.51,.647]},
  {name:'入夜',a:.62,e:.75,sky:[.039,.091,.181],air:[.174,.306,.428],light:[.34,.47,.61],fill:[.128,.202,.313]}
 ]
 const vec=(x,y,z)=>[(x-320)/4.8,y/4.8,(z-185)/4.8]
 const scene=(name,id,x,y,z,a,e,w,h)=>({name,id,x:(x-320)/4.8,y:y/4.8,z:(z-185)/4.8,a,e,w,h})
 const scenes=[
  scene('校园全景',0,276,22,241,-.122,.544,160,94),
  scene('正门',12,325,11.4,283,-.157,.158,11.6,7.1),
  scene('图书馆',8,298,31.2,232,.91,.344,17.2,10.75),
  scene('七一楼',4,250,54.8,105,-1.385,.28,19,11.8),
  scene('第一教学楼',3,-5,30.7,124,-2.928,.594,28.24,17.65),
  scene('篮球场',6,323,29,172,-.19,.867,20,15),
  scene('仲和堂',5,379,32,187,-.68,.397,20,14),
  scene('景观天桥',7,432,14,207,.115,.59,31,18),
  scene('运动场',2,512,15,235,.89,.56,66,40),
  scene('日月之歌',9,214.5,27,181.5,1.51,.27,10,6.25),
  scene('俯视对照',-1,292,16,261,0,1.5707963,165,122),
  scene('第二教学楼',10,180,33,166,.34,.514,21.19,13.24375),
  scene('第三教学楼',11,352,39.5,140,.025,.259,21,14),
  scene('人行天梯',18,229,10,270,.025,.206,7.44,4.97),
  scene('西校区',14,90,23,448,.91,.56,42,26),
  scene('山海远眺',-2,288,29,220,-.18,.32,161,86),
  scene('体艺馆',20,9,26.6,70,-.16,.29,15.8,9.875),
  scene('观海平台',21,74.83,36.88,104.71,.975,.166,6.46,4.0375),
  scene('实验楼',22,86,29,180,.36,.47,18,11),
  scene('守素亭',23,193,28.92,230.95,1.773,.256,8.74,5.4625),
  scene('食堂组团',24,430,31,128,1.32,.34,33,18),
  scene('临湾鸟瞰',-3,249,32,244,.74,.45,160,93),
  scene('五一楼',25,104,39,106,-.705,.41,8.58,5.4),
  scene('一二九楼',26,329,65,61,.95,.585,17,11),
  scene('九三楼',27,186,24,274,1.57,.24,10,6.8),
  scene('百步梯',33,70.8,24.7,146.7,-1.81,.92,12.1,9.3),
  scene('国英楼',30,169,48.8,126,1.714,.352,13.55,8.65),
  scene('东区宿舍',28,178,56,57,-.52,.68,41,25),
  scene('北侧宿舍',29,-68,30,168,-.83,.657,31,18),
  scene('昭清亭',31,401,45.42,32,-1.03,.59,6.3,4.2),
  scene('春涛园',32,82,31.65,130,1.33,.48,5.14,3.45),
  scene('书锐天象厅',34,84.8,24.1,157.76,1.6,.61,6.75,4.8),
  scene('旗杆',35,345.34,36.2,169.8,1.16,.44,7.85,5.64),
  scene('校门侧坡',-4,316.4,11.6,280,-.29,.756,15.4,11.1),
  scene('仲和堂前坡道',-5,330,24,224,.275,.646,32,22),
  scene('硕洞',36,215,27.56,190.4,1.83,.184,6.32,3.95),
  scene('克伦科教楼',37,177,35.25,224.3,2.614,.243,11.01,6.88125),
  scene('饶园',38,325.8,21.37,218,.562,.249,3.255,2.034375),
  scene('翘苑',39,374.74,26.71,223,-2.608,.231,3.255,2.034375),
  scene('游泳馆',40,12,16.96,59,.121,.84,15.82,9.8875),
  scene('体艺馆二楼',41,12,20.21,59,-.066,.714,16.64,10.4),
  scene('学术报告厅',42,286.3,32.53,206.4,3.37,.591,7.38,4.6125),
  scene('梦之谷',-6,74.58,37.31,112.24,1.41,.4,3.42,2.1375),
  scene('日晷',-7,84,30.65,128.88,1.22,.31,3.75,2.34375),
  scene('绍唐楼',19,116.5,29.8,280.8,2.78,0.338,18.3,11.4375),
  scene('西区临湖楼',-8,46,23.3,472,0.85,0.625,22.8,14.25)
 ]
 const tags=[
  [1,320,16,280],[4,6,55,155],[8,518,5,249],[14,46,50,462],[12,352,63,129],
  [17,75,44,102],[16,12,40,59],[20,426,42,146],[18,86,46,180],[19,196,39.3,232],
  [3,258,65.8,110],[2,285,51,231],[11,173,53,159],[6,380,38,197],[13,229,19,270],
  [7,429,22,206],[5,325,31,172],[9,214,30,173],[22,104,49,106],[23,332,79,57],
  [24,186,33,274],[26,168,62.8,126],[27,180,73,62],[28,-68,46,168],[29,401,55,32],
  [25,66,27,148],[30,82,36,130],[31,84,34.4,157.76],[32,345,47,170],
  [35,217,32,190],[36,168,52,230],[37,326,25,218],[38,376,30,223]
 ].map(([i,...v])=>[i,vec(...v)])
 const basis=(a,e)=>{
  const s=Math.sin(a),c=Math.cos(a),u=Math.sin(e),v=Math.cos(e)
  return [[c,0,-s],[-s*u,v,-c*u],[s*v,u,c*v]]
 }
 const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
 function camera(o,w,h){
  const tall=w/h<.8, span=Math.max(o.w*h/w,o.h)
  const height=span*(tall?1.08:1.04)
  // Orthographic at the tracing angle. Smoothly open the lens on descent.
  // A tall display changes framing without moving the eye behind hills or other buildings.
  const inv=Math.min(1,(Math.PI/2-o.e)*3)*.47/Math.max(Math.min(height,1.04*Math.max(o.h,o.w*.625)),o.w*.63)
  return {b:basis(o.a,o.e),t:[o.x,o.y,o.z],inv:Math.max(0,inv),k:h/height,cx:w*.5,cy:h*(tall?.475:.51)}
 }
 function project(c,p){
  let v=p.map((x,i)=>x-c.t[i]),d=1-dot(c.b[2],v)*c.inv
  return [c.cx+dot(c.b[0],v)*c.k/d,c.cy-dot(c.b[1],v)*c.k/d,d]
 }
 const vs=`#version 300 es
 layout(location=0) in vec3 p;
 layout(location=1) in vec4 color;
 uniform vec3 origin;
 uniform vec4 shadowRegion;
 uniform mat3 view,light;
 uniform vec4 lens;
 uniform float inv;
 uniform int pass;
 out vec3 P,C,S;
 flat out int group;
 void main(){
  P=p;C=color.rgb;group=int(round(255.*color.w));
  S=vec3((p-shadowRegion.xyz)*light)*vec3(.0108,.0108,-.0047)*shadowRegion.w;
  if(pass==1){gl_Position=vec4(S,1.);return;}
  // Pass 3 mirrors just the lookout garden about the pond plane.
  vec3 pos=p;
  if(pass==3)pos.y=2.*(34.36/4.8)-p.y;
  vec3 v=(pos-origin)*view;
  float k=1.-inv*v.z;
  gl_Position=vec4(v.xy*lens.xy+lens.zw*k,-v.z*.00225,k);
 }`
 const fs=`#version 300 es
 precision highp float;
 precision highp int; precision highp sampler2DShadow;
 uniform vec3 origin,air,sun,ambient;
 uniform mat3 view,light;
 uniform float px,inv;
 uniform int mode,pass;
 uniform sampler2DShadow tex;
 uniform sampler2D pondMap;
 uniform vec2 pondPx;
 in vec3 P,C,S;
 flat in int group;
 out vec4 frag;
 float noise(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711,.005837))));}
 void main(){
  if(pass==2){frag=vec4(float(group)/255.,0.,0.,1.);return;}
  vec3 N=normalize(cross(dFdx(P),dFdy(P)));
  float lambert=max(0.,dot(N,light[2]));
  float shadow=1.;
  vec3 t=S*.5+.5;
  if(max(abs(S.x),abs(S.y))<.997 && lambert>.003){
   t.z-=px*(.52+.96*(1.-lambert));
   vec2 d=px*vec2(.82,.37);
   shadow=.25*(texture(tex,t+vec3(d,0))+texture(tex,t-vec3(d,0))+texture(tex,t+vec3(-d.y,d.x,0))+texture(tex,t+vec3(d.y,-d.x,0)));
  }
  shadow=mix(shadow,1.,smoothstep(.84,.996,max(abs(S.x),abs(S.y))));
  float ao=.86+.14*N.y-.056*N.x+.035*N.z;
  vec3 col=C*(ambient*ao+(sun-ambient*.81)*pow(lambert,.68)*shadow);
  // Pale shaded facades receive diffuse bounce from the court and sky.
  if(group==3 || group==10 || group==11 || group==22 || (group>=24 && group<=32))
   col+=C*ambient*.205*smoothstep(.42,.9,C.r)*(1.-lambert*shadow)*(1.-abs(N.y));
  float grain=noise(gl_FragCoord.xy)-.5;
  if(group==21 && distance(P.xz,vec2(-50.9131,-15.3233))<1.46){
   // The reflecting surface is separate from the leaves and emergent rock.
   if(pondPx.x>0. && abs(P.y-34.36/4.8)<.00045 && N.y>.96){
    vec2 q=P.xz*36.;
    float wave=sin(3.*q.x+cos(2.*q.y))*sin(q.y+sin(q.x));
    vec2 uv=gl_FragCoord.xy*pondPx+vec2(.0017,.0034)*vec2(wave,sin(q.x-4.*q.y));
    vec3 reflected=texture(pondMap,uv).rgb;
    vec3 ray=normalize(view[2]+inv*(origin-P));
    float fresnel=.26+.48*pow(1.-clamp(ray.y,0.,1.),2.);
    col=mix(C*vec3(.47,.58,.7)*sun,reflected,fresnel)+wave*.016*sun;
   }else if(P.y>36./4.8 && C.g>C.r+.06 && C.g>C.b+.08){
    // Diffuse skylight through the leaves above the rock face.
    col+=C*ambient*vec3(.46,.38,.19)*(1.-lambert*shadow);
   }else if(P.y>34.41/4.8 && C.r>C.b+.028 && C.g<C.r+.02){
    // Soft reflected light and thin mineral bands on the shaded crags.
    float strata=sin(115.*P.y+P.x*31.+3.1*sin(P.z*36.)+sin(P.x*62.));
    float detail=1.-smoothstep(.002,.014,fwidth(P.y)+fwidth(P.z));
    col+=C*ambient*vec3(1.22,1.,.76)*(.23+detail*(.024*strata+.09*grain));
   }
  }
  if(group==38 || group==39){
   // Local bounce on pale marble and gilt inscriptions under the palms.
   if(C.r>.85 && C.g>.63 && C.b<.43)col=max(col,C*sun*.95);
   else if(C.r>.52){
    col+=C*ambient*vec3(.37,.23,.15)*(1.-lambert*shadow);
    col=mix(col,vec3(dot(col,vec3(.28,.56,.16))),.18);
    col*=.925+.041*(noise(floor((P.xy+P.z*.44)*211.))-.5);
   }else if(group==39 && C.r>C.g*1.54 && C.g>C.b){
    float grain=sin(P.z*528.+sin(P.x*8.5)*2.+P.y*324.);
    col*=1.+.036*grain;
   }
  }
  if(group==13 || group==15 || group==1 || group==18 || group==12 || group==21 || group==33 || group==36){
   float green=smoothstep(.025,.17,C.g-C.r);
   col*=mix(vec3(1.),vec3(.91,.98,1.015),green);
   vec2 v=P.xz+P.y*vec2(.64,-.78);
   float fine=1.-smoothstep(.015,.11,length(fwidth(v)));
   float leaves=noise(floor(v*32.))-.5;
   float crowns=sin(P.x*5.7+sin(P.z*6.))*cos(P.z*4.+P.y*5.);
   col+=green*sun*(.017*crowns+.035*leaves*fine+.015*sin(P.x*1.7+sin(P.z))*cos(P.z*2.));
   col+=green*.038*sun*(1.-lambert)*max(0.,N.y+.18);
  }
  if((group==21 || group==10 || group==30 || group==35 || group==36) && C.r>C.g*2.5){
   col=max(col,C*sun*.8);
  }
  if(group==1 || group==16){
   if(C.b>C.r+.14 && C.g>C.r+.12 && N.y>.8){
    float spec=noise(floor(P.xz*vec2(1.85,13.)));
    col+=sun*.116*smoothstep(.964,1.,spec);
   }
  }
  if(abs(N.y)<.21 && C.b>C.r+.1 && C.r<.49 && group!=1 && group!=13 && group!=15 && group!=18){
   col=mix(col,air,.09);
   if(mode==3&&noise(floor(vec2(P.x+P.z,P.y)*vec2(1.55,1.)))>.32)col=vec3(1.,.808,.483);
  }
  if(group==9 && P.y>4.93 && C.b>C.r*.94){
   // Sky, tree line and stone apron reflected on the curved metal surface.
   vec3 p=P*4.8+vec3(320.,0.,185.);
   vec3 d=p-vec3(216.384,26.86,169.933);
   if(length(d)>3.3)d=p-vec3(212.255,25.74,176.655);
   if(abs(length(d)-3.2)<.09 || abs(length(d)-2.12)<.06){
    vec3 normal=normalize(d);
    vec3 ray=reflect(-view[2],normal);
    float ridge=.07+.025*sin(ray.x*15.)+.025*cos(ray.z*25.);
    vec3 horizon=mix(vec3(.26,.295,.295),vec3(.34,.39,.39),smoothstep(-.5,.05,ray.y));
    horizon-=vec3(.085)*smoothstep(-.33,-.11,ray.y);
    vec3 sky=mix(vec3(.88,.944,.998),vec3(.43,.51,.58),smoothstep(.03,1.,ray.y));
    col=sun*mix(horizon,sky,smoothstep(ridge-.045,ridge+.045,ray.y));
    col+=sun*pow(max(0.,dot(normal,normalize(view[2]+light[2]))),72.)*.68;
   }
  }
  if(group==12 && abs(P.z-21.36)<.24 && abs(P.x+.70)<1.60 && C.r>.64 && C.g>.45 && C.b<.52 && P.y>1.47)
   col=max(col,vec3(.93,.751,.392)*sun);
  if(group==13 && mode==3 && C.r>.92 && C.b<.69)col=vec3(1.,.83,.49);
  if(group>=40){
   // Diffuse room lighting stays on while sunlight follows the time of day.
   vec3 fill=mode==3?vec3(.61,.56,.48):vec3(.72,.74,.74);
   col=C*(fill*(.86+.14*N.y-.075*N.x)+sun*(.12+.39*lambert)*shadow);
   if(group==40 && C.b>C.r+.27 && C.g>C.r+.16 && N.y>.97){
    vec2 v=vec2(P.x*.976+P.z*.218,P.z*.976-P.x*.218);
    float ripple=sin(v.x*79.+sin(v.y*39.))*sin(v.y*59.+2.*sin(v.x*23.));
    float wave=sin(v.y*24.+.68*sin(v.x*14.));
    col+=vec3(.13,.29,.29)*(.19*ripple+.09*wave+.54*smoothstep(.82,1.,ripple));
   }
   frag=vec4(col+grain*.012,1.);return;
  }
  float r=length(P.xz);
  float depth=dot(origin-P,view[2]);
  float haze=.13*smoothstep(-15.,78.,depth)+.79*smoothstep(60.,180.,r);
  haze+=.08*smoothstep(130.,240.,r);
  if(group==16){
   haze=min(haze,P.y>0.?.50:.65);
   vec2 wp=vec2(P.x+P.z,P.y)*vec2(1.7,1.35);
   if(mode!=3 && P.y>0. && abs(N.y)<.2){
    float near=1.-smoothstep(.22,1.1,fwidth(wp.y));
    col*=1.-.17*near*step(.36,fract(wp.y))*step(.23,fract(wp.x));
   }
   if(mode==3 && abs(N.y)<.2 && fract(wp.x)<.48 && fract(wp.y)<.4 && noise(floor(wp))>.48)
    col=vec3(1.,.83,.51);
  }
  if(mode==0)haze*=1.14;
  if(mode==3)haze*=.82;
  col=mix(col,air,min(.99,haze));
  frag=vec4(col+grain*.013,1.);
 }`
 const bgVert=`#version 300 es
 out vec2 uv;
 void main(){uv=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(uv*2.-1.,.99,1.);}`
 const mirrorFrag=`#version 300 es
 precision highp float;
 in vec3 P,C;
 uniform vec3 sun;
 out vec4 frag;
 void main(){
  if(P.y<=34.37/4.8)discard;
  frag=vec4(C*sun*.90,1.);
 }`
 const bgFrag=`#version 300 es
 precision highp float;
 in vec2 uv;
 uniform vec3 sky,air;
 uniform float elev;
 uniform int section;
 out vec4 frag;
 void main(){
  float f=smoothstep(.22,.92,uv.y-elev*.75);
  vec3 c=mix(air,sky,f);
  float n=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711,.005837))));
  if(section>0){
   vec2 p=uv-vec2(.49,.48);
   c=mix(vec3(.69,.794,.75),vec3(.992,.962,.859),.95-.72*length(p+vec2(.13,-.23)));
   c*=mix(vec3(1.),air,.39);
   c*=1.-.285*exp(-dot(p*p,vec2(11.,20.)));
  }
  frag=vec4(c+(n-.5)*.009,1.);
 }`
 function geometry(buf){
  const len=new DataView(buf).getUint32(12,true)
  const doc=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,20,len)))
  const n=doc.meshes.reduce((t,m)=>t+doc.accessors[m.primitives[0].attributes.POSITION].count,0)
  const pos=new Float32Array(n*3),color=new Uint8Array(n*4),index=[]
  const shade=new Uint8Array(buf,new DataView(buf).getUint32(8,true));const rgb=Array.from({length:256},(_,i)=>Math.round(255*(i<1?0:1.055*Math.pow(i/255,1/2.4)-.055)))
  const attr=(i,T)=>{const d=doc.bufferViews[doc.accessors[i].bufferView];return new T(buf,len+28+d.byteOffset,d.byteLength/T.BYTES_PER_ELEMENT)}
  // Interior groups form a contiguous tail of the GLB. Isolate each
  // section with one array range, including its separate shadow pass.
  const rooms=new Map()
  let k=0,outside=n,lookout=null
  for(const mesh of doc.meshes){
   const id=parseInt(mesh.name,10),a=mesh.primitives[0].attributes,p=attr(a.POSITION,Float32Array),c=attr(a.COLOR_0,Uint8Array)
   if(id===21)lookout=[k,p.length/3]
   if(id>=40){
    outside=Math.min(k,outside)
    rooms.set(id,[k,p.length/3])
   }else if(outside!==n)throw Error('Place sections after exterior meshes')
   pos.set(p,k*3)
   for(let i=0;i<p.length;i+=9,k+=3){
    const j=i/3*4
    for(let l=4*k;l<4*k+12;l+=4){
     const ao=id>=40?1:1-.017*(shade[l/4]||0);color[l]=rgb[c[j]]*ao;color[l+1]=rgb[c[j+1]]*ao;color[l+2]=rgb[c[j+2]]*ao;color[l+3]=id
    }
    const ax=p[i+3]-p[i],ay=p[i+4]-p[i+1],az=p[i+5]-p[i+2]
    const bx=p[i+6]-p[i],by=p[i+7]-p[i+1],bz=p[i+8]-p[i+2]
    const area2=(ay*bz-az*by)**2+(az*bx-ax*bz)**2+(ax*by-ay*bx)**2
    if(id<40 && (area2>.00044 || id===2 || id===6 || id===7 || id===18 || id===21 || id>=32)) index.push(k,k+1,k+2)
   }
  }
  return {pos,color,index:new Uint32Array(index),n,outside,rooms,lookout}
 }
 function create(canvas,buf,low){
  const gl=canvas.getContext('webgl2',{antialias:true,alpha:false,preserveDrawingBuffer:false})
  if(!gl)throw Error('WebGL 2')
  const {pos,color,index,n,outside,rooms,lookout}=geometry(buf)
  function compile(v,f){
   const p=gl.createProgram()
   for(let [src,type] of [[v,gl.VERTEX_SHADER],[f,gl.FRAGMENT_SHADER]]){
    const sh=gl.createShader(type);gl.shaderSource(sh,src);gl.compileShader(sh)
    if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(sh))
    gl.attachShader(p,sh);gl.deleteShader(sh)
   }
   gl.linkProgram(p)
   if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p))
   const loc={}
   for(let i=0;i<gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i++){
    const k=gl.getActiveUniform(p,i).name;loc[k]=gl.getUniformLocation(p,k)
   }
   return {p,...loc}
  }
  const main=compile(vs,fs),sky=compile(bgVert,bgFrag)
  const depth=compile(vs,'#version 300 es\nprecision highp float;void main(){}')
  for(const [i,arr] of [pos,color].entries()){
   gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,arr,gl.STATIC_DRAW)
   gl.vertexAttribPointer(i,i?4:3,i?gl.UNSIGNED_BYTE:gl.FLOAT,!!i,0,0);gl.enableVertexAttribArray(i)
  }
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer())
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,index,gl.STATIC_DRAW)
  const size=Math.min(gl.getParameter(gl.MAX_TEXTURE_SIZE),low?1024:3072)
  const tex=gl.createTexture(),fb=gl.createFramebuffer()
  gl.bindTexture(gl.TEXTURE_2D,tex)
  gl.texStorage2D(gl.TEXTURE_2D,1,gl.DEPTH_COMPONENT24,size,size)
  for(const [key,v] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_COMPARE_MODE,gl.COMPARE_REF_TO_TEXTURE],[gl.TEXTURE_COMPARE_FUNC,gl.LEQUAL]])gl.texParameteri(gl.TEXTURE_2D,key,v)
  gl.bindFramebuffer(gl.FRAMEBUFFER,fb)
  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.TEXTURE_2D,tex,0)
  gl.drawBuffers([gl.NONE]);gl.readBuffer(gl.NONE)
  if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE)throw Error('Shadow map')
  gl.bindFramebuffer(gl.FRAMEBUFFER,null)
  // Only the localized water view needs a second, small colour target.
  // No image asset or per-frame allocation. Disable it on older comparators
  // without the lookout group, or if the optional target is incomplete.
  const pool=compile(vs,mirrorFrag),pond=gl.createFramebuffer()
  const width=low?448:896,height=low?288:576
  gl.activeTexture(gl.TEXTURE1)
  const reflection=gl.createTexture()
  gl.bindTexture(gl.TEXTURE_2D,reflection)
  gl.texStorage2D(gl.TEXTURE_2D,1,gl.RGBA8,width,height)
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR)
  for(const axis of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,axis,gl.CLAMP_TO_EDGE)
  gl.bindFramebuffer(gl.FRAMEBUFFER,pond)
  gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,reflection,0)
  const surface=gl.createRenderbuffer()
  gl.bindRenderbuffer(gl.RENDERBUFFER,surface)
  gl.renderbufferStorage(gl.RENDERBUFFER,gl.DEPTH_COMPONENT16,width,height)
  gl.framebufferRenderbuffer(gl.FRAMEBUFFER,gl.DEPTH_ATTACHMENT,gl.RENDERBUFFER,surface)
  const ready=lookout&&gl.checkFramebufferStatus(gl.FRAMEBUFFER)===gl.FRAMEBUFFER_COMPLETE
  gl.bindFramebuffer(gl.FRAMEBUFFER,null)
  gl.activeTexture(gl.TEXTURE0)
  gl.useProgram(main.p);gl.uniform1i(main.pondMap,1)

  let cached=-1
  const stats={triangles:n/3,lod:index.length/3,size,draws:0,frames:0}
  function draw(o,w,h,mode,fast=false,pick=null){
   if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h}
   const c=camera(o,w,h),t=themes[mode],light=basis(t.a,t.e).flat()
   const room=rooms.get(o.id),section=room?o.id:0,key=section*4+mode
   const [start,count]=room||[0,outside]
   const region=section===42?[...vec(286.3,33,206.4),20]:room?[...vec(12,22,59),10]:[-6,5,11,1]
   stats.draws=0
   if(cached!==key){
    gl.bindFramebuffer(gl.FRAMEBUFFER,fb);gl.viewport(0,0,size,size)
    gl.enable(gl.DEPTH_TEST);gl.clear(gl.DEPTH_BUFFER_BIT);gl.useProgram(depth.p)
    gl.uniform4fv(depth.shadowRegion,region);gl.uniform1i(depth.pass,1);gl.uniformMatrix3fv(depth.light,false,light)
    gl.enable(gl.POLYGON_OFFSET_FILL);gl.polygonOffset(1.1,1)
    gl.drawArrays(gl.TRIANGLES,start,count);stats.draws++
    gl.disable(gl.POLYGON_OFFSET_FILL);gl.bindFramebuffer(gl.FRAMEBUFFER,null);cached=key
   }
   function setCamera(program){
    gl.uniformMatrix3fv(program.view,false,c.b.flat())
    gl.uniform4f(program.lens,2*c.k/w,2*c.k/h,2*c.cx/w-1,1-2*c.cy/h)
    gl.uniform3fv(program.origin,c.t);gl.uniform1f(program.inv,c.inv)
    gl.uniform3fv(program.sun,t.light)
   }
   const mirror=ready&&!room&&!pick&&o.w<12&&Math.hypot(o.x+50.9131,o.z+15.3233)<6
   if(mirror){
    gl.bindFramebuffer(gl.FRAMEBUFFER,pond)
    gl.viewport(0,0,width,height)
    gl.clearColor(...t.sky,1)
    gl.enable(gl.DEPTH_TEST);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)
    gl.useProgram(pool.p);setCamera(pool);gl.uniform1i(pool.pass,3)
    gl.drawArrays(gl.TRIANGLES,...lookout);stats.draws++
    gl.bindFramebuffer(gl.FRAMEBUFFER,null)
    gl.clearColor(0,0,0,0)
   }
   gl.viewport(0,0,w,h)
   if(pick){gl.enable(gl.SCISSOR_TEST);gl.scissor(...pick,1,1)}
   gl.disable(gl.DEPTH_TEST);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)
   if(!pick){
    gl.useProgram(sky.p);gl.uniform3fv(sky.sky,t.sky);gl.uniform3fv(sky.air,t.air)
    gl.uniform1i(sky.section,section);gl.uniform1f(sky.elev,o.e);gl.drawArrays(gl.TRIANGLES,0,3);stats.draws++
   }
   gl.enable(gl.DEPTH_TEST);gl.useProgram(main.p)
   gl.uniform4fv(main.shadowRegion,region)
   setCamera(main)
   gl.uniform2f(main.pondPx,mirror?1/w:0,mirror?1/h:0)
   gl.uniformMatrix3fv(main.light,false,light)
   gl.uniform3fv(main.ambient,t.fill);gl.uniform3fv(main.air,t.air)
   gl.uniform1i(main.mode,mode);gl.uniform1i(main.pass,pick?2:0);gl.uniform1f(main.px,1/size)
   stats.coarse=!room&&fast&&o.w>48
   if(stats.coarse)gl.drawElements(gl.TRIANGLES,index.length,gl.UNSIGNED_INT,0)
   else gl.drawArrays(gl.TRIANGLES,start,count)
   stats.draws++;stats.frames++
   if(pick){
    let rgb=new Uint8Array(4)
    gl.readPixels(...pick,1,1,gl.RGBA,gl.UNSIGNED_BYTE,rgb)
    gl.disable(gl.SCISSOR_TEST)
    return rgb[0]
   }
   return c
  }
  return {draw,stats,gl}
 }
 const route=[1,33,13,24,14,36,19,2,9,35,11,18,31,4,28,16,25,30,17,22,27,26,3,23,29,12,20,5,32,34,6,7,8,21,15,0]
 function flight(prev,dest,fields,f){
  const o={}
  const turn=Math.atan2(Math.sin(dest.a-prev.a),Math.cos(dest.a-prev.a))
  const distance=Math.hypot(prev.x-dest.x,prev.z-dest.z)
  const lift=Math.min(distance*.026+Math.abs(turn)*.29,1)
  f=f*f*(3-2*f)
  for(const k of fields)o[k]=prev[k]+f*(dest[k]-prev[k])
  o.a=prev.a+turn*f
  // Climb towards an open overhead arc before crossing courtyards.
  const up=Math.sin(f*Math.PI)*lift
  o.e+=up*Math.max(0,.94-o.e)
  o.y+=up*3.5;o.w+=up*27;o.h+=up*17
  return o
 }
 return {create,project,camera,scenes,themes,tags,vec,flight,route}
})()

