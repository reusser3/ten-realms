/* The 3D scene: renderer, land, trees, seasons and labels. */
let R,scene,cam,sun,mats={},grownGroup,parts;
const G={},M=(c,o)=>{const k=c+(o?JSON.stringify(o):'');return mats[k]||(mats[k]=new T.MeshLambertMaterial({color:c,flatShading:true,...o}))};
const mesh=(g,m,x=0,y=0,z=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;return o};
const geo=(k,f)=>G[k]||(G[k]=f());
const box=(w,h,d,m,x,y,z)=>{const o=mesh(geo('box',()=>new T.BoxGeometry(1,1,1)),m,x,y+h/2,z);o.scale.set(w,h,d);return o};
const cyl=(a,b,h,n,m,x,y,z)=>mesh(geo('c'+[a,b,h,n],()=>new T.CylinderGeometry(a,b,h,n)),m,x,y+h/2,z);
const ball=(r,m,x,y,z)=>mesh(geo('s'+r,()=>new T.SphereGeometry(r,12,9)),m,x,y,z);
function gable(w,h,d,m,y){const g=geo('gable',()=>{const s=new T.Shape();s.moveTo(-.5,0);s.lineTo(.5,0);s.lineTo(0,1);const e=new T.ExtrudeGeometry(s,{depth:1,bevelEnabled:false});e.translate(0,0,-.5);return e});const o=mesh(g,m,0,y,0);o.scale.set(w,h,d);return o}
const seasonMats={};
function decor(list){const g=new T.Group(),q=new T.Object3D(),put={};const add=(k,x,y,z,s,ry,sy)=>(put[k]||(put[k]=[])).push([x,y,z,s,ry,sy||s]);
 for(const t of list){if(t.kind!='wild')continue;const f=rng(t.id*77+5),n=[11,8,46,8][t.i];for(let i=0;i<n;i++){const a=f()*TAU,d=1.9+f()*3.3,x=t.x+Math.cos(a)*d,z=t.z+Math.sin(a)*d,s=.75+f()*.6,ry=f()*6;
  if(t.i==0){add('trunk',x,.3*s,z,s,ry);add('leaf',x,1.35*s,z,s,ry);add('leaf',x,2.2*s,z,s*.72,ry)}if(t.i==1)add('rock',x,.35*s,z,s*(1+f()*.5),ry);if(t.i==2)add('wheat',x,.4,z,s,ry);if(t.i==3)add('gem',x,.6*s,z,s*.62,ry,s*1.25)}}
 const gs={trunk:new T.CylinderGeometry(.16,.22,.8,6),leaf:new T.ConeGeometry(1,1.8,7),rock:new T.DodecahedronGeometry(.8),wheat:new T.ConeGeometry(.16,1,4),gem:new T.OctahedronGeometry(1)};
 const ms={trunk:M(0x7a5134),leaf:seasonMats.leaf,rock:M(0x8e9298),wheat:seasonMats.wheat,gem:M(0xa86cf0,{emissive:0x4a1f90})};
 for(const k in put){const im=new T.InstancedMesh(gs[k],ms[k],put[k].length);im.castShadow=true;put[k].forEach((p,i)=>{q.position.set(p[0],p[1],p[2]);q.scale.set(p[3],p[5],p[3]);q.rotation.y=p[4];q.updateMatrix();im.setMatrixAt(i,q.matrix)});g.add(im)}return g}
const mini=[],court=[],figs={},labels={};
function initWorld(){R=new T.WebGLRenderer({canvas:$('c'),antialias:true});R.setPixelRatio(Math.min(devicePixelRatio||1,1.75));R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;
 scene=new T.Scene();scene.background=new T.Color(0x7fd0f2);scene.fog=new T.Fog(0x7fd0f2,110,260);cam=new T.PerspectiveCamera(45,1,.5,600);
 scene.add(new T.HemisphereLight(0xffffff,0x8fa58a,.72));sun=new T.DirectionalLight(0xfff0d8,.75);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);const c=sun.shadow.camera;c.left=c.bottom=-34;c.right=c.top=34;c.far=140;sun.shadow.bias=-.002;scene.add(sun,sun.target);
 for(const k of['grass','leaf','wheat'])seasonMats[k]=new T.MeshLambertMaterial({flatShading:true});
 const sea=new T.Mesh(new T.CircleGeometry(420,48),new T.MeshLambertMaterial({color:0x1789a8}));sea.rotation.x=-Math.PI/2;sea.position.y=-1.5;scene.add(sea);const sea2=sea.clone();sea2.material=M(0x1789a8);sea2.scale.setScalar(4);sea2.position.set(BX+900,-3.4,0);scene.add(sea2);
 grownGroup=new T.Group();scene.add(grownGroup);const top=new T.CylinderGeometry(S*.965,S*.99,.9,6),low=new T.CylinderGeometry(S,S*1.02,.9,6);
 for(const t of tiles){const p=t.ring==4?grownGroup:scene,mt=t.kind=='home'?M(REALMS[t.i].ground):t.kind=='arena'?M(0xe9d7a0):t.i==1?M(0xb0aa9c):t.i==3?M(0xb9a6d8):seasonMats.grass;t.mesh=mesh(top,mt,t.x,-.45,t.z);p.add(t.mesh,mesh(low,M(0xe9d7a0),t.x,-1.2,t.z))}
 scene.add(decor(tiles.filter(t=>t.ring<4)));grownGroup.add(decor(tiles.filter(t=>t.ring==4)));
 const ar=new T.Group();for(let i=0;i<14;i++){const a=i/14*TAU;if(Math.abs(a-TAU/4)<.4)continue;ar.add(cyl(.28,.34,2.8,8,M(0xffffff),Math.cos(a)*5,0,Math.sin(a)*5),box(1.2,.4,1.2,M(0xe8432a),Math.cos(a)*5,2.8,Math.sin(a)*5))}ar.add(cyl(2.6,2.9,.35,6,M(0xffc83d),0,0,0));const gem=mesh(new T.OctahedronGeometry(.9),M(0x3fd6c5,{emissive:0x0f6a60}),0,3.2,0);gem.userData.bob=1;ar.add(gem);scene.add(ar);
 REALMS.forEach((_,i)=>refreshBase(i));
 const pg=new T.BufferGeometry(),a=new Float32Array(260*3);for(let i=0;i<a.length;i+=3){a[i]=(Math.random()-.5)*60;a[i+1]=Math.random()*24;a[i+2]=(Math.random()-.5)*60}pg.setAttribute('position',new T.BufferAttribute(a,3));parts=new T.Points(pg,new T.PointsMaterial({size:.35,transparent:true,opacity:.9}));parts.frustumCulled=false;scene.add(parts);
 marker=new T.Mesh(new T.RingGeometry(.5,.8,20),new T.MeshBasicMaterial({color:0xffffff}));marker.rotation.x=-Math.PI/2;marker.visible=false;scene.add(marker);
 size();addEventListener('resize',size)}
let marker;
function size(){const w=innerWidth,h=innerHeight;R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix()}
function refreshBase(i){const p=i==me?my:players[i],key=JSON.stringify(p?.plots||{});if(mini[i]?.key===key)return;for(const o of[mini[i]?.g,court[i]])if(o)scene.remove(o);const t=tiles.find(t=>t.kind=='home'&&t.i==i);
 const g=baseGroup(i,p?.plots,false);g.scale.setScalar(.27);g.position.set(t.x,0,t.z);scene.add(g);mini[i]={key,g};const c=baseGroup(i,p?.plots,true);c.position.set(BX+i*200,0,0);scene.add(c);court[i]=c}
let season=-1;
function setSeason(){const s=Math.floor(Date.now()/300000)%4;if(s==season)return;const first=season<0;season=s;const k=SEASONS[s];for(const n of['grass','leaf','wheat'])seasonMats[n].color.setHex(k[n]);scene.background.setHex(k.sky);scene.fog.color.setHex(k.sky);parts.visible=!!k.p&&!calm;parts.material.color.setHex(k.p||0xffffff);if(!first&&my){hud();toast(k.n+' has arrived.')}}
function label(id,txt,x,y,z,cls){let l=labels[id];if(!l){l=labels[id]={e:el('div','',cls)};$('labels').append(l.e)}if(l.t!==txt)l.e.textContent=l.t=txt;l.x=x;l.y=y;l.z=z;l.seen=frame}
let frame=0;const v3=T?new T.Vector3():null;
function drawLabels(){const w=innerWidth,h=innerHeight;for(const id in labels){const l=labels[id];if(l.seen!==frame){l.e.remove();delete labels[id];continue}v3.set(l.x,l.y,l.z).project(cam);const vis=v3.z<1&&Math.abs(v3.x)<1.1&&Math.abs(v3.y)<1.1;l.e.style.display=vis?'':'none';if(vis)l.e.style.transform=`translate(${(v3.x+1)*w/2}px,${(1-v3.y)*h/2}px) translate(-50%,-100%)`}}
