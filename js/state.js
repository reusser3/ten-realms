/* Player state, saving, and sharing progress. */
let db=null,room=null,players={},loaded=false,offline=false,pick=-1,me=-1,my=null,view='start',peers=[],myPeer=null;
const pos={x:0,z:6,a:0,moving:false},target={on:false,x:0,z:0};
const levels=p=>Object.values(p?.plots||{}).reduce((a,b)=>a+num(b?.l),0);
const rank=p=>Ranks.of(p);
const lvl=t=>Object.values(my.plots).filter(b=>b.t==t).reduce((a,b)=>a+b.l,0);
/* Saves on this device are kept apart for each family code. DV marks this device and SV when this visit began. The newest visit to a realm wins. */
/* GEN is the age of the world. Raising it starts everyone fresh: older saves stay in the database but are ignored. */
const GEN=2,LK=k=>'tr'+GEN+'-'+k+'-'+Net.code(),DV=ls.get('tr-device')||Math.random().toString(36).slice(2,12);ls.set('tr-device',DV);let SV=0,paused=false,savedAt=0;
const ss={get(k){try{return sessionStorage.getItem(k)}catch(e){return null}},set(k,v){try{v==null?sessionStorage.removeItem(k):sessionStorage.setItem(k,v)}catch(e){}}};
const lastRealm=()=>{const r=ss.get(LK('realm'))??ls.get(LK('realm'));return r!==null&&r!==''&&REALMS[+r]?+r:-1};
const rememberRealm=r=>{ss.set(LK('realm'),r);ls.set(LK('realm'),r)};
const localSave=r=>{try{const l=JSON.parse(ls.get(LK('save-'+r))||'null');return l&&l.name?cleanSave({n:l.name,st:l}):null}catch(e){return null}};
/* Best scores in the games against henchmen: game id -> [easy, normal, hard] */
const cleanMg=o=>{const r={};if(o&&typeof o=='object')for(const k of Object.keys(o).slice(0,120))if(/^[a-z]{3,16}$/.test(k)&&Array.isArray(o[k]))r[k]=[0,1,2].map(i=>num(o[k][i]));return r};
const place=a=>Array.isArray(a)&&a.length==3&&a.every(v=>typeof v=='number'&&isFinite(v))?a:null;
/* A closed page can look present for a minute. Leftovers from this same device are not another player. */
const leftover=p=>p.presence.dv===DV&&(me<0||p.presence.r===me);
const others=()=>peers.filter(p=>!p.sameTab&&!leftover(p)&&p.kind!='agent'&&Number.isInteger(p.presence.r)&&REALMS[p.presence.r]);
const nameOf=r=>String((r==me?my:players[r])?.name||others().find(p=>p.presence.r==r)?.presence.n||REALMS[r].n).slice(0,14);
let guest=false,joining=false;
/* Guests cannot write to the shared save. Their progress stays on their device, travels in presence, and someone who can write stores it for them. */
const share=()=>{if(guest&&my)say({st:{credits:my.credits,res:my.res,plots:my.plots,best:my.best,wins:my.wins,games:my.games,at:my.at,hold:my.hold,ship:my.ship,ships:my.ships,dmg:my.dmg,sp:my.sp,ab:my.ab,q:my.q,look:my.look,own:my.own,xo:my.xo,met:my.met,nt:my.nt,beat:my.beat,lv:my.lv,lvw:my.lvw,mg:my.mg,arms:my.arms,wn:my.wn,wf:my.wf,food:my.food,hl:my.hl,ch:my.ch,rk:my.rk,xp:my.xp,bl:my.bl,isl:my.isl,mo:my.mo,tro:my.tro,fi:my.fi,gv:my.gv,gx:my.gx,bs:my.bs,gd:my.gd,of:my.of,on:my.on,tk:my.tk,dq:my.dq,wr:my.wr,rod:my.rod,fw:my.fw,pet:my.pet,it:my.it,pl:my.pl,so:my.so,bo:my.bo,dg:my.dg,gf:my.gf,sk:my.sk,tg:my.tg,up:my.up,pt:my.pt,rc:my.rc,rd:my.rd,dy:my.dy,rs:my.rs,gen:GEN,t:my.t}})};
const goGuest=()=>{guest=true;say({w:null});share();ls.set(LK('save-'+me),JSON.stringify(my))};
const cleanSave=(q)=>{const o=q.st;if(!o||typeof o!='object'||!num(o.t)||o.gen!==GEN)return null;const plots={};for(let i=0;i<PLOTS.length;i++){const b=o.plots?.[i];if(b&&BUILD[b.t])plots[i]={t:b.t,l:Math.max(1,Math.min(3,num(b.l,1)|0))}}
 return{name:String(q.n||'Guest').slice(0,14),credits:num(o.credits),res:RES.map((_,i)=>num(o.res?.[i])),plots,best:num(o.best),wins:num(o.wins),games:num(o.games),at:place(o.at),hold:RES.map((_,i)=>Math.max(0,num(o.hold?.[i]))),ship:Ships.clean(o.ship),ships:Ships.owned(o.ships),dmg:Ships.cleanDmg(o.dmg),sp:place(o.sp),ab:o.ab===true,q:num(o.q)|0,look:Folk.clean(o.look),own:Folk.owned(o.own),...Extras.read(o),met:num(o.met)|0,nt:num(o.nt),beat:num(o.beat),lv:num(o.lv),lvw:num(o.lvw),mg:cleanMg(o.mg),arms:Arms.clean(o.arms),wn:Arms.id0(o.wn),wf:Arms.id0(o.wf),food:Food.clean(o.food),hl:Math.max(1,Math.min(Food.MAX,num(o.hl,Food.MAX)|0)),ch:Chat.clean(o.ch),...Ranks.read({...o,plots}),...Monument.read(o),...Trade.read(o),...Daily.read(o),...Wreck.read(o),...Fishing.read(o),...Pet.read(o),...Things.read(o),...Shops.read(o),...Training.read(o),...Spring.read(o),...Lively.read(o),...Race.read(o),...Surprise.read(o),rs:num(o.rs),gen:GEN,t:o.t}};
/* When each realm was last reset by the owner. Progress from before that (an older `rs`) no longer counts anywhere. */
const resets={},outdated=(i,s)=>num(s?.rs)<num(resets[i]);
function wasReset(){if(paused)return;paused=true;match=null;$('rush').hidden=true;ls.set(LK('save-'+me),'');say({r:null,lobby:null,match:null,st:null});panel('Your realm was reset',p=>p.append(el('p','Your progress was cleared for testing. Pick a realm to start again.')),[['Start again',()=>location.reload(),'go']]);$('panel').querySelector('.foot').lastChild.remove();$('side').hidden=true;view='paused'}
const stored={},busyR={};
async function relay(i){if(busyR[i])return;busyR[i]=true;while(my&&!guest&&!offline&&db&&i!=me&&num(players[i]?.t)>num(stored[i])){const t=players[i].t;try{await db.doc('realms/r'+i).set(JSON.parse(JSON.stringify(players[i])));stored[i]=t}catch(e){break}await new Promise(r=>setTimeout(r,1200))}busyR[i]=false}
function absorb(){const wr=others().filter(p=>p.presence.w).map(p=>p.peer);const lead=my&&!guest&&!offline&&db&&myPeer&&wr.every(x=>myPeer<x);
 for(const p of others()){const i=p.presence.r;if(i===me)continue;const c=cleanSave(p.presence);if(!c||outdated(i,c))continue;if(c.t>num(players[i]?.t)){players[i]=c;refreshBase(i)}if(lead&&num(players[i]?.t)>num(stored[i]))relay(i)}}
let saving=false,dirty=false;
async function save(){if(!my||paused)return;my.sp=[+boat.x.toFixed(1),+boat.z.toFixed(1),+boat.a.toFixed(2)];my.ab=aboard;my.at=[+pos.x.toFixed(1),+pos.z.toFixed(1),+pos.a.toFixed(2)];my.t=Math.max(Date.now(),num(my.t)+1);savedAt=Date.now();players[me]=my;hud();ls.set(LK('save-'+me),JSON.stringify(my));if(guest){share();return}dirty=true;if(saving)return;saving=true;
 while(dirty){dirty=false;try{if(await db.doc('realms/r'+me).set(JSON.parse(JSON.stringify(my)))===false)return comeBack()}catch(e){await new Promise(r=>setTimeout(r,1500));try{await db.doc('realms/r'+me).set(JSON.parse(JSON.stringify(my)))}catch(e2){dirty=false;goGuest()}}}saving=false}
const say=(p,quick)=>{if(room)room.presence(p,quick).catch(()=>{})};
/* Save where you stand: soon after you stop, every few seconds while you walk, and when the page is hidden or closed. */
const moved=()=>my&&view!='ride'&&view!='game'&&(!my.at||Math.hypot(my.at[0]-pos.x,my.at[1]-pos.z)>.4);
function autosave(){if(!moved()||paused)return;const d=Date.now()-savedAt;if(d>(pos.moving?6000:1500))save()}
document.addEventListener('visibilitychange',()=>{if(document.hidden&&moved())save()});addEventListener('pagehide',()=>{if(moved())save()});
/* After a long sleep this page may be out of date, so load the newest save before playing on. */
function comeBack(){if(paused)return;paused=true;view='paused';toast('Getting you back in…');const go=()=>fetch(location.pathname,{method:'HEAD',cache:'no-store'}).then(()=>location.reload()).catch(()=>setTimeout(go,3000));go()}
/* A game that stays open does not notice an update by itself. When you come back to it, and every 10 minutes, look if a newer one is online. */
let updateAt=0;const newer=async()=>{if(document.hidden||paused||!my||Date.now()-updateAt<6e4)return;updateAt=Date.now();try{const r=await fetch(location.pathname,{method:'HEAD',cache:'no-store'}),t=Date.parse(r.headers.get('last-modified'));if(r.ok&&t-Number(VER.slice(3))>2000)toast('There is an update for the game.',[['Update now',async()=>{await save();location.reload()}],['Later',()=>{updateAt=Date.now()+18e5}]])}catch(e){}};
/* Browsers may keep the old page for 10 minutes. So the start page looks once if there is a newer one and opens that by itself, before you join. */
(async()=>{try{const r=await fetch(location.pathname,{method:'HEAD',cache:'no-store'}),t=Date.parse(r.headers.get('last-modified'));if(!r.ok||!(t-Number(VER.slice(3))>2000)||sessionStorage.fresh==t)return;if(my)return newer();sessionStorage.fresh=t;await fetch(location.pathname,{cache:'reload'});my?newer():location.reload()}catch(e){}})();
document.addEventListener('visibilitychange',newer);setInterval(newer,6e5);
/* The same realm was opened on another device or tab. Stop here so two copies never save over each other. */
function stepAside(){if(paused)return;paused=true;match=null;$('rush').hidden=true;panel('Your realm is open somewhere else',p=>p.append(el('p','Everything is saved. You can carry on here at any time.')),[['Play here',()=>location.reload(),'go']],'elsewhere');$('panel').querySelector('.foot').lastChild.remove();$('side').hidden=true;view='paused';say({r:null,lobby:null,match:null})}
