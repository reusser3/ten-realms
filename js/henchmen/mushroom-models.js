/* The five Mushroom forest henchmen of the mini games: shapes and basic movement, from Ian's henchmen gallery (concepts/henchmen).
   Y is up, they face +z, feet at zero. Their moves, lines and game patterns are in mushroom.js.
   make(index, true) leaves out the practice target. */
Henchmen.models.mushroom = (T => {
const realms=["Mushroom Island"],roster=[
["Snapbud","Plants both feet, stretches out and bites twice."],
["Truffle Tunneler","Digs with alternating claws and erupts beneath its target."],
["Puffbell","Coils two tentacles around the target and shocks it as it reels it in."],
["Nutmeg","Crouches, then flings a ripe acorn with both paws."],
["Berry Bat","Three bats circle high, then dive and bite in quick succession."]]
function make(id,wingman=false){
 const root=new T.Group(), mats=new Map(), sides=[-1,1], pi=Math.PI
 root.name=roster[id][0]
 const ink=0x17120f, brown=0x843f26, tan=0xc4793e, ivory=0xffedc8, white=0xfffaf0, gold=0xffb62c, red=0xf5482c, leaf=0x84b536, pine=0x247457, jade=0x48bd93, sky=0x80dafa, blue=0x3054a6, violet=0x824aa9, pink=0xf66aad, orange=0xff7728, navy=0x25385c, iron=0x758aa3
 const sphere=new T.SphereGeometry(1,24,18)
 function mesh(g,c,x,y,z,a=1,b=1,d=1,r=0){
  if(!mats.has(c))mats.set(c,new T.MeshStandardMaterial({color:new T.Color(c).convertSRGBToLinear(),roughness:c===ink?.32:.71,metalness:c===gold?.23:0}))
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
 function face(y,z,k=1,x=0,teeth=true){
  for(let s of sides){
   let u=x+s*.305*k
   ball(ink,u,y,z,.113*k,.157*k,.085*k)
   ball(white,u-.026*k,y+.054*k,z+.071*k,.028*k)
   ball(0x60321e,u,y+.171*k,z+.037*k,.214*k,.062*k,.074*k,s*.42)
   if(teeth)fang(u,y-.253*k,z+.051*k,k)
  }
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
 function eye(x,y,z,k,s){
  joint('eye'+s,x,y,z,()=>{
   ball(ink,x,y,z,.101*k,.144*k,.091*k).userData.glow=1
   ball(white,x-.031*k,y+.047*k,z+.077*k,.025*k)
  },(m,t)=>m.scale.y=1-.95*pulse(t%4.2,3.71,3.79,3.82,3.92))
  ball(0x512820,x,y+.163*k,z+.027*k,.178*k,.049*k,.06*k,s*.36)
 }
 function speck(x,y,z,k){
  ball(0xf8ead1,x,y,z,k,k,.041)
 }
 function berry(x,y,z,k,c=raspberry){
  ball(c,x,y,z,k);ball(0xffb8a6,x-k*.35,y+k*.39,z+k*.8,k*.168)
 }
 function shroom(x,y,z,k,c){
  ball(ivory,x,y,z,k*.41,k*.93,k*.42)
  ball(c,x,y+.71*k,z,k,k*.61,k)
  ball(white,x-.21*k,y+1.236*k,z+.24*k,k*.21,k*.06,k*.17)
  ball(white,x+.48*k,y+.95*k,z+.75*k,k*.131)
 }
 function burst(n,c,y,z,at,style){
  circle(n,(a,b,angle,i)=>{
   const bead=ball(i%3?c:honey,0,y,z,style===2?.095:.045)
   effects.push([bead,(obj,t,p)=>{
    const u=(p-at-i%3*.016)/.385
    obj.visible=u>=0&&u<1
    if(!obj.visible)return
    const r=.56+u*1.37
    obj.position.set(a*r,y+(style===1?b*r*.44+.33*u:Math.sin(u*pi)*(.46+.17*(i%4))-u*.44),z+travel(p)+(style===1?r*b:u*.79+b*.42))
    obj.scale.setScalar((style===2?.112:.076)*(1-u*u))
   }])
  })
 }
 // The lower half of a petal: it runs from the blade, around the back of the head, down to the stem.
 function root12(c,a,b){
  const line=new T.CatmullRomCurve3([[.8,-.11],[.8,-.3],[.735,-.56],[.55,-.85],[.3,-1.01],[.07,-1.03]].map(([r,z])=>new T.Vector3(a*r,1.545+b*r*.94,z)))
  const n=22,m=10,v=[],ix=[],side=new T.Vector3(b,-a,0).normalize()
  for(let i=0;i<=n;i++){
   const u=i/n,at=line.getPointAt(u),out=line.getTangentAt(u).cross(side).normalize(),w=.225-.155*u,h=.05+.012*u
   for(let j=0;j<=m;j++){const k=j*2*pi/m,q=at.clone().addScaledVector(side,w*Math.cos(k)).addScaledVector(out,h*Math.sin(k));v.push(q.x,q.y,q.z)}
  }
  for(let i=0;i<n;i++)for(let j=0;j<m;j++){const k=i*(m+1)+j;ix.push(k,k+m+1,k+1,k+1,k+m+1,k+m+2)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals()
  // Normals must point outward whichever way round the petal sits.
  const N=g.attributes.normal,o=new T.Vector3(),q=new T.Vector3();let sum=0
  for(let i=0;i<=n;i++){line.getPointAt(i/n,o);q.fromBufferAttribute(g.attributes.position,i*(m+1)).sub(o);sum+=q.x*N.getX(i*(m+1))+q.y*N.getY(i*(m+1))+q.z*N.getZ(i*(m+1))}
  if(sum<0){for(let i=0;i<ix.length;i+=3)[ix[i],ix[i+1]]=[ix[i+1],ix[i]];g.setIndex(ix);g.computeVertexNormals()}
  mesh(g,c,0,0,0)
 }
 if(id===0){
  for(let s of sides){
   joint('foot'+s,s*.423,.185,0,()=>{
    ball(pine,s*.423,.16,0,.297,.143,.454)
    for(let i=-1;i<=1;i++){
     const m=petal(i?moss:leaf,s*.423+i*.182,.177,.289,.139,.441,.119)
     m.rotation.order='YXZ';m.rotation.y=i*.383;m.rotation.x=1.423
    }
    path(pine,.104,[s*.423,.185,0],[s*.246,.398,0],[0,.509,0])
   },(m,t,p)=>m.rotation.z=s*.067*sin(t*3)*(1-pulse(p,0,.15,.8,1)))
   joint('leaf'+s,0,.696,0,()=>{
    petal(leaf,s*.476,.953,0,.203,.584,.111,-s*1.084)
    path(moss,.023,[0,.74,.117],[s*.48,.937,.116],[s*.775,1.14,.055])
   },(m,t,p)=>m.rotation.z=s*(.11*sin(t*2)+.556*pulse(p,.13,.4,.69,.92)))
  }
  joint('calyx',0,1.529,-.57,()=>{
   ball(0x347742,0,1.553,-.613,.709,.647,.331)
   circle(10,(a,b,r,i)=>{
    petal(i%2?0x487d2d:moss,.37*a,1.55+.37*b,-.842,.175,.333,.128,-r)
   })
   ball(pine,0,1.548,-.883,.268,.257,.124)
  },()=>{})
  // Seat each broad root within the cheek and roll the blade back at its tip.
  circle(12,(a0,b0,angle,i)=>{
   const r=angle+pi/12,a=sin(r),b=cos(r),upper=b>0
   const h=upper?.57:.448,dep=upper?-.095:-.139
   const x=a*.589,y=1.541+b*h
   joint((upper?'crown':'ruff')+i,x,y,dep,()=>{
    const g=sphere.clone(),pos=g.attributes.position
    for(let j=0;j<pos.count;j++){
     const q=pos.getY(j),u=.5+.5*q
     const w=pos.getX(j)*.312*Math.sqrt(1-.57*q)
     const reach=(upper?1.104:1.066)*u-.176
     const z=.188*pos.getZ(j)+.146*sin(u*pi)-.218*u*u-.055*pos.getX(j)**2
     pos.setXYZ(j,w,reach,z)
    }
    g.computeVertexNormals()
    mesh(g,i%2?0xff8528:0xffc339,x,y,dep,1,1,1,-r)
    ball(i%2?0xea5f21:0xf59822,x+.142*a,y+.142*b,dep+.051,.189,.269,.151,-r)
    root12(i%2?0xff8528:0xffc339,a,b)
   },(m,t,p)=>{
    const bend=.045*sin(2.4*t+i*.62)+.214*gape(p)-.086*chomp(p)
    m.quaternion.setFromAxisAngle(new T.Vector3(-b,a,0),bend)
   })
  })
  joint('upper pod',0,1.548,-.36,()=>{
   lathe(0xe7443d,0,1.574,0,[[0,0],[.746,0],[.849,.054],[.839,.234],[.711,.518],[.449,.681],[0,.754]],.97)
   ball(0x611938,0,1.582,.034,.791,.052,.762)
   ring(0xff8962,0,1.62,0,.785,.081,true)
   for(let i=-3;i<=3;i++)fang(i*.194,1.514,.674-i*i*.029,i%2?.844:1.281)
   for(let s of sides){ball(0xff9562,s*.594,1.852,.519,.087,.046,.041);speck(s*.518,2.056,.34,.066)}
   speck(0,2.208,.388,.089)
  },(m,t,p)=>m.rotation.x=-.062-.032*sin(t*2.4)-.63*gape(p)+.099*chomp(p))
  for(let s of sides)eye(s*.29,1.899,.692,1.056,s)
  joint('lower pod',0,1.525,-.39,()=>{
   ball(0xba2940,0,1.35,.023,.794,.294,.752)
   ball(0x611938,0,1.491,.027,.772,.077,.754)
   for(let j=-2;j<=2;j++)horn(ivory,.062,[j*.2,1.486,.613-j*j*.036],[j*.2,1.559,.631-j*j*.036],[j*.2,1.652,.61-j*j*.036]);ball(pink,0,1.522,.402,.327,.067,.254)
   ring(0xff8962,0,1.47,.023,.743,.062,true)
  },(m,t,p)=>m.rotation.x=.032+.069*sin(t*2.4)+.49*gape(p)-.097*chomp(p))
 }
 if(id===1){
  ball(0x634036,0,.855,-.155,.834,.84,.763)
  ball(tan,0,.733,.248,.578,.657,.469)
  ball(0x724133,0,1.361,.113,.797,.633,.664)
  ball(0xffd8a0,0,1.238,.699,.422,.246,.299)
  ball(0xea7880,0,1.324,.975,.194,.127,.119)
  for(let s of sides){
   eye(.336*s,1.511,.702,.941,s)
   ball(brown,.67*s,1.69,.09,.178);ball(0xf88c78,.693*s,1.702,.214,.094)
   ball(white,s*.088,1.066,.886,.076,.118,.063)
   ball(brown,s*.427,.194,.114,.324,.188,.416)
   for(let j=-1;j<=1;j++)ball(ivory,s*.43+j*.119,.121,.473,.065,.059,.087)
   joint('spade'+s,s*.636,1.066,.064,()=>{
    ball(brown,s*.823,.839,.236,.226,.397,.23,s*.49)
    ball(0x9c5845,s*.91,.696,.564,.321,.303,.243)
    for(let j=-1;j<=1;j++)horn(ivory,.108,[s*.91+j*.188,.757,.678],[s*.91+j*.197,.673,.933],[s*.91+j*.206,.491,1.009])
   },(m,t,p)=>{m.rotation.x=.097*sin(t*3+s)+.808*sin(p*62+s*1.57)*pulse(p,.01,.092,.29,.354)-1.51*pulse(p,.413,.57,.637,.789);m.rotation.z=s*.21*sin(t*3+s)})
  }
  joint('truffle patch',0,1.759,.078,()=>{
   ball(moss,0,1.898,.058,.55,.149,.41)
   shroom(-.163,2.104,.057,.295,orange);shroom(.242,2.033,.111,.211,red)
   petal(leaf,.366,2.04,.021,.117,.257,.076,-.94)
  },(m,t,p)=>m.rotation.z=.086*sin(t*2)+.264*sin(p*29)*sin(pi*p))
  circle(12,(a,b,r,i)=>{
   let pebble=ball(i%2?tan:brown,a*.83,.18,b*.67,.23,.113,.167)
   effects.push([pebble,(obj,t,p)=>{
    let h=pulse(p,.052,.23,.502,.807)
    obj.visible=h>.01
    obj.scale.set(.23*h,.154*h,.167*h)
    obj.position.set(a*(.75+.318*h),.056+sin(pi*pulse(p,.41,.57,.619,.76))*.18,b*(.644+.19*h)+travel(p))
   }])
  })
  burst(15,tan,.319,.154,.475,0)
 }
 if(id===2){
  ball(0x503078,0,2.052,0,.623,.576,.557)
  ball(0x37215d,0,1.875,.464,.229,.081,.086)
  for(let s of sides){
   eye(s*.255,2.078,.513,.909,s)
   fang(s*.133,1.824,.557,.81)
   ball(0xce77ba,s*.408,1.924,.415,.081,.041,.05)
  }
  joint('bell',0,2.374,0,()=>{
   lathe(0x7159bf,0,2.374,0,[[0,.027],[.863,-.012],[1,.03],[.926,.262],[.699,.55],[.373,.726],[0,.788]])
   circle(13,(a,b,r,i)=>{
    ball(i%2?0xa693f0:0xcbb2fc,.922*a,2.369,.922*b,.135,.097,.25).rotation.y=r+pi/2
    ball(mint,.844*a,2.75,.844*b,.062)
   })
   circle(6,(a,b)=>ball(mint,.472*a,3.035,.472*b,.097,.061,.087))
   petal(mint,0,3.199,0,.116,.184,.116)
  },(m,t,p)=>{let k=.047*sin(t*3)+.13*pulse(p,.04,.196,.232,.41);m.position.y+=.35*k})
 }
 if(id===3){
  const fur=0xb84a1d, light=0xe77b34, cocoa=0x602b1c
  // One continuous plume. The pivot sits inside the rump, with a buried root.
  joint('plume',.068,.513,-.214,()=>{
   const spline=new T.CatmullRomCurve3([
    new T.Vector3(0,.574,-.173),new T.Vector3(.153,.437,-.641),
    new T.Vector3(.74,.533,-.931),new T.Vector3(1.087,1.078,-.967),
    new T.Vector3(1.154,1.799,-.91),new T.Vector3(.916,2.29,-.817),
    new T.Vector3(.503,2.353,-.744),new T.Vector3(.341,2.169,-.641),
    new T.Vector3(.413,2.068,-.579)])
   const g=new T.TubeGeometry(spline,84,1,28),p=g.attributes.position
   const profile=[[0,.172],[.12,.234],[.31,.342],[.51,.475],[.635,.453],[.786,.316],[.919,.151],[1,.002]]
   for(let i=0;i<=84;i++){
    let u=i/84,c=spline.getPointAt(u),j=1
    while(profile[j][0]<u)j++
    let [lo,r0]=profile[j-1],[hi,r1]=profile[j],k=(u-lo)/(hi-lo)
    const slope=l=>{
     const a=profile[Math.max(0,l-1)],b=profile[Math.min(profile.length-1,l+1)]
     return (b[1]-a[1])/(b[0]-a[0])
    }
    const radius=r0+(r1-r0)*k*k*(3-2*k)+(hi-lo)*k*(1-k)*((1-k)*slope(j-1)-k*slope(j))
    for(let v=0;v<=28;v++){
     const n=i*29+v,pt=new T.Vector3().fromBufferAttribute(p,n).sub(c).multiplyScalar(radius).add(c)
     p.setXYZ(n,pt.x,pt.y,pt.z)
    }
   }
   g.computeVertexNormals()
   mesh(g,light,0,0,0).name='tail coat'
  },(m,t,p)=>{
   m.rotation.z=.067*sin(2.63*t)-.192*pulse(p,.024,.24,.287,.413)+.117*pulse(p,.317,.446,.512,.872)
   m.rotation.x=.043*cos(2.63*t)-.174*pulse(p,.061,.274,.37,.618)
  })
  ball(fur,0,.683,-.043,.592,.628,.499)
  ball(0xffdb9f,0,.689,.247,.443,.532,.261)
  ball(light,0,1.575,.041,.694,.614,.578)
  for(let s of sides){
   ball(fur,s*.372,.174,.148,.263,.181,.347)
   for(let j=-1;j<2;j++)ball(cocoa,s*.369+.104*j,.136,.427,.072,.083,.085)
   petal(fur,s*.475,1.998,.018,.19,.429,.164,-s*.337)
   petal(0xffac79,s*.475,2.019,.133,.121,.271,.069,-s*.337)
   ball(0xffddaf,s*.309,1.409,.436,.302,.193,.155,s*.115)
   ball(ivory,s*.107,1.426,.58,.165,.116,.101)
   eye(s*.248,1.687,.568,.934,s)
   for(let j=0;j<3;j++)ball(0xc47b43,s*(.306+.062*j),1.42+.038*(j%2),.591-.009*j,.017)
   ball(white,s*.065,1.296,.599,.059,.09,.042)
  }
  ball(cocoa,0,1.491,.677,.105,.066,.046)
  ball(0xfac5a5,-.031,1.506,.719,.019)
  for(let j=-1;j<=1;j++)petal(j?moss:leaf,j*.152,2.141,.196,.089,.225,.061,-j*.982)
  // Both palms follow the acorn until release.
  function grip(p){
   const gather=pulse(p,.02,.219,.238,.382),push=pulse(p,.235,.396,.47,.763)
   return [.784-.206*gather+.367*push,.865-.076*gather+.384*push]
  }
  for(let s of sides){
   joint('arm'+s,s*.431,.956,.174,()=>{
    ball(fur,s*.431,.956,.174,.158,.158,.509)
   },(m,t,p)=>{
    let [y,z]=grip(p),v=new T.Vector3(s*(.319+.127*pulse(p,.401,.487,.579,.692)),y-ground,z)
    let shoulder=new T.Vector3(s*.431,.956-ground,.174)
    const axis=v.clone().sub(shoulder)
    m.position.lerpVectors(shoulder,v,.5)
    m.scale.z=axis.length()/1.018
    m.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),axis.normalize())
   })
   joint('paw'+s,s*.319,.784,.865,()=>{
    ball(0x843b1d,s*.319,.784,.865,.135,.145,.152)
    for(let j=-1;j<=1;j++)ball(0x9c4928,s*.277,.782+.068*j,.967,.074,.045,.061)
   },(m,t,p)=>{
    let [y,z]=grip(p)
    m.position.set(s*(.319+.127*pulse(p,.401,.487,.579,.692)),y-ground,z)
   })
  }
  joint('acorn',0,.784,.865,()=>{
   lathe(0xd98c37,0,.784,.865,[[0,-.345],[.066,-.313],[.2,-.206],[.272,-.054],[.27,.094],[.193,.163],[0,.17]])
   lathe(cocoa,0,.784,.865,[[0,.057],[.29,.062],[.317,.115],[.283,.201],[.173,.265],[0,.282]])
   ring(0x924722,0,.882,.865,.291,.029,true)
   circle(12,(a,b,r)=>ball(0x914422,a*.279,.957,.865+b*.279,.04,.041,.04))
   path(cocoa,.034,[0,1.028,.866],[0,1.101,.866],[.064,1.142,.866])
   petal(leaf,.133,1.129,.866,.066,.144,.044,-1.157)
  },(m,t,p)=>{
   let [y,z]=grip(p),u=Math.max(0,Math.min(1,(p-.396)/.302))
   if(p>=.396&&p<.795){y=1.151-.356*u+3.17*u*(1-u);z=1.249+1.547*u}
   m.position.set(0,y-ground,z)
   m.rotation.x=2*pi*u
   m.scale.setScalar(1-pulse(p,.696,.756,.811,.977))
  })
  circle(10,(a,b,r,i)=>{
   const chip=ball(i%2?honey:tan,0,.642,0,.045)
   effects.push([chip,(m,t,p)=>{
    let u=(p-.696)/.183
    m.visible=u>0&&u<1
    if(m.visible){m.position.set(a*(.143+u*.576),.811+b*u*.66+.249*sin(u*pi)-.343*u*u,2.809-u*.36);m.scale.setScalar(.068*(1-u))}
   }])
  })
 }
 if(id===4){
  ball(plum,0,1.204,0,.469,.59,.43)
  ball(0xc64771,0,1.136,.212,.35,.424,.28)
  ball(0x713868,0,1.814,.034,.674,.577,.526)
  for(let s of sides){
   petal(plum,s*.483,2.218,0,.244,.462,.161,-s*.43)
   petal(0xf78492,s*.502,2.247,.119,.142,.322,.064,-s*.43)
   ball(0xa55c81,s*.245,1.833,.433,.276,.239,.102);eye(s*.251,1.866,.54,.924,s);fang(s*.124,1.563,.621,.696);ball(0xe98591,s*.41,1.69,.438,.078,.044,.042)
   ball(plum,s*.193,.689,.101,.109,.183,.113)
   joint('wing'+s,s*.332,1.427,-.119,()=>{
    for(let j=0;j<3;j++)ball(0xffbcc3,s*(1.049+.111*j),1.51+.073*j,-.111,.042)
    const wing=new T.Shape()
    wing.moveTo(.32,1.406);wing.quadraticCurveTo(.913,2.012,1.726,1.874)
    wing.quadraticCurveTo(1.455,1.677,1.447,1.213)
    wing.quadraticCurveTo(1.164,1.397,1.011,.948)
    wing.quadraticCurveTo(.645,1.254,.386,.869);wing.closePath()
    let g=new T.ExtrudeGeometry(wing,{depth:.062,bevelThickness:.051,bevelSize:.04,bevelSegments:4})
    let m=mesh(g,0xb75087,0,0,-.222);if(s<0)m.rotation.y=pi
    if(s<0)m.position.z=-.16
    path(plum,.075,[s*.32,1.406,-.111],[s*.922,1.811,-.111],[s*1.703,1.881,-.111])
    for(let j=0;j<2;j++)horn(plum,.051,[s*.806,1.724,-.09],[s*(.981+.216*j),1.488,-.09],[s*(1.01+.438*j),.938+.274*j,-.09])
   },(m,t,p)=>{let k=pulse(p,.222,.416,.499,.664);m.rotation.z=s*(.46*sin(t*8.8)*(1-k)-.816*k);m.rotation.y=s*(.323*cos(t*8.8)+.741*k)})
  }
  ball(0xef94a4,0,1.749,.575,.113,.072,.078)
  for(let j=-1;j<=1;j++)petal(moss,j*.154,2.338,.154,.098,.267,.067,-j*1.106)
  for(let j=-1;j<=1;j++)berry(j*.134,1.177-.112*(1-Math.abs(j)),.47,.129)
  for(let s of sides){

   petal(0xe89999,s*.151,1.66,.537,.093,.129,.064,s*1.23)
   ball(ink,s*.042,1.752,.642,.017)
   petal(leaf,s*.223,1.271,.412,.079,.187,.057,-s*1.027)
  }
  joint('bite',0,1.615,.453,()=>{
   ball(ink,0,1.57,.531,.197,.082,.064)
   ball(0xe57791,0,1.524,.565,.103,.037,.033)
  },(m,t,p)=>{m.scale.y=.497+1.29*pulse(p,.354,.469,.524,.572);m.position.y=1.615-ground-.044*pulse(p,.354,.469,.524,.572)})
 }
 function gape(p){return pulse(p,.04,.329,.392,.458)+.664*pulse(p,.501,.561,.588,.638)}
 function chomp(p){return pulse(p,.4,.46,.48,.518)+pulse(p,.59,.642,.687,.781)}
 function travel(p){return 1.79*pulse(p,.241,.49,.746,.979)}

 root.updateMatrixWorld(true)
 const bounds=new T.Box3().setFromObject(root)
 if(id===2)bounds.min.y=0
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
   const k=m.material.color.r<.06?1:(1-.66*shade)*(.82+.18*n.y)
   colors.set([k,k**1.11,k**1.26],3*j)
  }
  if(m.name==='tail coat'){
   for(let i=0;i<p.count;i++){
    const u=Math.floor(i/29)/84,t=i%29*2*pi/28
    const edge=.667+.013*cos(t*5)
    const tone=new T.Color(0xb84a1d).convertSRGBToLinear()
    const fade=(c,a,b)=>tone.lerp(new T.Color(c).convertSRGBToLinear(),ease(u,a,b))
    fade(0xe77b34,.19,.425)
    fade(0xffad51,edge-.085,edge-.015)
    fade(0xffe1a0,edge-.024,edge+.022)
    colors[3*i]*=tone.r;colors[3*i+1]*=tone.g;colors[3*i+2]*=tone.b
   }
   m.material=m.material.clone();m.material.color.set(0xffffff)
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
 if(id===0){
  let jaw=body.getObjectByName('upper pod')
  const lower=body.getObjectByName('lower pod')
  for(let m of [...body.children]){
   if(m.name.startsWith('crown'))jaw.attach(m)
   if(m.name.startsWith('ruff'))lower.attach(m)
  }
  for(let m of [...body.children])if(m.name.startsWith('eye')||m.isMesh&&m.position.y+ground>2.035&&m.position.z>.65)jaw.attach(m)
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
 // Deform a continuous tube along the centerline, retaining the same buffers.
 function rope(color,r,n=26){
  const curve=new T.CatmullRomCurve3([V(),V(0,1,0),V(0,2,0)])
  const g=new T.TubeGeometry(curve,n,r,10)
  const tube=piece(g,color);tube.frustumCulled=false
  return (pts,taper=0)=>{
   curve.points=pts;curve.arcLengthDivisions=55;curve.updateArcLengths()
   const {normals,binormals}=curve.computeFrenetFrames(n,false)
   for(let i=0;i<=n;i++){
    const v=curve.getPointAt(i/n),rad=r*(1-taper*i/n)
    for(let j=0;j<=10;j++){
     const a=j*pi/5,k=i*11+j
     let dir=normals[i].clone().multiplyScalar(-cos(a)).addScaledVector(binormals[i],sin(a))
     g.attributes.normal.setXYZ(k,dir.x,dir.y,dir.z)
     g.attributes.position.setXYZ(k,v.x+dir.x*rad,v.y+dir.y*rad,v.z+dir.z*rad)
    }
   }
   g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true
   return curve
  }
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
 const main=new T.Group();main.name='main';actor.add(main)
 if(id===0){
  for(const m of [...body.children])if(!/^(foot|leaf)/.test(m.name))main.add(m)
  const stem=rope(pine,.151)
  moves.push((t,p)=>{
   const reach=pulse(p,.26,.448,.683,.942),v=chomp(p),coil=pulse(p,.03,.236,.26,.379)
   const x=.083*sin(t*2)*(1-reach),y=2.354-.301*coil-.918*reach+.073*sin(3*t)*(1-reach)-.077*v,z=-.374*coil+2.244*reach+.127*v
   main.rotation.x=.378*reach-.155*coil
   main.position.copy(V(x,y,z).sub(V(0,1.55-ground,0).applyEuler(main.rotation)))
   stem([V(0,.429,0),V(x*.23,.846,-.153),V(x,.892+.439*(1-reach),z*.36-.369),V(x,y-.31,z-.586),V(x,y,z-.452)])
  })
 }
 if(id===2){
  const arcs=[],spots=[]
  // A diamond with soft edges and a raised middle, like the leaves of Snapbud.
  const blade=new T.SphereGeometry(1,20,16)
  {
   const p=blade.attributes.position
   for(let i=0;i<p.count;i++){
    const y=p.getY(i),r=Math.hypot(p.getX(i),p.getZ(i))||1,w=Math.pow(1-Math.abs(y),.86),c=p.getX(i)/r,s=p.getZ(i)/r
    p.setXYZ(i,.27*w*Math.sign(c)*Math.pow(Math.abs(c),1.25),.43*y,.09*w*s)
   }
   blade.computeVertexNormals()
  }
  // All suction cups are drawn in two calls.
  const lips=new T.InstancedMesh(new T.TorusGeometry(.045,.016,7,12),material(mint),62)
  const holes=new T.InstancedMesh(new T.SphereGeometry(1,10,8).scale(.037,.037,.013),material(0x216489),62)
  for(const m of [lips,holes]){m.frustumCulled=false;actor.add(m)}
  for(let s of sides){
   const bolt=piece(new T.TubeGeometry(new T.LineCurve3(V(),V(0,1,0)),12,.026,5),mint)
   bolt.material=new T.MeshBasicMaterial({color:0x93fcff});bolt.frustumCulled=false;arcs.push(bolt)
  }
  for(let j=0;j<7;j++){
   let a=sin((j+.5)*2*pi/7),b=cos((j+.5)*2*pi/7),side=Math.sign(a),grab=j===0||j===6
   const thick=grab?.215:.185,line=rope(grab?0x996aea:0x7762ce,thick)
   const cups=Array.from({length:grab?10:6},()=>{
    const spot=new T.Object3D();spots.push(spot);return spot
   })
   const tip=piece(blade,0x5b2fa8);tip.name='tip'
   moves.push((t,p)=>{
    const base=body.position.y+1.596-ground,sw=.159*sin(t*2.45+j*1.41)
    const extent=grab?pulse(p,.114,.354,.74,.924):0
    const center=target.position,wrap=ease(p,.29,.41)
    const pts=[V(.256*a,base,.226*b),V(.472*a,base-.489,.512*b),V(a*(.761+sw),base-1.042,.694*b+sw),V(a*(.84+sw),base-1.4+.06*sin(t*2+j),.95*b+sw*.5),V(a*(1.17+sw),base-1.38+.09*sin(t*2+j),1.27*b+sw*.5)]
    if(grab){
     const dz=center.z,dy=center.y+.572
     pts[1].lerp(V(side*.52,base-.291,dz*.316),extent)
     pts[2].lerp(V(side*.52,dy+.25,dz-.4),extent)
     pts[3].lerp(V(side*(.591-.254*wrap),dy,dz+.089),extent)
     pts[4].lerp(V(side*(.576-.508*wrap),dy+.079*side,dz+.311),extent)
    }
    const curve=line(pts,.5)
    // The leaf-shaped point carries on in the direction of the tentacle.
    const way=curve.getTangentAt(1)
    tip.position.copy(pts[4]).addScaledVector(way,.2)
    const flat=way.clone().cross(up).normalize()
    tip.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(flat,way,flat.clone().cross(way)))
    cups.forEach((m,h)=>{
     let u=.189+.762*h/(cups.length-1),v=curve.getPointAt(u),axis=curve.getTangentAt(u)
     let dir=V(-a*.38,0,1).cross(axis).cross(axis).negate().normalize()
     m.position.copy(v.addScaledVector(dir,thick*.96*(1-.5*u)))
     m.quaternion.setFromUnitVectors(V(0,0,1),dir);m.scale.setScalar(1.75*(1-.45*u))
    })
   })
  }
  moves.push((t,p)=>{
   spots.forEach((o,i)=>{o.updateMatrix();lips.setMatrixAt(i,o.matrix);holes.setMatrixAt(i,o.matrix)})
   lips.instanceMatrix.needsUpdate=holes.instanceMatrix.needsUpdate=true
   arcs.forEach((m,i)=>{
    m.visible=p>.385&&p<.738
    if(!m.visible)return
    const a=m.geometry.attributes.position
    for(let j=0;j<=12;j++){
     let u=j/12,theta=i*pi+u*6.28+t*6,r=.47+.096*sin(j*17+Math.floor(t*20))
     for(let k=0;k<=5;k++)a.setXYZ(6*j+k,target.position.x+r*cos(theta)+.028*cos(k*1.257),target.position.y+.143+u*1.112+.027*sin(k*1.257),target.position.z+r*sin(theta))
    }
    a.needsUpdate=true
   })
  })
 }
 const flock=[]
 if(id===4&&!wingman)for(const side of sides){
  const bat=make(4,true);actor.add(bat);flock.push([side,bat])
 }
 actor.pose=(t,p=0)=>{
  actor.strength=pulse(p,0,.147,.858,1)
  target.visible=!wingman&&actor.strength>.001
  target.scale.setScalar(actor.strength)
  target.position.set(0,id===4?-.5:0,[3.02,2.09,3.38,3.17,2.48][id])
  if(actor.strength<=.001)target.position.z=0
  const pull=ease(p,.377,.716)-ease(p,.762,.979)
  if(id===2){
   target.position.z-=2.285*pull
   target.position.y=-.5+.827*pull
   target.position.x=.057*sin(t*67)*pulse(p,.38,.416,.723,.753)
   target.rotation.z=target.position.x*1.48
  }else if(id===1){target.position.y=1.39*pulse(p,.493,.625,.646,.847);target.rotation.x=pi*2*ease(p,.496,.841)}
  else if(id===0)target.rotation.x=.244*chomp(p)
  else if(id===3)target.rotation.x=.785*pulse(p,.675,.725,.753,.929)
  body.rotation.set(0,0,0);body.position.set(0,0,0)
  let squash=0
  if(id===1){
   body.position.y=-2.53*pulse(p,.109,.302,.41,.556)+.349*pulse(p,.495,.579,.601,.713)
   body.position.z=travel(p)
   body.rotation.x=.555*pulse(p,.018,.152,.23,.37)-.222*pulse(p,.407,.57,.606,.709)
   body.rotation.z=.146*sin(p*63)*pulse(p,.044,.109,.27,.35)
   squash=.191*pulse(p,.022,.078,.09,.18)+.207*pulse(p,.643,.715,.741,.844)
  }
  if(id===2)body.position.y=.115*sin(t*2.77)+.191*pulse(p,.033,.186,.27,.45)
  if(id===3){
   body.rotation.y=.044*sin(t*2.24)*(1-actor.strength)
   squash=.142*pulse(p,.022,.201,.224,.391)+.064*pulse(p,.428,.524,.56,.747)
  }
  if(id===4){
   const high=pulse(p,.008,.246,.251,.48)+.559*pulse(p,.592,.766,.805,.985)
   const dive=pulse(p,.241,.496,.565,.812)
   body.position.set(0,2.393*high-.267*dive+.094*sin(t*8.8)*(1-dive),1.307*dive-.483*high)
   body.rotation.x=.492*dive-.124*high
   for(let [s,m] of flock){
    let u=Math.max(0,p-(s<0?.093:.188))
    m.visible=p>.013&&p<.986
    if(!m.visible)continue
    m.pose(t+s*.293,u)
    const k=pulse(u,.246,.496,.579,.791)
    m.scale.setScalar(.719*pulse(p,.013,.185,.823,.989))
    m.position.set(s*(1.636-1.011*k),.987-.826*k,-.644+1.279*k)
    m.rotation.y=-s*.295
   }
  }
  still.set(1+squash*.43,1-squash+.012*sin(t*2.66),1+squash*.38)
  for(const fn of moves)fn(t,p)
 }
 actor.pose(0)
 return actor
}
return {make,roster,realms}
})(THREE)
