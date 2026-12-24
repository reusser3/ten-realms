/* Player state, saving, and sharing progress. */
let db=null,room=null,players={},loaded=false,offline=false,pick=-1,me=-1,my=null,grown=false,view='start',peers=[],myPeer=null;
const pos={x:0,z:6,a:0,moving:false},target={on:false,x:0,z:0};
const levels=p=>Object.values(p?.plots||{}).reduce((a,b)=>a+num(b?.l),0);
const renown=p=>Object.values(p?.plots||{}).reduce((a,b)=>a+num(b?.l)*(b?.t=='mon'?3:1),0);
const lvl=t=>Object.values(my.plots).filter(b=>b.t==t).reduce((a,b)=>a+b.l,0);
const others=()=>peers.filter(p=>!p.sameTab&&p.kind!='agent'&&Number.isInteger(p.presence.r)&&REALMS[p.presence.r]);
const nameOf=r=>String((r==me?my:players[r])?.name||others().find(p=>p.presence.r==r)?.presence.n||REALMS[r].n).slice(0,14);
let guest=false,joining=false;
/* Guests cannot write to the shared save. Their progress stays on their device, travels in presence, and someone who can write stores it for them. */
const share=()=>{if(guest&&my)say({st:{credits:my.credits,res:my.res,plots:my.plots,best:my.best,wins:my.wins,games:my.games,invites:my.invites,t:my.t}})};
const goGuest=()=>{guest=true;say({w:null});share();try{ls.set('tr-save-'+me,JSON.stringify(my))}catch(e){}};
const cleanSave=(q)=>{const o=q.st;if(!o||typeof o!='object'||!num(o.t))return null;const plots={};for(let i=0;i<8;i++){const b=o.plots?.[i];if(b&&BUILD[b.t])plots[i]={t:b.t,l:Math.max(1,Math.min(3,num(b.l,1)|0))}}
 return{name:String(q.n||'Guest').slice(0,14),credits:num(o.credits),res:RES.map((_,i)=>num(o.res?.[i])),plots,best:num(o.best),wins:num(o.wins),games:num(o.games),invites:(Array.isArray(o.invites)?o.invites:[]).filter(i=>REALMS[i]).slice(0,10),t:o.t}};
const stored={},busyR={};
async function relay(i){if(busyR[i])return;busyR[i]=true;while(my&&!guest&&!offline&&db&&i!=me&&num(players[i]?.t)>num(stored[i])){const t=players[i].t;try{await db.doc('realms/r'+i).set(JSON.parse(JSON.stringify(players[i])));stored[i]=t}catch(e){break}await new Promise(r=>setTimeout(r,1200))}busyR[i]=false}
function absorb(){const wr=others().filter(p=>p.presence.w).map(p=>p.peer);const lead=my&&!guest&&!offline&&db&&myPeer&&wr.every(x=>myPeer<x);
 for(const p of others()){const i=p.presence.r;if(i===me)continue;const c=cleanSave(p.presence);if(!c)continue;if(c.t>num(players[i]?.t)){players[i]=c;refreshBase(i)}if(lead&&num(players[i]?.t)>num(stored[i]))relay(i)}}
let saving=false,dirty=false;
async function save(){if(!my)return;my.t=Date.now();players[me]=my;hud();if(guest){ls.set('tr-save-'+me,JSON.stringify(my));share();return}dirty=true;if(saving)return;saving=true;
 while(dirty){dirty=false;try{await db.doc('realms/r'+me).set(JSON.parse(JSON.stringify(my)))}catch(e){await new Promise(r=>setTimeout(r,1500));try{await db.doc('realms/r'+me).set(JSON.parse(JSON.stringify(my)))}catch(e2){dirty=false;goGuest()}}}saving=false}
const say=p=>{if(room)room.presence(p).catch(()=>{})};
