/* The five henchmen of the Chinese temple realm: shapes and basic movement, from Ian's henchmen gallery (concepts/henchmen).
   Y is up, they face +z, feet at zero. make(index, true) leaves out the practice target. Menacing moves, lines and game patterns are in china.js. */
Henchmen.models.china = (T => { const east=true
const realms=["Chinese Temple"],roster=[
["Jade Lion","Bats a golden orb across the courtyard and calls it back for a second hit."],
["Lantern Imp","Rises above the target and showers the ground with sparks."],
["Bamboo Bandit","Plants its feet, winds up and sweeps its bamboo staff in a wide arc."],
["Bell Toad","Puffs out its cheeks, then rings the bronze bell to send out a shockwave."],
["Cloud Dragon","Coils above the clouds and blows the target back with a spiraling gust."]]
function make(id,wingman=false){
 const root=new T.Group(), mats=new Map(), sides=[-1,1], pi=Math.PI
 root.name=roster[id][0]
 const ink=0x17120f, brown=0x843f26, tan=0xc4793e, ivory=0xffedc8, white=0xfffaf0, gold=0xffb62c, red=0xf5482c, leaf=0x84b536, pine=0x247457, jade=0x48bd93, sky=0x80dafa, blue=0x3054a6, violet=0x824aa9, pink=0xf66aad, orange=0xff7728, navy=0x25385c, iron=0x758aa3
 const sphere=new T.SphereGeometry(1,24,16)
 function mesh(g,c,x,y,z,a=1,b=1,d=1,r=0){
  if(!mats.has(c))mats.set(c,new T.MeshStandardMaterial({color:new T.Color(c).convertSRGBToLinear(),roughness:c===ink?.32:.63,metalness:c===gold||c===0xe0ab3a?.24:0}))
  const m=new T.Mesh(g,mats.get(c));m.castShadow=m.receiveShadow=true;m.position.set(x,y,z);m.scale.set(a,b,d);m.rotation.z=r;root.add(m);return m
 }
 // Small details get lighter shapes, so phones have less to draw.
 const bead=new T.SphereGeometry(1,10,7),knob=new T.SphereGeometry(1,16,11)
 const ball=(c,x,y,z,a,b=a,d=a,r=0)=>mesh(Math.max(a,b,d)<.085?bead.clone():Math.min(a,b,d)<.085&&Math.max(a,b,d)<.3?knob.clone():sphere,c,x,y,z,a,b,d,r)
 const cyl=(c,x,y,z,a,b,h)=>mesh(new T.CylinderGeometry(a,b,h,32),c,x,y,z)
 const ring=(c,x,y,z,a,b,flat=false)=>{let m=mesh(new T.TorusGeometry(a,b,8,32),c,x,y,z);if(flat)m.rotation.x=pi/2;return m}
 const spike=(c,x,y,z,a,h,r=0)=>mesh(new T.ConeGeometry(a,h,12),c,x,y,z,1,1,1,r)
 const path=(c,w,...p)=>mesh(new T.TubeGeometry(new T.CatmullRomCurve3(p.map(v=>new T.Vector3(...v))),Math.max(12,p.length*2),w,9),c,0,0,0)
 function horn(c,r,...points){
  const curve=new T.CatmullRomCurve3(points.map(v=>new T.Vector3(...v)))
  const g=new T.TubeGeometry(curve,24,r,14),p=g.attributes.position
  for(let i=0;i<p.count;i++){
   const t=Math.floor(i/15)/24,center=curve.getPointAt(t)
   const v=new T.Vector3().fromBufferAttribute(p,i).sub(center).multiplyScalar(Math.sqrt(1-t*t)).add(center)
   p.setXYZ(i,v.x,v.y,v.z)
  }
  g.computeVertexNormals()
  return mesh(g,c,0,0,0)
 }
 function circle(n,f){for(let i=0;i<n;i++){let a=i*2*pi/n;f(Math.sin(a),Math.cos(a),a,i)}}

 // Rounded profiles for silhouettes that taper and flare.
 function lathe(c,x,y,z,points,depth=1){
  const curve=new T.SplineCurve(points.map(([a,b])=>new T.Vector2(a,b)))
  return mesh(new T.LatheGeometry(curve.getPoints(points.length*3),30),c,x,y,z,1,1,depth)
 }
 function petal(c,x,y,z,w,h,d,r=0){
  let g=sphere.clone(),p=g.attributes.position
  for(let j=0;j<p.count;j++){
   let t=p.getY(j),f=Math.sqrt(1.01-t)
   p.setXYZ(j,p.getX(j)*f,t,p.getZ(j)*f)
  }
  g.computeVertexNormals()
  return mesh(g,c,x,y,z,w,h,d,r)
 }
 function fang(x,y,z,k){
  lathe(ivory,x,y,z,[[0,-.127],[.027,-.115],[.084,.021],[.083,.077],[.055,.098],[0,.1]].map(p=>p.map(v=>v*k)),.78)
 }
 const dark=0x322121, pearl=0xfff6db, ruby=0xd63732, emerald=0x237562, lapis=0x307cb2
 const arc=(u,a,b)=>{let f=Math.min(1,Math.max(0,(u-a)/(b-a)));return 4*f*(1-f)}
 function jewel(x,y,z,r,c){
  ball(0xe5b343,x,y,z,r,r,.46*r)
  ball(c,x,y,z+.323*r,.744*r,.744*r,.368*r)
  ball(white,x-.213*r,y+.228*r,z+.651*r,.106*r)
 }
 function face(y,z,k=1,x=0,teeth=true){
  const tint=(east?[0x6ad4a2,0xffcf50,0xda823e,0xa0e98c,0x38a49c]:[0xffc23a,0x7fbdad,0x80ddfd,0xe1a443,0xffd643])[id]
  const slit=id===4||east&&id===0
  for(let s of sides){
   let u=x+s*.305*k
   const parts=root.children.length
   ball(ink,u,y,z,.145*k,.175*k,.088*k,s*.206)
   ball(tint,u,y,z+.023*k,.125*k,.151*k,.086*k,s*.206).userData.glow=1
   ball(ink,u-s*.012*k,y,z+.095*k,(slit?.036:.069)*k,.112*k,.04*k)
   ball(white,u-.042*k,y+.05*k,z+.129*k,.026*k)
   ball(white,u+.021*k,y-.061*k,z+.124*k,.011*k)
   for(const m of root.children.slice(parts))m.userData.lid=y
   ball(dark,u,y+.151*k,z+.066*k,.199*k,.049*k,.061*k,s*.374)
   if(teeth)fang(u,y-.253*k,z+.051*k,k)
  }
 }

 // Smooth union of ellipsoids. Each connected moving part keeps its own pivot.
 function sculpt(color,parts,blend=.09,step=.04){
  let low=[Infinity,Infinity,Infinity],high=low.map(x=>-x)
  for(const p of parts)for(let k=0;k<3;k++){
   low[k]=Math.min(low[k],p[k]-p[k+3]-blend-step*2)
   high[k]=Math.max(high[k],p[k]+p[k+3]+blend+step*2)
  }
  const [nx,ny,nz]=high.map((h,k)=>Math.ceil((h-low[k])/step)+1)
  const stride=[1,nx,nx*ny],size=nx*ny*nz
  const field=new Float32Array(size).fill(20)
  for(const [x,y,z,a,b,c] of parts){
   const r=Math.min(a,b,c),margin=blend+step*2
   let l=[x,y,z].map((v,k)=>Math.max(0,Math.floor((v-[a,b,c][k]-low[k]-margin)/step)))
   let h=[x,y,z].map((v,k)=>Math.min([nx,ny,nz][k],Math.ceil((v+[a,b,c][k]-low[k]+margin)/step)))
   for(let k=l[2];k<h[2];k++)for(let j=l[1];j<h[1];j++){
    const yz=((low[1]+j*step-y)/b)**2+((low[2]+k*step-z)/c)**2
    for(let i=l[0];i<h[0];i++){
     const index=i+nx*(j+ny*k),old=field[index],v=r*(Math.sqrt(yz+((low[0]+i*step-x)/a)**2)-1)
     field[index]=Math.min(old,v)-Math.max(0,blend-Math.abs(old-v))**2/(4*blend)
    }
   }
  }
  const positions=[],indices=[],verts=new Int32Array(size).fill(-1)
  const corners=[0,1,nx,nx+1,nx*ny,nx*ny+1,nx*ny+nx,nx*ny+nx+1]
  for(let z=0;z<nz-1;z++)for(let y=0;y<ny-1;y++)for(let x=0;x<nx-1;x++){
   let base=x+nx*(y+ny*z),mask=0
   for(let k=0;k<8;k++)if(field[base+corners[k]]<0)mask|=1<<k
   if(mask===0||mask===255)continue
   const sum=[0,0,0];let n=0
   for(let k=0;k<8;k++)for(let d=0;d<3;d++){
    if(k&(1<<d))continue
    const a=field[base+corners[k]],b=field[base+corners[k]+stride[d]]
    if((a<0)===(b<0))continue
    n++;sum[0]+=k&1;sum[1]+=(k>>1)&1;sum[2]+=k>>2;sum[d]+=a/(a-b)
   }
   const v=positions.length/3;verts[base]=v
   positions.push(low[0]+step*(x+sum[0]/n),low[1]+step*(y+sum[1]/n),low[2]+step*(z+sum[2]/n))
   for(let d=0;d<3;d++){
    if((field[base]<0)===(field[base+stride[d]]<0))continue
    const u=stride[(d+1)%3],w=stride[(d+2)%3],a=verts[base-u],b=verts[base-u-w],c=verts[base-w]
    if(field[base]<0)indices.push(v,a,b,v,b,c);else indices.push(v,c,b,v,b,a)
   }
  }
  const g=new T.BufferGeometry()
  g.setAttribute('position',new T.Float32BufferAttribute(positions,3));g.setIndex(indices);g.computeVertexNormals()
  const m=mesh(g,color,0,0,0);m.name='sculpt';return m
 }
 // Paint markings directly onto the curved surface.
 function paintSkin(m,fn){m.userData.paint=fn;return m}
 function fillet(c,x,y,z,r,h){
  let e=Math.min(.043,h*.29)
  return lathe(c,x,y,z,[[0,-h/2],[r*.65,-h/2],[r-2*e,-h/2],[r-e,-h/2],[r,-h/2+e],[r,h/2-e],[r-e,h/2],[r-2*e,h/2],[r*.65,h/2],[0,h/2]])
 }

 // Sculpt in rest space, then collect the pieces into articulated joints.
 const joints=[],moves=[],effects=[]
 const joint=(name,x,y,z,build,pose)=>{
  const start=root.children.length
  build()
  joints.push({name,x,y,z,parts:root.children.slice(start),pose})
 }
 const {sin,cos}=Math
 const ease=(p,a,b)=>{let x=Math.max(0,Math.min(1,(p-a)/(b-a)));return x*x*(3-2*x)}
 const pulse=(p,a,b,c,d)=>ease(p,a,b)-ease(p,c,d)
 const moss=0x619638, plum=0x502752, raspberry=0xcf2852, mint=0x79f3d8, honey=0xffce56
 const brass=0xe0ab3a, bronze=0xad602b, wine=0xb62b26, stone=0xf3ead6, ochre=0xd6ac69
 const vermilion=0xd8302a,cream=0xffefcb,tea=0x328765,metal=0x398171
 const lob=p=>{
   // Fast launch, coast to the turnaround, then accelerate home and settle.
   const out=Math.min(1,Math.max(0,(p-.244)/.294))
   const back=Math.min(1,Math.max(0,(p-.538)/.329))
   return sin(out*pi/2)-back*back*(2-back)
 }
 function seal(x,y,z,k){
   ball(0x8c2319,x,y,z,.155*k,.155*k,.054*k)
   ring(brass,x,y,z+.035*k,.126*k,.023*k)
   ball(0x19634d,x,y,z+.041*k,.102*k,.102*k,.044*k)
   ball(0x6ac89a,x,y,z+.079*k,.044*k,.064*k,.016*k,.45)
 }
 function cord(x,y,z,k){
   for(let s of sides)path(wine,.022*k,[x,y,z],[x+s*.103*k,y-.108*k,z],[x+s*.068*k,y-.214*k,z])
   ball(brass,x,y-.183*k,z,.046*k)
   for(let j=-2;j<=2;j++)path(vermilion,.018*k,[x,y-.21*k,z],[x+j*.016*k,y-.314*k,z],[x+j*.026*k,y-.415*k,z])
 }
 const rise=p=>pulse(p,.024,.341,.638,.955)
 const puff=p=>pulse(p,.042,.381,.425,.502)
 const coil=p=>pulse(p,.066,.326,.397,.554)
 const charge=p=>pulse(p,.04,.202,.268,.432)
 const sweep=p=>-.72*ease(p,.038,.309)+2.705*ease(p,.401,.525)-2.16*ease(p,.603,.876)+.175*ease(p,.874,1)
 function curl(c,x,y,z,r,s=1){
  const pts=Array.from({length:36},(_,i)=>[x+s*r*(1-i/39)*cos(i*.256),y+r*(1-i/39)*sin(i*.256),z])
  path(c,r*.149,...pts);for(let k of [0,35])ball(c,...pts[k],r*.15)
 }
 function paw(x,y,z,k,c){
  sculpt(c,[[x,y,z,.241*k,.216*k,.284*k],...[-1,0,1].map(j=>[x+j*.116*k,y-.05*k,z+.167*k,.106*k,.123*k,.15*k])],.039,.03)
 }
 if(id===0){
  const coat=sculpt(white,[[0,.841,-.176,.72,.668,.934],[0,1.26,.291,.624,.621,.606],...sides.flatMap(s=>[[s*.494,.696,-.594,.321,.382,.349],[s*.498,.44,-.68,.204,.192,.201]]),[-.481,.54,.248,.254,.48,.254],[.422,.885,.276,.281,.326,.297]],.14)
  coat.name="lion coat"
  paintSkin(coat,(x,y,z)=>[cream,0x4c9977,ease(y+.09*cos(12*x),1.191,1.323)])
  for(let s of sides){
   joint('hind'+s,s*.498,.33,-.628,()=>{
    paw(s*.498,.22,-.655,1,ivory)
    ring(brass,s*.498,.318,-.671,.223,.028,true)
   },()=>{})
   for(let k=0;k<3;k++)petal(tea,s*(.615-.042*k),.913+k*.133,-.562+k*.087,.125,.195,.148,-s*.367)
  }
  joint('fore',-.469,.437,.323,()=>{
   paw(-.469,.225,.426,1.07,ivory)
   ring(wine,-.469,.364,.366,.225,.036,true)
   ring(brass,-.469,.406,.366,.221,.026,true)
  },()=>{})
  joint('orb',.526,.334,.941,()=>{
   ball(brass,.526,.334,.941,.331)
   ring(0xffcf4e,.526,.334,.941,.315,.025)
   ring(0xffcf4e,.526,.334,.941,.315,.025,true)
   ball(tea,.526,.334,1.259,.089,.089,.031)
   for(let i=0;i<4;i++){
    const r=ring(0xffda78,.526,.334,.941,.322,.012)
    r.rotation.y=pi*i/4
   }
   circle(8,(a,b)=>ball(vermilion,.526+.324*a,.334,.941+.324*b,.027))
  },(m,t,p)=>{
   const d=lob(p)
   m.position.set(.526*(1-d),.334-ground+.095*Math.abs(sin(d*pi*3))*(1-d),.941+3.388*d)
   m.rotation.x=d*10.34;m.rotation.z=d*1.655
  })
  joint('batting paw',.492,.936,.205,()=>{
   sculpt(ivory,[[.51,.893,.519,.226,.215,.428],[.519,.785,.884,.231,.177,.235],...[-1,0,1].map(j=>[.52+j*.113,.749,1.027,.089,.118,.135])],.048,.027)
   ring(brass,.514,.838,.683,.216,.037).rotation.x=.27
   ring(wine,.514,.854,.621,.213,.046).rotation.x=.27
  },(m,t,p)=>{
   m.rotation.x=-.721*pulse(p,.03,.152,.177,.256)+.438*pulse(p,.203,.285,.482,.732)-.334*pulse(p,.707,.833,.854,.961)
   m.position.z=.205+.238*pulse(p,.161,.279,.351,.622)-.064*pulse(p,.729,.853,.871,.992)
  })
  joint('tail',0,.788,-.856,()=>{
   path(tea,.093,[0,.788,-.856],[-.233,1.167,-1.188],[-.65,1.491,-1.074],[-.797,1.227,-.947])
   ball(jade,-.804,1.256,-.957,.201)
  },(m,t)=>m.rotation.z=.16*sin(t*2.72))
  joint('mane',0,1.356,.398,()=>{
   const lobes=[[0,1.47,.437,.866,.851,.541]]
   circle(12,(a,b)=>lobes.push([a*.787,1.458+b*.728,.549,.253,.259,.273]))
   sculpt(tea,lobes,.096,.04)
   circle(10,(a,b,r,i)=>{
    const m=ball(0x408c69,a*.661,1.458+b*.64,.258,.198,.209,.159)
    curl(0x246749,a*.661,1.458+b*.64,.107,.122,i%2?-1:1)
   })
   circle(12,(a,b,r,i)=>{if(b>-.82){
    ball(0x55a77e,a*.778,1.458+b*.716,.707,.228,.236,.145)
    curl(0x21684f,a*.778,1.458+b*.716,.841,.147,i%2?1:-1)
   }})
   sculpt(ivory,[[0,1.42,.815,.673,.62,.526],[-.144,1.264,1.263,.212,.144,.123],[.144,1.264,1.263,.212,.144,.123]],.074,.031)
   for(let s of sides){ball(cream,s*.648,1.967,.754,.174);ball(tea,s*.648,1.967,.881,.102)}
   for(let s of sides){
    petal(tea,s*.338,1.797,1.236,.086,.234,.065,-s*1.145)
    for(let j=0;j<3;j++){
     petal(j===1?brass:vermilion,s*(.459+.078*j),1.115+.065*j,1.025,.113,.214,.074,s*2.471)
     horn(ivory,.013,[s*.213,1.273,1.354],[s*.422,1.245+.062*j,1.386],[s*.829,1.091+.133*j,1.266])
    }
    for(let i=0;i<4;i++)ball(i%2?brass:vermilion,s*(.11+.124*i),.836+.027*i*i,1.046-.036*i,.054)
   }
   seal(0,1.852,1.232,.788)
   for(let j=-1;j<=1;j++)petal(j?tea:jade,.086*j,1.032,1.167,.079,.167,.047,pi+j*.418)
   face(1.52,1.283,.937)
   ball(0x663921,0,1.363,1.377,.134,.088,.071)
   path(wine,.054,[-.563,1.014,.937],[-.376,.846,.984],[0,.789,1.067],[.376,.846,.984],[.563,1.014,.937])
   seal(0,.806,1.082,1.013);cord(0,.725,1.061,.634)
   for(let s of sides)for(let j=0;j<3;j++)ball(0xbb8154,s*(.149+.053*j),1.247+.029*(j%2),1.384-.019*j,.017)
  },(m,t,p)=>{m.rotation.y=.081*sin(2.163*t)-.083*lob(p)+.187*charge(p);m.rotation.x=.047*sin(3*t)+.167*pulse(p,.114,.268,.366,.541)+.088*pulse(p,.676,.801,.848,.988)})
 }
 if(id===1){
  const lantern=ball(white,0,1.511,0,.853,.824,.853)
  lantern.geometry=new T.SphereGeometry(1,128,54)
  const v=lantern.geometry.attributes.position
  for(let i=0;i<v.count;i++){
   const a=Math.atan2(v.getX(i),v.getZ(i)),r=1+.021*cos(16*a)
   v.setXYZ(i,r*v.getX(i),v.getY(i),r*v.getZ(i))
  }
  lantern.geometry.computeVertexNormals()
  lantern.name='paper'
  paintSkin(lantern,(x,y,z)=>[0xbf1424,0xff8026,.76*(1-ease(y,.762,1.679))+.21*(.5+.5*cos(16*Math.atan2(x,z)))])
  for(let s of sides){
   const trim=[]
   for(let j=0;j<=96;j++){
    const a=j*pi/48,y=.524+.043*cos(8*a),r=.858*Math.sqrt(1-(y/.824)**2)*(1+.021*cos(16*a))
    trim.push([r*sin(a),1.511+s*y,r*cos(a)])
   }
   path(0xffbd49,.018,...trim)
  }
  for(let k=0;k<4;k++){
   let a=k*pi/2+pi/4
   for(let i=-1;i<=1;i++){
    const r=.807+.044*cos(i*1.62)
    const leaf=petal(brass,r*sin(a),1.533+i*.158,r*cos(a),.061,.098,.025)
    leaf.rotation.order='YXZ';leaf.rotation.y=a;leaf.rotation.z=.785
   }
  }
  seal(0,1.935,.78,.754)
  for(let j=0;j<8;j++){
   let a=j*pi/4
   const leaf=petal(brass,.643*sin(a),1.046,.643*cos(a),.061,.109,.032)
   leaf.rotation.order='YXZ';leaf.rotation.y=a;leaf.rotation.x=.691
  }
  for(let y of [.828,2.193]){
   fillet(0x88351d,0,y,0,.48,.134)
   ring(brass,0,y,0,.472,.056,true)
   circle(12,(a,b)=>ball(gold,a*.481,y+(y>1?-.052:.052),b*.481,.081))
  }
  ring(brass,0,2.401,0,.177,.042)
  ball(0xffda5a,0,.77,0,.383,.121,.383).name="core"
  for(let s of sides){
   const silk=[]
   for(let i=0;i<=18;i++){
    let a=i*.094
    silk.push([s*(.382+.327*sin(a)),1.387-.19*cos(a),.766-.302*sin(a)])
   }
   path(honey,.021,...silk)
   curl(brass,s*.5,1.368,.701,.076,s)
   for(let j=0;j<3;j++)petal(j===1?gold:wine,s*(.421+.118*j),2.036+.054*j,.172,.098,.291,.079,-s*(.52+.199*j))
   for(let j=0;j<3;j++)ball(0x8c2319,s*(.394+.052*j),1.422+.019*j,.749-.032*j,.024)
  }
  ring(0xf7f7f2,0,2.249,0,.378,.052,true)
  circle(12,(a,b)=>ball(0x2f5fa8,.402*a,2.27,.402*b,.035))
  face(1.568,.824,1.048)
  for(let s of sides){
   joint('glove'+s,s*.792,1.431,0,()=>{
    path(0x512239,.075,[s*.715,1.431,0],[s*.944,1.346,.021],[s*1.037,1.436,.189])
    ring(brass,s*.977,1.373,.117,.09,.027)
    for(let j=-1;j<=1;j++)ball(0x542443,s*1.048+.092*j,1.442,.362,.077,.098,.085)
    ring(brass,s*1.04,1.558,.219,.169,.025,true)
    sculpt(0x381c32,[[s*1.043,1.476,.217,.187,.213,.206],[s*.926,1.425,.349,.103,.11,.106]],.052,.025)
   },(m,t,p)=>m.rotation.z=s*(.177*sin(t*3+s)+1.071*pulse(p,.095,.375,.389,.498)-.648*pulse(p,.39,.492,.626,.872)))
  }
  joint('silk tassel',0,.791,0,()=>{
   ball(brass,0,.626,0,.117)
   for(let j=-3;j<=3;j++)path(vermilion,.044,[0,.603,0],[j*.027,.334,.019],[j*.058+.131,.095,.031])
   ring(gold,0,.474,0,.083,.022,true)
  },(m,t,p)=>{m.rotation.z=.218*sin(t*2.91)+.298*sin(31*p)*rise(p);m.rotation.x=.89*sin(5*pi*p)*rise(p)-.526*pulse(p,.39,.46,.613,.818)})
 }
 if(id===2){
  const fur=0xbd4c22,mask=0x492426
  joint('brush',0,.583,-.335,()=>{
   const points=[]
   for(let i=0;i<=21;i++){
    const u=i/21,r=.193+.217*sin(pi*u*.803)
    points.push([-.23-1.037*sin(u*2.021),.504+1.237*u*u,-.556-.216*sin(u*pi),r,r,r])
   }
   points.unshift([0,.585,-.29,.215,.215,.215]);const tail=sculpt(white,points,.061,.031)
   paintSkin(tail,(x,y)=>[0xd26626,0x7a331c,ease(cos(14*y+4*x),-.32,.21)])
  },(m,t,p)=>{m.rotation.z=.122*sin(t*2.59)-.156*sweep(Math.max(0,p-.071));m.rotation.y=.126*sweep(Math.max(0,p-.084))})
  sculpt(mask,[[0,.827,0,.632,.679,.537]],.093)
  for(let s of sides)joint('boot'+s,s*.328,.542,0,()=>{
   sculpt(mask,[[s*.328,.403,0,.241,.341,.274]])
   paw(s*.348,.197,.165,.931,mask)
   ring(brass,s*.34,.297,.046,.225,.027,true)
  },()=>{})
  const vest=lathe(white,0,0,0,[[0,.448],[.565,.486],[.624,.61],[.635,.758],[.59,.947],[.465,1.141],[0,1.179]],.905)
  paintSkin(vest,(x,y,z)=>[0xf1a33a,0x462329,ease(sin(Math.atan2(x,z)*14+1.37*sin(14*y)),.36,.62)])
  ring(wine,0,.832,0,.622,.076,true).scale.y=.893
  jewel(0,.831,.604,.09,brass)
  ball(0x1f6756,0,1.263,0,.662,.185,.609)
  ring(brass,0,1.214,0,.589,.026,true)
  seal(0,1.255,.616,.841)
  for(let s of sides)petal(tea,s*.343,1.033,-.511,.148,.426,.077,s*2.36)
  joint('mask',0,1.467,0,()=>{
   const maskFace=sculpt(white,[[0,1.816,0,.803,.689,.63],[0,1.688,.556,.322,.169,.156],...sides.map(s=>[s*.567,2.252,0,.262,.284,.197]),...sides.map(s=>[s*.49,1.707,.383,.284,.167,.152])],.088,.026)
   paintSkin(maskFace,(x,y,z)=>[fur,cream,ease(z,.257,.486)*(1-ease(y-.093*Math.abs(x),1.712,1.805))])
   for(let s of sides){
    ball(ivory,s*.581,2.288,.124,.188,.206,.107)
    ball(mask,s*.577,2.284,.19,.129,.142,.064)
    ball(ivory,s*.312,2.122,.493,.216,.092,.078,-s*.333)
    ball(0x783125,s*.323,1.824,.516,.183,.208,.091)
   }
   for(let s of sides)ball(0xb73d26,s*.261,1.666,.638,.034,.019,.013)
   ball(ink,0,1.742,.707,.103,.061,.052)
   ring(brass,0,2.23,.019,.522,.036,true).scale.x=1.256
   jewel(0,2.217,.542,.105,ruby)
   for(let s of sides){
    path(brass,.024,[0,2.217,.536],[s*.216,2.231,.503],[s*.437,2.23,.399],[s*.615,2.231,.172])
    petal(cream,s*.583,1.75,.446,.123,.224,.058,-s*1.81)
    for(let j=0;j<2;j++)horn(cream,.009,[s*.214,1.719,.648],[s*.421,1.713+.046*j,.636],[s*.636,1.713+.081*j,.532])
   }
   face(1.908,.598,.968)
  },(m,t,p)=>{m.rotation.y=-.274*sweep(p)+.052*sin(t*2.4);m.rotation.z=.089*charge(p)})
  joint('bamboo',0,1,.826,()=>{
   const pole=cyl(0x8eae31,0,1,.826,.092,.094,2.932)
   pole.rotation.z=-pi/2
   for(let i=-2;i<=2;i++)ring(0x4c7f25,i*.604,1,.826,.093,.019).rotation.y=pi/2
   for(let s of sides){
    cyl(0xd9b468,s*1.451,1,.826,.101,.101,.06).rotation.z=pi/2
    ring(brass,s*1.404,1,.826,.103,.021).rotation.y=pi/2
    for(let j=-1;j<=1;j++)ball(mask,s*.336+j*.077,1.025,.961,.062,.126,.078)
    ball(mask,s*.331,1,.826,.177,.187,.186)
    ball(0x67352b,s*.293,1.107,.923,.091)
   }
   for(let j=-1;j<2;j++)petal(j?moss:pine,1.313+j*.108,1.123,.823,.077,.253,.045,-j*.94)
   for(let s of sides)for(let j=0;j<4;j++)ring(wine,s*(.492+j*.036),1,.826,.093,.022).rotation.y=pi/2
  },(m,t,p)=>{
   const swing=pulse(p,.372,.465,.56,.808)
   m.rotation.order='YXZ';m.rotation.z=.373+.026*sin(2.26*t)-.397*pulse(p,.14,.303,.573,.903)+.85*pulse(p,.543,.643,.761,.937)
   m.rotation.y=-sweep(p)
   m.position.set(-.084*sin(sweep(p)*2),.94-ground+.178*charge(p)-.147*swing,.859+.207*swing-.103*hop(p,.56,.821))
  })
 }
 if(id===3){
  const grape=0x63508e
  const belly=sculpt(white,[[0,.688,0,.893,.652,.768],...sides.map(s=>[s*.728,.492,-.396,.484,.446,.517])],.115)
  paintSkin(belly,(x,y,z)=>[grape,cream,ease(z-.44*y,.107,.236)*(1-ease(y,.577,.821))])
  for(let s of sides){
   joint('hand'+s,s*.679,.606,.308,()=>{
   sculpt(grape,[[s*.679,.432,.347,.291,.362,.34],[s*.68,.206,.51,.267,.182,.197]],.057,.026)
   ring(ochre,s*.68,.316,.407,.289,.038,true)
   for(let i=-1;i<=1;i++){
    ball(cream,s*.691+i*.151,.171,.644-.052*Math.abs(i),.097,.105,.155)
   }
   },()=>{})
   for(let i=-1;i<=1;i++)ball(grape,s*.968+i*.146,.142,-.175,.108,.091,.192)
   for(let j=0;j<6;j++)ball(0x9076b5,s*(.943+.117*sin(j*1.4)),.639+.075*cos(j*1.4),-.259-.116*(j%3),.076)
   joint('cheek'+s,s*.696,.741,.512,()=>{
    ball(0xad8aca,s*.696,.741,.512,.284,.291,.251)
    for(let j=0;j<3;j++)ball(0xd7c5e9,s*(.639+j*.069),.849,.741,.023)
   },(m,t,p)=>m.scale.setScalar(1+.074*sin(t*3)+.683*puff(p)+.064*sin(p*111)*pulse(p,.422,.46,.52,.701)))
  }
  for(let s of sides)ball(0x432548,s*.079,.79,.762,.026,.023,.018)
  face(.895,.697,1.022)
  path(0x432548,.019,[-.26,.694,.749],[0,.682,.778],[.26,.694,.749])
  joint('bell',0,1.132,0,()=>{
   lathe(metal,0,0,0,[[0,1.087],[.833,1.087],[.997,1.119],[1.014,1.201],[.941,1.296],[.811,1.527],[.723,1.974],[.62,2.089],[.403,2.152],[0,2.16]])
   ring(brass,0,1.18,0,.991,.061,true)
   ring(ochre,0,1.529,0,.799,.036,true)
   ring(brass,0,1.924,0,.739,.035,true)
   ring(ochre,0,2.259,0,.197,.075)
   seal(0,1.73,.776,1.21)
   for(let i=0;i<12;i++){
    const a=i*pi/6
    const tile=petal(0xc27a50,.644*sin(a),2.036,.644*cos(a),.147,.161,.068)
    tile.rotation.order='YXZ';tile.rotation.y=a;tile.rotation.x=-.59
    ball(0xf0d0a0,.696*sin(a),2.012,.696*cos(a),.042)
    const x=.879*sin(a),z=.879*cos(a)
    const med=ball(0x226051,x,1.377,z,.118,.093,.062)
    med.rotation.y=a
   }
   for(let s of sides)cord(.864*s,1.154,.506,.716)
   ring(wine,0,2.107,0,.574,.035,true)
   for(let s of sides)path(brass,.026,[s*.184,1.735,.762],[s*.246,1.825,.739],[s*.35,1.815,.689],[s*.365,1.702,.699],[s*.278,1.654,.749])
   circle(10,(a,b,r,i)=>{
    ball(brass,.898*a,1.347,.898*b,.065)
    if(i===0||i===1||i===9)return;const m=ring(ochre,.768*a,1.721,.768*b,.105,.023);m.rotation.y=r;m.rotateX(-.19)
   })
  },(m,t,p)=>{const u=Math.max(0,p-.431);m.rotation.z=.026*sin(t*2)-.111*puff(p)+.253*sin(91*u)*Math.exp(-8*u);m.position.y=1.132-ground+.108*puff(p)+.084*Math.abs(sin(53*u))*Math.exp(-10*u)})
 }
 if(id===4){
  const azure=0x5aa4cc
  const spine=new T.CatmullRomCurve3([[-.739,1.952,.382],[-.72,.929,.172],[-.21,.701,-.014],[.684,1.243,-.421],[1.245,.716,-.218],[1.742,1.133,.077]].map(v=>new T.Vector3(...v)))
  const segments=[],line=spine.getPoints(48)
  line.forEach((v,i)=>{let r=.337-.229*(i/48)**2;segments.push([...v.toArray(),r,r,r])})
  for(let x of [-.599,.952])segments.push([x,.753,.107,.197,.258,.314],[x-.055,.696,.337,.159,.21,.211])
  const dragon=sculpt(white,segments,.042,.031);dragon.name='spine'
  paintSkin(dragon,(x,y,z)=>{
   let closest=line[0],d=99
   for(let i=0;i<line.length-1;i++){
    const v=line[i],w=line[i+1],dx=w.x-v.x,dy=w.y-v.y,dz=w.z-v.z
    const u=Math.min(1,Math.max(0,((x-v.x)*dx+(y-v.y)*dy+(z-v.z)*dz)/(dx*dx+dy*dy+dz*dz)))
    const l=(x-v.x-u*dx)**2+(y-v.y-u*dy)**2+(z-v.z-u*dz)**2
    if(l<d){d=l;closest={y:v.y+dy*u,z:v.z+dz*u}}
   }
   const dapple=cos(x*23+1.45*cos(18*y)+z*3)>.26
   return [dapple?0x4794be:azure,cream,ease(z-closest.z-.63*(y-closest.y),.129,.285)]
  })
  for(let i=19;i<35;i+=3){let v=line[i];petal(i%2?ivory:brass,v.x,v.y+.306,v.z,.105,.185,.09,-.707).name="fin"}
  for(let x of [-.599,.952]){
   ring(brass,x-.068,.639,.386,.158,.029,true)
   paw(x-.131,.535,.466,.748,azure)
   for(let i=-1;i<=1;i++)fang(x-.131+i*.086,.481,.678,.516)
  }
  const cloud=[[.096,.219,-.026,1.387,.233,.464],[-.414,.361,-.236,.537,.241,.421],[.746,.354,-.229,.533,.235,.483]]
  for(let i=0;i<10;i++){let x=-1.231+i*.289;cloud.push([x,.278,.104,.312,.223+.062*sin(i*2.24),.49])}
  sculpt(white,cloud,.135,.034)
  for(let s of sides)curl(0xc7dfed,.083+s*1.13,.31,.568,.173,s)
  joint('tail',1.644,1.025,.021,()=>{
   for(let j=-1;j<=1;j++)petal(white,1.758+.109*j,1.253,.097,.119,.26,.121,-.337-j*.728)
  },(m,t)=>m.rotation.z=.221*sin(3*t))
  joint('dragon',-.739,1.768,.371,()=>{
   const head=sculpt(white,[[-.739,1.97,.42,.614,.586,.517],[-.739,1.819,.841,.424,.252,.296]],.111,.028)
   paintSkin(head,(x,y,z)=>[azure,0x96d8ec,ease(z-.56*(y-1.85),.846,1.056)])
   for(let s of sides){
    ball(ivory,-.739+s*.294,2.069,.849,.191,.207,.129)
    for(let j=0;j<4;j++){
     const m=petal(j%2?0x256690:tea,-.739+s*(.47+.038*j),1.856+.124*j,.41,.159,.374,.119,-s*(1.906-j*.328))
    }
    horn(brass,.037,[-.739+s*.226,1.813,1.065],[-.739+s*.458,1.807,1.151],[-.739+s*.686,2.001,1.102],[-.739+s*.76,1.951,1.048])
   }
   for(let j=-2;j<=2;j++)petal(j%2?ivory:white,-.739+.114*j,1.599,.892,.095,.226,.059,pi+j*.226)
   face(2.064,.946,.953,-.739,false)
   seal(-.739,2.376,.854,.661)
   for(let s of sides)petal(tea,-.739+s*.343,2.319,.718,.112,.236,.066,-s*1.08)
   for(let s of sides){
    const x=-.739+s*.31
    horn(brass,.083,[x,2.388,.301],[x+.143*s,2.719,.224],[x+.397*s,2.915,.226],[x+.438*s,3.083,.183])
    horn(brass,.056,[x+.122*s,2.641,.229],[x+.042*s,2.779,.246],[x+.041*s,2.932,.227])
    for(let i=0;i<4;i++)petal(ivory,x+s*(.31-.075*i),1.779+.174*i,.282,.156,.352,.138,-s*(1.39-.231*i))
    ball(navy,-.739+s*.139,1.883,1.103,.047,.033,.038)
    fang(-.739+s*.229,1.692,1.047,.865)
    horn(ivory,.039,[x,1.821,1.011],[x+s*.316,1.65,1.061],[x+s*.596,1.973,1],[x+s*.825,1.92,.973]).name="whisker"
   }
  },(m,t,p)=>{m.rotation.y=.396+.097*sin(t*2)*(1-rise(p));m.rotation.x=.037*cos(t*3)-.297*coil(p)+.377*pulse(p,.346,.496,.687,.872);m.position.z=.371-.184*coil(p)+.136*pulse(p,.376,.47,.61,.815)})
 }

 root.updateMatrixWorld(true)
 const bounds=new T.Box3().setFromObject(root)
 if(id===1||id===4)bounds.min.y=0
 for(const m of root.children)m.position.y-=bounds.min.y
 root.updateMatrixWorld(true)
 // Bake soft contact shading against the larger rounded forms. Work in
 // model space so that turning the viewer also turns the shaded details.
 const forms=[]
 for(const m of root.children){
  if(m.geometry!==sphere||Math.min(...m.scale.toArray())<.085)continue
  let {x,y,z}=m.position,{x:a,y:b,z:d}=m.scale
  let radii=[a,b,d].sort((a,b)=>a-b)
  const r=Math.min(radii[1],radii[0]*1.34)
  if(r<.117)continue
  const axis=new T.Vector3(+(a===radii[2]),+(b===radii[2]),+(d===radii[2])).normalize().applyQuaternion(m.quaternion)
  const len=Math.max(0,radii[2]-r)
  forms.push({m,x,y,z,r,axis,len})
 }
 const v=new T.Vector3(),n=new T.Vector3()
 for(const m of root.children){
  if(m.geometry===sphere)m.geometry=sphere.clone()
  const g=m.geometry,p=g.attributes.position,colors=new Float32Array(3*p.count)
  const palette=new Map()
  function shadeColor(code){
   if(!palette.has(code))palette.set(code,new T.Color(code).convertSRGBToLinear())
   return palette.get(code)
  }
  // Isolated pole duplicates from tapered geometry need a valid normal.
  const normals=g.attributes.normal
  for(let j=0;j<p.count;j++){
   if(n.fromBufferAttribute(normals,j).lengthSq()<1e-10){
    const adjacent=j===0?1:j-1
    n.fromBufferAttribute(normals,adjacent).normalize()
    if(n.lengthSq()===0)n.set(0,p.getY(j)<0?-1:1,0)
    normals.setXYZ(j,n.x,n.y,n.z)
   }
  }
  const mat=new T.Matrix3().getNormalMatrix(m.matrixWorld)
  for(let j=0;j<p.count;j++){
   v.fromBufferAttribute(p,j).applyMatrix4(m.matrixWorld)
   n.fromBufferAttribute(g.attributes.normal,j).applyMatrix3(mat).normalize()
   let shade=0
   for(const f of forms){
    if(f.m===m)continue
    let x=f.x-v.x,y=f.y-v.y,z=f.z-v.z
    let t=Math.max(-f.len,Math.min(f.len,x*f.axis.x+y*f.axis.y+z*f.axis.z))
    x-=f.axis.x*t;y-=f.axis.y*t;z-=f.axis.z*t
    const d2=x*x+y*y+z*z
    if(d2>(f.r+.57)**2)continue
    let d=Math.sqrt(d2)+.0001
    let facing=(x*n.x+y*n.y+z*n.z)/d
    let s=Math.max(0,.36+.64*facing)*Math.exp(-Math.max(d-f.r,0)*6.5)
    shade=Math.max(shade,s)
   }
   const k=m.material.color.r<.06?1:(1-.51*shade)*(.82+.18*n.y)
   if(m.userData.paint){
    const [a,b,f]=m.userData.paint(v.x,v.y+bounds.min.y,v.z)
    const c=shadeColor(a).clone().lerp(shadeColor(b),f)
    colors.set([k*c.r,k**1.11*c.g,k**1.18*c.b],3*j)
   }else colors.set([k,k**1.11,k**1.18],3*j)
  }
  g.setAttribute('color',new T.BufferAttribute(colors,3))
  m.material.vertexColors=true
 }

 const actor=new T.Group(),body=new T.Group()
 // Nobody is ever squashed or stretched: whatever a movement asks for, the body keeps its size.
 const still={get x(){return 1},get y(){return 1},get z(){return 1},set x(v){},set y(v){},set z(v){},set(){return this},multiplyScalar(){return this}}
 actor.add(body)
 const ground=bounds.min.y
 for(const m of [...root.children])body.add(m)
 for(const {name,x,y,z,parts,pose} of joints){
  const bone=new T.Group();bone.name=name;bone.position.set(x,y-ground,z)
  body.add(bone)
  for(const m of parts){m.position.sub(bone.position);bone.add(m)}
  moves.push((t,p)=>pose(bone,t,p))
 }
 for(let [m,pose] of effects){actor.add(m);moves.push((t,p)=>pose(m,t,p))}
 actor.name=root.name
 const V=(...v)=>new T.Vector3(...v),up=V(0,1,0)
 const material=c=>new T.MeshStandardMaterial({color:new T.Color(c).convertSRGBToLinear()})
 function piece(g,c,parent=actor){
  let m=new T.Mesh(g,material(c));parent.add(m);m.castShadow=true;return m
 }
 function dot(parent,c,x,y,z,a,b=a,d=a){
  let m=piece(sphere,c,parent);m.position.set(x,y,z);m.scale.set(a,b,d);return m
 }
 const target=new T.Group();actor.add(target)
 if(!wingman){
  dot(target,0x387b8a,0,.462,0,.31,.358,.243)
  dot(target,ivory,0,.906,0,.315,.303,.27)
  dot(target,0x28647b,0,1.105,0,.336,.18,.291)
  dot(target,gold,0,1.316,0,.077)
  dot(target,orange,0,.667,0,.342,.081,.269)
  for(let s of sides){
   dot(target,ink,s*.116,.91,-.252,.033,.051,.033)
   dot(target,brown,s*.138,.118,0,.137,.117,.174)
   dot(target,ivory,s*.334,.463,0,.082,.122,.11)
  }
 }
 const floor=id===1||id===4?-.5:0
 const distance=[3.54,2.32,2.41,3.08,3.35][id]
 const warning=piece(new T.RingGeometry(.493,.586,48),red)
 warning.rotation.x=-pi/2;warning.material=new T.MeshBasicMaterial({color:0xff301d,side:T.DoubleSide});warning.castShadow=false
 const fill=piece(new T.CircleGeometry(.52,48),red)
 warning.name=fill.name='warn'
 fill.rotation.x=-pi/2;fill.material=new T.MeshBasicMaterial({color:0xff4621,transparent:true,opacity:.31,depthWrite:false})
 warning.position.set(0,floor+.037,distance);fill.position.copy(warning.position)
 const sparks=Array.from({length:30},(_,i)=>{
  const m=piece(new T.IcosahedronGeometry(.06,1),id===4?mint:i%2?honey:orange)
  m.castShadow=false
  if(id===1)m.material.emissive.setHex(i%2?0xff970d:0xde4003)
  return m
 })
 const arms=id===2?sides.map(s=>[s,...[.145,.131,.141,.146].map((r,i)=>dot(body,i===3?brass:0x492426,0,1,0,r))]):[]
 const glow=id===1?new T.PointLight(0xff9b25,1,3):null
 if(glow)actor.add(glow)
 const get=n=>body.getObjectByName(n)
 const ribbons=[]
 if(id===4)for(let k=0;k<3;k++){
  const g=new T.BufferGeometry(),indices=[]
  g.setAttribute('position',new T.BufferAttribute(new Float32Array(65*6),3))
  for(let j=0;j<128;j+=2)indices.push(j,j+1,j+2,j+1,j+3,j+2)
  g.setIndex(indices)
  const m=new T.Mesh(g,new T.MeshBasicMaterial({color:[0xeaffff,0x86ede8,0xffffff][k],side:T.DoubleSide,transparent:true,depthWrite:false}))
  m.frustumCulled=false;actor.add(m);ribbons.push(m)
 }
 const waves=id===3?[0,1,2].map(i=>{
  const m=new T.Mesh(new T.TorusGeometry(1,.012,10,88),new T.MeshBasicMaterial({color:i===1?0xffad39:0xffef97,transparent:true,depthWrite:false}))
  actor.add(m);m.rotation.x=pi/2;return m
 }):[]
 const clamp=x=>Math.min(1,Math.max(0,x))
 const hop=(p,a,b)=>{let u=clamp((p-a)/(b-a));return 4*u*(1-u)}
 const ringDown=(x,f,d)=>x>0?sin(x*f)*Math.exp(-x*d):0
 const fetchPart=n=>body.getObjectByName(n)
 // Everything that belongs to one eye goes in a group at its eyelid, so it can blink, glare and glow.
 const eyes=[]
 body.updateMatrixWorld(true)
 {
  const sets=new Map(),found=[]
  body.traverse(m=>{if(m.isMesh&&m.userData.lid!==undefined)found.push(m)})
  for(const m of found){
   const own=m.parent,h=m.userData.lid-ground-(own===body?0:own.position.y),key=own.uuid+(m.position.x<(own===body?0:0))+h.toFixed(3)
   if(!sets.has(key)){const g=new T.Group();g.name='lid'+(m.position.x<0?-1:1)+(sets.size>1?':'+sets.size:'');g.position.y=h;own.add(g);sets.set(key,g);eyes.push(g)}
   const g=sets.get(key);m.position.y-=h;g.add(m)
  }
 }
 const cache=new Map()
 function deform(m,fn){
  const g=m.geometry.attributes.position
  if(!cache.has(m))cache.set(m,g.array.slice())
  const d=cache.get(m)
  for(let i=0;i<g.count;i++)fn(g,i,d[i*3],d[i*3+1],d[i*3+2])
  g.needsUpdate=true;m.geometry.computeVertexNormals()
 }
 function expression(t,p){
  const close=.963*Math.pow(Math.max(0,cos(t*2.017-2.568)),116)*(1-actor.strength)
  for(const g of eyes)g.scale.y=1-close
 }
 const trail=[]
 function ribbon(n,color){
  const g=new T.BufferGeometry(),ix=[]
  g.setAttribute('position',new T.BufferAttribute(new Float32Array(6*(n+1)),3))
  for(let i=0;i<2*n;i+=2)ix.push(i,i+1,i+2,i+1,i+3,i+2)
  g.setIndex(ix)
  const m=new T.Mesh(g,new T.MeshBasicMaterial({color,transparent:true,side:T.DoubleSide,depthWrite:false}))
  actor.add(m);m.frustumCulled=false;trail.push(m)
 }
 function sweepTrail(m,opacity,fn){
  m.visible=opacity>.002
  if(!m.visible)return
  m.material.opacity=opacity
  const g=m.geometry.attributes.position
  for(let j=0;j<g.count;j++){
   let u=Math.floor(j/2)/(g.count/2-1),v=fn(u,(j%2?1:-1)*sin(u*pi))
   g.setXYZ(j,v.x,v.y,v.z)
  }
  g.needsUpdate=true
 }

 for(let i=0;i<2;i++)ribbon(42,id===2?0xc8ff78:0xffd852)
 actor.pose=(t,p=0,walk=false)=>{
  const run=walk?1:0
  actor.strength=pulse(p,0,.167,.856,1)
  const again=id===0&&p>.497
  const when=again?.604:[.368,.534,.483,.637,.627][id],age=p-when
  const warn=(p-(again?.497:.042))/(when-(again?.497:.042))
  warning.visible=fill.visible=warn>0&&warn<1
  fill.scale.setScalar(clamp(warn))
  const impact=ringDown(age,34,19)*(1-ease(age,.13,.235))
  const sign=again?-1:1,air=hop(age,0,.139)
  target.visible=p>0&&p<1;target.scale.setScalar(actor.strength)
  const push=id===4?1.02*pulse(p,.627,.816,.874,.999):sign*.32*pulse(age,0,.069,.084,.212)
  target.position.set(id===2?-.26*air:0,floor+(.161+(id===3?.16:0))*air,distance+push)
  target.rotation.set(sign*.78*impact,0,id===2?.62*impact:0)
  const breath=sin(t*2.86)
  body.position.set(0,0,0);body.rotation.set(0,0,0)
  still.set(1,1+.012*breath,1)
  if(id===0)still.y+=-.055*charge(p)+.043*ringDown(p-.243,43,17)-.043*hop(p,.81,.948)
  if(id===1){
   body.position.y=.085*breath+1.31*rise(p)+.133*ringDown(p-.409,38,9)
   body.position.z=distance*pulse(p,.072,.368,.666,.963)
   body.rotation.x=.176*hop(p,.072,.345)-.15*hop(p,.688,.956)
   body.rotation.z=.054*sin(2*t)+.11*ringDown(p-.367,43,7)
   glow.position.copy(body.position);glow.position.y+=.61;glow.intensity=.22+2.55*rise(p)
   get('paper').material.emissive.setRGB(.274,.041,.002).multiplyScalar(rise(p))
   get('core').material.emissive.setRGB(1,.49,.03).multiplyScalar(rise(p))
  }
  if(id===2)still.y-=.083*hop(p,.081,.426)+.047*hop(p,.473,.712)
  if(id===3){
   body.position.y=.285*hop(p,.248,.431)
   still.y+=.086*puff(p)-.143*hop(p,.083,.248)-.173*ringDown(p-.431,54,16)
   still.x=still.z=1/Math.sqrt(still.y)
  }
  if(id===4){
   body.position.y=.077*breath+.176*coil(p)+.062*ringDown(p-.451,32,8)
   still.z=1-.163*coil(p)+.067*hop(p,.404,.755)
   body.rotation.z=.047*sin(t*2.4)-.069*coil(p)
  }
  for(const fn of moves)fn(t,p)
  expression(t,p)
  const stride=t*6.75
  if(id===0){
   const swat=pulse(p,.158,.241,.28,.491),catchOrb=arc(p,.798,.929)
   still.y+=.033*run*sin(stride*2)-.072*swat
   // Drive the upper leg and paw with the same stride, with a flexing hock.
   const steps=[]
   for(const s of sides){
    const m=get('hind'+s),u=(stride/(2*pi)+(s>0?.5:0)+.17)%1
    const swing=Math.min(1,u/.395),lift=run*sin(pi*swing)**2
    const advance=run*.175*(u<.395?-cos(pi*swing):cos(pi*(u-.395)/.605))
    const rise=.146*lift
    m.position.set(.498*s,.33-ground+rise-.01084,-.628+advance)
    m.rotation.x=.165*lift*sin(2*pi*swing)
    steps.push({advance,rise,lift})
   }
   const coat=get('lion coat')
   if(run||coat.userData.stepping){
    deform(coat,(g,i,x,y,z)=>{
     const leg=steps[x<0?0:1],w=ease(-z,.082,.419)*ease(Math.abs(x),.056,.312)
     const bend=w*(1-ease(y,.32,1.046))
     const knee=bend*(1-bend)*leg.lift
     g.setXYZ(i,x+.054*Math.sign(x)*knee,y+bend*(leg.rise-.01084*run),z+bend*leg.advance+.21*knee)
    })
    coat.userData.stepping=!!run
   }
   const foot=get('fore')
   foot.position.z=.323+.138*run*cos(stride);foot.position.y=.437-ground+.148*run*Math.max(0,sin(stride))
   get('mane').rotation.z=-.127*swat+.138*catchOrb+.054*run*sin(stride)
   get('mane').rotation.x+=.106*catchOrb
   get('tail').rotation.x=.483*swat-.231*catchOrb
   get('batting paw').rotation.z=.341*swat-.122*catchOrb
   const orb=get('orb')
   orb.position.z+=.166*run*cos(stride);orb.rotation.x+=run*t*3.5
   for(let j=0;j<2;j++)sweepTrail(trail[j],.637*pulse(p,.246,.316,.786,.859),(u,w)=>{
    const d=lob(p-u*.068),a=p*53-4*u+j*pi
    return V(.526*(1-d)+.201*sin(a),.375+.154*cos(a)+.046*w,.941+3.388*d)
   })
  }
  if(id===1){
   body.position.y+=.139*run*sin(t*4.4)
   body.rotation.x+=.166*run-.075*rise(p)
   const flare=pulse(p,.166,.386,.413,.517)
   still.y+=.145*flare-.084*arc(p,.41,.552)
   still.x=still.z=1/Math.sqrt(still.y)
   for(let s of sides)get('glove'+s).rotation.x=-.619*rise(p)+.374*run*sin(stride+s)
   get('silk tassel').rotation.x+=.628*run+.182*ringDown(p-.61,45,9)
   for(let j=0;j<2;j++)sweepTrail(trail[j],.78*pulse(p,.39,.486,.56,.706),(u,w)=>{
    const a=39*p-5*u+pi*j,r=.151+u*.549
    return V(r*sin(a),1.999-2.41*u*u+.053*w,distance+r*cos(a))
   })
  }
  if(id===2){
   const staff=get('bamboo')
   for(let s of sides){
    const m=get('boot'+s),phase=stride+s*pi/2
    m.position.set(s*.328,.542-ground+.114*run*Math.max(0,cos(phase)),.151*run*sin(phase))
    m.rotation.x=.293*run*sin(phase);m.rotation.y=s*.236*charge(p)
   }
   staff.position.y+=run*.061*sin(stride*2)+.576*pulse(p,.549,.645,.767,.929);staff.position.y=Math.max(staff.position.y,1.49*Math.abs(sin(staff.rotation.z))+.107)
   staff.rotation.z+=.086*run*sin(stride)
   get('brush').rotation.x=.166*run*sin(stride+.08)-.226*pulse(p,.397,.569,.61,.913)
   get('mask').rotation.z+=.114*arc(p,.412,.614)
   still.y+=.046*run*Math.abs(sin(stride))-.056*arc(p,.273,.451)
   for(let j=0;j<2;j++)sweepTrail(trail[j],.77*pulse(p,.412,.454,.507,.564),(u,w)=>{
    const f=p-.055*u,a=sweep(f)+j*pi,k=1.436+w*.111
    return V(-.084*sin(a*2)+k*cos(a),staff.position.y*still.y+.072*w,staff.position.z+k*sin(a))
   })
  }
  if(id===3){
   let hopCycle=run*Math.max(0,sin(t*5.26))
   body.position.y+=.477*hopCycle+.194*hop(p,.248,.431)
   still.y-=.082*run*Math.max(0,-sin(t*5.26))
   const bell=get('bell')
   bell.rotation.x=.156*hopCycle+.143*ringDown(p-.431,61,10)
   for(let s of sides){
    const m=get('hand'+s)
    m.rotation.x=-.822*(hopCycle+hop(p,.248,.431))
    m.rotation.z=s*.188*puff(p)
   }
   for(let j=0;j<2;j++)sweepTrail(trail[j],.634*pulse(p,.425,.471,.592,.684),(u,w)=>{
    const a=pi*(2*u+j),r=.975+(p-.419)*6.8+j*.102
    return V(r*sin(a),.188+.128*j+.041*w+.073*cos(8*a),r*cos(a))
   })
  }
  if(id===4){
   const wind=pulse(p,.394,.506,.668,.852),h=get('dragon')
   const sway=x=>(.042+.079*run+.049*wind)*sin(4.051*t-2.703*x)
   const pushZ=h.position.z-.371
   body.position.y+=.083*run*sin(4*t)
   h.position.y=1.768-ground+sway(-.739)
   h.rotation.z=.076*sin(3*t)-.127*coil(p)
   const tail=get('tail')
   tail.position.y=1.025-ground+sway(1.644)
   deform(get('spine'),(g,i,x,y,z)=>{
    const k=ease(y,1.069,1.852)*(1-ease(x,-.54,.053))
    g.setXYZ(i,x,y+sway(x)*ease(y,.606,1.04),z+k*pushZ)
   })
   for(const part of body.children)if(part.name==='fin'){
    if(part.userData.rest===undefined)part.userData.rest=part.position.y
    part.position.y=part.userData.rest+sway(part.position.x)
   }
   for(const part of h.children)if(part.name==='whisker')deform(part,(g,i,x,y,z)=>{
    const k=ease(Math.abs(x+.739),.314,1.195)
    g.setXYZ(i,x,y+k*(.071*sin(t*4.23-x*3)+.091*wind),z-.334*wind*k)
   })
  }

  for(const [s,upper,lower,joint,band] of arms){
   const staff=get('bamboo'),a=V(s*.47,1.092-ground,.183),b=V(s*.331,0,0).applyQuaternion(staff.quaternion).add(staff.position)
   const d=b.clone().sub(a).normalize(),normal=V(s*.76,-1,0)
   normal.addScaledVector(d,-normal.dot(d)).normalize()
   const elbow=joint.position.lerpVectors(a,b,.5).addScaledVector(normal,Math.max(.066,.393-.297*a.distanceTo(b)))
   for(const [m,x,y] of [[upper,a,elbow],[lower,elbow,b]]){
    m.position.lerpVectors(x,y,.5);m.scale.y=.5*x.distanceTo(y)+.093
    m.quaternion.setFromUnitVectors(up,y.clone().sub(x).normalize())
   }
   band.position.lerpVectors(elbow,b,.62);band.quaternion.copy(lower.quaternion);band.scale.y=.055
  }
  waves.forEach((m,i)=>{
   const u=(p-.431-i*.052)/.294
   m.visible=u>=0&&u<=1
   if(!m.visible)return
   m.material.opacity=.93*(1-ease(u,.67,1))
   m.scale.setScalar(.399+3.83*u);m.position.y=.105+i*.102+.08*sin(pi*u)
  })
  if(id===4){
   const head=get('dragon'),origin=V(0,-.078,.742).applyQuaternion(head.quaternion).add(head.position).multiply(still).applyQuaternion(body.quaternion).add(body.position)
   get('tail').rotation.z+=.36*ringDown(p-.475,26,6)
   ribbons.forEach((m,k)=>{
    const start=clamp((p-.602)/.213),end=clamp((p-.414)/.213)
    m.visible=end>start
    if(!m.visible)return
    m.material.opacity=.94*pulse(p,.414,.491,.714,.815)
    const pos=m.geometry.attributes.position
    for(let j=0;j<=64;j++){
     const f=j/64,u=start+f*(end-start),a=k*2*pi/3+u*9-p*41,r=.045+.49*u,w=.091*sin(pi*f)
     for(let h=0;h<2;h++){
      const q=r+(h?1:-1)*w
      pos.setXYZ(2*j+h,origin.x*(1-u)+q*cos(a),origin.y*(1-u)+.31*u+q*sin(a),origin.z*(1-u)+(distance+push)*u+.39*q*sin(a))
     }
    }
    pos.needsUpdate=true
   })
  }
  sparks.forEach((m,i)=>{
   const a=i*2.4
   if(id===1){
    const birth=.398+i*.0047,u=(p-birth)/.189,r=.086+(.43+.35*sin(i*3.71))*u
    m.visible=u>0&&u<1.34
    if(!m.visible)return
    m.position.set(sin(a)*r,u<1?floor+2.6*(1-u*u):floor+.215*hop(u,1,1.34),distance+r*cos(a))
    m.scale.set(.74,.72+1.78*Math.min(u,1),.74).multiplyScalar(1-ease(u,.933,1.34))
   }else if(id===0&&i<12){
    const d=lob(p-i*.003)
    m.visible=d>.01&&d<.995
    m.position.set(.526*(1-d)+.154*sin(a),.19+.118*cos(a),.941+3.388*d)
    m.scale.setScalar(.94-i*.072)
   }else{
    const dust=id===3&&i<15,u=(dust?p-.431:age)/(.149+.05*sin(i))
    m.visible=u>0&&u<1
    if(!m.visible)return
    const r=(dust?.8:.093)+.62*u
    m.position.set(sin(a)*r,floor+(dust?.03:.53)*(1-u)+(.32+.42*(i%3))*4*u*(1-u),(dust?0:distance)+r*cos(a)+push)
    m.scale.setScalar(.96*(1-u));m.rotation.z=a+u*5
   }
  })
 }
 actor.pose(0)
 return actor
}
return {make,roster,realms}
})(THREE)
