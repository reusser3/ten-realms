function warrior(T,parts){
 const ref=new T.Group()
 for(const [data,n,t,pal] of parts){
 const buf=data
 const g=new T.BufferGeometry(),a=t*6,b=a+n*6,c=b+n*3
 g.setIndex(new T.BufferAttribute(new Uint16Array(buf,0,t*3),1))
 g.setAttribute('position',new T.BufferAttribute(Float32Array.from(new Int16Array(buf,a,n*3),x=>x*1.6/32767),3))
 g.setAttribute('normal',new T.BufferAttribute(new Int8Array(buf,b,n*3),3,true))
 const colors=pal.map(x=>new T.Color(x).convertSRGBToLinear().multiplyScalar(x==='#8ff05a'?1.5:1))
 const rgb=new Float32Array(n*3)
 new Uint8Array(buf,c,n).forEach((k,i)=>colors[k].toArray(rgb,i*3))
 g.setAttribute('color',new T.BufferAttribute(rgb,3))
 const m=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.62}));m.castShadow=true;ref.add(m)
 }
 const box=new T.Box3().setFromObject(ref);ref.scale.setScalar(2.7/(box.max.y-box.min.y));ref.position.y=-box.min.y*ref.scale.x
 return ref
}

// Use the existing game meshes only on demand, without initializing game code.
async function loadCostume(key){
 const rows=[library.head,library.face,library.hands,library[key]]
 await Promise.all(rows.map(async row=>{
  if(typeof row[0]!=='string')return
  const response=await fetch('../../assets/beans/'+row[0])
  if(!response.ok)throw Error('Missing comparison mesh')
  row[0]=await response.arrayBuffer()
 }))
}
