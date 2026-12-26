/* The five henchmen of the Greek and Roman realm: shapes and basic movement, from Ian's henchmen gallery (concepts/henchmen).
   Y is up, they face +z, feet at zero. make(index, true) leaves out the practice target. Menacing moves, lines and game patterns are in greek.js. */
Henchmen.models.greek = (T => { const east=false
const realms=["Greek and Roman"],roster=[
["Bronze Bull","Scrapes a hoof, lowers its horns and charges straight through the warning circle."],
["Marble Munch","Heaves a loose paving stone overhead and hurls it in an arc."],
["Storm Harpy","Beats its wings to call down three bolts, one after another."],
["Shieldback","Tucks into its shield, spins across the sand and bounces back."],
["Ember Hydra","Three heads breathe fire in sequence. Watch which crest lights up next."]]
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
 const rush=p=>pulse(p,.327,.571,.608,.957)
 const tuck=p=>pulse(p,.072,.221,.821,.961)
 const charge=p=>pulse(p,.072,.289,.395,.645)
 function crest(y,z,k){
  const fan=[]
  for(let i=-6;i<=6;i++){
   let a=i*.154
   fan.push([0,y+k*.495*cos(a),z+k*.495*sin(a),k*.122,k*.19,k*.102])
  }
  sculpt(0xc83026,fan,.065*k,.029*k)
  ball(brass,0,y+.231*k,z,.164*k,.146*k,.49*k)
 }
 function olive(x,y,z,s,k,c){
  path(0x476e2d,.029,...Array.from({length:6},(_,i)=>[x+s*.51*k*sin(i*.23),y+.51*k*(1-cos(i*.23)),z-.044*i]))
  for(let i=0;i<5;i++){
   let a=.16+i*.238
   petal(i%2?c:0x789f3c,x+s*.51*k*sin(a),y+.51*k*(1-cos(a)),z-.048*i,.079*k,.134*k,.082*k,-s*(.65-a*.39))
  }
 }
 function foot(x,z,c){
  ball(c,x,.239,z,.277,.233,.315)
  for(let j=-1;j<=1;j++)ball(ivory,x+j*.125,.157,z+.24,.064,.081,.103)
 }
 if(id===0){
  sculpt(0x92502d,[[0,.918,-.237,.798,.714,.99],[0,1.127,-.225,.85,.591,.932],[0,1.146,.336,.643,.598,.565]],.145)
  for(let s of sides){
   for(let j of [-1,1]){
    const x=.49*s,z=j*.568-.167
    joint('hoof'+s+j,x,.807,z,()=>{
     sculpt(bronze,[[x,.574,z,.247,.37,.278],[x,.792,z,.299,.328,.311]],.11,.034)
     sculpt(0x38211d,[...sides.map(k=>[x+.115*k,.151,z+.081,.159,.156,.295]),[x,.224,z,.244,.141,.228]],.031,.021)
     ring(brass,x,.286,z,.251,.049,true)
     ball(brass,x+s*.274,.708,z,.061,.121,.121)
    },(m,t,p)=>{
     const scrape=s===1&&j===1?pulse(p,.021,.089,.29,.34):0
     let stride=sin(25*p+s*j*pi/2)
     m.rotation.x=scrape*(.064+.493*sin(p*49))+.566*stride*pulse(p,.31,.38,.504,.566)
     m.position.y=.807-ground+.124*scrape+.102*Math.max(0,stride)*rush(p)
    })
   }
   if(s===1){const strap=ring(0x552818,0,1.056,.177,.786,.073);strap.scale.y=.892}
   for(let j=-2;j<=2;j++)ball(brass,s*.813,1.149+.31*sin(j*.591),.179,.043)
   const plate=ball(brass,s*.754,1.084,-.324,.128,.338,.527)
   ball(0x914721,s*.766,1.084,-.324,.126,.284,.467)
   for(let j=-1;j<=1;j++)petal(brass,s*(.889-.013*Math.abs(j)),1.083,-.324+j*.168,.023,.109,.052).rotation.x=j*.406
  }
  for(let j=-2;j<=2;j++)ball(0x492320,.182*j,1.679-.029*j*j,.173,.15,.137,.197)
  joint('tail',0,1.084,-1,()=>{
   path(brown,.047,[0,1.084,-1],[.222,1.33,-1.28],[.586,1.456,-1.246],[.817,1.223,-1.124])
   petal(0x572714,.829,1.222,-1.125,.093,.202,.114,2.58)
  },(m,t)=>m.rotation.z=.201*sin(4*t))
  joint('bull head',0,1.125,.368,()=>{
   const skull=sculpt(white,[[0,1.177,.747,.734,.658,.637],[0,.979,1.219,.481,.321,.288],...sides.map(s=>[s*.548,1.452,.778,.237,.232,.238])],.102,.028)
   paintSkin(skull,(x,y,z)=>[0x94522e,0xda9768,ease(z-.56*(y-1.01),1.202,1.372)])
   for(let s of sides){
    ball(ink,s*.184,1.028,1.478,.049,.069,.036)
    ring(brass,s*.746,1.51,.784,.201,.041).quaternion.setFromUnitVectors(new T.Vector3(0,0,1),new T.Vector3(s*.93,.36,0).normalize())
    horn(ivory,.194,[s*.575,1.498,.778],[s*.959,1.557,.798],[s*1.115,1.916,.846],[s*.922,2.209,.902])
    petal(brown,s*.695,1.24,.626,.129,.279,.124,-s*1.357)
   }
   const mane=[]
   for(let j=-5;j<=5;j++){
    const a=j*.284
    mane.push([.604*sin(a),1.322+.457*cos(a),.966+.073*cos(a),.174,.183,.178])
   }
   sculpt(0x40221e,mane,.079,.022)
   for(let s of sides){
    petal(0xe7aa7b,s*.788,1.227,.705,.078,.169,.055,-s*1.463)
    for(let j=0;j<3;j++)ball(0x62311d,s*(.338+j*.046),1.11+.042*(j%2),1.442-.043*j,.023)
    for(let j=0;j<4;j++)petal(0x54281e,s*(.482+j*.043),1.087+.063*j,.961,.127,.241,.093,s*2.8)
   }
   jewel(0,1.721,1.232,.134,ruby)
   face(1.307,1.315,.962,0,false)
   ring(brass,0,.858,1.521,.172,.048)
   ball(brass,0,1.703,.724,.508,.204,.501);crest(1.658,.751,.981)
  },(m,t,p)=>{m.rotation.x=.035*sin(2*t)+.59*pulse(p,.033,.293,.496,.597)-.214*pulse(p,.498,.596,.621,.839);m.rotation.y=.066*sin(3*t)*(1-rush(p))})
 }
 if(id===1){
  for(let s of sides){
   joint('step'+s,s*.373,.367,.025,()=>{
    sculpt(stone,[[s*.373,.258,.025,.283,.242,.314],[s*.373,.143,.113,.314,.137,.39]],.077,.028)
    ring(brass,s*.373,.231,.042,.289,.029,true)
    for(let i=-1;i<=1;i++)ball(ochre,s*.373+i*.127,.129,.46-.046*Math.abs(i),.036,.075,.03)
   },()=>{})
   const palm=(p)=>{
    const lift=pulse(p,.029,.233,.355,.52),swing=pulse(p,.36,.474,.518,.769)
    return new T.Vector3(s*(.914-.091*lift-.174*swing),1.074-ground+lift*(1.105+.171*ease(p,.15,.316))+.201*swing,.494-.456*lift+.433*swing)
   }
   joint('link'+s,s*.638,1.15,0,()=>{
    ball(0xe7d3b1,s*.638,1.15,0,.193,.201,.5)
   },(m,t,p)=>{
    const a=new T.Vector3(s*.638,1.15-ground,0),b=palm(p),v=b.clone().sub(a)
    m.position.lerpVectors(a,b,.5);m.scale.z=v.length()+.053
    m.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),v.normalize())
   })
   joint('palm'+s,s*.914,1.074,.494,()=>{
    sculpt(stone,[[s*.914,1.074,.494,.326,.336,.344],[s*.694,1.019,.634,.124,.137,.139],...[-1,0,1].map(j=>[s*.919+j*.132,1.119,.754,.094,.163,.083])],.046,.026)
   },(m,t,p)=>{m.position.copy(palm(p));m.rotation.z=-s*.4*charge(p)})
  }
  // Flutes fade smoothly into a flat face panel and into both end bands.
  const column=new T.CylinderGeometry(.697,.717,1.53,160,34)
  const verts=column.attributes.position
  for(let i=0;i<verts.count;i++){
   const a=Math.atan2(verts.getX(i),verts.getZ(i)),h=verts.getY(i)
   const w=1-.066*(.5+.5*cos(16*a))*ease(Math.abs(a),.475,.809)*(1-ease(Math.abs(h),.535,.749))
   verts.setXYZ(i,verts.getX(i)*w,h,verts.getZ(i)*w)
  }
  column.computeVertexNormals();mesh(column,stone,0,1.223,0)
  for(let y of [.484,1.861,2.053]){
   fillet(stone,0,y,0,.779,.16)
   ring(ochre,0,y-.058,0,.767,.023,true)
  }
  for(let s of sides){
   ball(stone,s*.655,1.993,.433,.282)
   path(ochre,.028,...Array.from({length:33},(_,i)=>[s*(.655+(.207-.005*i)*cos(i*.306)),1.993+(.207-.005*i)*sin(i*.306),.697-.063*(1-i/32)]))
   olive(0,1.617,.726,s,1.09,moss)
  }
  for(let i=0;i<2;i++){
   const pts=Array.from({length:42},(_,j)=>{
    const a=(j/41-.5)*1.85,h=.848+i*.122-.222*sin(a*1.41)
    return [.713*sin(a),h,.715*cos(a)]
   })
   path(i?0x792c85:0xfef4dc,i?.051:.083,...pts)
  }
  jewel(.456,.793,.576,.139,0x872b96)
  for(let s of sides){
   path(ochre,.013,[s*.541,1.834,.413],[s*.458,1.622,.532],[s*.521,1.587,.458],[s*.493,1.488,.477])
   for(let j=0;j<3;j++)ball(0x56296c,s*(.184+.093*j),1.68+.041*j,.694-.029*j,.053)
  }
  jewel(0,1.612,.75,.082,0x804e94)
  for(let j=0;j<3;j++)ring(brass,0,.625+.078*j,0,.685,.019,true)
  for(let s of sides)path(ochre,.012,[s*.224,1.779,-.658],[s*.122,1.663,-.686],[s*.213,1.605,-.648],[s*.179,1.429,-.672])
  face(1.299,.651,1.02)
  joint('paver',0,2.221,0,()=>{
   fillet(0xd8bd96,0,2.22,0,.767,.19)
   fillet(stone,0,2.308,0,.753,.753*.149)
   ring(brass,0,2.367,0,.529,.036,true)
   circle(8,(a,b,r)=>{let m=petal(ochre,.253*a,2.374,.253*b,.073,.211,.023);m.rotation.order="YXZ";m.rotation.y=r;m.rotation.x=pi/2})
  },(m,t,p)=>{
   const f=Math.max(0,Math.min(1,(p-.357)/.289)),lift=ease(p,.147,.323)
   m.position.set(0,2.22+.179*lift+3.48*f*(1-f)-1.267*f,2.934*f)
   m.rotation.x=f*pi*2;m.rotation.z=.296*sin(pi*f)
   m.scale.setScalar(1-pulse(p,.644,.704,.798,.962))
   if(p>.742){m.position.set(0,2.22,0);m.rotation.x=0}
  })
 }
 if(id===2){
  const plum=0x603396
  sculpt(plum,[[0,1.062,0,.511,.599,.47],[0,1.764,.047,.622,.57,.541]],.126,.037)
  ball(0xc585ca,0,1.035,.208,.38,.486,.306)
  for(let s of sides){
   joint('fan'+s,s*.369,1.269,-.127,()=>{
    sculpt(plum,[[s*.512,1.309,-.133,.331,.382,.226],[s*.841,1.443,-.144,.425,.456,.176],[s*1.144,1.489,-.179,.261,.382,.115]],.098,.034)
    for(let j=0;j<5;j++){
     let a=.754-.201*j,length=.793-j*.054
     petal(brass,s*(.559+length*.82*cos(a)),1.416+length*.93*sin(a)-j*.103,-.191,.167,length,.146,-s*(pi/2-a))
     petal(j%2?0x8853bd:0x7138a6,s*(.532+length*.539*cos(a)),1.372+length*.64*sin(a)-j*.101,-.049,.161,length*.758,.122,-s*(pi/2-a))
     petal(j%2?0xb87ed4:0x9d65ce,s*(.501+.401*cos(a)),1.328+.403*sin(a)-j*.072,.041,.142,.361,.096,-s*(pi/2-a))
    }
    jewel(s*.595,1.356,.168,.119,lapis)
   },(m,t,p)=>{let beat=pulse(p,.187,.297,.303,.39)+pulse(p,.377,.487,.493,.581)+pulse(p,.567,.677,.683,.79);m.rotation.z=s*(.235*sin(t*7.15)+.489*charge(p)-.975*beat);m.rotation.y=.166*s*cos(t*4.5)})
   ball(brass,s*.272,.592,.156,.145,.149,.166)
   for(let j=-1;j<=1;j++)horn(honey,.052,[s*.274+j*.07,.614,.205],[s*.274+j*.07,.545,.333],[s*.274+j*.07,.432,.302])
  }

  for(let j=-1;j<=1;j++)petal(0x8a54bc,j*.162,2.233,.041,.137,.329,.145,-.531-j*.246)
  const ruff=[]
  circle(14,(a,b)=>ruff.push([a*.456,1.395,b*.395,.129,.139,.146]))
  sculpt(ivory,ruff,.071,.031)
  sculpt(ivory,sides.map(s=>[s*.212,1.735,.421,.334,.35,.184]),.093,.025)
  face(1.802,.59,.852,0,false)
  horn(gold,.147,[0,1.681,.508],[0,1.639,.737],[0,1.489,.809])
  for(let s of sides){
   for(let j=0;j<3;j++)petal(j%2?0x583491:0xb17edb,s*(.173+.093*j),1.044+.083*j,.421-.06*j,.089,.179,.069,-s*2.96)
   for(let j=0;j<4;j++)petal(j%2?brass:0x82d4ea,s*(.381+.039*j),1.936+.046*j,.378-.047*j,.067,.221,.059,-s*1.093)
  }
  ring(brass,0,1.327,.027,.486,.035,true)
  jewel(0,1.336,.546,.134,lapis)
  jewel(0,2.105,.509,.098,lapis)
  joint('train',0,.852,-.269,()=>{
   for(let j=-2;j<=2;j++){const m=petal(j%2?0x9258c2:plum,.136*j,.603,-.549,.148,.565-.055*Math.abs(j),.119,pi+.326*j);m.rotation.x=1.005}
  },(m,t,p)=>m.rotation.x=.185*sin(7*t)+.38*charge(p))
  const bolt=new T.Shape()
  bolt.moveTo(.558,.666);bolt.lineTo(-.426,.361);bolt.lineTo(-.091,.297);bolt.lineTo(-.478,-.042);bolt.lineTo(.451,.386);bolt.lineTo(.14,.432)
  const sigil=mesh(new T.ExtrudeGeometry(bolt,{depth:.089,bevelSize:.028,bevelThickness:.025,bevelSegments:3}),gold,0,.024,.221);sigil.scale.setScalar(.83)
 }
 if(id===3){
  const green=0x608b37
  ball(pine,0,.731,-.142,.896,.443,1.011)
  // A continuous domed shell with an inlaid lower brass band.
  const shell=ball(white,0,.918,-.145,1.055,.838,1.137)
  shell.geometry=new T.SphereGeometry(1,72,54)
  paintSkin(shell,(x,y)=>[brass,wine,ease(y,.893,.927)])
  ring(brass,0,.891,-.145,1.038,.062,true).scale.y=1.092
  ball(brass,0,1.731,-.145,.295,.125,.295)
  ball(0x8d2424,0,1.809,-.145,.165,.084,.166)
  for(let i=0;i<12;i++){
   let a=i*pi/6
   const pts=[]
   for(let j=0;j<=12;j++){
    let b=.261+.105*j
    pts.push([1.057*sin(b)*sin(a),.918+.841*cos(b),-.145+1.139*sin(b)*cos(a)])
   }
   path(i%2?0xffc352:0x96272b,i%2?.019:.014,...pts)
   ball(brass,.989*sin(a),1.19,-.145+1.082*cos(a),.049)
  }
  for(let s of sides){
   for(let j of [-1,1])joint('foot'+s+j,0,.598,0,()=>{
    sculpt(green,[[s*.594,.399,j*.586-.081,.308,.336,.334],[s*.623,.239,j*.601-.082,.277,.233,.315]],.08,.034)
    for(let k=-1;k<=1;k++)ball(ivory,s*.623+k*.125,.157,j*.601+.158,.064,.081,.103)
   },(m,t,p)=>{let d=tuck(p);m.position.y=.598-ground+.49*d;m.scale.setScalar(1-.637*d)})
   ball(brass,s*.979,1.161,-.164,.121,.192,.202)
   for(let u of sides)for(let j=0;j<5;j++){
    let y=1.013+.104*j,z=u*(.213+j*.084),x=1.055*Math.sqrt(1-((y-.918)/.838)**2-(z/1.137)**2)
    petal(brass,s*x,y,z-.145,.061,.104,.057,s*.342).rotation.x=u*.65
   }
  }
  joint('helmet',0,.892,.637,()=>{
   sculpt(green,[[0,.946,1.001,.579,.517,.574],[0,.821,.681,.488,.408,.439]],.121,.035)
   face(.964,1.516,.821)
   sculpt(0xa9b2bc,[[0,1.291,1.001,.624,.391,.606],...sides.map(s=>[s*.531,1.103,1.212,.105,.251,.124])],.069,.028)
   ring(0xffc356,0,1.254,1.001,.583,.067,true)
   jewel(0,1.321,1.622,.088,ruby)
   for(let s of sides){
    for(let j=0;j<3;j++)ball(brass,s*(.135+j*.134),1.283,1.618-.037*j*j,.033)
    ball(0x4b6c2b,s*.115,.837,1.557,.035,.021,.025)
    petal(brass,s*.517,1.048,1.264,.084,.213,.065,s*2.791)
   }
   crest(1.494,1,.814)
  },(m,t,p)=>{let d=tuck(p);m.position.z=.637-.77*d+.049*sin(t*2.23);m.position.y=.892-ground-.063*d;m.scale.set(1-.63*d,1-.63*d-.18*sin(pi*d),1-.63*d);m.rotation.y=.134*sin(t*2)})
 }
 if(id===4){
  const scales=[[0,.686,-.127,.842,.644,.732]]
  for(let s of sides)for(let z of [.362,-.468]){
   const x=s*(z>0?.543:.481)
   scales.push([x,.239,z,.277,.233,.315],[x,.439,z,.262,.333,.284])
   for(let k=-1;k<=1;k++)ball(ivory,x+k*.125,.157,z+.24,.064,.081,.103).name="talon"
  }
  const tail=new T.CatmullRomCurve3([[0,.558,-.52],[.638,.473,-.896],[1.235,.474,-.839],[1.58,.953,-.692]].map(v=>new T.Vector3(...v)))
  for(let i=0;i<=19;i++){
   let u=i/19,v=tail.getPointAt(u),r=.292*(1-u**1.84)+.021
   scales.push([...v.toArray(),r,r,r])
  }
  for(let j=-1;j<=1;j++){
   const m=ring(brass,j*.418,.986,.003,.261,.044,true);m.rotation.z=-.46*j
   jewel(j*.418,.998,.274,.076,0xb03fc0)
  }
  const curves=[]
  for(let j=-1;j<=1;j++){
   const x=j*1.036,y=2.342-.494*Math.abs(j)
   const neck=new T.CatmullRomCurve3([[j*.33,.756,-.064],[x*.716,1.362,.006],[x,y,.192]].map(v=>new T.Vector3(...v)))
   for(let i=0;i<13;i++){
    const v=neck.getPointAt(i/12),r=.211+.078*(1-i/12)**3
    scales.push([...v.toArray(),r,r,r])
   }
   curves.push(neck.getPoints(28))
  }
  const shell=sculpt(white,scales,.056,.036)
  shell.name="trunk";paintSkin(shell,(x,y,z)=>{
   let patch=0
   if(z>.18)patch=(1-ease((x/.503)**2+((y-.688)/.556)**2,.857,1.045))*ease(z,.209,.469)
   for(const pts of curves)for(const v of pts){
    if(Math.abs(v.y-y)>.16)continue
    const d=Math.hypot(x-v.x,y-v.y)
    patch=Math.max(patch,(1-ease(d,.117,.176))*ease(z-v.z,.076,.169))
   }
   const scale=sin(y*28+1.35*cos(x*23)+z*4)>.47
   return [scale?0xb53826:0xe84b25,0xffce80,patch]
  })
  for(let j=-1;j<=1;j++){
   const x=j*1.036,y=2.342-.494*Math.abs(j)
   joint('neck'+j,x,y-.167,.191,()=>{
    const faceMesh=sculpt(white,[[x,y,.22,.487,.459,.459],[x,y-.112,.579,.369,.189,.246]],.091,.025)
    paintSkin(faceMesh,(a,b,z)=>[0xe6502b,0xff8140,ease(z-(b-y)*.6,.632,.779)])
    for(let s of sides){
     horn(0xffdb8b,.084,[x+s*.327,y+.232,.202],[x+s*.493,y+.416,.11],[x+s*.478,y+.576,.023])
     petal(0xb72222,x+s*.33,y+.145,.487,.081,.227,.065,-s*.951)
    }
    jewel(x,y+.292,.566,.078,0xb03fc0)
    face(y+.058,.657,.661,x,false)

    for(let s of sides){
     ball(brown,x+s*.116,y-.103,.811,.038,.026,.03)
     fang(x+s*.226,y-.236,.72,.607)
     for(let k=0;k<2;k++)petal(ivory,x+s*.409,y+.117-.179*k,.169,.075,.236,.103,-s*1.123)
    }
    for(let k=-1;k<=1;k++)horn(k?gold:orange,k?.119:.154,[x+.13*k,y+.301,.193],[x+.161*k,y+.524,.168],[x+.153*k+.101,y+(k?.616:.734),.137],[x+.184*k+.102,y+(k?.689:.798),.123])
   },(m,t,p)=>{
    const u=p-(j+1)*.202
    m.rotation.y=-j*.367+.077*sin(t*2+j)
    m.rotation.x=.063*sin(t*3+j)-.327*pulse(u,.027,.126,.134,.204)+.375*pulse(u,.139,.208,.331,.419)
   })
  }
 }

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
 const floor=id===2?-.5:0
 const distance=[3.69,3.04,3.013,3.444,3.115][id]
 const warning=piece(new T.RingGeometry(.493,.586,48),red)
 warning.rotation.x=-pi/2;warning.material=new T.MeshBasicMaterial({color:0xff301d,side:T.DoubleSide});warning.castShadow=false
 const fill=piece(new T.CircleGeometry(.52,48),red)
 warning.name=fill.name='warn'
 fill.rotation.x=-pi/2;fill.material=new T.MeshBasicMaterial({color:0xff4621,transparent:true,opacity:.31,depthWrite:false})
 warning.position.set(0,floor+.037,distance);fill.position.copy(warning.position)
 const chips=Array.from({length:12},(_,i)=>piece(new T.DodecahedronGeometry(.072),i%2?ochre:stone))
 const lightning=[]
 if(id===2)for(let i=0;i<7;i++){
  let m=piece(new T.CylinderGeometry(.029,.055,1,7),gold)
  m.material=new T.MeshBasicMaterial({color:0xffef65});lightning.push(m)
 }
 const heads=[]
 if(id===4)for(let j=-1;j<=1;j++){
  const head=body.getObjectByName('neck'+j)
  const jaw=dot(head,0x922f25,0,-.116,.338,.315,.084,.215)
  let crest=head.children.filter(m=>m.geometry.type==="TubeGeometry")
  for(let m of crest)m.material=m.material.clone()
  heads.push({head,jaw,crest,fire:Array.from({length:24},(_,i)=>dot(actor,i%4===0?honey:orange,0,0,0,.13))})
 }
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

 for(let i=0;i<2;i++)ribbon(42,id===2?0xfffaab:0xffdb67)
 if(id===4){
  trail.forEach(m=>actor.remove(m));trail.length=0
  for(let i=0;i<9;i++)ribbon(46,[0xff5717,0xff851a,0xffeb70][i%3])
 }
 actor.pose=(t,p=0,walk=false)=>{
  const run=walk?1:0
  actor.strength=pulse(p,0,.146,.867,1)
  const when=[.522,.645,.296,.497,.296][id],gap=id===2?.19:.202
  const count=id===2||id===4?3:1
  let impact=0,warn=0,age=1
  for(let i=0;i<count;i++){
   const u=p-when-gap*i
   if(u>=0)age=u
   if(u<0&&u>-(i?.15:when-.045))warn=1+u/(i?.15:when-.045)
   impact+=pulse(u,-.008,.048,.064,.177)
  }
  warning.visible=fill.visible=warn>0
  fill.scale.setScalar(warn)
  target.visible=actor.strength>0
  target.scale.setScalar(actor.strength)
  target.position.set(0,floor+.102*impact,target.visible?distance+.345*impact:0)
  target.rotation.x=.463*impact
  body.position.set(0,0,0);body.rotation.set(0,0,0)
  let squash=0
  if(id===0){
   body.position.z=2.464*rush(p)-.307*charge(p)
   body.position.y=.067*Math.abs(sin(31*p))*pulse(p,.318,.396,.547,.631)
   squash=.091*charge(p)
  }
  if(id===1)squash=.078*pulse(p,.023,.116,.123,.292)
  if(id===2){
   body.position.y=.086*sin(t*4.5)+.286*charge(p)+.133*impact
   let a=V(0,3.645,distance)
   lightning.forEach((m,i)=>{
    m.visible=age<.086
    if(!m.visible)return
    const b=V(i===6?0:(i%2?.214:-.214)+.124*sin(66*t+i),3.645-(i+1)*.54,distance+.071*cos(i*7+t*66))
    m.position.lerpVectors(a,b,.5);m.scale.y=a.distanceTo(b)+.059
    m.quaternion.setFromUnitVectors(up,b.clone().sub(a).normalize());a=b
   })
  }
  if(id===3){
   const d=tuck(p)
   body.position.y=-.077*d+.066*sin(8*pi*p)**2*d
   body.position.z=2.264*pulse(p,.236,.533,.561,.817)
   body.rotation.y=pi*8*ease(p,.181,.838)
  }
  still.set(1+.26*squash,1+.011*sin(t*2.66)-squash,1+.26*squash)
  for(const fn of moves)fn(t,p)
  expression(t,p)
  const step=t*7.1
  if(id===0){
   const power=pulse(p,.312,.384,.53,.614),brake=arc(p,.531,.708)
   still.y-=.071*brake
   body.position.y+=.057*Math.abs(sin(step))*run
   fetchPart('bull head').rotation.x+=.114*brake+.078*run*sin(step)
   fetchPart('tail').rotation.x=.386*power+.113*sin(step)
   for(let s of sides)for(let j of sides){
    const m=fetchPart('hoof'+s+j),phase=run?step+s*j*pi/2:p*59+s*pi/2+j*.72
    const f=power+run+.584*pulse(p,.632,.696,.896,.961)
    m.rotation.x=m.rotation.x*(1-power)+.61*f*sin(phase)*(p>.608?-1:1)
    m.position.y+=.138*f*Math.max(0,cos(phase))-.069*f*Math.abs(sin(phase))
   }
   for(let s of sides)sweepTrail(trail[s<0?0:1],power*.73,(u,w)=>V(s*(.692+u*.096),.239+.115*u+w*.079,body.position.z-.184-u*1.73))
  }
  if(id===1){
   const thrust=pulse(p,.285,.369,.395,.534),sink=arc(p,.36,.581)
   still.y+=.048*thrust-.074*sink
   const disc=fetchPart('paver')
   if(p>.356&&p<.721){
    const f=Math.min(1,(p-.357)/.289)
    disc.position.y=(2.492+3.657*f*(1-f)-1.362*f)/still.y
    disc.rotation.y=2*pi*f
   }
   for(let s of sides){
    let phase=step+s*pi/2,m=fetchPart('step'+s)
    m.rotation.x=.382*run*sin(phase);m.position.y=.367-ground+.15*run*Math.max(0,cos(phase))
    m.position.z=.025+.177*run*sin(phase)
   }
   body.rotation.z=.046*run*sin(step)
   body.position.y=.047*run*Math.abs(sin(step))
   sweepTrail(trail[0],.58*pulse(p,.361,.446,.607,.654),(u,w)=>{
    const f=Math.max(0,(p-.357)/.289-u*.421)
    return V(w*.316,2.492+3.657*f*(1-f)-1.362*f,2.934*f)
   })
  }
  if(id===2){
   body.position.y+=run*.229*sin(t*7.15-.8)
   body.rotation.x=.221*run-.086*charge(p)+.128*impact
   for(let s of sides)fetchPart('fan'+s).rotation.z+=s*.381*run*sin(t*7.15)
   for(let j=0;j<2;j++)sweepTrail(trail[j],.78*pulse(age,0,.014,.042,.082),(u,w)=>V((j?1:-1)*(.627*u+.049*sin(19*u)),2.791-1.547*u+w*.041,distance+.123*cos(29*u)))
  }
  if(id===3){
   const d=tuck(p)
   body.position.y-=.048*arc(p,.068,.203)
   body.rotation.z=.072*run*sin(step)+d*.15*sin(28*p)
   body.rotation.x=.101*impact;still.y-=.131*impact
   for(let s of sides)for(let j of sides){
    const m=fetchPart('foot'+s+j),phase=step+s*j*pi/2
    m.position.y+=run*.125*Math.max(0,cos(phase));m.position.z=.167*run*sin(phase)
   }
   for(let s of sides)sweepTrail(trail[s<0?0:1],.74*d,(u,w)=>{
    const a=body.rotation.y-3.12*u+s*pi/2
    return V(1.176*sin(a),.711+.147*sin(a)+w*.063,body.position.z+1.176*cos(a))
   })
  }
  if(id===4){
   for(let j=-1;j<=1;j++){
    const m=fetchPart('neck'+j),u=p-(j+1)*.202
    m.position.z=.191-.163*pulse(u,.037,.126,.145,.213)+.208*pulse(u,.149,.204,.309,.427)
    m.position.x=j*1.036+.073*sin(t*2.399+j)
    m.rotation.z=.061*sin(t*2.8+j)
   }
   deform(fetchPart('trunk'),(g,i,x,y,z)=>{
    const j=y>1.93&&Math.abs(x)<.51?0:Math.abs(x)<.315?0:Math.sign(x)
    const h=fetchPart('neck'+j),k=ease(y,.974,j?1.757:2.105)
    g.setXYZ(i,x+k*(h.position.x-j*1.036),y+.132*run*ease(.522-y,0,.342)*Math.max(0,sin(step+Math.sign(x*z)*pi/2)),z+k*(h.position.z-.191)+.108*run*sin(step+x*4)*(1-k))
   })
   body.rotation.y=.057*run*sin(step)
   for(const m of body.children)if(m.name==='talon'){
    if(!m.userData.rest)m.userData.rest=m.position.clone()
    const v=m.userData.rest
    m.position.y=v.y+.132*run*Math.max(0,sin(step+Math.sign(v.x*(v.z-.24))*pi/2))
    m.position.z=v.z+.108*run*sin(step+v.x*4)
   }
  }

  chips.forEach((m,i)=>{
   let u=age/.157
   m.visible=u<1
   if(!m.visible)return
   let a=i*2.4,r=.172+.663*u
   m.position.set(r*sin(a),floor+.154+(.63+i%4*.144)*4*u*(1-u),distance+r*cos(a))
   m.scale.setScalar(1-u*u);m.rotation.set(u*pi,a,u*2*pi)
  })
  heads.forEach(({head,jaw,crest,fire},j)=>{
   const u=p-j*.202,glow=pulse(u,.031,.141,.275,.362)
   jaw.position.set(0,-.022-.11*glow,.501);jaw.scale.set(.213,.064,.137)
   for(const m of crest){m.material.emissive.setHex(0xff6400);m.material.emissiveIntensity=glow*1.279}
   const start=V(0,-.011,.61).applyQuaternion(head.quaternion).add(head.position).multiply(still)
   const end=V(0,.756,distance)
   const front=ease(u,.172,.296),back=ease(u,.286,.418)
   for(let layer=0;layer<3;layer++){
    const m=trail[j*3+layer]
    const opacity=pulse(u,.173,.208,.326,.418)
    sweepTrail(m,opacity*(layer===0?.93:.86),(f,w)=>{
     const k=back+(front-back)*f,v=start.clone().lerp(end,k)
     const a=k*11-57*u+layer*2.094
     const rad=(.074+.175*k)*(1-.23*layer)*(1+.193*sin(29*k-66*u))
     v.x+=.056*sin(a)*k+rad*w*(layer===1?1:.36)
     v.y+=.177*sin(pi*k)+.05*k*cos(a)+rad*w*(layer===1?.4:1)
     return v
    })
   }
   fire.forEach((m,i)=>{
    const k=(u-.179-i*.0051)/.128
    m.visible=k>=0&&k<=1
    if(!m.visible)return
    const a=i*2.412+u*16,r=(.043+.264*k)*(.71+.22*cos(i))
    m.position.lerpVectors(start,end,k)
    m.position.x+=r*sin(a);m.position.y+=.177*sin(pi*k)+r*cos(a)
    m.material.emissive.setHex(i%3?0xf55b00:0xffc32a)
    m.scale.set(.035,.043,.102).multiplyScalar(.891+.411*sin(i*9))
    m.quaternion.setFromUnitVectors(V(0,0,1),end.clone().sub(start).normalize())
   })
  })
 }
 actor.pose(0)
 return actor
}
return {make,roster,realms}
})(THREE)
