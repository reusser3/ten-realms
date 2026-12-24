/* The hex map: which land goes where, and the building plots inside a base. */
const DIR=[[1,0],[1,-1],[0,-1],[-1,0],[-1,1],[0,1]], tiles=[], byKey={};
const hx=(q,r)=>S*Math.sqrt(3)*(q+r/2), hz=r=>S*1.5*r;
function addTile(q,r,ring,kind,i){const t={q,r,ring,kind,i,x:hx(q,r),z:hz(r),id:tiles.length,rest:0};tiles.push(t);byKey[q+','+r]=t}
addTile(0,0,0,'arena',0);
for(let ring=1;ring<5;ring++){let q=-ring,r=ring,n=0;const homes=ring==3?REALMS.map((_,i)=>Math.floor(i*1.8)):[];
 for(let d=0;d<6;d++)for(let k=0;k<ring;k++){const h=homes.indexOf(n);h>=0?addTile(q,r,ring,'home',h):addTile(q,r,ring,'wild',(n+ring*(ring==4?1:3))%4);q+=DIR[d][0];r+=DIR[d][1];n++}}
function tileAt(x,z){let r=z/(S*1.5),q=x/(S*Math.sqrt(3))-r/2,s=-q-r,a=Math.round(q),b=Math.round(r),c=Math.round(s);
 const dq=Math.abs(a-q),dr=Math.abs(b-r),ds=Math.abs(c-s);if(dq>dr&&dq>ds)a=-b-c;else if(dr>ds)b=-a-c;const t=byKey[a+','+b];return t&&(t.ring<4||grown)?t:null}
const PLOTS=[...Array(8)].map((_,i)=>{const a=Math.PI/2+TAU*(i+.5)/8;return{x:Math.cos(a)*11.5,z:Math.sin(a)*11.5}});
const baseOf=x=>x>500?Math.round((x-BX)/200):-1;
