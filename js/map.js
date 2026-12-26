/* The world map: islands, ground height, docks, building plots and places to gather. No drawing happens here.
   Every island is described in its own small units. l.S is how much bigger it stands in the world. toWorld() converts. */
const SEA=122, WHIRL=17, LANDS=[], tiles=[];
/* Where buildings go on a home island: x, z, size. Plot 0 is the hill, only for the great hall. */
const PLOTS=[[-.3,-1.7,1.35],[-3,.35,.68],[-2.2,1.8,.68],[-1.05,3.05,.68],[1.9,2.9,.68],[2.8,1.55,.68],[3.45,.02,.68],[3.2,-1.47,.68]].map(([x,z,r])=>({x,z,r}));
/* The hall opens the other plots, a few with every level. */
const PLOT_NEEDS=[0,3,2,1,1,2,3,3];
const DOCK={x:.55,z0:4.35,z1:6.75,w:.42};
const WILD=['Timber island','Quarry island','Farm island','Crystal island','Iron island'];
/* Building levels a player needs before a resource island opens. Timber, quarry and farm are open from the start. */
const NEEDS=[0,0,0,6,3],FAR_NEEDS=[9,11,13,15,18];
{const land=(kind,i,rad,a,R,S,more)=>{const l={id:LANDS.length,kind,i,x:Math.cos(a)*rad,z:Math.sin(a)*rad,R0:R,S,R:R*S,k:LANDS.length*3+2,need:0,solid:[],built:[],...more};LANDS.push(l);return l};
 const spots=(l,ring)=>{for(let j=0;j<4;j++){const a=.5+j*TAU/4,t={id:tiles.length,kind:'wild',i:l.i,ring,land:l,x:l.x+Math.cos(a)*1.3*l.S,z:l.z+Math.sin(a)*1.3*l.S,rest:0};tiles.push(t);l.solid.push([t.x,t.z,.36*l.S])}};
 land('arena',0,0,0,13,1);
 REALMS.forEach((_,i)=>land('home',i,65,i*TAU/10-TAU/4,5.35,1.6));
 for(let j=0;j<5;j++)spots(land('wild',j,34,TAU/20+j*TAU/5-TAU/4,2.55,1.9,{need:NEEDS[j]}),1);
 for(let j=0;j<5;j++)spots(land('wild',(j+2)%5,101,TAU*.15+j*TAU/5-TAU/4,2.4,1.9,{need:FAR_NEEDS[j]}),4)}
const homeOf=r=>LANDS[1+r],arena=LANDS[0];
const toWorld=(l,x,z)=>[l.x+x*l.S,l.z+z*l.S];
/* Shore distance from the middle in direction a, in island units. rim() is 0 in the middle and about 1 at the shore. */
const edge=(l,a)=>l.R0*(.88+.26*Kit.fbm(Math.cos(a)*1.5+l.k*9+4,Math.sin(a)*1.5+l.k*5+4));
const SKY=8,VOLCANO=7,CONE={x:-2.95,z:-2.75,r:1.95},ARENA_Y=7,/* the round stage in the Arena, and where you arrive */STAGE_R=4.2,GATE_Z=10.6;
/* How far the stage floor is raised or lowered at a spot. js/island/arena.js sets it, because the stage changes shape. */
let stageLift=()=>0;
/* Height in island units */
function localHeight(l,x,z){const d=Math.hypot(x,z);if(d>l.R0*1.3)return-1.2;const r=d/edge(l,Math.atan2(z,x)),e=Kit.ease;if(r>1.15)return-1.2;
 if(l.kind=='arena')return r<.97?ARENA_Y+(d<STAGE_R?.35+stageLift(x,z):.35*(1-(Math.min(d,STAGE_R+.75)-STAGE_R)/.75)):-1.2;
 let y=-1.2+1.32*(1-e(.93,1.12,r))+.38*(1-e(.76,.84,r));if(l.kind!='home')return y;
 const h=Math.hypot((x+.3)*.95,z+1.6),hill=1-e(2.25,2.7,h),ramp=(1-Math.min(1,Math.max(0,(h-2.05)/1.7)))*(1-e(.34,.6,Math.abs(x-.4)));
 if(l.i==SKY)return r<.97?1.9+.62*Math.max(hill,ramp):-1.2;
 y+=.62*Math.max(hill,ramp);if(l.i==VOLCANO){const c=Math.hypot(x-CONE.x,z-CONE.z);y+=3.1*Math.pow(Math.max(0,1-c/CONE.r),1.2)-(c<.42?(.42-c)*3:0)}return y}
const landHeight=(l,x,z)=>localHeight(l,(x-l.x)/l.S,(z-l.z)/l.S)*l.S;
function height(x,z){let b=-1.2;for(const l of LANDS)if(Math.abs(x-l.x)<l.R*1.3&&Math.abs(z-l.z)<l.R*1.3)b=Math.max(b,landHeight(l,x,z));return b}
const nearLand=(x,z)=>{let b=null,d=1e9;for(const l of LANDS){const q=Math.hypot(x-l.x,z-l.z)-l.R;if(q<d){d=q;b=l}}return{l:b,d}};
const dockY=l=>(l.i==SKY?1.9:.34);
const onDock=(l,x,z)=>{if(!l||l.kind!='home')return false;const a=(x-l.x)/l.S,b=(z-l.z)/l.S;return Math.abs(a-DOCK.x)<DOCK.w&&b>3.8&&b<DOCK.z1+.05};
/* Rooms inside buildings sit far away from the map: one row per realm, one room per plot. */
const baseOf=x=>x>500?Math.max(0,Math.min(9,Math.floor((x-BX+20)/400))):-1;
const plotOf=x=>Math.max(0,Math.min(7,Math.round((x-BX-baseOf(x)*400)/40)));
const roomX=(r,i)=>BX+r*400+i*40, ROOM={w:3,d:2.3};
function ground(x,z){if(x>500)return 0;const l=nearLand(x,z).l,h=height(x,z);if(!onDock(l,x,z))return h;/* a short slope joins the dock to the beach */const k=Math.min(1,((z-l.z)/l.S-3.8)/.6);return Math.max(h,h+(dockY(l)*l.S-h)*k)}
/* A wide ship lies a bit farther from the dock */
const shipHome=r=>{const l=homeOf(r),w=Ships.size(r,(r===me?my:players[r])?.ship)[3]*SHS;return{x:l.x+2.35*l.S+Math.max(0,Math.min(1.6,w-1.7)),z:l.z+6.5*l.S,a:-.35}};
