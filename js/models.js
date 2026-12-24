/* 3D looks: roofs, buildings, bases and characters for each realm. */
function roof(r,w,d,y,g){const k=REALMS[r],m=M(k.roof),W=M(k.wall),gold=M(0xffc83d),add=o=>{g.add(o);return o},mx=Math.max(w,d);
 if(r==0){for(let i=-2;i<3;i++){add(box(.4,.5,.4,W,i*w/4.6,y,d/2-.2));add(box(.4,.5,.4,W,i*w/4.6,y,-d/2+.2))}
  for(const a of[-1,1])for(const b of[-1,1]){add(cyl(.5,.5,y+1,8,W,a*w/2,0,b*d/2));add(cyl(.02,.75,1.4,8,m,a*w/2,y+1,b*d/2))}}
 if(r==1){add(box(w+1,.3,d+1,W,0,y,0));add(gable(w+1.2,1.2,d+1,m,y+.3));for(let i=0;i<5;i++)for(const b of[-1,1])add(cyl(.2,.25,y,8,W,(i/4-.5)*(w+.6),0,b*(d/2+.35)))}
 if(r==2)for(let i=0;i<2;i++){const f=1-i*.35,o=add(cyl(mx*.28*f,mx*.86*f,.8,4,m,0,y+i*1.5,0));o.rotation.y=Math.PI/4;add(box(w*f*.6,.8,d*f*.6,W,0,y+.8+i*1.5,0));if(i)add(cyl(.02,.2,1.1,6,gold,0,y+3,0))}
 if(r==3){add(cyl(.1,mx*.8,1.8,9,M(0xb98d45),0,y,0));add(ball(.9,m,w/2,y+.5,d/2));add(ball(.7,m,-w/2,y+.2,-d/2));add(ball(.6,m,-w/2,y+.6,d/2))}
 if(r==4){add(box(w*.8,.5,d*.8,W,0,y,0));const o=add(cyl(.05,mx*.5,1.6,4,m,0,y+.5,0));o.rotation.y=Math.PI/4;add(ball(.3,gold,0,y+2.2,0))}
 if(r==5){add(gable(w+1,2.6,d+1,m,y-.2));for(const b of[-1,1])for(const a of[-1,1]){const o=add(box(.2,1.6,.2,W,a*.3,y+1.9,b*(d/2+.5)));o.rotation.z=-a*.6}}
 if(r==6){add(gable(w+.6,1.3,d+.6,m,y));add(cyl(.12,.16,4,6,W,0,y+.6,0));add(box(2,1.5,.08,M(0xf4efe4),0,y+2.4,.15));add(box(.7,.4,.06,M(0xb5302a),.35,y+4.2,0))}
 if(r==7){for(let i=0;i<5;i++){const a=i/5*TAU;const o=add(cyl(.02,.5,2+i%2,5,W,Math.cos(a)*w*.35,y,Math.sin(a)*d*.35));o.rotation.z=-Math.cos(a)*.25}add(box(w*.5,.35,d*.5,M(k.roof,{emissive:0xff4400,emissiveIntensity:.8}),0,y,0))}
 if(r==8){add(cyl(.05,mx*.7,2,10,m,0,y,0));const f=new T.Group();f.position.set(0,y+.6,d/2+.5);f.userData.spin=1;for(let i=0;i<4;i++){const b=box(.35,1.9,.08,M(0xffffff),0,.1,0),h=new T.Group();h.rotation.z=i*Math.PI/2;h.add(b);f.add(h)}g.add(f)}
 if(r==9){const o=add(ball(1,M(k.roof,{transparent:true,opacity:.85}),0,y,0));o.scale.set(mx*.62,mx*.5,mx*.62);for(const a of[-1,1]){add(cyl(.12,.3,1.8,6,M(0xff7a59),a*w*.55,0,d*.5));add(ball(.35,M(0xff7a59),a*w*.55,1.9,d*.5))}}}
function building(t,l,r){const g=new T.Group(),k=REALMS[r],W=M(k.wall),m=M(k.roof),dark=M(0x3a2a20),lit=M(0xffdf80,{emissive:0xffb020,emissiveIntensity:.5});
 if(t=='hall'||t=='work'){const w=t=='hall'?4.4:3,d=t=='hall'?3:2.6,h=t=='hall'?1.8+l*.7:1.6+l*.5;g.add(box(w,h,d,W,0,0,0),box(.8,1.3,.12,dark,0,0,d/2+.02));
  for(const a of[-1,1])g.add(box(.5,.6,.1,lit,a*w*.32,h*.45,d/2+.02));roof(r,w,d,h,g);
  if(t=='work'){g.add(cyl(.28,.34,h+1.8,7,M(0x6b6560),w*.42,0,-d*.4));for(let i=0;i<l;i++)g.add(box(.8,.5,.5,M(0x9a7047),-w/2-.7,i*.5,0))}
  else for(let i=1;i<l;i++){const s=new T.Group();s.add(box(1.8,h*.7,1.8,W,0,0,0));roof(r,1.8,1.8,h*.7,s);s.position.set((i==1?1:-1)*3,0,-.4);g.add(s)}}
 if(t=='market')for(let i=0;i<l;i++){const x=(i-(l-1)/2)*2.4;for(const a of[-1,1])for(const b of[-1,1])g.add(cyl(.08,.08,1.8,6,dark,x+a*.9,0,b*.9));const o=cyl(.3,1.6,.8,4,i%2?M(0xffffff):m,x,1.8,0);o.rotation.y=Math.PI/4;g.add(o,box(1.7,.7,.8,W,x,0,0));for(let j=0;j<3;j++)g.add(ball(.2,M([0xe8432a,0xffc83d,0x6fb34a][j]),x-.5+j*.5,.85,0))}
 if(t=='yard'){g.add(cyl(2.7,2.7,.12,8,M(0xd9bd84),0,0,0));for(let i=0;i<8;i++){const a=i/8*TAU;g.add(cyl(.1,.12,.9,5,dark,Math.cos(a)*2.6,0,Math.sin(a)*2.6))}
  for(let i=0;i<l;i++){const x=(i-(l-1)/2)*1.5;g.add(cyl(.1,.1,1.6,5,dark,x,0,0),box(1,.15,.15,dark,x,1.1,0),ball(.28,W,x,1.75,0))}g.add(cyl(.07,.07,3.4,5,dark,0,0,-2.2),box(1.1,.8,.06,m,.6,2.5,-2.2))}
 if(t=='mon'){g.add(cyl(2,2.3,.5,8,W,0,0,0),cyl(1.5,1.7,.4,8,W,0,.5,0));const s=new T.Group(),h=1.4+l*1.5;s.add(box(1.5,h,1.5,W,0,0,0));roof(r,1.5,1.5,h,s);s.position.y=.9;g.add(s);for(let i=0;i<l;i++)g.add(ball(.32,M(0xffc83d,{emissive:0x8a5a00}),Math.cos(i*2.1+1)*1.7,.85,Math.sin(i*2.1+1)*1.7))}
 return g}
function baseGroup(r,plots,full){const g=new T.Group(),k=REALMS[r],W=M(k.wall),m=M(k.roof);
 if(full)g.add(cyl(BR,BR+1.5,2,6,M(k.ground),0,-2,0),cyl(BR+7,BR+9,1.4,6,M(0xe9d7a0),0,-3.2,0));
 const V=[...Array(6)].map((_,i)=>({x:Math.sin(i*TAU/6)*(BR-1),z:Math.cos(i*TAU/6)*(BR-1)}));
 V.forEach((a,i)=>{const b=V[(i+1)%6],L=Math.hypot(a.x-b.x,a.z-b.z),o=box(L,1.6,.7,W,(a.x+b.x)/2,0,(a.z+b.z)/2);o.rotation.y=-Math.atan2(b.z-a.z,b.x-a.x);g.add(o);
  if(i){g.add(cyl(.9,1.1,2.6,8,W,a.x,0,a.z),cyl(.05,1.3,1.5,r==2||r==4?4:8,m,a.x,2.6,a.z))}});
 for(const a of[-1,1])g.add(cyl(1,1.2,3.6,8,W,a*2.4,0,BR-2),cyl(.05,1.5,1.8,r==2||r==4?4:8,m,a*2.4,3.6,BR-2));g.add(box(4.4,.7,.8,m,0,3,BR-2));
 PLOTS.forEach((p,i)=>{const b=plots?.[i];g.add(cyl(3,3.1,.16,8,M(b&&BUILD[b.t]?0xcfc4ae:0xffffff,{transparent:true,opacity:b?1:.45}),p.x,0,p.z));
  if(b&&BUILD[b.t]){const o=building(b.t,Math.max(1,Math.min(3,num(b.l,1))),r);o.position.set(p.x,.1,p.z);o.rotation.y=Math.atan2(-p.x,-p.z);g.add(o)}});
 g.add(cyl(2.4,2.7,.6,10,W,0,0,0),cyl(2,2,.1,10,M(r==7?0xff5a1f:0x3fb4dc,r==7?{emissive:0xff4400}:undefined),0,.56,0));return g}
function figure(r){const g=new T.Group(),k=REALMS[r],skin=M(0xe9b48c),c=M(new T.Color(k.c).getHex()),d=M(0x2b2b35);g.add(cyl(.32,.62,1.2,8,c,0,.6,0),ball(.42,skin,0,2.15,0));
 const L=[-1,1].map(a=>{const h=new T.Group();h.position.set(a*.22,.7,0);h.add(box(.24,.7,.28,d,0,-.7,0));g.add(h);return h});
 const A=[-1,1].map(a=>{const h=new T.Group();h.position.set(a*.46,1.65,0);h.add(box(.2,.8,.22,c,0,-.8,0));g.add(h);return h});
 g.add(box(.08,.08,.06,d,-.15,2.18,.38),box(.08,.08,.06,d,.15,2.18,.38));
 const m=M(k.roof),gold=M(0xffc83d);
 if(r==0)g.add(cyl(.44,.46,.45,8,M(0xc9ccd2),0,2.3,0),box(.12,.5,.5,m,0,2.7,-.05));if(r==1)g.add(cyl(.45,.45,.14,10,gold,0,2.35,0));if(r==2)g.add(cyl(.03,.8,.45,10,gold,0,2.4,0));
 if(r==3)for(let i=0;i<4;i++){const o=box(.14,.7,.05,m,(i-1.5)*.18,2.4,-.1);o.rotation.z=(1.5-i)*.25;g.add(o)}if(r==4)g.add(ball(.47,M(0xffffff),0,2.35,-.06));
 if(r==5)g.add(cyl(.3,.46,.4,8,M(0x8b8f98),0,2.35,0),cyl(.02,.12,.5,5,M(0xffffff),-.5,2.4,0),cyl(.02,.12,.5,5,M(0xffffff),.5,2.4,0));if(r==6)g.add(box(1.15,.3,.6,d,0,2.42,0),box(.6,.25,.5,d,0,2.7,0));
 if(r==7)for(const a of[-1,1])g.add(cyl(.02,.14,.6,5,m,a*.28,2.4,0));if(r==8)g.add(cyl(.46,.46,.16,10,M(0x7a5134),0,2.3,0),ball(.3,m,0,2.6,0));if(r==9)g.add(ball(.52,M(0xbff3ff,{transparent:true,opacity:.35}),0,2.2,0));
 g.userData={L,A};return g}
