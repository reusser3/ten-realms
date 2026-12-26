/* The five henchmen of the Desert realm: shapes and basic movement, from Ian's henchmen gallery (concepts/henchmen).
   Y is up, they face +z, feet at zero. make(index, true) leaves out the practice target. Menacing moves, lines and game patterns are in desert.js. */
Henchmen.models.desert = (T => { const east=true
const realms=['desert'],roster=[
['Sun Scarab','Opens its wing cases to reflect a beam of sunlight.'],
['Dune Snapper','Burrows into sand and erupts claws first.'],
['Mirage Fox','Leaves two fading decoys as it dashes past.'],
['Cactus Jack','Puffs up and fires needles through gaps in its flowers.'],
['Urn Warden','Tilts its urn and pours out a rolling wave of sand.']]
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
  const tint=(east?[0x63f4e9,0xffce45,0xffce34,0xffbd36,0x66f5ff]:[0x79eaff,0x4ff0e0,0x84d8fe,0x73c8fa,0xa8f4ff])[id]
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
  joints.push({name,x,y,z,parts:root.children.slice(start),pose:pose||(()=>{})})
 }
 const {sin,cos}=Math
 const ease=(p,a,b)=>{let x=Math.max(0,Math.min(1,(p-a)/(b-a)));return x*x*(3-2*x)}
 const pulse=(p,a,b,c,d)=>ease(p,a,b)-ease(p,c,d)
 const moss=0x619638, plum=0x502752, raspberry=0xcf2852, mint=0x79f3d8, honey=0xffce56
 const brass=0xe0ab3a, bronze=0xad602b, wine=0xb62b26, stone=0xf3ead6, ochre=0xd6ac69
 const snow=0xf7fcff,ice=0xa8e4f7,steel=0xaab4be,ocean=0x2f4665,leather=0x563521,cyan=0x4ff0e0,amber=0xf0b83a,royal=0x2a4fa0,sea=0x2fa0b0,sand=0xe9c288,clay=0xc8743a,night=0x26242e
 const quad=east?id===2:id<=1
 const ram=!east&&id===1
 function fluff(x,y,z,w,h,r,c){
  let pts=[]
  circle(18,(a,b,t,i)=>pts.push([x+a*w,y-.056*b,z+b*h,r,r*(1+.073*cos(i*3)),r]))
  sculpt(c,pts,.067,.025)
 }
 function band(y,r,c,k=.042,z=0){return ring(c,0,y,z,r,k,true)}
 function toe(x,y,z,c,r=1){
  sculpt(c,[[x,y,z,.221*r,.165*r,.259*r],...[-1,0,1].map(j=>[x+.122*j*r,y-.035*r,z+(.172-.027*j*j)*r,.094*r,.107*r,.127*r])],.05,.023)
 }
 function rune(x,y,z,k,c){
  path(c,.017*k,[x,y-.128*k,z],[x,y+.125*k,z],[x+.086*k,y+.043*k,z],[x,y-.009*k,z],[x-.082*k,y+.065*k,z])
 }
 if(quad){
  const fur=east?0xd47a32:ram?0xe7d9bf:0x465f83,limb=ram?leather:fur,mask=east?night:ram?0x39292a:0x263951
  const coat=[[0,.895,-.143,.596,.539,.911],[0,1.07,.338,.573,.634,.626]]
  if(ram)for(let j=0;j<4;j++)circle(12,(a,b,t,i)=>coat.push([a*.483,.953+b*.415,-.784+j*.342,.238,.224,.246]))
  if(!east&&!ram)coat.push([0,1.076,.084,.682,.719,.723])
  sculpt(fur,coat,.103,.028)
  for(let s of sides)for(let f of sides){
   const x=s*.411,z=f*.534-.085
   joint('leg'+s+f,x,.824,z,()=>{
    sculpt(limb,[[x,.697,z,.245,.417,.277],[x,.411,z-.064*f,.173,.307,.194],[x,.246,z,.163,.164,.181]],.084,.024)
    if(ram)fillet(dark,x,.135,z+.057,.201,.268)
    else toe(x,.163,z+.087,east?night:snow)
    ring(east?amber:steel,x,.331,z-.02*f,.178,.036,true)
    if(!ram)for(let j=-1;j<=1;j++)ball(mask,x+j*.116,.109,z+.356-.025*j*j,.032,.054,.052)
   })
  }
  joint('tail',0,.931,-.762,()=>{
   if(ram)ball(stone,0,1.007,-1.084,.21,.221,.226)
   else{
    const pts=[]
    for(let i=0;i<=29;i++){
     let u=i/29,r=.115+.221*sin(pi*u)**.7-.082*u
     pts.push([.846*sin(u*2.27),.823+u*u*1.105,-.787-.655*sin(u*2.225),r,r,r])
    }
    paintSkin(sculpt(white,pts,.051,.025),(x,y,z)=>[fur,east?pearl:snow,ease(y+.12*sin(17*x),1.26,1.39)])
   }
  })
  if(!east&&!ram){band(.91,.607,leather,.067,-.219).rotation.x=.173;for(let s of sides)jewel(s*.56,1.176,.846,.094,ruby)}
  fluff(0,1.058,.45,.544,.505,.148,ram?stone:east?night:snow)
  for(let i=-4;i<=4;i++){
   let a=i*.338
   petal(east?i%2?amber:sea:ram?ocean:0x305982,.595*sin(a),.934,.48+.562*cos(a),.124,.261,.073,pi+.376*a)
  }
  jewel(0,.926,1.106,.139,east?ruby:cyan)
  joint('head',0,1.344,.474,()=>{
   const skull=sculpt(white,[[0,1.58,.632,.694,.608,.611],[0,1.397,.992,.519,.351,.365],[0,1.404,1.272,ram?.337:east?.294:.341,.185,.212]],.087,.022)
   paintSkin(skull,(x,y,z)=>[ram?mask:fur,ram?0xbd8658:pearl,ease(z-.579*y+.17*Math.abs(x),.301,.431)])
   for(let s of sides){
    if(!ram){
     const h=east?.523:.341
     petal(mask,s*.482,2.073,.557,.247,h,.165,-s*.363)
     petal(east?amber:ice,s*.497,2.098,.679,.139,h*.7,.068,-s*.363)
     for(let j=0;j<3;j++)petal(j===1?mask:fur,s*(.503+.044*j),1.337+.134*j,.772,.144,.238,.094,-s*2.041)
     if(east)ring(amber,.638*s,2.193,.633,.083,.024)
    }else{
     const spiral=[]
     for(let j=0;j<=44;j++){
      const a=j*.144,r=.49-.0059*j
      spiral.push([s*(.594+.0076*j),1.638+r*cos(a),.533+r*sin(a)])
     }
     horn(ochre,.176,...spiral)
     for(let j=3;j<29;j+=4){
      const m=ring(leather,...spiral[j],.173*Math.sqrt(1-(j/44)**2),.019)
      m.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),new T.Vector3(...spiral[j+1]).sub(new T.Vector3(...spiral[j])).normalize())
     }
     petal(leather,s*.559,1.477,.501,.145,.301,.092,-s*1.964)
    }
    ball(pearl,s*.137,1.353,1.371,.17,.117,.116)
    if(!ram)fang(s*.17,1.241,1.409,.763)
    for(let i=0;i<3;i++)ball(dark,s*(.161+.046*i),1.368-.032*(i%2),1.48-.014*i,.012)
   }
   if(!east&&!ram){for(let s of sides){for(let j=0;j<4;j++)petal(j%2?steel:snow,s*(.394+.076*j),1.334+.101*j,.925-.036*j,.146,.297,.084,-s*2.492);ball(0x27394c,s*.154,1.432,1.371,.211,.14,.119)}
    path(0x2f7fc0,.049,[-.11,2.171,.63],[-.084,2.118,.926],[0,1.991,1.052],[.068,1.873,1.134])}
   face(1.64,1.192,.923,0,false)
   petal(ink,0,1.451,1.469,.141,.101,.069,pi)
   if(east){
    for(let s of sides)for(let j=0;j<3;j++)petal(j%2?amber:sea,s*(.404+j*.062),1.838+.042*j,1.048-.085*j,.053,.151,.042,-s*1.042)
    jewel(0,1.955,1.13,.109,ruby)
   }else if(ram){
    ball(pearl,0,2.112,.61,.372,.138,.283);fluff(0,2.012,.607,.324,.271,.166,pearl)
    rune(0,1.939,1.124,1.14,cyan)
    for(let j=-1;j<=1;j++)petal(stone,j*.091,1.161,1.201,.104,.235,.063,pi+j*.184)
   }else for(let s of sides)for(let j=0;j<2;j++)petal(ice,s*(.318+.103*j),1.885,1.113-.072*j,.049,.139,.052,-s*.54)
  })
  joint('jaw',0,1.306,1.112,()=>{
   ball(mask,0,1.247,1.247,.271,.118,.184)
   ball(0xb75454,0,1.291,1.327,.194,.064,.126)
  })
 }
 if(id===0){
  sculpt(night,[[0,.883,-.121,.744,.61,.867],[0,1.16,.51,.626,.523,.502]])
  for(let s of sides){
   for(let j=-1;j<=1;j++){
    let z=j*.459-.099
    joint('leg'+s+j,s*.489,.777,z,()=>{
     path(night,.093,[s*.469,.772,z],[s*.887,.558,z+j*.13],[s*.948,.176,z+j*.191])
     ball(amber,s*.861,.594,z+j*.122,.138)
     ball(royal,s*.954,.12,z+j*.195,.149,.119,.189)
    })
   }
   joint('wing'+s,s*.172,1.373,.188,()=>{
    const m=ball(white,s*.404,1.121,-.194,.448,.613,.844,-s*.309)
    m.geometry=new T.SphereGeometry(1,96,64)
    paintSkin(m,(x,y,z)=>[royal,amber,ease(cos(16*z+3*y),.49,.608)])
    ball(amber,s*.736,1.258,-.197,.141,.302,.401)
    ball(sea,s*.749,1.277,-.18,.14,.241,.326)
    ball(amber,s*.401,1.644,-.188,.179,.121,.463)
   })
   horn(amber,.057,[s*.276,1.489,.568],[s*.567,1.78,.547],[s*.533,1.976,.638])
   ball(ruby,s*.535,1.976,.638,.093)
   fang(s*.234,.964,.977,.86)
  }
  band(.708,.652,amber,.056)
  face(1.223,.966,.923,0,false)
  ring(amber,0,1.615,.901,.187,.043)
  jewel(0,1.615,.901,.176,ruby)
  ball(gold,0,1.642,-.184,.309).name='sun'
 }
 if(id===1){
  sculpt(clay,[[0,.747,-.095,.848,.549,.695],[0,1.021,.089,.756,.471,.58]])
  ball(sand,0,.671,.404,.607,.294,.273)
  for(let s of sides){
   for(let j=-1;j<=1;j++)joint('leg'+s+j,s*.532,.573,.387*j-.142,()=>{
    let z=.409*j-.142
    sculpt(0xaa4434,[[s*.757,.427,z,.239,.223,.142],[s*.901,.263,z,.157,.222,.128],[s*.925,.104,z+.054,.109,.103,.161]])
   })
   joint('claw'+s,s*.667,.94,.048,()=>{
    path(clay,.156,[s*.592,.911,.082],[s*1.09,.818,.352],[s*1.141,1.023,.581])
    ball(brass,s*1.066,.869,.426,.181)
    sculpt(ruby,[[s*1.179,1.213,.674,.345,.366,.311],[s*1.315,1.474,.736,.193,.309,.164]])
    horn(ruby,.158,[s*1.32,1.521,.74],[s*1.308,1.757,.741],[s*1.168,1.878,.764])
    ball(amber,s*1.189,1.208,.962,.091,.091,.027)
   })
   joint('pinch'+s,s*1.114,1.323,.714,()=>{
    horn(0xf26538,.147,[s*1.113,1.331,.716],[s*.982,1.594,.741],[s*1.064,1.793,.782])
   })
  }
  face(1.119,.641,1.032)
  band(1.362,.564,sea,.071,.078);band(1.452,.503,pearl,.118,.078)
  ball(pearl,0,1.516,.079,.555,.265,.475)
  petal(sea,.083,1.882,.253,.152,.393,.086,-.343)
  jewel(0,1.529,.592,.141,ruby)
 }
 if(id===3){
  const cactus=m=>paintSkin(m,(x,y,z)=>[0x307d50,0x78b93c,.5+.5*cos(14*Math.atan2(x,z))])
  cactus(sculpt(white,[[0,1.133,0,.722,.963,.611],[0,1.57,0,.694,.58,.595]],.087,.023))
  for(let s of sides){
   toe(s*.31,.163,.129,leather)
   joint('arm'+s,s*.521,1.068,0,()=>{
    sculpt(0x50a154,[[s*.778,1.053,0,.353,.204,.221],[s*1.026,1.274,0,.19,.414,.219]])
    for(let j=0;j<3;j++)spike(pearl,s*(.924+.102*j),1.696-.069*Math.abs(j-1),0,.046,.175,-s*(j-1)*.46)
   })
  }
  for(let j=0;j<5;j++){
   let x=.586*sin(j*1.257),z=.459*cos(j*1.257),y=1.952+.052*cos(j*3.1)
   circle(6,(a,b)=>ball(j%2?0xe44870:orange,x+a*.127,y+b*.128,z,.099,.093,.092))
   ball(gold,x,y,z+.063,.106)
  }
  for(let j=0;j<3;j++)circle(12,(a,b,r,i)=>{
   if(b>.5&&j===2)return
   const m=spike(pearl,a*.728,.89+j*.358,b*.62,.035,.204)
   m.rotation.order='YXZ';m.rotation.y=r;m.rotation.x=1.067
  })
  face(1.512,.54,.978)
  for(let s of sides){ball(0x38613c,s*.093,1.324,.602,.039,.024,.022);petal(0x23643a,s*.094,1.239,.619,.061,.152,.04,s*1.056)}
  band(.724,.632,0x8a2f4a,.111).scale.y=.86
  circle(14,(a,b,r,i)=>ball(i%2?pearl:amber,a*.729,.73,b*.626,.046))
  jewel(0,.734,.636,.124,sea)
 }
 if(id===4){
  for(let s of sides){
   joint('leg'+s,s*.355,.472,0,()=>{toe(s*.355,.164,.063,royal,1.291);ball(night,s*.349,.36,0,.218,.231,.238)})
  }
  joint('pot',0,.504,0,()=>{
   lathe(clay,0,0,0,[[0,.36],[.441,.364],[.54,.461],[.831,1.036],[.798,1.522],[.512,1.983],[.56,2.13],[.463,2.157],[.418,2.032],[0,1.982]])
   for(let [y,r,c] of [[.439,.502,brass],[.753,.728,royal],[.831,.763,amber],[1.712,.699,royal],[1.784,.659,amber],[2.123,.566,amber]])band(y,r,c,.061)
   fillet(sand,0,2.076,0,.487,.057)
   for(let s of sides){
    path(brass,.087,[s*.571,1.802,0],[s*1.044,1.768,0],[s*1.072,1.37,0],[s*.763,1.132,0])
    path(royal,.047,[s*.474,1.414,.68],[s*.666,1.168,.549],[s*.56,1.017,.629])
   }
   circle(16,(a,b,r,i)=>ball(i%2?sea:pearl,.787*a,.938,.787*b,.066))
   face(1.35,.818,1.11)
   jewel(0,1.74,.715,.139,sea)
  })
 }

 root.updateMatrixWorld(true)
 const bounds=new T.Box3().setFromObject(root)
 bounds.min.y=0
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
 const floor=0
 const distance=(east?[3.38,3.01,3.41,3.15,3.32]:[3.36,3.23,3.54,3.39,3.14])[id]
 const warning=piece(new T.RingGeometry(.493,.586,48),red)
 warning.rotation.x=-pi/2;warning.material=new T.MeshBasicMaterial({color:0xff301d,side:T.DoubleSide});warning.castShadow=false
 const fill=piece(new T.CircleGeometry(.52,48),red)
 warning.name=fill.name='warn'
 fill.rotation.x=-pi/2;fill.material=new T.MeshBasicMaterial({color:0xff4621,transparent:true,opacity:.31,depthWrite:false})
 warning.position.set(0,floor+.037,distance);fill.position.copy(warning.position)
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
 const get=fetchPart,head=get('head'),clamp=x=>Math.min(1,Math.max(0,x)),slide=(p,a,b)=>clamp((p-a)/(b-a))
 function attach(child,parent){child.position.sub(parent.position);parent.add(child)}
 if(quad)attach(get('jaw'),head)
 if(east&&id===1)for(let s of sides)attach(get('pinch'+s),get('claw'+s))
 const fx=[],ghosts=[]
 for(let i=0;i<24;i++){
  const m=piece(new T.IcosahedronGeometry(1,0),east?i%2?amber:sand:i%2?ice:snow);m.castShadow=false;fx.push(m)
 }
 for(let i=0;i<3;i++)ribbon(36,east?i===0?0xffec82:0xfffbe0:i?0x70e6ff:0xf7ffff)
 if(east&&id===2){
  for(let i=0;i<2;i++){
   let m=body.clone();m.traverse(o=>{if(o.material){o.material=o.material.clone();o.material.transparent=true;o.material.depthWrite=false;o.material.emissive.setHex(i?0xcc6b13:0x198e95);o.castShadow=false}})
   actor.add(m);ghosts.push(m)
  }
 }
 const volley=[]
 if(east&&id===3)for(let j=-3;j<=3;j++){
  let m=piece(new T.ConeGeometry(.051,.56,12),pearl)
  m.rotation.order='YXZ';m.rotation.x=pi/2;m.rotation.y=j*.317
  dot(m,orange,0,-.191,0,.073,.111,.073);volley.push(m)
 }
 let rock
 if(ram){
  rock=piece(new T.DodecahedronGeometry(1,0),0x536581)
  dot(rock,snow,0,.646,0,.84,.32,.84)
 }
 const shards=[]
 if(!east&&(id===2||id===4))for(let i=0;i<14;i++){
  const m=piece(new T.IcosahedronGeometry(1,0),i%2?0x85d4f0:ice)
  shards.push(m)
 }
 function strip(i,amount,start,end,width){
  sweepTrail(trail[i],amount,(u,w)=>start.clone().lerp(end,u).add(V(w*width*(i?1:.24),w*width*(i?.31:1),0)))
 }
 actor.pose=(t,p=0,walk=false)=>{
  const run=walk?1:0,phase=t*7.47,breath=sin(t*3.43)
  const hit=(east?[.476,.533,.432,.586,.638]:[.539,.573,.561,.468,.683])[id],age=p-hit
  actor.strength=pulse(p,0,.163,.854,1)
  const warn=slide(p,.048,hit),kick=arc(age,0,.166)
  warning.visible=fill.visible=warn>0&&warn<1;fill.scale.setScalar(warn)
  target.visible=actor.strength>0;target.scale.setScalar(actor.strength)
  target.position.set(0,.203*kick,distance+.371*pulse(age,0,.066,.106,.213));target.rotation.x=.456*kick
  body.position.set(0,0,0);body.rotation.set(0,0,0);still.set(1,1+.013*breath,1)
  expression(t,p)
  for(const m of trail)m.visible=false
  if(quad){
   const wind=arc(p,.039,.331),lunge=pulse(p,.244,.39,.583,.77),back=arc(p,.685,.945)
   const sprint=east?pulse(p,.227,.289,.598,.714):ram?pulse(p,.18,.259,.58,.678):pulse(p,.279,.364,.434,.489)
   const gate=run+sprint+.65*back
   for(let s of sides)for(let f of sides){
    const m=get('leg'+s+f),u=(walk?phase:p*62)+s*f*pi/2
    m.rotation.x=.58*gate*sin(u)+(ram||east?0:-f*.454*lunge)
    m.position.y=.824+.127*gate*Math.max(0,cos(u))
   }
   const jaw=get('jaw')
   head.rotation.set(.046*breath+.091*run*sin(phase),.05*sin(2.76*t),.042*sin(t*2))
   get('tail').rotation.z=.18*sin(t*3.68)+.375*lunge
   body.position.y=.082*gate*Math.abs(sin(walk?phase:p*62))
   still.y-=.177*wind+.096*arc(p,.581,.736)
   jaw.rotation.x=.133+.43*lunge
   if(east){
    head.rotation.x+=.194*wind-.136*lunge
    body.position.z=4.061*pulse(p,.241,.618,.665,.959)
    body.position.x=.257*sin(11*p)*actor.strength+1.27*arc(p,.639,.959)
    ghosts.forEach((m,i)=>{
     const s=i?1:-1,q=p-.051*(i+1)
     m.visible=p>.117&&p<.775
     m.position.set(s*1.107*pulse(p,.117,.303,.611,.778),.12*Math.abs(sin(62*q)),3.477*ease(q,.241,.618))
     m.rotation.y=s*.196*sin(p*7)
     if(m.visible)m.traverse(o=>{if(o.material)o.material.opacity=.51*pulse(p,.117,.338,.445,.731)})
     for(let a of sides)for(let f of sides)m.getObjectByName('leg'+a+f).rotation.x=.552*sin(q*62+a*f*pi/2)
    })
   }else if(ram){
    const bank=slide(p,.209,.411),out=slide(p,.411,.63),home=ease(p,.669,.972)
    rock.visible=actor.strength>0;rock.position.set(-2.059,.442,1.746);rock.scale.set(.684,.612,.773).multiplyScalar(actor.strength)
    body.position.set(-1.057*bank+1.057*out,.193*arc(p,.373,.501)+body.position.y,1.157*bank+.852*out-2.009*home)
    body.rotation.y=-.745*pulse(p,.07,.191,.373,.452)+.786*pulse(p,.392,.464,.527,.612)
    body.rotation.z=-.19*arc(p,.391,.514);head.rotation.x+=.558*pulse(p,.048,.186,.556,.712)
   }else{
    const howl=pulse(p,.028,.172,.221,.342)
    head.rotation.x+=-.855*howl+.348*lunge
    jaw.rotation.x+=.609*howl
    still.y+=.224*howl-.155*lunge
    body.position.z=2.13*pulse(p,.353,.616,.651,.948)
    for(let i=0;i<3;i++){
     const u=slide(p,.095+.046*i,.301+.046*i)
     sweepTrail(trail[i],sin(pi*u), (f,w)=>V((.227+.62*u)*sin(2*pi*f),1.98+.847*u+.332*cos(2*pi*f)+w*.034,1.447+.723*u-.274*cos(2*pi*f)))
    }
   }
   if(east||!ram)for(let s of sides)strip(s<0?1:2,.81*lunge,V(s*.44,.113,body.position.z-.211),V(s*.619,.061,body.position.z-1.621),.11)
  }else if(east&&id<2){
   for(let j=-1;j<=1;j++)for(let s of sides){
    const leg=get('leg'+s+j),cycle=phase+j*2.212+s*1.571
    leg.rotation.x=.51*run*sin(cycle)
    leg.position.y=(id===0?.777:.573)+.123*run*Math.max(0,cos(cycle))
   }
   body.rotation.z=run*.064*sin(phase)
   if(id===0){
    const open=pulse(p,.04,.306,.725,.95),flare=pulse(p,.24,.428,.608,.767)
    for(let s of sides){
     const w=get('wing'+s)
     w.rotation.z=s*(1.448*open+.061*sin(5*t)+.13*run)
     w.rotation.y=-s*.656*open;w.position.x=s*(.172+.288*open);w.position.y=1.373+.172*open
    }
    body.position.y=.326*open+.049*run*Math.abs(sin(phase))
    body.rotation.x=-.148*open+.17*arc(p,.421,.593)
    const sun=get('sun')
    sun.material.emissive.setRGB(1,.61,.056).multiplyScalar(flare*2.11)
    const origin=sun.position.clone().multiply(still).applyQuaternion(body.quaternion).add(body.position)
    strip(0,flare,V(-.61,3.931,-1.16),origin,.157)
    for(let j=1;j<=2;j++){
     const end=V(0,.827,distance)
     strip(j,pulse(p,.375,.454,.612,.709),origin.clone().lerp(end,ease(p,.586,.709)),origin.clone().lerp(end,ease(p,.375,.476)),j===1?.203:.076)
    }
   }else{
    const sink=pulse(p,.055,.224,.429,.522),burst=arc(p,.518,.702)
    body.position.set(.122*sin(p*76)*sink,-2.168*sink+.492*burst,1.987*pulse(p,.221,.424,.707,.985))
    body.rotation.x=.172*arc(p,.049,.203)-.254*burst
    for(let s of sides){
     const claw=get('claw'+s)
     claw.rotation.x=.119*sin(phase+s)-1.241*pulse(p,.394,.481,.498,.557)+.769*pulse(p,.509,.568,.635,.837)
     claw.rotation.y=-s*.951*pulse(p,.454,.551,.612,.828)
     claw.rotation.z=s*.61*pulse(p,.441,.523,.586,.782)
     get('pinch'+s).rotation.z=s*(.092*sin(t*4)+.36*arc(p,.392,.529)-.371*arc(p,.537,.682))
    }
   }
  }else if(east&&id===3){
   const puff=pulse(p,.052,.376,.411,.484),pop=arc(p,.411,.609)
   still.set(1+.276*puff-.047*pop,1-.143*puff+.108*pop,1+.276*puff)
   const h=run*Math.max(0,sin(phase));body.position.y=.293*h+.147*pop
   for(let s of sides)get('arm'+s).rotation.z=s*(.72*puff-.33*pop+.12*sin(t*3+s)+.143*h)
   volley.forEach((m,j)=>{
    const u=(p-.413)/.173,a=(j-3)*.317
    m.visible=u>0&&u<(j===3?1:1.4)
    m.position.set((.793+2.357*u)*sin(a),1.177+.23*sin(pi*u)-.31*u*u,(.793+2.357*u)*cos(a))
   })
  }else if(east){
   const pot=get('pot'),tilt=pulse(p,.232,.389,.623,.797)
   pot.rotation.x=.051*breath+.764*tilt-.182*arc(p,.03,.237)
   pot.rotation.z=.074*run*sin(phase)
   body.position.y=.081*run*Math.abs(sin(phase))+.219*tilt
   for(let s of sides){
    const foot=get('leg'+s)
    foot.position.z=.181*run*sin(phase+s*1.571);foot.position.y=.472+.123*run*Math.max(0,s*cos(phase))
   }
   const lip=V(0,1.586,.041).applyQuaternion(pot.quaternion).add(pot.position).add(body.position)
   for(let j=0;j<3;j++)sweepTrail(trail[j],.934*pulse(p,.333,.421,.577,.666),(u,w)=>{
    const v=u*ease(p,.333,.459)
    return V(.259*w+.054*(j-1),lip.y*(1-v*v)+.126*w+.031*sin(21*u-t*17),lip.z+.674*v+.091*j)
   })
  }else if(id===2){
   const rise=pulse(p,.018,.274,.297,.482),glide=pulse(p,.292,.436,.605,.769)
   body.position.set(0,1.283*rise+.171*glide+.114*breath,3.248*pulse(p,.329,.664,.713,.978))
   body.rotation.x=.233*run+.629*glide+.197*arc(p,.285,.448)
   for(let s of sides)get('wing'+s).rotation.z=s*(.171+.589*sin(t*11.59)*(1-glide)+.311*glide)
  }else if(id===3){
   const toss=pulse(p,.244,.361,.381,.493),catchIt=arc(p,.709,.851)
   still.y+=-.161*arc(p,.031,.264)+.102*toss-.126*catchIt
   body.rotation.z=.034*sin(t*3.37)+run*.081*sin(phase)
   for(let s of sides)get('flipper'+s).rotation.z=s*(.336*run*sin(phase)+.933*toss-.256*catchIt)
   const m=get('shield'),u=slide(p,.294,.785),z=sin(pi*u)
   m.position.set(.468*sin(2*pi*u),2.007-.942*z+.336*sin(2*pi*u)**2,.395+2.341*z)
   m.rotation.set(.133*z,u*8*pi,.211*sin(2*pi*u)+.043*sin(t*3))
  }else{
   const raise=pulse(p,.056,.361,.395,.518),slam=arc(p,.481,.659)
   head.rotation.x=.053*breath-.317*raise+.297*slam
   still.y+=.072*raise-.168*slam
   for(let s of sides){
    const a=get('arm'+s),leg=get('leg'+s),u=phase+s*pi/2
    a.rotation.x=s===1?-.987-1.961*raise+.443*pulse(p,.447,.518,.607,.846):-.251-.962*raise+.216*slam
    a.rotation.z=s*(.126+.157*raise)
    leg.position.set(s*.362,.65+.171*run*Math.max(0,cos(u)),.174*run*sin(u))
    a.rotation.x-=.242*run*sin(u)
   }
  }
  shards.forEach((m,i)=>{
   const u=i/13,show=id===2?pulse(p,.426+.182*u,.485+.182*u,.761,.891):pulse(p,.511+.172*u,.548+.172*u,.721+.061*u,.913)
   m.visible=show>0
   if(!m.visible)return
   m.position.set((i%2?1:-1)*.145,.046,id===2?.841+3.214*u:1.028+2.44*u)
   m.scale.set(.51*show,(id===2?.071:.491+.331*sin(9*i))*show,.371*show);m.rotation.z=.256*sin(8*i)
  })
  fx.forEach((m,i)=>{
   const a=2.4*i,u=age/(.136+.042*sin(i)),sandWave=east&&id===4,burrow=east&&id===1
   m.visible=u>0&&u<1
   if(sandWave){
    const f=slide(p,.441,.734),s=pulse(p,.432,.515,.661,.764)
    m.visible=s>0
    m.position.set((i%6-2.5)*.186,.104+.172*Math.floor(i/6)*s,2.081+1.794*f+.14*cos(i*4+t*16))
    m.scale.set(.214,.222,.259).multiplyScalar(s);m.rotation.x=t*11
   }else if(burrow&&p>.081&&p<.663){
    m.visible=true
    const q=(i*.317+5*p)%1,r=.41+q*.887
    m.position.set(r*sin(a),.034+.811*4*q*(1-q)*(.237+arc(p,.399,.616)),body.position.z+r*cos(a))
    m.scale.setScalar(.122*sin(pi*q))
   }else if(m.visible){
    m.position.set(.746*u*sin(a),.212*(1-u)+.689*4*u*(1-u),distance+.547*u*cos(a))
    m.scale.setScalar(.077*(1-u))
   }
  })
 }
 actor.pose(0)
 return actor
}
return {make,roster,realms}
})(THREE)
