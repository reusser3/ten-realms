/* Walking, camera, touch and keyboard. */
let zoom=1,far=false,last=0,camAt={x:0,z:0},lastMove=0;const keys={};
function canStand(x,z){const b=baseOf(x);if(b<0)return!!tileAt(x,z);const lx=x-BX-b*200,d=Math.max(Math.abs(lx),Math.abs(lx/2)+Math.abs(z)*.866);return d<BR*.866-1.4&&Math.hypot(lx,z)>3}
function step(dt){let dx=0,dz=0;if(keys.w||keys.arrowup)dz--;if(keys.s||keys.arrowdown)dz++;if(keys.a||keys.arrowleft)dx--;if(keys.d||keys.arrowright)dx++;
 if(dx||dz)target.on=false;else if(target.on){dx=target.x-pos.x;dz=target.z-pos.z;if(Math.hypot(dx,dz)<.35){target.on=false;dx=dz=0}}
 const n=Math.hypot(dx,dz);pos.moving=false;if(n&&view=='play'){const v=11*dt,nx=pos.x+dx/n*v,nz=pos.z+dz/n*v,ox=pos.x,oz=pos.z;if(canStand(nx,nz)){pos.x=nx;pos.z=nz}else if(canStand(nx,pos.z))pos.x=nx;else if(canStand(pos.x,nz))pos.z=nz;else target.on=false;
  pos.moving=Math.hypot(pos.x-ox,pos.z-oz)>v*.15;if(!pos.moving)target.on=false;pos.a=Math.atan2(dx,dz);say({x:+pos.x.toFixed(2),z:+pos.z.toFixed(2),a:+pos.a.toFixed(2)})}}
function animate(f,mv,t){const s=mv?Math.sin(t*11)*.7:0;f.userData.L[0].rotation.x=s;f.userData.L[1].rotation.x=-s;f.userData.A[0].rotation.x=-s;f.userData.A[1].rotation.x=s;f.position.y=mv?Math.abs(Math.sin(t*11))*.12:0}
function fig(id,r){let f=figs[id];if(!f||f.r!==r){if(f)scene.remove(f.g);f=figs[id]={g:figure(r),r};scene.add(f.g)}f.seen=frame;return f}
function loop(ms){requestAnimationFrame(loop);const t=ms/1000;if(my&&last&&t-last>60&&!offline&&!paused)comeBack();const dt=Math.min(.1,t-last||0);last=t;if(!$('rush').hidden)return;frame++;setSeason();step(dt);autosave();
 const all=Object.values(players).reduce((a,p)=>a+levels(p),0);const g=all>=GROW;if(g&&!grown&&my&&view!='start')toast('New land has risen around the island. Its fields give 1 extra resource.');grown=g;grownGroup.visible=g;
 for(const x of tiles)x.mesh.position.y=x.rest>Date.now()?-.8:-.45;
 if(my){const f=fig('me',me);f.g.position.set(pos.x,0,pos.z);f.g.rotation.y=pos.a;animate(f.g,pos.moving,t);label('me',my.name,pos.x,3.3,pos.z,'me')}
 for(const p of others()){const q=p.presence,f=fig(p.peer,q.r),x=num(q.x),z=num(q.z,6);if(f.x==null||Math.hypot(x-f.x,z-f.z)>15){f.x=x;f.z=z}const k=Math.min(1,dt*10),d=Math.hypot(x-f.x,z-f.z);f.x+=(x-f.x)*k;f.z+=(z-f.z)*k;f.g.position.set(f.x,0,f.z);f.g.rotation.y=num(q.a);animate(f.g,d>.15,t);label(p.peer,String(q.n||REALMS[q.r].n).slice(0,14),f.x,3.3,f.z,'pl')}
 for(const id in figs)if(figs[id].seen!==frame){scene.remove(figs[id].g);delete figs[id]}
 const inB=baseOf(pos.x);court.forEach((c,i)=>c.visible=i==inB);if(inB<0&&(far||view=='start')||view=='start'){for(const x of tiles)if(x.kind=='home')label('h'+x.i,players[x.i]?nameOf(x.i):REALMS[x.i].n,x.x,5,x.z);}
 if(inB<0)label('ar','Arena',0,5.6,0);
 const portrait=Math.max(1,.95/cam.aspect);
 if(view=='start'){const a=calm?.6:t*.06,d=72*portrait;cam.position.set(Math.sin(a)*d,d*.62,Math.cos(a)*d);cam.lookAt(0,portrait>1?-22:-12,0);camAt={x:0,z:0}}
 else{const F=far&&inB<0,k=Math.min(1,dt*6);const tx=F?0:pos.x,tz=F?0:pos.z;if(Math.hypot(tx-camAt.x,tz-camAt.z)>120)camAt={x:tx,z:tz};camAt.x+=(tx-camAt.x)*k;camAt.z+=(tz-camAt.z)*k;const d=F?(grown?100:82)*portrait:(inB<0?25:30)*zoom*Math.min(1.35,portrait);curD=curD?curD+(d-curD)*k:d;cam.position.set(camAt.x,curD*.82,camAt.z+curD*.68);cam.lookAt(camAt.x,0,camAt.z)}
 scene.fog.near=view=='start'||far?200:110;scene.fog.far=view=='start'||far?600:260;
 const sx=view=='start'||far?0:pos.x,sz=view=='start'||far?0:pos.z,e=sun.shadow.camera,w=view=='start'||far?62:34;if(e.right!=w){e.left=e.bottom=-w;e.right=e.top=w;e.updateProjectionMatrix()}sun.position.set(sx+26,48,sz+20);sun.target.position.set(sx,0,sz);
 if(parts.visible){const a=parts.geometry.attributes.position;for(let i=0;i<a.count;i++){let y=a.getY(i)-dt*2.4;if(y<0)y=24;a.setY(i,y)}a.needsUpdate=true;parts.position.set(camAt.x,0,camAt.z)}
 marker.visible=target.on;marker.position.set(target.x,.12,target.z);
 scene.traverseVisible(o=>{if(o.userData.spin&&!calm)o.rotation.z=t;if(o.userData.bob){o.rotation.y=t;o.position.y=3.2+Math.sin(t*2)*.25}});
 if(view=='play'&&frame%6==0)acts();drawLabels();R.render(scene,cam)}
let curD=0;
const ptr={};let pinch=0;
function aim(e){const r=new T.Raycaster();r.setFromCamera({x:e.clientX/innerWidth*2-1,y:1-e.clientY/innerHeight*2},cam);const o=new T.Vector3();if(r.ray.intersectPlane(new T.Plane(new T.Vector3(0,1,0),0),o)){target.on=true;target.x=o.x;target.z=o.z}}
$('c').addEventListener('pointerdown',e=>{if(view!='play')return;document.activeElement?.blur?.();ptr[e.pointerId]=e;try{$('c').setPointerCapture(e.pointerId)}catch(x){}if(Object.keys(ptr).length==1)aim(e);else target.on=false});
$('c').addEventListener('pointermove',e=>{if(!ptr[e.pointerId])return;ptr[e.pointerId]=e;const p=Object.values(ptr);if(p.length==2){const d=Math.hypot(p[0].clientX-p[1].clientX,p[0].clientY-p[1].clientY);if(pinch)zoom=Math.max(.55,Math.min(2.2,zoom*pinch/d));pinch=d}else aim(e)});
for(const n of['pointerup','pointercancel'])$('c').addEventListener(n,e=>{delete ptr[e.pointerId];pinch=0});
$('c').addEventListener('wheel',e=>{zoom=Math.max(.55,Math.min(2.2,zoom*(1+e.deltaY*.001)))},{passive:true});
addEventListener('keydown',e=>{if(e.target.tagName=='INPUT')return;keys[e.key.toLowerCase()]=1});addEventListener('keyup',e=>{delete keys[e.key.toLowerCase()]});addEventListener('blur',()=>{for(const k in keys)delete keys[k]});
