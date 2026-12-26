/* One rig for the henchmen of four realms: Pirate cove, Volcano forge, Sky islands and Undersea. From Ian's henchmen gallery (concepts/henchmen).
   Y is up, they face +z. make(index, true) leaves out the practice target. */
Henchmen.creatures = function (T,realm,warm,rows){ const east=warm
const realms=[realm],roster=rows.map(r=>[r[0],r[4]])
function make(id,wingman=false){
 const [,kind,,,,coat,trim,glow]=rows[id]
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
 const is=(...k)=>k.includes(kind),bird=is('parrot','phoenix','rook'),fish=is('angler','shark','puffer'),ray=is('kite','ray'),quad=is('turtle','dillo','dragon','ram'),arm=is('imp','storm','golem','keg'),hover=bird||fish||ray||is('storm','balloon','eel')
 const parts=[],flex=[]
 function pivot(key,x,y,z,build){joint(key,x,y,z,build);parts.push(key)}
 function plume(x,y,z,s,c,w=.11){horn(c,w,[x,y,z],[x+.16*s,y+.24,z-.08],[x+.23*s,y+.47,z-.29])}
 function down(c,x,y,z,r,h){let a=spike(c,x,y,z,r,h);a.rotation.x=pi}
 function cloud(x,y,z,r,c){circle(9,(a,b,t,i)=>ball(c,x+a*r,y+.05*cos(3*t),z+b*r,.224+.034*cos(5*t)))}
 function scarf(y,z,r){
  ring(trim,0,y,z,r,.114,true)
  ring(gold,0,y-.09,z,r,.044,true)
  jewel(0,y,z+r+.079,.144,glow)
 }
 function flippers(y,z){
  for(let s of sides)pivot('wing'+s,.42*s,y,z,()=>{
   ball(coat,.69*s,y,z,.414,.224,.31,.27*s)
   for(let i=0;i<5;i++){
    let x=.83+i*.128,h=.41+i*.061
    petal(i<2?glow:trim,x*s,y-.23+.117*i,z-.25+i*.102,.157,h,.094,-s*(.98+i*.016))
    petal(i===4?gold:coat,(x-.096)*s,y-.11+.098*i,z-.178+i*.101,.118,h*.79,.086,-s*1.05)
   }
   ball(gold,.836*s,y+.092,z+.246,.218,.115,.069,s*.417)
   jewel(.84*s,y+.108,z+.291,.086,glow)
  })
 }
 function feet(y,dz,n=2){
  for(let s of sides)for(let i=0;i<n/2;i++){
   let x=(n===4?.435:.34)*s,z=dz-i*.91
   pivot('foot'+s+':'+i,x,y,z,()=>{
    ball(coat,x,y*.74,z,.233,y*.52,.233)
    fillet(trim,x,.348,z,.242,.145)
    ring(gold,x,.312,z,.232,.023,true)
    ball(trim,x,.184,z+.052,.267,.187,.334)
    for(let k=-1;k<=1;k++)ball(is('golem','keg')?iron:ivory,x+k*.119,.123,z+.316-.04*k*k,.068,.068,.102)
   })
  }
 }
 function cap(y,z,r){
  ball(navy,0,y,z,r,.254,r*.79)
  for(let s of sides){
   ball(navy,.338*s,y+.003,z+.115,.5,.207,.385,s*.32)
   path(gold,.035,[0,y-.102,z+.49],[s*.39,y-.04,z+.47],[s*.66,y+.06,z+.402],[s*.791,y+.19,z+.255])
  }
  ball(navy,0,y+.094,z+.343,.403,.318,.199)
  ball(ivory,0,y+.146,z+.536,.142,.124,.05)
  for(let s of sides){ball(ink,s*.052,y+.154,z+.58,.037);ball(white,s*.041,y+.056,z+.56,.026,.052,.023)}
  plume(.47,y+.021,z,1,red)
 }
 if(bird){
  paintSkin(ball(white,0,1.177,0,.608,.593,.626),(x,y,z)=>[ivory,coat,ease(y+.41*z,.97,1.02)*(z<.4?1:ease(Math.abs(x)+y*.42,.83,.88))])
  for(let s of sides){
   pivot('leg'+s,s*.24,.87,0,()=>{
    ball(trim,s*.24,.788,0,.174,.216,.19)
    for(let j=-1;j<=1;j++)horn(gold,.059,[s*.238,.727,.089],[s*.24+j*.086,.608,.24],[s*.24+j*.103,.508,.223])
   })
   for(let j=0;j<3;j++)petal([glow,trim,coat][j],s*(.12+j*.11),1.04,-.787+j*.076,.163,.531,.086,s*.23).rotation.x=-1.67
  }
  scarf(1.473,.09,.53)
  pivot('head',0,1.64,.124,()=>{
   ball(coat,0,1.863,.15,.63,.571,.566)
   for(let s of sides){
    ball(is('rook')?ice:ivory,s*.297,1.821,.56,.277,.263,.12,s*.2)
    horn(trim,.13,[s*.44,1.932,.27],[s*.572,2.07,.12],[s*.784,2.32,-.105])
   }
   face(1.89,.666,.92,0,false)
   horn(gold,.201,[0,1.745,.617],[0,1.689,.879],[0,1.451,.896])
   ball(orange,0,1.568,.716,.154,.105,.169)
   if(is('parrot')){
    ring(red,0,2.174,.141,.505,.094,true)
    ball(red,.556,2.174,.074,.137)
    petal(wine,.655,2,.075,.115,.255,.074,.58)
    ring(gold,-.587,1.66,.3,.104,.023)
   }else{
    for(let j=-2;j<=2;j++)plume(j*.144,2.281-.03*j*j,.079,j*.777,j%2?glow:coat,.144)
    jewel(0,2.14,.641,.115,glow)
   }
  })
  if(is('phoenix')){
   for(let j=-2;j<=2;j++){
    horn(j%2?orange:red,.132,[.081*j,1.137,-.31],[.207*j,.923,-.914],[.264*j,1.09,-1.214],[.302*j,1.546-.058*j*j,-1.647+.079*j*j])
    ball(gold,j*.263,1.16,-1.222+.031*j*j,.062,.142,.069)
   }
  }
  if(is('rook')){
   for(let s of sides)for(let j=0;j<3;j++){
    petal(j===1?ice:gold,s*(.315+.063*j),1.691-.055*j,.586-.032*j,.063,.149,.041,s*.844)
    petal(ice,s*(.117+.138*j),1.337-.037*j,.579-.043*j,.103,.259,.065,s*.357).rotation.x=pi
   }
  }
  flippers(1.3,0)
 }else if(quad){
  feet(.695,.442,4)
  paintSkin(ball(white,0,.901,-.049,.697,.637,.948),(x,y,z)=>[sand,coat,ease(y,.732,.766)])
  if(is('ram')){
   for(let i=-1;i<=1;i++)cloud(0,1.109+.263*i,-.08,.561-.083*i*i,ivory)
   ball(white,0,1.087,-.94,.212)
  }else if(is('turtle')){
   ball(trim,0,1.09,-.174,.804,.544,.867)
   ring(gold,0,1.082,-.173,.808,.051,true)
   for(let i=-2;i<=2;i++)ball(lapis,.31*i,1.322-.058*i*i,-.172,.185,.176,.518)
   pivot('gun',0,1.567,-.241,()=>{
    ball(bronze,0,1.539,-.268,.364,.259,.42)
    fillet(navy,0,1.811,-.096,.228,1.082).rotation.x=pi/2
    for(let z of [-.463,.035,.395])ring(gold,0,1.811,z,.224,.038)
    ball(ink,0,1.811,.448,.179,.179,.013)
   })
  }else if(is('dillo')){
   for(let j=-2;j<=2;j++){
    let r=.807-.042*j*j
    ball(trim,0,1.02,-.16+j*.284,r,r*.896,.234)
    ball(glow,0,1.02,-.18+j*.284,r-.008,r*.881,.188)
    spike(orange,0,1.02+r*.916,-.16+j*.284,.107,.25)
   }
  }else{
   flippers(1.159,-.205)
   for(let j=0;j<5;j++)plume(0,1.347-.038*j*j,.309-j*.25,0,glow,.132)
  }
  if(is('dillo','dragon'))pivot('tail',0,.915,-.699,()=>{
   horn(coat,.249,[0,.898,-.672],[0,.694,-1.142],[.127,.801,-1.483],[.244,1.084,-1.594])
   ball(glow,.215,.995,-1.558,.111,.163,.113,-.45)
  })
  pivot('head',0,1.033,.52,()=>{
   ball(coat,0,1.217,.74,.602,.556,.543)
   for(let s of sides){
    if(is('ram')){
     ball(trim,s*.542,1.443,.633,.29,.34,.34)
     const spiral=Array.from({length:23},(_,i)=>[s*(.627+.009*i),1.436+(.397-.014*i)*cos(.37*i),.722+(.397-.014*i)*sin(.37*i)])
     path(gold,.105,...spiral)
     ball(bronze,...spiral.at(-1),.098)
     ball(white,s*.21,1.709,.874,.269,.174,.216)
    }else if(is('dragon'))plume(s*.394,1.583,.64,s,gold,.142)
    else if(is('dillo'))petal(coat,s*.385,1.708,.659,.135,.304,.098,-s*.41)
    else ball(trim,s*.495,1.109,.956,.107,.109,.091)
   }
   face(1.299,1.192,.96,0,false)
   ball(is('dragon')?trim:sand,0,1.033,1.224,.354,.234,.261)
   if(is('dillo'))ball(ink,0,1.058,1.464,.146,.098,.086)
   else for(let s of sides){ball(ink,s*.096,1.103,1.461,.036,.045,.026);if(is('dragon'))fang(s*.226,.924,1.398,.864)}
   if(is('turtle'))ring(red,0,1.527,.747,.48,.067,true)
   if(is('dragon'))jewel(0,1.582,1.128,.112,glow)
  })
 }else if(ray){
  ball(coat,0,1.08,0,.664,.394,.952)
  ball(ivory,0,.925,.273,.586,.271,.712)
  face(1.172,.814,.91,0,false)
  jewel(0,1.375,.547,.11,glow)
  for(let s of sides){
   pivot('wing'+s,s*.406,1.115,0,()=>{
    if(is('kite')){
     const corners=[[.34,1.24,.387],[1.71,1.44,-.32],[.694,1.046,-1.072],[.35,1.053,-.31]]
     const center=[.853,1.432,-.196]
     const side=p=>[s*p[0],p[1],p[2]]
     for(let j=0;j<4;j++){
      const a=side(corners[j]),b=side(corners[(j+1)%4]),c=side(center)
      const g=new T.BufferGeometry()
      g.setAttribute('position',new T.Float32BufferAttribute([...a,...b,...c,...c,...b,...a],3));g.computeVertexNormals()
      mesh(g,[coat,trim,red,ivory][j],0,0,0)
      path(gold,.03,a,b);path(brass,.018,a,c)
     }
     jewel(s*.853,1.432,-.196,.106,red)
     return
    }
    for(let j=0;j<4;j++)ball(mint,s*(.719+j*.196),1.325+.047*j,.14-.084*j,.068-.007*j)
    horn(coat,.399,[s*.35,1.103,.061],[s*.969,1.097,-.119],[s*1.68,1.49,-.461]).scale.y=.99
    for(let i=0;i<4;i++)petal([trim,glow,trim,coat][i],s*(.686+.183*i),1.096+i*.05,-.356,.291,.57-.052*i,.095,-s*.207).rotation.x=-1.58
    horn(glow,.073,[s*.535,1.206,.419],[s*.964,1.264,.224],[s*1.682,1.482,-.45])
    horn(trim,.109,[s*.357,1.027,.639],[s*.492,1.054,.959],[s*.562,1.256,1.193])
   })
   pivot('tail'+s,0,1.08,-.611,()=>{
    horn(trim,.105,[0,1.08,-.598],[s*.32,.911,-1.265],[s*.54,1.379,-1.916])
    for(let j=0;j<3;j++)ball(glow,s*(.21+j*.087),.934+j*j*.023,-1.11-j*.133,.074)
    if(is('kite'))for(let j of sides)petal(red,.431*s+.124*j,1.125,-1.637,.103,.22,.055,-j*1.1)
   })
  }
 }else if(arm||is('balloon')){
  if(is('keg')){
   lathe(coat,0,0,0,[[0,.371],[.53,.39],[.72,1.044],[.592,1.75],[0,1.78]])
   circle(16,(a,b,t,i)=>{
    path(leather,.012,[a*.558,.464,b*.558],[a*.72,1.04,b*.72],[a*.605,1.69,b*.605])
    ball(gold,a*.674,1.589,b*.674,.036)
   })
   for(let y of [.534,1.58]){fillet(trim,0,y,0,.658,.174);ring(brass,0,y-.076,0,.649,.027,true)}
   path(sand,.054,[0,1.74,0],[0,2.035,0],[.261,2.124,0])
   for(let i=0;i<7;i++)spike(i%2?gold:red,.292,2.123,.003*i,.073,.441,i*.88)
   ball(ink,0,.84,.674,.297,.108,.04)
   for(let j=-2;j<=2;j++)ball(ivory,.098*j,.873,.709-.008*j*j,.048,.064,.032)
   face(1.202,.661,1,0,false)
  }else if(is('balloon')){
   paintSkin(ball(white,0,2.035,0,.834,.843,.834),(x,y,z)=>[coat,ivory,ease(cos(Math.atan2(x,z)*6),-.1,.1)])
   ring(gold,0,2.035,0,.84,.03,true)
   fillet(brass,0,2.857,0,.134,.104)
   for(let s of sides)for(let j of sides)path(leather,.023,[.552*s,2.04,.632*j],[.304*s,1.04,.31*j])
   ball(trim,0,.835,0,.506,.467,.492)
   scarf(.634,0,.449)
   face(.966,.433,.784,0,false)
   for(let s of sides)ring(brass,.24*s,.966,.473,.151,.026)
   fillet(bronze,0,.401,0,.171,.119)
  }else{
   ball(trim,0,1.021,0,.679,.66,.554)
   scarf(1.342,0,.58)
   jewel(0,.99,.534,.23,glow)
   if(is('storm')){cloud(0,.659,0,.453,ice);cloud(0,.497,0,.237,white)}
   if(is('imp')){ring(bronze,0,.798,0,.61,.09,true);fillet(gold,0,.791,0,.629,.046)}
   pivot('head',0,1.521,0,()=>{
    ball(coat,0,1.78,0,.644,.574,.568)
    for(let s of sides){
     plume(s*.414,2.04,.013,s,is('storm')?gold:trim,.155)
     if(is('golem')){ball(trim,s*.47,1.719,.248,.205,.282,.216);path(glow,.028,[s*.52,1.833,.448],[s*.45,1.711,.466],[s*.565,1.619,.432])}
    }
    if(is('storm'))cloud(0,2.131,0,.42,white)
    if(is('imp')){ring(leather,0,2.076,0,.504,.061,true);for(let s of sides){ring(brass,s*.192,2.117,.468,.165,.038);ball(ocean,s*.192,2.117,.467,.163,.163,.045)}}
    face(1.816,.501,.959,0,false)
    ball(ink,0,1.541,.504,.238,.076,.054)
    for(let s of sides)fang(s*.134,1.566,.541,.535)
   })
  }
  if(!hover)feet(.692,.038)
  if(arm)for(let s of sides)pivot('arm'+s,.568*s,1.284,0,()=>{
   ball(trim,s*.761,1.127,.026,.235,.337,.252,s*.59)
   ball(coat,s*.742,1.294,.038,.295,.259,.291)
   let r=is('golem')?.394:.263
   fillet(brass,.98*s,1.04,.177,r,.152)
   ball(coat,s*.993,.837,.24,r,r,r)
   for(let i=-1;i<=1;i++)ball(is('golem')?trim:leather,s*.993+i*r*.49,.818,.24+r*.726,r*.373,r*.581,r*.37)
   if(is('golem'))ring(glow,s*.993,.786,.23,.389,.034,true)
   if(is('imp')&&s===1){
    fillet(leather,1.123,1.148,.53,.06,1.489)
    fillet(trim,1.124,1.775,.53,.285,.813).rotation.x=pi/2
    for(let z of [.182,.897])fillet(glow,1.124,1.775,z,.296,.11).rotation.x=pi/2
    jewel(1.124,1.774,.961,.14,red)
   }
  })
 }else if(is('kraken')){
  ball(coat,0,1.206,-.082,.749,.829,.704)
  cap(1.932,-.002,.737)
  face(1.388,.556,1.02,0,false)
  ring(plum,0,1.033,.574,.147,.064)
  ball(ink,0,1.033,.563,.127,.126,.054)
  for(let s of sides)for(let i=0;i<4;i++){
   let x=s*(.357+i*.385),z=.802-.474*i
   pivot('tentacle'+s+':'+i,s*.31,.746,.04,()=>{
    let pts=[[s*.233,.756,0],[x*.647,.302,z*.58],[x,.167,z],[x*1.05,.304,z+.089],[x,.458,z+.011]]
    if(i===0)pts=[[s*.34,.879,.26],[s*.819,.756,.682],[s*1.136,.992,.894],[s*1.017,1.404,.889],[s*.862,1.468,.78]]
    horn(coat,.193,...pts)
    for(let j=1;j<=3;j++){
     let [a,b,c]=pts[j]
     ball(glow,a,b,c+.162-.014*j,.084,.088,.033)
     ball(plum,a,b,c+.193-.014*j,.046,.047,.018)
    }
   })
  }
 }else if(is('crab')){
  ball(coat,0,.697,0,.817,.49,.645)
  ball(sand,0,.514,.124,.679,.265,.556)
  for(let s of sides){
   ball(coat,s*.303,1.012,.36,.221,.273,.249)
   for(let i=0;i<3;i++){
    let x=s*(1.073+.078*sin(i*2)),z=.251-i*.391
    pivot('leg'+s+':'+i,s*.585,.639,z,()=>{
     path(wine,.101,[s*.479,.536,z],[x*.84,.661,z],[x,.511,z])
     horn(coat,.123,[x,.546,z],[x*1.071,.337,z],[x*1.122,.006,z+.064])
     ball(glow,x,.539,z,.117)
    })
    plume(s*(.392+.109*i),.944-.058*i,.053-i*.152,s*.452,glow,.071)
   }
   pivot('claw'+s,.583*s,.73,.328,()=>{
    ball(wine,.872*s,.768,.507,.374,.186,.211,.333*s)
    ball(red,1.122*s,.897,.762,.338,.319,.316)
    horn(red,.168,[1.286*s,.921,.849],[1.34*s,1.22,.913],[1.206*s,1.473,.951],[1.098*s,1.536,.947])
    for(let j=0;j<3;j++)spike(ivory,1.214*s,1.136+.083*j,.947,.046,.137,s*1.57)
    const start=root.children.length
    horn(glow,.149,[1.003*s,.961,.841],[.891*s,1.229,.935],[1.032*s,1.473,.937])
    flex.push([s,root.children.slice(start)])
   })
  }
  face(1.061,.569,.977,0,false)
  for(let s of sides)horn(wine,.074,[s*.178,.733,.65],[s*.116,.798,.716],[s*.052,.85,.739])
 }else if(fish){
  let p=is('puffer'),a=is('angler'),r=p?.873:.719
  paintSkin(ball(white,0,1.202,0,r,r,p?.818:1.017),(x,y,z)=>[p?0xffdb80:a?0xde79af:ivory,coat,ease(y-.085*cos(x*7),1.113,1.148)])
  let z=p?.829:1.029
  ball(trim,0,1.034,z-.091,.51,.327,.151)
  ball(ink,0,1.048,z-.046,.463,.285,.146)
  pivot('jaw',0,.916,z-.242,()=>{
   ball(p?orange:a?plum:ice,0,.845,z-.127,.459,.139,.241)
   for(let j=-3;j<=3;j++)spike(ivory,j*.112,.956+.009*j*j,z+.074-.012*j*j,.061,j%2?.194:.139)
  })
  for(let j=-3;j<=3;j++)down(pearl,.117*j,1.179-.01*j*j,z+.093-.011*j*j,.069,j%2?.259:.181)
  face(1.482,z-.109,1.114,0,false)
  for(let s of sides){
   pivot('fin'+s,s*.584,1.117,0,()=>{
    for(let i=0;i<3;i++)petal(i===1?gold:trim,s*(r+.098),1.123+.119*(i-1),-.07,.119,.393,.141,-s*(1.48-.31*(i-1))).rotation.y=s*.419
   })
   for(let i=0;i<5;i++)ball(glow,s*r*.852,1.382+.097*sin(i),.401-.202*i,.104,.061,.068)
   if(a)plume(.448*s,1.649,.165,s,trim,.165)
  }
  if(p){
   for(let i=0;i<58;i++){
    let b=1-2*(i+.5)/58,x=Math.sqrt(1-b*b)*cos(i*2.4),d=Math.sqrt(1-b*b)*sin(i*2.4)
    if(d>.598)continue
    let m=spike(i%3?glow:pink,x*.975,1.202+b*.975,d*.93,.098,.398)
    m.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),new T.Vector3(x,b,d))
    ball(trim,x*.85,1.202+b*.85,d*.813,.104)
   }
  }else if(a)pivot('lure',0,1.799,0,()=>{
   path(trim,.049,[0,1.802,0],[0,2.32,.238],[0,2.453,.792],[0,2.164,1.145])
   ball(glow,0,2.142,1.134,.149);ball(white,-.039,2.19,1.244,.043)
  })
  else {
   for(let s of sides)for(let j=0;j<3;j++)ball(navy,s*(.671+.008*j),1.226,.281-.103*j,.033,.118-.016*j,.029).rotation.x=-.267
   horn(trim,.245,[0,1.742,-.213],[0,2.121,-.283],[0,2.463,-.664]).scale.x=.54
   ring(gold,0,1.834,.195,.311,.051,true)
   circle(6,(a,b,t,i)=>{spike(gold,a*.291,1.959,.189+b*.29,.099,i%2?.293:.424);ball(ruby,a*.291,2.099+.063*(1-i%2),.189+b*.29,.046)})
  }
  pivot('tail',0,1.199,-.611,()=>{
   horn(coat,.313,[0,1.2,-.59],[0,1.193,-1.012],[0,1.2,-1.502])
   for(let s of sides)petal(p?orange:trim,0,1.2+s*.186,-1.388,.086,.46,.131).rotation.x=-s*.699
  })
 }else if(is('eel')){
  // One continuous tapered skin, including the blunt head and dorsal markings.
  const rows=78,cols=32,pts=[],idx=[]
  for(let i=0;i<=rows;i++)for(let j=0;j<cols;j++){
   let u=i/rows,a=j*2*pi/cols,r=.55*Math.sqrt(Math.max(.0001,1-u))*Math.min(1,Math.sqrt(1-Math.pow(Math.max(0,1-u/.177),2)))
   pts.push(r*cos(a),1.137+r*sin(a),1.063-3.174*u)
   if(i<rows){let h=i*cols+j,k=i*cols+(j+1)%cols;idx.push(h,h+cols,k,k,h+cols,k+cols)}
  }
  let g=new T.BufferGeometry();g.setIndex(idx);g.setAttribute('position',new T.Float32BufferAttribute(pts,3));g.computeVertexNormals()
  paintSkin(mesh(g,white,0,0,0),(x,y,z)=>[y<.953?0x8fbadb:coat,y>1.22?glow:trim,z<.29?ease(cos(15*z+3*sin(9*y)),.448,.669):0])
  root.children.at(-1).name='skin'
  face(1.236,.916,.819,0,false)
  ball(navy,0,1.02,1.022,.261,.064,.029)
  for(let s of sides){
   fang(.144*s,1.032,1.051,.584)
   for(let i=0;i<3;i++)petal(i===1?glow:trim,.542*s,1.151+i*.118,.502,.085,.348,.079,-s*(1.27-.24*i)).rotation.y=s*.787
  }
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
 const distance=3.18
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
 for(let [s,meshes] of flex){
  let bone=get('claw'+s),m=new T.Group()
  m.name='thumb'+s;m.position.set(.42*s,.231,.51);bone.add(m)
  for(let part of meshes){part.position.sub(m.position);m.add(part)}
 }
 const shots=[],sparks=[]
 const electric=is('storm','eel'),ranged=electric||is('turtle','dragon','puffer','phoenix','balloon')
 for(let i=0;i<21;i++)sparks.push(piece(new T.OctahedronGeometry(1),i%2?glow:pearl))
 for(let i=-3;i<=3;i++){
  let m=piece(is('puffer','phoenix')?new T.ConeGeometry(.072,.507,12):sphere,is('turtle','balloon')?navy:i%2?glow:orange)
  m.rotation.x=pi/2;shots.push(m)
 }
 for(let j=0;j<3;j++)ribbon(48,j===0?white:glow)
 const shock=piece(new T.TorusGeometry(1,.034,8,48),glow);shock.material.transparent=true;shock.castShadow=false
 shock.rotation.x=pi/2;shock.position.set(0,.048,distance)
 const reach={parrot:2.195,turtle:0,keg:2.45,ray:3.96,kraken:1.773,dillo:2.29,imp:1.69,golem:1.86,phoenix:0,dragon:0,kite:2.814,balloon:3.18,ram:1.51,storm:0,rook:2.423,puffer:0,eel:0,crab:1.68,angler:1.97,shark:1.98}[kind]
 actor.pose=(t,p=0,walk=false)=>{
  const a=actor.strength=pulse(p,0,.195,.802,1),load=pulse(p,.098,.318,.358,.485),rush=pulse(p,.317,.538,.614,.946),hit=pulse(p,.449,.54,.59,.78)
  const jump=arc(p,.268,.539),bounce=arc(p,.573,.876),kick=arc(p,.535,.809),step=t*(walk?7:2.85),breath=sin(2.96*t),sway=sin(step),run=walk?1:0
  expression(t,p)
  body.position.set(.044*sway*run,(hover?.072*sway:run*.074*Math.abs(sway)),reach*rush-.179*load)
  body.rotation.set(-.106*load+.12*hit,.042*sin(t*1.8),.036*sway*(hover?1:run))
  still.set(1+.045*load,1+.019*breath-.084*load-.036*hit,1+.039*load)
  if(head)head.rotation.set(.047*breath-.219*load+.128*hit,.092*sin(1.94*t)*(1-a),.044*sin(2.13*t))
  if(bird){
   body.position.y+=is('phoenix')?.37*load-.18*hit:.73*jump-.184*hit+.48*bounce
   body.rotation.x+=is('rook')?-.321*hit+.29*jump:is('parrot')?.489*hit-.326*bounce:-.18*load
  }
  if(ray){
   body.position.y+=.418*jump+.367*hit
   body.rotation.z+=is('kite')?-.76*load+.772*hit:.39*jump
   if(is('ray')){body.position.z=3.87*pulse(p,.318,.603,.62,.922)-.193*load;body.position.x=.784*bounce;body.rotation.y=pi*2*ease(p,.564,.971)}
  }
  if(is('dillo','keg')){
   const roll=ease(p,.308,.625)
   body.rotation.x=roll*2*pi
   body.position.y+=.312*jump+.214*bounce+.26*arc(p,.477,.639)
   if(head)head.position.z=.52-.387*pulse(p,.222,.345,.633,.815)
  }
  if(is('ram')){head.rotation.x+=.61*load+.375*rush;body.position.y+=.253*jump+.141*bounce}
  if(is('golem','imp')){body.position.y+=(is('imp')?.637:.377)*jump;body.rotation.x+=-.268*load+.211*hit}
  if(is('turtle')){get('gun').position.z=-.241-.245*arc(p,.34,.602);body.rotation.x-=.13*arc(p,.34,.564)}
  if(is('dragon'))head.rotation.x+=.139*hit
  if(is('balloon')){body.position.z=3.18*pulse(p,.144,.409,.592,.933);body.position.y+=1.164*pulse(p,.132,.381,.644,.921);body.rotation.x=.175*jump-.193*bounce}
  if(is('angler','shark')){
   body.position.y+=is('shark')?-.395*load+.436*jump-.226*hit:-.337*load+.244*jump-.23*hit
   body.rotation.x+=is('shark')?.286*load-.539*jump+.207*hit:.179*hit
   if(get('lure'))get('lure').rotation.x=.188*sway+.41*load
  }
  if(is('puffer'))still.multiplyScalar(1+.306*pulse(p,.104,.344,.384,.54)-.095*hit)
  if(fish)get('jaw').rotation.x=.089+.081*breath+.897*pulse(p,.217,.413,.481,.55)
  if(is('eel')){
   body.position.z=.374*hit
   deform(get('skin'),(g,i,x,y,z)=>{
    let u=Math.max(0,(.564-z)/2.674)
    g.setXYZ(i,x+(.461+.221*run+.151*load)*sin(8.62*u-step)*ease(u,0,.379),y+u*.26*cos(6*u-step)+.041*hit*sin(55*t+17*u),z+.43*u*load)
   })
  }
  if(get('tail'))get('tail').rotation.y=(.233+run*.367+.481*load)*sway
  for(let s of sides){
   let wing=get('wing'+s),hand=get('arm'+s)
   if(wing)wing.rotation.set(.122*sway,.291*s*load,s*((ray?.261:.438)*sin(step*(bird?1.84:1))+.641*load-.64*hit))
   if(ray)get('tail'+s).rotation.y=.22*sin(step-.841)
   if(fish)get('fin'+s).rotation.set(.292*sway,s*.386*cos(step),s*.306*sway)
   if(bird)get('leg'+s).rotation.x=-.175*s*sway-(is('rook')?1.46:.424)*rush
   if(hand){
    hand.rotation.x=.284*s*sway*run-(is('imp')&&s===1?.63:2.16)*load-(is('imp')&&s===1?-1.207:.454)*hit
    hand.rotation.z=s*(.117*breath+.42*load-.456*hit)
    hand.rotation.y=-s*(is('storm')?.48:1.02)*hit
    if(is('imp')&&s===1){hand.rotation.z=-.66*hit;hand.rotation.y=-.52*hit}
   }
   for(let j=0;j<2;j++){
    let foot=get('foot'+s+':'+j)
    if(foot){
     let phase=s*(j?-1:1),gait=phase*sway*run
     foot.position.y=(quad?.695:.692)+.094*Math.max(0,gait)
     foot.rotation.x=.386*phase*cos(step)*run+.446*jump
    }
   }
   if(is('crab')){
    let claw=get('claw'+s)
    claw.rotation.set(.068*sway-.696*load+.873*hit,-s*(.137+.149*sway+1.144*hit),s*(.302*load+.007*hit))
    get('thumb'+s).rotation.z=s*(.183+.113*sway+.885*pulse(p,.134,.351,.493,.548)-.282*hit)
    for(let j=0;j<3;j++)get('leg'+s+':'+j).rotation.z=s*.199*Math.max(0,sin(step+pi*j+s))*run
   }
   if(is('kraken'))for(let j=0;j<4;j++){
    let b=get('tentacle'+s+':'+j)
    b.rotation.x=j?.164*sin(step+j)*run:.16*sway-.855*load+.751*hit
    b.rotation.y=s*(.139*sin(step+j)-(j?0:.661*hit))
   }
  }
  // Rotate around the mass center in flight and during rolls.
  if(hover||is('dillo','keg')){
   const c=V(0,hover?1.174:1,0)
   body.position.add(c.clone().sub(c.applyQuaternion(body.quaternion)))
  }
  warning.visible=fill.visible=p>.038&&p<.53;fill.scale.setScalar(ease(p,.041,.53))
  target.visible=p>.012&&p<.993
  target.position.set(0,.369*kick,distance+.437*kick)
  target.rotation.x=.579*kick;target.rotation.z=electric?.13*hit*sin(64*t):-.11*kick
  target.scale.setScalar(a)
  shock.visible=kick>0;shock.scale.setScalar(.184+1.18*ease(p,.535,.809));shock.material.opacity=kick
  sparks.forEach((m,i)=>{
   let q=slide(p,.529,.72+.009*(i%9)),h=i*2.399
   m.visible=q>0&&q<1;m.scale.setScalar(.069*(1-q))
   m.position.set(sin(h)*q*1.08,.712*(1-q)+4*q*(1-q)*(.56+.136*(i%6)),distance+cos(h)*q)
  })
  shots.forEach((m,j)=>{
   let i=j-3,u=slide(p,.345,.546)
   m.visible=false
   if(is('dragon')){
    u=slide(p,.326+j*.031,.533+j*.031);m.visible=u>0&&u<1;m.scale.setScalar(.113+.196*u)
    m.position.set(.086*sin(j*3+12*u),.94-.247*u,1.371+u*1.918)
   }else if(is('turtle','balloon')&&i===0){
    let drop=is('balloon');u=slide(p,drop?.402:.345,.539)
    m.visible=u>0&&u<1;m.scale.setScalar(.177)
    m.position.set(0,drop?1.512-.952*u*u:1.789+.61*u-1.71*u*u,drop?distance:.308+2.862*u)
   }else if(is('puffer','phoenix')&&(is('puffer')||Math.abs(i)<=1)){
    let wing=is('phoenix');m.visible=u>0&&u<1
    m.position.set(i*(wing?1.138*(1-u)+.083:.295*sin(pi*u)+.118),wing?1.632-.887*u:1.202+.144*i-.408*u,(wing?.24:.921)+(wing?2.94:2.259)*u)
    m.rotation.order='YXZ';m.rotation.y=wing?-i*.354:i*.289*cos(pi*u)
   }
  })
  trail.forEach((m,i)=>{
   let flash=electric?pulse(p,.391,.529,.693,.758):0
   sweepTrail(m,flash*(i?.71:1),(u,w)=>{
    let d=.122*sin(pi*u)*sin(Math.floor(u*16)*1.73+Math.floor(t*28)+i*2)
    return V(d+w*.052,is('storm')?3.19-2.53*u:1.112-.513*u+d,distance-(is('storm')?0:(1-u)*1.876)+d+w*.053)
   })
  })
 }

 actor.pose(0)
 return actor
}
return {make,roster,realms}
}
