/* Realms, buildings, costs, seasons and small helpers. Balance changes go here. */
const $=i=>document.getElementById(i), T=window.THREE, TAU=Math.PI*2;
const RES=['Timber','Stone','Food','Crystal'], LAND=['Forest','Quarry','Farmland','Crystal field'];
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
 mon:{n:'Monument',c:[1,3,1,3],d:'Counts triple toward your renown'}};
const SEASONS=[
 {n:'Spring',grass:0x8cc663,leaf:0xf2a7c3,wheat:0xa8d25a,sky:0x9fdcf0,p:0xffc4dc},
 {n:'Summer',grass:0x6fb34a,leaf:0x2f8a43,wheat:0xf2c53d,sky:0x7fd0f2,p:0},
 {n:'Fall',grass:0xb9a650,leaf:0xe06a26,wheat:0xd99a2b,sky:0xf0c79a,p:0xe06a26},
 {n:'Winter',grass:0xe9f2f5,leaf:0xbfd9dd,wheat:0xdccfa8,sky:0xc4d9e6,p:0xffffff}];
const S=7, BR=20, BX=1000, GROW=8, REST=15000, calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const el=(t,txt,cls)=>{const e=document.createElement(t);if(txt!=null)e.textContent=txt;if(cls)e.className=cls;return e};
const rng=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const num=(v,d=0)=>typeof v==='number'&&isFinite(v)?v:d;
let ls={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
