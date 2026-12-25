/* Realms, buildings, costs, seasons and small helpers. Balance changes go here. */
const $=i=>document.getElementById(i), T=window.THREE, TAU=Math.PI*2;
const RES=['Timber','Stone','Food','Crystal','Iron'], LAND=['Trees','Rocks','Wheat','Crystals','Iron ore'];
const REALMS=[
 {n:'Castle',wall:0xb9b7b0,roof:0x35589c,ground:0x86a865,c:'#35589c'},
 {n:'Greek and Roman',wall:0xf4efe4,roof:0xc9653f,ground:0xc9c08d,c:'#c9653f'},
 {n:'Chinese temple',wall:0xb5302a,roof:0x2f6d5a,ground:0xa9b77a,c:'#b5302a'},
 {n:'Jungle',wall:0x8a6238,roof:0x3f8f3a,ground:0x4f8f43,c:'#3f8f3a'},
 {n:'Desert',wall:0xe0b36b,roof:0xc78a3a,ground:0xecd08e,c:'#d59a3c'},
 {n:'Viking',wall:0x7a5134,roof:0x4a3528,ground:0xe4edf0,c:'#6d8fa8'},
 {n:'Pirate cove',wall:0x9a7047,roof:0x2b2b35,ground:0xe6cf98,c:'#33333f'},
 {n:'Volcano forge',wall:0x35303a,roof:0xff5a1f,ground:0x59484a,c:'#ff5a1f'},
 {n:'Sky islands',wall:0xf7f7ff,roof:0x5aa9f0,ground:0xb7e08c,c:'#5aa9f0'},
 {n:'Undersea',wall:0xf39aa9,roof:0x19a7a0,ground:0x3f9fb0,c:'#19a7a0'}];
const BUILD={
 hall:{n:'Great hall',c:[3,2,1,0],d:'Earns credits while you are away'},
 work:{n:'Workshop',c:[2,3,0,0],d:'+1 resource every time you gather, per level'},
 market:{n:'Market',c:[2,0,3,0],d:'Gathering costs 1 credit less, per level'},
 yard:{n:'Training yard',c:[1,2,2,1],d:'+3 credits from every mini game, per level'},
 mon:{n:'Monument',c:[1,3,1,3],d:'Counts triple toward your rank'}};
const SEASONS=[{n:'Spring',p:0xffc4dc},{n:'Summer',p:0},{n:'Fall',p:0xe06a26},{n:'Winter',p:0xffffff}];
/* What each ship part costs. Going from level n to n+1 costs n times this. Order: timber, stone, food, crystal, iron. */
const SHIP_COST={hull:[2,1,0,0,1],sails:[2,0,1,0,0],cargo:[2,1,0,0,0],guns:[1,0,0,0,2],figure:[1,0,0,1,0]};
const BX=1000, GROW=8, REST=15000, calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const el=(t,txt,cls)=>{const e=document.createElement(t);if(txt!=null)e.textContent=txt;if(cls)e.className=cls;return e};
const rng=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const num=(v,d=0)=>typeof v==='number'&&isFinite(v)?v:d;
let ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
