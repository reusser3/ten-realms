/* The five henchmen of the Jungle realm: shapes and basic movement, from Ian's henchmen gallery (concepts/henchmen).
   Y is up, they face +z, feet at zero. make(index, true) leaves out the practice target. Menacing moves, lines and game patterns are in jungle.js. */
Henchmen.models.cat = (T => {
const realms=['Jungle'],roster=[['Canopy Cat','Overhead slash']]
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
 function face(y,z,k=1,x=0,teeth=true){
  for(let s of sides){
   let u=x+s*.305*k
   ball(ink,u,y,z,.113*k,.157*k,.085*k)
   ball(white,u-.026*k,y+.054*k,z+.071*k,.028*k)
   ball(0x60321e,u,y+.171*k,z+.037*k,.214*k,.062*k,.074*k,s*.42)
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
 const fur=0xe8a53a,dark=0x33231a,belly=0xfbeccb,tooth=0xfffaf0,glow=0x8ff05a,gilt=0xe8b53a,gem=0x2fa08a,teal=0x2f9a7a,scarlet=0xd8432f
 const clamp=x=>Math.max(0,Math.min(1,x)),arc=(x,a,b)=>{let u=clamp((x-a)/(b-a));return 4*u*(1-u)}
 function spots(list,cream){
  return (x,y,z)=>{
   x=Math.abs(x)
   if(cream(x,y,z))return [belly,belly,0]
   for(const [a,b,c,r] of list){
    const q=((x-a)**2+(y-b)**2+(z-c)**2)/(r*r)
    if(q<1.28)return q<.35?[dark,0x955121,1-ease(q,.04,.23)]:[dark,fur,ease(q,.77,1.28)]
   }
   return [fur,fur,0]
  }
 }
 const core=[[0,.91,-.47,.608,.571,.64],[0,.904,.052,.539,.492,.783],[0,.97,.536,.596,.611,.565]]
 for(const s of sides)for(const f of sides){
  const x=.416*s,z=.611*f
  if(f>0)continue
  core.push([x,.769,z,f<0?.344:.246,f<0?.588:.504,.314],[x,.47,z-f*.079,.217,.341,.212],[x,.275,z,.176,.227,.186],[x,.169,z+.102,.235,.166,.274])
  for(let j=-1;j<=1;j++)core.push([x+j*.129,.123,z+.278-.026*Math.abs(j),.104,.121,.136])
 }
 const patches=[[.664,1.021,-.597,.113],[.736,.782,-.51,.091],[.683,.62,-.733,.094],[.51,1.25,-.403,.103],[.331,1.382,-.651,.081],[.195,1.39,-.207,.1],[.42,1.256,-.04,.097],[.533,1.023,.125,.092],[.125,1.456,.223,.085],[.617,.929,.502,.106],[.641,.676,.654,.079],[.441,.574,.863,.069],[.223,1.151,-.99,.093],[.416,.938,-.94,.088]]
 const hide=paintSkin(sculpt(white,core,.077,.023),spots(patches,(x,y,z)=>y<.238+.03*cos(12*z)||y<.73&&x<.321&&z>.01))
 hide.name='coat'
 for(const s of sides)for(const f of sides){
  if(f>0){
   const x=s*.416
   joint('arm'+s,x,.96,.611,()=>{
    paintSkin(sculpt(white,[[x,.884,.611,.262,.364,.284],[x,.582,.555,.211,.316,.214],[x,.351,.597,.177,.224,.189]],.079,.02),spots(patches,()=>false))
   },()=>{})
  }
  joint('pad'+s+f,.416*s,.154,.611*f,()=>{
   if(f>0){
    let paw=[[s*.416,.166,.713,.237,.166,.278]]
    for(let j=-1;j<=1;j++)paw.push([s*.416+j*.129,.123,.889-.026*Math.abs(j),.104,.121,.136])
    sculpt(belly,paw,.05,.017)
   }
   for(let i=-1;i<=1;i++){
    ball(0xb36a45,.416*s+i*.125,.034,.611*f+.241,.052,.025,.06)
    if(f>0)horn(tooth,.035,[.416*s+i*.125,.143,.936],[.416*s+i*.125,.113,1.012],[.416*s+i*.125,.069,1.055])
   }
  },()=>{})
 }
 joint('ruff',0,1.115,.639,()=>{
  for(let i=-9;i<=9;i++){
   let a=i*.327,x=sin(a),z=cos(a),k=i%2===0
   const m=petal(k?teal:scarlet,.634*x,1.037-.141*z,.602+.534*z,.124,k?.288:.225,.073)
   m.rotation.order='YXZ';m.rotation.y=a;m.rotation.x=pi-.471
   ball(i%2?gem:tooth,.633*x,1.145-.128*z,.602+.54*z,.059)
  }
  const r=ring(gilt,0,1.087,.602,.619,.052,true);r.scale.y=.89;r.rotation.x+=.216
  ring(gilt,0,.91,1.207,.148,.036)
  petal(gem,0,.908,1.209,.13,.168,.073,pi)
  ball(tooth,-.037,.956,1.275,.021)
 },()=>{})
 const markings=[[0,2.164,1.211,.063],[.15,2.21,1.131,.059],[.301,2.236,.981,.082],[.539,2.05,1.029,.074],[.653,1.94,1.014,.091],[.769,1.735,.929,.083],[.701,1.533,1.073,.073],[.791,1.545,.685,.087],[.738,1.855,.542,.111],[.56,1.921,.334,.093],[.339,2.049,.265,.076],[.399,1.731,.129,.108],[.135,1.894,.12,.089],[.63,1.5,.317,.085],[.121,2.302,.757,.082]]
 joint('skull',0,1.423,.636,()=>{
  paintSkin(sculpt(white,[[0,1.693,.768,.805,.642,.694],[0,1.509,.951,.753,.431,.541],[0,1.483,1.312,.295,.244,.272]],.112,.017),spots(markings,(x,y,z)=>y<1.279+.19*x&&z>.853))
  for(let s of sides){
   sculpt(belly,[[s*.186,1.432,1.423,.246,.177,.189],[s*.326,1.409,1.369,.19,.136,.13]],.05,.018)
   fang(s*.278,1.293,1.509,1.07)
   for(let j=0;j<3;j++){
    let y=1.423+.038*j
    ball(dark,s*(.249+.052*(j%2)),y,1.598-.017*(j%2),.014)
    horn(tooth,.011,[s*.327,y,1.529],[s*.551,y+.031*(j-1),1.534],[s*(.837-.038*Math.abs(j-1)),y+.096*(j-1),1.461])
   }
   ball(dark,s*.336,1.766,1.386,.178,.195,.085,s*.19)
   ball(glow,s*.333,1.765,1.411,.149,.162,.081,s*.19).userData.glow=1
   ball(ink,s*.319,1.769,1.487,.041,.125,.02)
   ball(white,s*.286,1.837,1.501,.026)
   ball(dark,s*.347,1.911,1.429,.244,.059,.064,s*.34)
  }
  petal(dark,0,1.542,1.589,.141,.099,.067,pi)
  ball(0x915a45,-.025,1.584,1.642,.047,.014,.012)
  path(dark,.012,[0,1.512,1.596],[0,1.444,1.576],[0,1.37,1.53])
 },()=>{})
 joint('jaw',0,1.364,1.185,()=>{
  ball(belly,0,1.28,1.341,.308,.125,.212)
  ball(0x71252e,0,1.333,1.375,.287,.085,.192)
  ball(0xf98776,0,1.306,1.482,.178,.053,.107)
 },()=>{})
 for(let s of sides){
  joint('ear'+s,s*.535,2.037,.682,()=>{
   ball(dark,s*.613,2.159,.631,.259,.255,.151,-s*.354)
   ball(fur,s*.613,2.154,.664,.252,.248,.157,-s*.354)
   ball(belly,s*.628,2.167,.764,.179,.172,.066,-s*.354)
   ball(0xb36946,s*.638,2.16,.794,.114,.119,.041,-s*.354)
   ball(belly,s*.622,2.17,.49,.089,.09,.022)
   if(s===1)ring(gilt,.807,2.069,.742,.074,.02)
  },()=>{})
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
 const floor=id===4?-.5:0
 const distance=1.985
 const warning=piece(new T.RingGeometry(.493,.586,48),red)
 warning.rotation.x=-pi/2;warning.material=new T.MeshBasicMaterial({color:0xff301d,side:T.DoubleSide});warning.castShadow=false
 const fill=piece(new T.CircleGeometry(.52,48),red)
 warning.name=fill.name='warn'
 fill.rotation.x=-pi/2;fill.material=new T.MeshBasicMaterial({color:0xff4621,transparent:true,opacity:.31,depthWrite:false})
 warning.position.set(0,floor+.037,distance);fill.position.copy(warning.position)
 const get=n=>body.getObjectByName(n),head=get('skull'),ruff=get('ruff'),jaw=get('jaw')
 for(let obj of [jaw,get('ear1'),get('ear-1')]){
  obj.position.sub(head.position);head.add(obj)
 }
 const lids=head.children.filter(m=>m.isMesh&&m.position.y>.27&&m.position.y<.442&&m.position.z>.71)
 const height=lids.map(m=>[m.position.y,m.scale.y])
 const pos=hide.geometry.attributes.position,rest=pos.array.slice()
 const legs=[],weights=new Float32Array(pos.count*3)
 for(let f of sides)for(let s of sides)legs.push({f,s,pad:get('pad'+s+f),delta:V()})
 for(let i=0;i<pos.count;i++){
  let y=pos.getY(i),z=pos.getZ(i)
  weights[3*i]=ease(y,.268,.891)
  weights[3*i+1]=ease(z,-.571,.576)
  weights[3*i+2]=(z>0?2:0)+(pos.getX(i)>0?1:0)
 }
 const curve=new T.CatmullRomCurve3([V(),V(0,1,0),V(1,2,0)])
 const tail=piece(new T.TubeGeometry(curve,60,.1,16),white,body),tip=dot(body,dark,0,0,0,.117)
 tail.frustumCulled=false
 const rgb=new Float32Array(61*17*3)
 for(let i=0;i<=60;i++)for(let j=0;j<=16;j++)new T.Color(i>=53||i>=43&&i<48||i>=33&&i<37||i>=23&&i<26?dark:fur).convertSRGBToLinear().toArray(rgb,(i*17+j)*3)
 tail.geometry.setAttribute('color',new T.BufferAttribute(rgb,3));tail.material.vertexColors=true
 const dust=Array.from({length:14},(_,i)=>dot(actor,i%3===0?teal:0xffdd8c,0,0,0,.05))
 const slide=(p,a,b)=>clamp((p-a)/(b-a))


 // Rotate the chest around the hips. Keep the heels in world contact.
 const stand=p=>pulse(p,.138,.404,.501,.655)
 function paw(p,s){
  const rise=stand(p),raise=pulse(p,.149,.448,.504,.638),swing=pulse(p,.502,.597,.644,.805)
  const wide=pulse(p,.149,.359,.526,.603)
  return V(s*(.416+.578*wide-.245*swing),.154+2.574*raise+.381*rise+.186*swing,.611-.351*rise+.197*raise+.959*swing)
 }
 const pitch=p=>-1.01*pulse(p,.214,.441,.517,.604)+.267*pulse(p,.573,.63,.679,.826)
 const trails=[]
 for(let s of sides)for(let j=-1;j<=1;j++){
  const g=new T.BufferGeometry(),ix=[]
  g.setAttribute('position',new T.BufferAttribute(new Float32Array(21*6),3))
  for(let i=0;i<40;i+=2)ix.push(i,i+1,i+2,i+1,i+3,i+2)
  g.setIndex(ix)
  const m=new T.Mesh(g,new T.MeshBasicMaterial({color:0xfff4c3,side:T.DoubleSide,transparent:true,depthWrite:false}))
  m.frustumCulled=false;body.add(m);trails.push({s,j,m})
 }
 actor.pose=(t,p=0,walk=false)=>{
  const run=walk?1:0,phase=t*6.3

  const hit=.586,age=p-hit,recoil=arc(age,0,.21)
  const jump=stand(p),low=arc(p,.009,.15)+.93*arc(p,.622,.789),load=arc(p,.009,.15)
  actor.strength=pulse(p,0,.218,.796,1)
  const breath=.021*sin(t*3.48)+.039*run*sin(phase*2)
  const slam=pulse(p,.521,.631,.692,.836)
  const front=breath-.267*low+.15*jump,rear=breath*.48-.143*low+.139*jump
  const reach=-.15*load+.11*slam
  const angle=1.314*jump,cy=cos(angle),sy=sin(angle)
  const chestY=.915+front+1.131*sy,chestZ=-.52+1.131*cy+reach
  for(let l of legs){
   const {s,f,pad,delta}=l,cycle=phase+(s>0?pi:0)+(f<0?2.36:0)
   delta.set(0,.134*run*Math.max(0,sin(cycle)),-run*cos(cycle)*.211)
   pad.position.set(s*.416,.154,f*.611).add(delta)
   if(f===1){
    pad.position.copy(paw(p,s)).add(delta)
    const arm=get('arm'+s)
    arm.position.set(s*(.416+.097*jump),chestY,chestZ+.096*jump+.092*slam)
    pad.rotation.x=pitch(p)
    const bone=pad.position.clone().add(V(0,.077,.024).applyQuaternion(pad.quaternion)).sub(arm.position)
    arm.scale.y=bone.length()/.71
    arm.quaternion.setFromUnitVectors(V(0,-1,0),bone.normalize())
   }
  }
  for(let i=0;i<pos.count;i++){
   const k=3*i,w=weights[k],f=weights[k+1],l=legs[weights[k+2]],d=l.delta
   const a=l.f<0?1-w:0,y=rest[k+1]-.915,z=rest[k+2]+.52
   const influence=ease(z,-.17,.82)*Math.max(ease(rest[k+1],.29,.79),ease(z,.345,.595))
   pos.setXYZ(i,rest[k],rest[k+1]+a*d.y+w*(front*f+rear*(1-f))+influence*(y*(cy-1)+z*sy),rest[k+2]+w*reach*f+a*d.z+a*w*.45*low+influence*(z*(cy-1)-y*sy))
  }
  for(const {s,j,m} of trails){
   m.visible=p>.524&&p<.714
   if(!m.visible)continue
   m.material.opacity=.953*pulse(p,.524,.572,.631,.714)
   const attr=m.geometry.attributes.position
   for(let i=0;i<=20;i++){
    const u=i/20,at=p-.065*(1-u),v=paw(at,s),b=pitch(at),width=.03*sin(pi*u)
    for(let h=0;h<2;h++)attr.setXYZ(i*2+h,v.x+j*.125+(h?width:-width),v.y-.085*cos(b)-.444*sin(b),v.z+.444*cos(b)-.085*sin(b))
   }
   attr.needsUpdate=true
  }
  pos.needsUpdate=true;hide.geometry.computeVertexNormals()
  head.position.set(.029*sin(phase)*run,chestY+.508+.022*sin(t*3.48-.6),chestZ+.025+.121*jump-.086*slam)
  head.rotation.set(.028*sin(t*2.19)+.153*low+.241*jump+.189*slam,.074*sin(t*1.79)*(1-actor.strength),.033*sin(t*1.83))
  jaw.rotation.x=.013+.48*pulse(p,.224,.393,.504,.576)
  ruff.position.set(0,chestY+.2,chestZ+.028);ruff.rotation.x=.037*sin(t*3.48-.9)-.17*jump-.104*low
  for(let s of sides)get('ear'+s).rotation.z=-s*(.45*low+.365*jump+.24*Math.pow(Math.max(0,sin(t*3+s)),22))
  const blink=1-.96*Math.pow(Math.max(0,cos(t*1.91-2.53)),124)*(1-actor.strength)
  lids.forEach((m,i)=>{m.scale.y=height[i][1]*blink;m.position.y=.342+(height[i][0]-.342)*blink})
  const wag=.43*sin(t*2.351)+.49*sin(p*6*pi)*actor.strength
  curve.points=[V(0,.923+rear,-.821),V(.06,.853+rear,-1.279),V(.382+wag*.32,1.071-.369*jump,-1.566),V(.777+wag*.48,1.555-.65*jump,-1.545),V(.709+wag*.72,1.871-.751*jump+.093*sin(t*3),-1.31),V(.472+wag*.77,1.886-.675*jump+.131*sin(t*3-.36),-1.197)]
  curve.updateArcLengths();tip.position.copy(curve.points[5])
  let frame=curve.computeFrenetFrames(60,false),g=tail.geometry.attributes,n=V()
  for(let i=0;i<=60;i++){
   const c=curve.getPointAt(i/60),r=.105+.038*(1-ease(i,0,16))+.012*ease(i,38,58)
   for(let j=0;j<=16;j++){
    let a=pi*j/8,k=i*17+j
    n.copy(frame.normals[i]).multiplyScalar(-cos(a)).addScaledVector(frame.binormals[i],sin(a))
    g.normal.setXYZ(k,n.x,n.y,n.z);g.position.setXYZ(k,c.x+r*n.x,c.y+r*n.y,c.z+r*n.z)
   }
  }
  g.position.needsUpdate=g.normal.needsUpdate=true
  target.visible=p>0&&p<1;target.scale.setScalar(actor.strength)
  target.position.set(0,.133*arc(age,.032,.191),distance+.517*pulse(age,0,.078,.133,.344))
  target.rotation.set(.735*recoil,0,.066*recoil)
  target.scale.y*=1-.243*arc(age,0,.083)
  let u=slide(p,.059,hit)
  warning.visible=fill.visible=u>0&&u<1;fill.scale.setScalar(u)
  dust.forEach((m,i)=>{
   let a=i*2.4,u=age/.119
   m.visible=u>0&&u<1
   if(!m.visible)return
   m.position.set( .76*u*sin(a),.12*(1-u)+.65*4*u*(1-u)*(.68+.31*sin(i)),distance-.246+.47*u*cos(a))
   m.scale.set(.032,.096,.035).multiplyScalar(1-u);m.rotation.z=a+u*4
  })
 }
 actor.pose(0)
 return actor
}
return {make,roster,realms}
})(THREE)

Henchmen.models.jungle = (T => {
const realms=['Jungle'],roster=[['Drum Gorilla','Jump slam'],['Dart Hopper','Dart volley'],['Vine Viper','Constrict'],['Mango Macaw','Mango drop'],['Canopy Cat','Overhead slash']]
function make(id,wingman=false){ if(id===4)return Henchmen.models.cat.make(0,wingman)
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
 function face(y,z,k=1,x=0,teeth=true){
  for(let s of sides){
   let u=x+s*.305*k
   ball(ink,u,y,z,.113*k,.157*k,.085*k)
   ball(white,u-.026*k,y+.054*k,z+.071*k,.028*k)
   ball(0x60321e,u,y+.171*k,z+.037*k,.214*k,.062*k,.074*k,s*.42)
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
 const dark=0x33231a,cream=0xfbeccb,tooth=0xfffaf0,gilt=0xe8b53a,gem=0x2fa08a,teal=0x2f9a7a,scarlet=0xd8432f
 const fur=0x342b3e,skin=0x70423d,stone=0xa9a894,slate=0x86876f,aqua=0x4af0d0,moss=0x6f9a3a,fern=0x3f8038,lime=0x85c540,azure=0x2f7fd0,sea=0x11af98
 const clamp=x=>Math.min(1,Math.max(0,x)),arc=(p,a,b)=>{let u=clamp((p-a)/(b-a));return 4*u*(1-u)}
 function jewel(x,y,z,r,c){
  ball(gilt,x,y,z,r,r,.49*r)
  ball(c,x,y,z+.31*r,.744*r,.744*r,.394*r)
  ball(tooth,x-r*.2,y+r*.28,z+.66*r,r*.109)
 }
 function eye(x,y,z,s,k,c,slit=false){
  ball(dark,x,y,z,.152*k,.183*k,.091*k,s*.16)
  ball(c,x,y,z+.023*k,.131*k,.155*k,.091*k,s*.16).userData.glow=1
  ball(ink,x-.012*s*k,y,z+.102*k,(slit?.033:.073)*k,.124*k,.043*k)
  ball(white,x-.04*k,y+.066*k,z+.139*k,.028*k)
  ball(dark,x,y+.15*k,z+.077*k,.197*k,.051*k,.061*k,s*.364)
 }
 function blossom(x,y,z,k){
  circle(5,(a,b)=>ball(0xff8ab0,x+a*k*.69,y+b*k*.69,z,.54*k,.54*k,.33*k))
  ball(gold,x,y,z+.027,.43*k)
 }
 if(id===0){
  sculpt(fur,[[0,1.057,-.146,.734,.773,.578],[0,1.492,0,.992,.67,.621],[0,1.773,-.221,.707,.632,.563]])
  sculpt(0x694d58,[[0,1.182,.279,.603,.595,.317],[0,1.502,.339,.708,.395,.31]])
  for(let s of sides){
   joint('heel'+s,s*.38,.719,-.086,()=>{
    sculpt(fur,[[s*.395,.524,-.131,.35,.477,.398],[s*.426,.284,-.057,.265,.236,.282]])
    sculpt(skin,[[s*.431,.176,.114,.331,.173,.402],...[-1,0,1].map(j=>[s*.43+j*.166,.124,.399,.111,.119,.163])],.045,.024)
    for(let i=-1;i<=1;i++)ball(0xb08b71,s*.43+i*.166,.141,.544,.062,.046,.025)
   })
   joint('fist'+s,s*.84,1.535,0,()=>{
    sculpt(fur,[[s*.854,1.479,0,.434,.449,.458],[s*1.042,1.111,.083,.355,.472,.375],[s*1.092,.863,.114,.355,.293,.33]])
    for(let j=0;j<3;j++)petal(0x493549,s*(.815+.152*j),1.521-j*.059,.339,.164,.292,.103,-s*(2.78-j*.27))
    const x=1.099*s
    fillet(stone,x,.844,.131,.431,.475)
    for(let y of [.646,1.046])ring(slate,x,y,.131,.416,.04,true)
    ring(moss,x,1.097,.131,.42,.042,true)
    ring(gilt,x,.69,.131,.427,.022,true)
    jewel(x,.869,.57,.145,aqua)
    for(let d of sides)path(aqua,.017,[x+d*.115,.86,.555],[x+d*.227,.938,.502],[x+d*.319,.841,.421],[x+d*.377,.888,.339])
    sculpt(skin,[[x,.424,.175,.424,.356,.389],[x-s*.291,.469,.436,.176,.184,.182],...[-1,0,1].map(j=>[x+j*.209,.255,.386,.156,.248,.196])],.049,.023)
    for(let j=-1;j<=1;j++)ball(0x956457,x+j*.209,.202,.562,.089,.094,.028)
   })
  }
  joint('head',0,1.787,.324,()=>{
   sculpt(fur,[[0,2.067,.334,.66,.618,.542],[0,1.827,.493,.552,.412,.41]])
   for(let s of sides){
    ball(fur,s*.608,2.031,.311,.191,.207,.142);ball(skin,s*.648,2.046,.399,.107,.136,.074)
    ball(0x955c42,s*.218,2.084,.765,.29,.247,.129,s*.285)
    eye(s*.218,2.094,.871,s,.85,aqua)
    for(let j=0;j<2;j++)petal(fur,s*(.481+.099*j),1.923+.103*j,.629,.156,.301,.117,s*2.93)
   }
   sculpt(0x986044,[[0,1.798,.819,.461,.291,.292],[0,1.664,.747,.392,.219,.255]])
   ball(dark,0,1.941,1.048,.232,.129,.088)
   for(let s of sides){ball(ink,s*.093,1.931,1.127,.054,.032,.016);fang(s*.308,1.718,1.036,.913)}
   path(dark,.019,[-.312,1.691,1.024],[0,1.723,1.103],[.312,1.691,1.024])
   for(let i=-2;i<=2;i++)petal(slate,.19*i,2.515-.045*i*i,.479,.144,.246,.127,-i*.34)
   ring(moss,0,2.421,.317,.534,.064,true);jewel(0,2.424,.864,.131,aqua);blossom(.424,2.442,.729,.084)
  })
 }
 if(id===1){
  const paint=m=>paintSkin(m,(x,y,z)=>[sea,0x153e49,ease(sin(y*12+2*sin(z*8))*cos(x*13),.41,.57)])
  paint(sculpt(white,[[0,.694,-.092,.499,.529,.51],[0,.961,-.032,.54,.45,.45]]))
  ball(0xffd878,0,.658,.219,.424,.435,.30)
  ball(0x6f8a4a,0,.906,-.562,.485,.381,.263)
  cyl(0x4f7fa0,0,1.093,-.662,.14,.14,1.047).rotation.z=pi/2
  for(let s of sides){
   ring(brown,s*.3,1.093,-.662,.14,.031).rotation.y=pi/2
   joint('heel'+s,s*.371,.504,-.162,()=>{
    paint(sculpt(white,[[s*.524,.424,-.197,.327,.384,.38],[s*.551,.215,-.129,.216,.188,.308]]))
    ball(orange,s*.56,.104,.073,.212,.1,.347)
    for(let j=-1;j<=1;j++)ball(orange,s*.554+.133*j,.079,.343-.043*Math.abs(j),.092,.078,.18,j*.22)
   })
   joint('hand'+s,s*.421,.843,.16,()=>{
    sculpt(sea,[[s*.488,.63,.321,.131,.281,.159],[s*.457,.376,.478,.109,.223,.13],[s*.39,.217,.602,.124,.152,.148]])
    ball(orange,s*.401,.112,.655,.155,.094,.164)
    for(let j=-1;j<=1;j++){
     path(orange,.043,[s*.401,.114,.682],[s*.401+.074*j,.083,.786],[s*.401+.127*j,.069,.872-.047*Math.abs(j)])
     ball(orange,s*.401+.127*j,.069,.872-.047*Math.abs(j),.072,.059,.077)
    }
   })
  }
  ring(0xc8432f,0,.985,.017,.515,.105,true)
  for(let j of [1,2])petal(scarlet,-.102*j,.85,.573,.092,.193,.054,2.54+j*.37)
  jewel(-.147,.977,.625,.091,gilt)
  joint('head',0,1.285,.078,()=>{
   paint(sculpt(white,[[0,1.332,.114,.763,.429,.59],...sides.map(s=>[s*.431,1.586,.157,.346,.356,.36])]))
   for(let s of sides){
    ball(0x113e46,s*.431,1.591,.366,.283,.302,.199)
    eye(s*.431,1.594,.508,s,1.56,0xf7b52f)
    ball(cream,s*.478,1.235,.527,.177,.113,.096)
    for(let j=-1;j<=1;j++)ball(orange,s*(.485+j*.065),1.245+.023*(j%2),.619,.023)
    ball(0x153e49,s*.101,1.433,.671,.032,.024,.018)
   }
   lathe(0xe6d6ae,0,1.84,.06,[[0,.032],[.61,.017],[.747,.063],[.685,.115],[.468,.138],[.414,.301],[.285,.408],[0,.43]],.836)
   ring(0x7a4a2a,0,2.012,.06,.457,.057,true).scale.y=.84
   petal(teal,.385,2.157,.267,.079,.237,.044,-.531)
   jewel(0,2.021,.451,.092,gem)
  })
  joint('lips',0,1.245,.566,()=>{
   ball(0x15765d,0,1.242,.648,.242,.188,.216)
   ring(0xb6df65,0,1.242,.809,.143,.05);ball(ink,0,1.242,.831,.121,.115,.028)
  })
 }
 if(id===2){
  const emerald=0x207554
  joint('hood',0,1.602,.196,()=>{
   for(let s of sides){
    ball(emerald,s*.496,1.456,.015,.468,.793,.196,-s*.412)
    for(let j=0;j<4;j++){
     let y=1.096+j*.201,x=s*(.524+.098*j)
     petal(j%2?fern:lime,x,y,.163,.145,.374,.096,-s*(.809+.104*j))
     horn(0xffdc77,.019,[x-.126*s,y-.107,.235],[x,y,.259],[x+.191*s,y+.133,.228])
    }
    ball(0x124a37,s*.72,1.715,.254,.153,.214,.061,-s*.431)
    ball(gilt,s*.72,1.715,.296,.114,.169,.041,-s*.431)
    ball(scarlet,s*.72,1.715,.332,.068,.114,.027,-s*.431)
    blossom(s*.801,1.968,.217,.082)
   }
   sculpt(emerald,[[0,1.894,.346,.652,.534,.533],[0,1.744,.638,.559,.288,.454]],.069,.023)
   for(let s of sides){
    eye(s*.335,1.975,.801,s,1.065,0xfac044,true)
    fang(s*.269,1.543,.973,1.427)
    ball(0x0d3c2a,s*.134,1.792,1.075,.037,.046,.02,s*.313)
    for(let j=0;j<3;j++)ball(lime,s*(.42+j*.07),1.754+.033*j,.932-j*.071,.034)
   }
   for(let j=-3;j<=3;j++)ball(j%2?orange:scarlet,.116*j,2.292-.024*j*j,.691-.032*j*j,.067)
   jewel(0,2.244,.756,.113,gilt)
   for(let i=-1;i<=1;i++)petal(i?fern:lime,.149*i,2.408,.402,.107,.247,.076,-i*.728)
   ball(0x5a2630,0,1.533,.642,.473,.084,.405)
  })
  joint('jaw',0,1.526,.381,()=>{
   ball(cream,0,1.47,.676,.478,.124,.382)
   ball(0xde6263,0,1.529,.701,.417,.078,.331)
  })
 }
 if(id===3){
  const ruby=0xe8433a,amber=0xf7b52f
  sculpt(ruby,[[0,1.329,-.061,.556,.691,.514],[0,1.154,-.24,.432,.519,.471]])
  ball(amber,0,1.233,.196,.438,.518,.341)
  for(let i=-3;i<=3;i++){
   const a=.366*i
   petal(i%2?teal:azure,.429*sin(a),1.372,.455*cos(a)+.052,.108,.233,.081,pi+.313*a)
   ball(gilt,.481*sin(a),1.493,.479*cos(a)+.076,.061)
  }
  jewel(0,1.363,.564,.128,azure)
  joint('train',0,1.121,-.348,()=>{
   for(let i=-2;i<=2;i++){
    let m=petal(i===0?ruby:Math.abs(i)===1?teal:azure,.143*i,.817,-.856,.143,.756-.085*Math.abs(i),.102)
    m.rotation.order='YXZ';m.rotation.y=-.231*i;m.rotation.x=-2.08
   }
  })
  for(let s of sides){
   joint('talon'+s,s*.194,.924,.018,()=>{
    ball(amber,s*.194,.896,.018,.126,.186,.136)
    for(let j=-1;j<=1;j++)horn(0x593623,.048,[s*.193+j*.064,.811,.053],[s*.182+j*.079,.73,.144],[s*.151+j*.057,.613,.138],[s*.123+j*.035,.572,.052])
   })
   joint('wing'+s,s*.401,1.537,-.044,()=>{
    for(let j=0;j<7;j++){
     let a=.378+.205*j
     for(let layer=0;layer<3;layer++){
      let length=[.82,.613,.434][layer]-.068*cos(3*a)
      let m=petal([azure,teal,amber][layer],s*(.424+length*sin(a)),1.517-length*cos(a),-.222+.097*layer,.185-.014*layer,[.634,.483,.363][layer]-.124*cos(a),.091,-s*(pi-a))
      m.position.z-=.062*cos(a)
     }
    }
    ball(ruby,s*.721,1.382,.006,.447,.306,.239,s*.345)
    for(let j=0;j<4;j++)ball(ruby,s*(.57+j*.134),1.159+.036*j,.041,.122,.154,.136)
    jewel(s*.785,1.393,.238,.108,azure)
   })
  }
  joint('head',0,1.851,.053,()=>{
   sculpt(ruby,[[0,2.008,.119,.64,.608,.581],[0,1.863,.269,.56,.42,.452]])
   for(let s of sides){
    ball(cream,s*.302,2.012,.554,.29,.311,.174)
    eye(s*.285,2.038,.694,s,1.049,0xf7b52f)
    for(let j=0;j<3;j++)ball(ruby,s*(.3+.076*j),1.86+.037*j,.695-.021*j,.024)
   }
   ball(dark,0,1.699,.752,.211,.191,.217)
   horn(amber,.249,[0,1.927,.625],[0,1.91,.871],[0,1.818,1.01],[0,1.61,1.012])
   for(let s of sides)ball(0x99502b,s*.121,2.081,.945,.027,.019,.022)
   for(let i=-3;i<=3;i++){
    const a=i*.313
    petal(i%2?teal:azure,.573*sin(a),2.28+.412*cos(a),.047,.128,.39,.076,-a)
    petal(i%2?ruby:amber,.481*sin(a),2.256+.336*cos(a),.196,.112,.291,.079,-a)
   }
   ring(gilt,0,2.392,.122,.523,.054,true);jewel(0,2.388,.642,.121,azure)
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
 const distance=[2.88,3.35,3.49,3.29][id]
 const warning=piece(new T.RingGeometry(.493,.586,48),red)
 warning.rotation.x=-pi/2;warning.material=new T.MeshBasicMaterial({color:0xff301d,side:T.DoubleSide});warning.castShadow=false
 const fill=piece(new T.CircleGeometry(.52,48),red)
 warning.name=fill.name='warn'
 fill.rotation.x=-pi/2;fill.material=new T.MeshBasicMaterial({color:0xff4621,transparent:true,opacity:.31,depthWrite:false})
 warning.position.set(0,floor+.037,distance);fill.position.copy(warning.position)
 const get=n=>body.getObjectByName(n)
 // Sample one continuous backbone from the resting spiral through the attack path.
 function makeSpine(){
  const N=256,S=24,geo=new T.BufferGeometry(),indices=[]
  for(let i=0;i<N;i++)for(let j=0;j<S;j++){
   const a=i*(S+1)+j,b=a+S+1
   indices.push(a,b,a+1,b,b+1,a+1)
  }
  geo.setIndex(indices)
  for(const k of ['position','normal','color'])geo.setAttribute(k,new T.BufferAttribute(new Float32Array((N+1)*(S+1)*3),3))
  const m=piece(geo,white,body);m.material.vertexColors=true;m.material.side=T.DoubleSide;m.frustumCulled=false;m.receiveShadow=true
  const colors=[0x175941,0x207554,lime,cream].map(x=>new T.Color(x).convertSRGBToLinear())
  const rest=[]
  for(let i=0;i<=96;i++){
   const f=i/96,a=11.85*(f-1)-pi/2,r=.81-.23*f
   rest.push(V(r*cos(a),.129+.515*f,r*sin(a)))
  }
  const route=[...rest,V(.384,.481,-.407),V(.477,.264,.196),V(.006,.217,.815),V(-.59,.206,1.535),V(-.614,.207,2.372)]
  const entry=route.length
  for(let i=0;i<=84;i++){
   const a=3.5*pi*i/84
   route.push(V(.658*sin(a),.191+.492*i/84,distance-.658*cos(a)))
  }
  const path=new T.CatmullRomCurve3(route);path.arcLengthDivisions=1800
  const lengths=path.getLengths(),end=path.getLength(),base=lengths[Math.round(1800*96/(route.length-1))],begin=lengths[Math.round(1800*entry/(route.length-1))]
  const {position:pos,normal:norm,color}=geo.attributes
  return (t,p,walk)=>{
   const advance=pulse(p,.056,.514,.718,.984),squeeze=pulse(p,.499,.566,.603,.639)+.94*pulse(p,.629,.682,.705,.758)
   const unroll=walk?ease(t,0,1.09):0
   actor.unroll=unroll
   const lead=base+(end-base)*advance,along=ease(lead,begin-.7,begin+.45)
   const pts=[],n=V(),side=V(),top=V(),tangent=V()
   for(let i=0;i<=100;i++){
    let f=i/100,d=lead-base*(1-f)
    const onPath=path.getPointAt(clamp(d/end))
    const k=(.046+.294*squeeze)*ease(d,begin-.38,begin+.08)
    onPath.x*=1-k;onPath.z=distance+(onPath.z-distance)*(1-k)
    if(walk){
     const z=5.35*unroll-5.35*(1-f)
     const line=V(.63*sin(2.48*z-5.61*t),.211,z-3.25*unroll)
     if(d+base*unroll>base)onPath.copy(line)
     else onPath.copy(path.getPointAt((d+base*unroll)/end)).add(V(0,0,-3.25*unroll))
     const join=ease(z,0,1)
     if(z>0&&z<1)onPath.lerpVectors(V(0,.64,-.58-3.25*unroll),line,join)
    }
    pts.push(onPath)
   }
   actor.wrap=ease(advance,.57,.991)
   const anchor=pts[100],sway=.079*sin(t*2.8),coil=ease(advance,0,.2)
   head.position.set(anchor.x+sway+.01-.34*along,1.602+.042*sin(t*3.4)-.213*coil+.438*along-.105*squeeze-.361*unroll,anchor.z+.776-.661*along)
   head.rotation.set(.043*sin(t*2.63)+.391*along,.117*sin(t*2.31)+.303*along-.21*unroll*cos(t*4),-.089*squeeze)
   get('jaw').rotation.x=.374*pulse(p,.117,.248,.469,.581)+.078*squeeze
   const h=head.position
   pts.push(anchor.clone().lerp(h,.32).add(V(0,.07,-.107)),anchor.clone().lerp(h,.72).add(V(0,.054,-.136)),h.clone(),h.clone().add(V(0,.203,.048)))
   const curve=new T.CatmullRomCurve3(pts);curve.arcLengthDivisions=425
   const segments=curve.getSpacedPoints(N)
   for(let i=0;i<=N;i++){
    const f=i/N,o=segments[i]
    tangent.subVectors(segments[Math.min(i+1,N)],segments[Math.max(i-1,0)]).normalize()
    if(i===0||i<199&&Math.abs(tangent.y)<.93)side.crossVectors(tangent,up).normalize()
    else side.addScaledVector(tangent,-side.dot(tangent)).normalize()
    top.crossVectors(side,tangent).normalize()
    const radius=(.209+.037*ease(f,.821,.996))*(.025+.975*Math.sqrt(ease(f,0,.147)))*(1-.12*along)
    o.y=Math.max(o.y,radius)
    for(let j=0;j<=S;j++){
     const a=2*pi*j/S,b=i*(S+1)+j
     n.copy(side).multiplyScalar(cos(a)).addScaledVector(top,sin(a))
     pos.setXYZ(b,o.x+n.x*radius,o.y+n.y*radius,o.z+n.z*radius)
     norm.setXYZ(b,n.x,n.y,n.z)
     const stripe=cos(2*pi*19*f+1.67*Math.abs(cos(a)))
     const c=colors[sin(a)<-.54?3:stripe>.48&&f<.855?2:f>.62?1:0]
     color.setXYZ(b,c.r,c.g,c.b)
    }
   }
   pos.needsUpdate=norm.needsUpdate=color.needsUpdate=true
   target.position.set(0,0,distance);target.rotation.set(.094*squeeze,0,.11*squeeze*sin(61*p))
   target.scale.set(1-.179*squeeze,1-.076*squeeze,1-.179*squeeze).multiplyScalar(actor.strength)
  }
 }
 const local=(obj,parent)=>{obj.position.sub(parent.position);parent.add(obj)}
 const head=get('head')||get('hood')
 const waves=[],darts=[]
 let neck,fruit
 if(id===0)for(let i=0;i<2;i++){
  const m=piece(new T.TorusGeometry(1,.018,9,80),aqua)
  m.rotation.x=pi/2;m.material=new T.MeshBasicMaterial({color:i?0xffe18a:aqua,transparent:true,depthWrite:false});m.castShadow=false;waves.push(m)
 }
 if(id===1){
  local(get('lips'),head)
  for(let j=-1;j<=1;j++){
   const m=new T.Group();actor.add(m)
   dot(m,0x73412a,0,0,0,.031,.031,.211)
   dot(m,scarlet,0,0,.172,.051,.051,.106)
   for(let s of sides)dot(m,lime,s*.042,0,-.173,.034,.038,.102).rotation.y=-s*.41
   darts.push(m)
  }
 }
 if(id===2){
  local(get('jaw'),head);neck=makeSpine()
 }
 if(id===3){
  fruit=new T.Group();actor.add(fruit)
  let m=dot(fruit,white,0,0,0,.247,.303,.234)
  m.geometry=sphere.clone();const g=m.geometry.attributes.position,colors=[]
  for(let i=0;i<g.count;i++){
   let y=g.getY(i)
   g.setX(i,g.getX(i)+.21*y*y)
   colors.push(...new T.Color(0xffbd26).lerp(new T.Color(0xe43f23),ease(y,-.27,.86)).convertSRGBToLinear().toArray())
  }
  m.material.vertexColors=true;m.geometry.setAttribute('color',new T.Float32BufferAttribute(colors,3))
  dot(fruit,fern,.118,.281,0,.137,.051,.071).rotation.z=.36
  dot(fruit,brown,.027,.304,0,.024,.079,.021)
 }
 const dust=Array.from({length:24},(_,i)=>dot(actor,id===3?i%3?orange:gold:i%2?cream:teal,0,0,0,.05))
 const slide=(p,a,b)=>clamp((p-a)/(b-a))
 actor.pose=(t,p=0,walk=false)=>{
  const run=walk?1:0,phase=t*6.7,breath=sin(t*3.53),hit=[.715,.599,.545,.739][id],age=p-hit
  actor.strength=id===0?pulse(p,0,.211,.791,1):pulse(p,0,.185,.849,1)
  const u=slide(p,.045,hit),recoil=arc(age,0,.152)
  warning.visible=fill.visible=u>0&&u<1;fill.scale.setScalar(u)
  target.visible=p>0&&p<1;target.scale.setScalar(actor.strength)
  target.position.set(0,.144*recoil,distance+.289*recoil)
  target.rotation.x=.434*recoil
  still.set(1,1+.011*breath,1)
  if(id===0){
   // Keep the hands up between the alternating beats and the overhead lift.
   // Keyframes are [phase, angle, angular velocity per unit phase].
   function track(keys){
    for(let j=1;j<keys.length;j++){
     const [a,x,v=0]=keys[j-1],[b,y,w=0]=keys[j]
     if(p>b)continue
     const h=b-a,u=clamp((p-a)/h)
     return x+(y-x)*u*u*(3-2*u)+h*u*(1-u)*(v*(1-u)-w*u)
    }
    return keys[keys.length-1][1]
   }
   const left=pulse(p,.056,.142,.154,.256),right=pulse(p,.192,.274,.288,.379)
   const lift=pulse(p,.35,.489,.533,.639),jump=arc(p,.376,.641),crouch=pulse(p,.264,.331,.34,.383)
   body.position.y=1.054*jump
   const settle=track([[0,0],[.566,0],[.633,.65,17],[.674,1],[.787,.12,-3],[.874,-.065],[.996,0]])
   const turn=.084*(left-right),weight=left+right
   const rest=1-pulse(p,0,.128,.844,1)
   still.y+=.051*lift-.133*crouch-.099*settle-.023*weight+.023*run*sin(phase*2)
   still.x=1+.036*settle
   for(const s of sides){
    const arm=get('fist'+s),leg=get('heel'+s),cycle=phase+(s<0?pi:0)
    const beat=s<0?left:right
    const raise=track([[0,0],...(s<0?[[.142,1.145],[.263,.714],[.362,1.18,8.7]]:[[.127,.398,4.2],[.275,1.147],[.335,1.061]]),[.447,2.242,6.8],[.509,2.47],[.557,2.209,-12],[.627,.276,-29],[.641,.035],[.694,.061],[.809,.027],[.977,0]])
    const spread=pulse(p,.289,.423,.527,.623)
    arm.rotation.set(-.038*breath*rest-.43*run*sin(cycle)-raise,-s*(.701*beat-.246*spread),s*(.059+.161*spread-.058*beat),'YXZ')
    arm.position.set(s*.84,1.535+.082*run*Math.max(0,-cos(cycle))+.073*lift-.043*beat-(.028+.009*settle)*pulse(p,.602,.641,.751,.879),.067*beat+.162*settle)
    leg.rotation.x=.424*run*sin(cycle)+.644*jump;leg.rotation.z=s*.228*jump
    leg.position.y=.719+.138*jump+.14*run*Math.max(0,cos(cycle))
   }
   head.position.set(-.59*turn,1.787-.082*crouch-.072*settle-.04*weight,.324+.115*settle-.058*lift)
   head.rotation.set(.043*breath+.108*weight-.245*pulse(p,.337,.524,.546,.666)+.23*settle+.17*crouch,.068*sin(t*2.12)*rest+turn,.035*run*sin(phase)+.59*turn)
   waves.forEach((m,i)=>{
    const f=(p-.641-.032*i)/.158
    m.visible=f>=0&&f<1
    if(m.visible){m.scale.setScalar(.736+3.94*f);m.position.set(0,.066+i*.09,.311);m.material.opacity=(.53+.47*ease(f,0,.058))*(1-ease(f,.582,1))}
   })
   const bounce=age<0?0:Math.max(0,sin(pi*clamp(age/.167)))
   target.position.set(0,.337*bounce,distance+.322*pulse(age,0,.078,.096,.229))
   target.rotation.x=.413*pulse(age,0,.058,.068,.19)-.064*arc(age,.19,.268)
  }
  if(id===1){
   const jump=arc(p,.219,.699),load=arc(p,.025,.219)+arc(p,.699,.859)
   const step=run*Math.max(0,sin(t*5)),blast=pulse(p,.374,.455,.467,.546)
   body.position.set(-.447*jump,.897*jump+.352*step,.343*jump)
   still.y+=-.193*load+.061*jump-.08*run*Math.max(0,-sin(t*5))
   still.x=1+.11*load
   for(let s of sides){
    const leg=get('heel'+s),arm=get('hand'+s)
    leg.rotation.x=1.31*(jump+step)-.138*load
    leg.rotation.z=s*.35*(jump+step)
    arm.rotation.x=-.679*(jump+step)+.194*load
   }
   head.rotation.set(.04*breath+.449*jump-.164*arc(p,.47,.567),.169*jump,.052*run*sin(phase))
   const lips=get('lips');lips.scale.z=1+.796*blast;lips.scale.x=lips.scale.y=1+.257*arc(p,.206,.45)
   darts.forEach((m,i)=>{
    const f=(p-.461)/.138
    m.visible=f>0&&f<(i===1?1.033:1.36)
    if(!m.visible)return
    m.position.set(-.278*(1-f)+(i-1)*1.077*f,1.79-.707*f-.168*f*f,1.268+2.082*f)
    m.rotation.set(.352+.146*f,Math.atan2(.278+(i-1)*1.077,2.037),0,'YXZ')
   })
  }
  if(id===2){
   neck(t,p,walk)
  }
  if(id===3){
   const rise=pulse(p,.035,.249,.315,.703),release=pulse(p,.227,.292,.712,.844)
   const wing=sin(10.7*t+.9*sin(t*2)+run*t*4)
   body.position.set(0,.098*breath*(1-actor.strength)+rise*.823+run*.104*wing,.489*rise)
   body.rotation.x=.155*run+.158*arc(p,.037,.28)-.119*arc(p,.315,.641)
   for(let s of sides){
    const m=get('wing'+s)
    m.rotation.order='YZX';m.rotation.z=s*(.228+.633*wing+.364*rise)
    m.rotation.y=s*(.274*cos(t*10.7)+.261*run)
    get('talon'+s).rotation.z=s*.745*release
   }
   get('train').rotation.x=.139*sin(10.7*t-.738)-.181*rise
   head.rotation.set(.054*breath+.49*pulse(p,.174,.326,.667,.827),.078*sin(t*2),.086*cos(t*2.4))
   fruit.visible=p<.739||p>.847
   const f=slide(p,.28,.739),held=p<.28||p>.739
   fruit.scale.setScalar(1-ease(p,.725,.739)+ease(p,.847,.978))
   fruit.position.set(0,held?body.position.y+.527:1.35-1.06*slide(p,.28,.465)**2+.885*arc(p,.465,.62)+.434*arc(p,.62,.739),held?body.position.z+.137:.626+2.664*f)
   fruit.rotation.x=f*4*pi
  }
  dust.forEach((m,i)=>{
   const a=2.4*i,u=age/(.116+.029*sin(i))
   m.visible=u>0&&u<1
   if(!m.visible)return
   m.position.set(.79*u*sin(a),.178*(1-u)+(.61+.263*sin(i))*4*u*(1-u),distance+.647*u*cos(a))
   m.scale.set(.044,.105,.05).multiplyScalar(1-u);m.rotation.z=a+u*4
  })
 }
 actor.pose(0)
 return actor
}
return {make,roster,realms}
})(THREE)
