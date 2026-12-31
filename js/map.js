/* The world map: islands, ground height, docks, building plots, roads and places to gather. No drawing happens here.
   Every island is described in its own small units. l.S is how much bigger it stands in the world. toWorld() converts. */
const SEA=208, WHIRL=17, LANDS=[], tiles=[];
/* BIG is how much bigger buildings stand than they were sculpted. */
const BIG=1.25;
/* Where buildings go on a home island: x, z, size. Plot 0 is the hill, only for the Realm House. Doors point south (+z). */
const HILL={x:0,z:-4,r:2.6},PLOTS=[[0,-4.1,1.75],[-3.4,5.2,.85],[4.2,5,.85],[-4.4,1.6,.85],[5,1.4,.85],[-7.4,4.2,.85],[8,4,.85],[-2.4,8.1,.85],[3.8,8.1,.85],[8.6,-.6,.85],[-8.4,-.2,.85],[7.2,-5.4,.85],[4.35,-3.9,.85],[-.36,14.7,.5]].map(([x,z,r])=>({x,z,r}));
/* The hall opens the other plots, a few with every level. */
const /* the spot of the pet house opens with the egg */PET=12,/* the port stands at the dock */PORT=13,PLOT_NEEDS=[0,1,1,1,2,2,2,2,3,3,3,3,9,1];
/* Roads from the dock to the hill and past every door */
const ROADS=[[[.55,12.6],[.45,9.5],[.2,4.6],[0,-1.5]],[[.2,4.6],[-3.3,6.5],[-7.4,5.5]],[[.2,3.4],[-4.4,2.9],[-8.4,1.1]],[[.2,4.6],[4.2,6.3],[8,5.3]],[[.2,3.4],[5,2.7],[8.6,.7]],[[6.7,1.8],[6.4,-2.4],[7.2,-4.1]],[[.45,9.5],[-2.4,9.4]],[[.45,9.5],[3.8,9.4]]];
const roadAt=(x,z)=>{let d=9;for(const r of ROADS)for(let i=1;i<r.length;i++){const[a,b]=r[i-1],u=r[i][0]-a,v=r[i][1]-b,t=Math.max(0,Math.min(1,((x-a)*u+(z-b)*v)/(u*u+v*v)));d=Math.min(d,Math.hypot(x-a-u*t,z-b-v*t))}return d};
/* The dock: where it starts and ends, and where you step off the ship */
const DOCK={x:.55,z0:12.3,z1:16.3,w:.45,step:15.3};
const WILD=['Timber island','Quarry island','Farm island','Crystal island','Iron island'],/* the outer five have the same goods, so they are called far */wildName=l=>(l.need>8?'Far ':'')+WILD[l.i];
/* Building levels a player needs before a resource island opens. Timber, quarry and farm are open from the start. */
const NEEDS=[0,0,0,6,3],FAR_NEEDS=[9,11,13,15,18];
{const land=(kind,i,rad,a,R,S,more)=>{const l={id:LANDS.length,kind,i,x:Math.cos(a)*rad,z:Math.sin(a)*rad,R0:R,S,R:R*S,k:LANDS.length*3+2,need:0,solid:[],built:[],...more};LANDS.push(l);return l};
 const spots=(l,ring)=>{for(let j=0;j<8;j++){const a=.5+j*TAU/8,d=j%2?4.15:2.35,t={id:tiles.length,kind:'wild',i:l.i,ring,land:l,x:l.x+Math.cos(a)*d*l.S,z:l.z+Math.sin(a)*d*l.S,rest:0};tiles.push(t);l.solid.push([t.x,t.z,.36*l.S])}};
 land('arena',0,0,0,13,1);
 REALMS.forEach((_,i)=>land('home',i,122,i*TAU/10-TAU/4,13.4,1.6));
 for(let j=0;j<5;j++)spots(land('wild',j,57,TAU/20+j*TAU/5-TAU/4,6.4,1.9,{need:NEEDS[j]}),1);
 for(let j=0;j<5;j++)spots(land('wild',(j+2)%5,182,TAU*.15+j*TAU/5-TAU/4,6,1.9,{need:FAR_NEEDS[j]}),4);
 /* The Lantern market (js/trade.js): round decks with five jetties */land('trade',0,57,-TAU/10,1.36,4.6)}
const homeOf=r=>LANDS[1+r],arena=LANDS[0];
const toWorld=(l,x,z)=>[l.x+x*l.S,l.z+z*l.S];
/* Shore distance from the middle in direction a, in island units. At the dock it is always the same. */
const shoreAt=(l,a)=>{const s=l.R0*(.88+.26*Kit.fbm(Math.cos(a)*1.5+l.k*9+4,Math.sin(a)*1.5+l.k*5+4));if(l.kind!='home')return s;const k=1-Kit.ease(.12,.34,Math.abs(a-TAU/4));return s+(l.R0-s)*k};
function edge(l,a){const N=720,E=l.edge=l.edge||Float32Array.from({length:N+1},(_,i)=>shoreAt(l,i/N*TAU-Math.PI)),u=((a+Math.PI)/TAU%1+1)%1*N,i=Math.floor(u);return E[i]+(E[Math.min(N,i+1)]-E[i])*(u-i)}
const SKY=8,VOLCANO=7,CONE={x:-7.1,z:-7.1,r:4.1,top:5.2},ARENA_Y=7,/* the floor of the Arena, all of it stage */STAGE_R=7.5;
/* How far the stage floor is raised or lowered at a spot. js/island/arena.js sets it, because the stage changes shape. */
let stageLift=()=>0;
/* Low hills in the open parts of an island, never under buildings or roads */
function rolling(l,x,z,s){const e=Kit.ease,n=e(.5,.74,Kit.fbm(x*.27+l.k*3.1,z*.27+l.k));if(!n||s>-2)return 0;let m=1-e(-4,-2,s);if(l.kind=='home'){for(const p of PLOTS)m*=e(p.r+.5,p.r+1.9,Math.hypot(x-p.x,z-p.z));m*=e(3.2,4.4,Math.hypot(x-HILL.x,z-HILL.z));if(m>.001)m*=e(.5,1.7,roadAt(x,z))}else m*=e(.9,1.8,Math.hypot(x,z));return n*m*(l.kind=='home'?.85:.6)}
/* The exact height in island units */
function shapeOf(l,x,z){const d=Math.hypot(x,z),e=Kit.ease;if(l.kind=='trade'){if(d<1.01)return.1;if(d>1.34)return-1.2;for(let k=0;k<5;k++){const a=TAU/4+k*TAU/5,c=Math.cos(a),s=Math.sin(a);if(x*c+z*s>0&&Math.abs(x*s-z*c)<.06)return.1}return-1.2}if(l.kind=='arena'){const r=d/edge(l,Math.atan2(z,x));return r<.97?ARENA_Y+(d<STAGE_R?stageLift(x,z):0):-1.2}
 const s=d-edge(l,Math.atan2(z,x));if(s>1.1)return-1.2;const sky=l.kind=='home'&&l.i==SKY;if(sky&&s>-.35)return-1.2;
 let y=(sky?1.9:-1.2+1.32*(1-e(-.6,1,s))+.38*(1-e(-1.9,-1.2,s)))+rolling(l,x,z,s);if(l.kind!='home')return y;
 const h=Math.hypot(x-HILL.x,z-HILL.z);if(h<7){const hill=1-e(HILL.r,HILL.r+.75,h),ramp=(1-Math.min(1,Math.max(0,(h-2.3)/2.5)))*(1-e(.55,.95,Math.abs(x)));y+=.85*Math.max(hill,z>HILL.z?ramp:0)}
 if(l.i==VOLCANO){const c=Math.hypot(x-CONE.x,z-CONE.z);y+=CONE.top*Math.pow(Math.max(0,1-c/CONE.r),1.2)-(c<.8?(.8-c)*2.4:0)}return y}
/* Heights are worked out once on a fine grid, so asking for one is quick */
const GRID=.2;
function localHeight(l,x,z){if(l.kind=='arena'||l.kind=='trade')return shapeOf(l,x,z);const M=l.R0*1.24,n=l.gn=l.gn||Math.ceil(M*2/GRID)+1;if(!l.hs){const H=l.hs=new Float32Array(n*n);for(let j=0;j<n;j++)for(let i=0;i<n;i++)H[j*n+i]=shapeOf(l,i*GRID-M,j*GRID-M)}
 const u=(x+M)/GRID,v=(z+M)/GRID,i=Math.floor(u),j=Math.floor(v);if(i<0||j<0||i>=n-1||j>=n-1)return-1.2;const H=l.hs,k=j*n+i,p=u-i,q=v-j,a=H[k],b=H[k+1],c=H[k+n],d=H[k+n+1];
 /* the cliff of a sky island stays sharp */if(l.i==SKY&&l.kind=='home'&&Math.min(a,b,c,d)<0)return shapeOf(l,x,z);return(a*(1-p)+b*p)*(1-q)+(c*(1-p)+d*p)*q}
const landHeight=(l,x,z)=>localHeight(l,(x-l.x)/l.S,(z-l.z)/l.S)*l.S;
function height(x,z){let b=-1.2;for(const l of LANDS)if(Math.abs(x-l.x)<l.R*1.3&&Math.abs(z-l.z)<l.R*1.3)b=Math.max(b,landHeight(l,x,z));return b}
const nearLand=(x,z)=>{let b=null,d=1e9;for(const l of LANDS){const q=Math.hypot(x-l.x,z-l.z)-l.R;if(q<d){d=q;b=l}}return{l:b,d}};
const dockY=l=>(l.i==SKY?1.9:.34);
const onDock=(l,x,z)=>{if(!l||l.kind!='home')return false;const a=(x-l.x)/l.S,b=(z-l.z)/l.S;return Math.abs(a-DOCK.x)<DOCK.w&&b>DOCK.z0-.55&&b<DOCK.z1+.05};
/* Rooms inside buildings sit far away from the map: one row per realm, one room per plot. */
/* How far apart the rooms of one realm lie */
const ROOMGAP=28;
const baseOf=x=>x>500?Math.max(0,Math.min(9,Math.floor((x-BX+15)/400))):-1;
const plotOf=x=>Math.max(0,Math.min(PLOTS.length-1,Math.round((x-BX-baseOf(x)*400)/ROOMGAP)));
const roomX=(r,i)=>BX+r*400+i*ROOMGAP;
/* Height of the ground on one island, with its dock */
function groundOn(l,x,z){const h=landHeight(l,x,z);if(!onDock(l,x,z))return h;/* a short slope joins the dock to the beach */const k=Math.min(1,((z-l.z)/l.S-DOCK.z0+.55)/.6);return Math.max(h,h+(dockY(l)*l.S-h)*k)}
function ground(x,z){return x>500?0:groundOn(nearLand(x,z).l,x,z)}
/* A wide ship lies a bit farther from the dock */
const shipHome=r=>{const l=homeOf(r),w=Ships.size(r,(r===me?my:players[r])?.ship)[3]*SHS;return{x:l.x+2.35*l.S+Math.max(0,Math.min(1.6,w-1.7)),z:l.z+(DOCK.z1-.1)*l.S,a:-.35}};
