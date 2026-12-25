/* The world map: islands, ground height, docks, building plots and places to gather. No drawing happens here. */
const SEA=48, LANDS=[], tiles=[];
/* Where buildings go on a home island: x, z, size. Plot 0 is the hill, only for the great hall. */
const PLOTS=[[-.3,-1.7,1.35],[-3,.35,.68],[-2.2,1.8,.68],[-1.05,3.05,.68],[1.9,2.9,.68],[2.8,1.55,.68],[3.45,.02,.68],[3.2,-1.47,.68]].map(([x,z,r])=>({x,z,r}));
const DOCK={x:.55,z0:4.35,z1:6.75,w:.42};
const WILD=['Timber island','Quarry island','Farm island','Crystal island','Iron island'];
{const land=(kind,i,rad,a,R,more)=>{const l={id:LANDS.length,kind,i,x:Math.cos(a)*rad,z:Math.sin(a)*rad,R,k:LANDS.length*3+2,solid:[],built:[],...more};LANDS.push(l);return l};
 const spots=(l,ring)=>{for(let j=0;j<4;j++){const a=.5+j*TAU/4,t={id:tiles.length,kind:'wild',i:l.i,ring,land:l,x:l.x+Math.cos(a)*1.3,z:l.z+Math.sin(a)*1.3,rest:0};tiles.push(t);l.solid.push([t.x,t.z,.36])}};
 land('arena',0,0,0,4.3);
 REALMS.forEach((_,i)=>land('home',i,27,i*TAU/10-TAU/4,5.35));
 for(let j=0;j<5;j++)spots(land('wild',j,13,TAU/20+j*TAU/5-TAU/4,2.55),1);
 for(let j=0;j<5;j++)spots(land('wild',(j+2)%5,39,TAU*.15+j*TAU/5-TAU/4,2.4,{late:true}),4)}
const homeOf=r=>LANDS[1+r];
/* Shore distance from the middle in direction a. rim() is 0 in the middle and about 1 at the shore. */
const edge=(l,a)=>l.R*(.88+.26*Kit.fbm(Math.cos(a)*1.5+l.k*9+4,Math.sin(a)*1.5+l.k*5+4));
const rim=(l,x,z)=>Math.hypot(x-l.x,z-l.z)/edge(l,Math.atan2(z-l.z,x-l.x));
const SKY=8,VOLCANO=7,CONE={x:-2.95,z:-2.75,r:1.95};
function landHeight(l,x,z){const d=Math.hypot(x-l.x,z-l.z);if(d>l.R*1.3||l.late&&!grown)return-1.2;const r=rim(l,x,z),e=Kit.ease;if(r>1.15)return-1.2;
 let y=-1.2+1.32*(1-e(.93,1.12,r))+.38*(1-e(.76,.84,r));if(l.kind!='home')return y;
 const lx=x-l.x,lz=z-l.z,h=Math.hypot((lx+.3)*.95,lz+1.6),hill=1-e(2.25,2.7,h),ramp=(1-Math.min(1,Math.max(0,(h-2.05)/1.7)))*(1-e(.34,.6,Math.abs(lx-.4)));
 if(l.i==SKY)return r<.97?1.9+.62*Math.max(hill,ramp):-1.2;
 y+=.62*Math.max(hill,ramp);if(l.i==VOLCANO){const c=Math.hypot(lx-CONE.x,lz-CONE.z);y+=3.1*Math.pow(Math.max(0,1-c/CONE.r),1.2)-(c<.42?(.42-c)*3:0)}return y}
function height(x,z){let b=-1.2;for(const l of LANDS)if(Math.abs(x-l.x)<7&&Math.abs(z-l.z)<7)b=Math.max(b,landHeight(l,x,z));return b}
const nearLand=(x,z)=>{let b=null,d=99;for(const l of LANDS){if(l.late&&!grown)continue;const q=Math.hypot(x-l.x,z-l.z)-l.R;if(q<d){d=q;b=l}}return{l:b,d}};
const dockY=l=>l.i==SKY?1.78:.34;
const onDock=(l,x,z)=>l&&l.kind=='home'&&Math.abs(x-l.x-DOCK.x)<DOCK.w&&z-l.z>3.8&&z-l.z<DOCK.z1+.1;
/* Rooms inside buildings sit far away from the map: one row per realm, one room per plot. */
const baseOf=x=>x>500?Math.max(0,Math.min(9,Math.floor((x-BX+20)/400))):-1;
const plotOf=x=>Math.max(0,Math.min(7,Math.round((x-BX-baseOf(x)*400)/40)));
const roomX=(r,i)=>BX+r*400+i*40, ROOM={w:3,d:2.3};
function ground(x,z){if(x>500)return 0;const l=nearLand(x,z).l,h=height(x,z);if(!onDock(l,x,z))return h;/* a short slope joins the dock to the beach */const k=Math.min(1,(z-l.z-3.8)/.6);return Math.max(h,h+(dockY(l)-h)*k)}
const shipHome=r=>({x:homeOf(r).x+2.4,z:homeOf(r).z+6.75,a:-.35});
