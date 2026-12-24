/* Start screen, joining a realm and connecting to the shared world. */
function drawRealms(){const g=$('realms');const active=others().map(p=>p.presence.r);REALMS.forEach((k,i)=>{let b=g.children[i];if(!b){b=el('button');const s=el('i');s.style.background=k.c;b.append(s,el('span',k.n),el('small'));b.onclick=()=>{pick=i;if(players[i]?.name)$('nm').value=String(players[i].name).slice(0,14);drawRealms()};g.append(b)}
  b.setAttribute('aria-pressed',pick==i);b.disabled=active.includes(i);b.lastChild.textContent=active.includes(i)?'Playing now':players[i]?.name?nameOf(i):'Free'});
 if(active.includes(pick))pick=-1;$('enter').disabled=joining||!(loaded||offline)||pick<0||!$('nm').value.trim();$('enter').textContent=joining?'Joining':players[pick]?.name?'Continue':'Enter'}
$('nm').oninput=drawRealms;$('nm').onkeydown=e=>{if(e.key=='Enter'&&!$('enter').disabled)enter()};$('enter').onclick=()=>enter();
async function enter(){const r=pick,n=$('nm').value.trim().slice(0,14);$('enter').disabled=true;
 joining=true;$('enter').textContent='Joining';$('status').textContent='Joining…';
 const lim=p=>Promise.race([p,new Promise((_,x)=>setTimeout(()=>x(Error('slow')),6000))]);guest=offline||!db;
 if(!guest)try{const d=db.doc('realms/r'+r),a=await lim(d.acquire({holder:Math.random().toString(36),ttlMs:3000}));
  if(a.acquired&&!players[r]?.name){const s=await lim(d.get());if(s.exists&&s.data()?.name){players[r]=s.data();joining=false;pick=-1;drawRealms();$('status').textContent='That realm was just taken. Pick another.';toast('That realm was just taken. Pick another.');return}}}catch(e){guest=true}
 joining=false;if(guest)try{const l=JSON.parse(ls.get('tr-save-'+r)||'null');if(l&&l.name&&(!players[r]?.name||players[r].name===l.name&&num(l.t)>num(players[r].t)))players[r]=l}catch(e){}
 const o=players[r]||{},isNew=!o.name;my={name:n,credits:num(o.credits,20),res:RES.map((_,i)=>num(o.res?.[i])),plots:JSON.parse(JSON.stringify(o.plots||{})),best:num(o.best),wins:num(o.wins),games:num(o.games),invites:Array.isArray(o.invites)?[...o.invites]:[],t:num(o.t)};
 for(const i in my.plots)if(!BUILD[my.plots[i]?.t])delete my.plots[i];me=r;let away=0;if(my.t)away=Math.min(40,Math.floor((Date.now()-my.t)/600000*lvl('hall')*2));if(away>0)my.credits+=away;
 ls.set('tr-realm',r);const t=tiles.find(t=>t.kind=='home'&&t.i==r);pos.x=t.x*.8;pos.z=t.z*.8;pos.a=Math.atan2(-pos.x,-pos.z);$('start').hidden=$('title').hidden=true;$('hud').hidden=$('side').hidden=$('acts').hidden=false;view='play';curD=60;
 say({r,n,x:pos.x,z:pos.z,a:pos.a,w:guest?null:true});save();absorb();acts();setTimeout(()=>{if(!room||!myPeer)toast('The live link is off on this device, so you cannot see other players.',[['OK',()=>{}]])},12000);if(isNew)help();else if(away)toast('Your great hall earned '+away+' credits while you were away.')}
function onRoom(c){peers=c.peers;myPeer=peers.find(p=>p.sameTab)?.peer||myPeer;absorb();if(view=='start')drawRealms();if(!my)return;
 for(const p of c.joined)if(!p.sameTab&&REALMS[p.presence.r])toast(nameOf(p.presence.r)+' is here.');
 for(const p of others()){const q=p.presence;const m=q.match;
  if(m&&inLobby&&!match&&typeof m.id=='string'&&Array.isArray(m.p)&&m.p.includes(myPeer)&&!seen.has(m.id))begin({id:m.id,seed:num(m.seed,1)|0,p:m.p.filter(x=>typeof x=='string').slice(0,10)},false);
  const k='g'+p.peer;if(q.g&&tiles[q.g.k]&&gseen[k]!==q.g.n){if(k in gseen)tiles[q.g.k].rest=Date.now()+REST;gseen[k]=q.g.n}else if(!q.g)gseen[k]=0;
  const a='a'+p.peer;if(q.ask&&q.ask.to===me&&gseen[a]!==q.ask.k){gseen[a]=q.ask.k;if(!my.invites.includes(q.r)&&!match)toast(nameOf(q.r)+' wants to visit your base.',[['Let them in',()=>invite(q.r,true)],['Not now',()=>{}]])}}
 if(match)scores();else if(inLobby&&lobbyKey!==waiting().map(p=>p.peer).join())lobby()}
const gseen={};
async function connect(){const st=$('status');const slow=setTimeout(()=>{if(loaded)return;st.textContent='Still connecting. You can wait, or ';const b=el('button','try it without saving');b.onclick=()=>{offline=true;st.textContent='Practice mode: nothing is saved or shared.';drawRealms()};st.append(b)},10000);
 const off=()=>{clearTimeout(slow);if(loaded)return;offline=true;st.textContent='The shared world could not be reached. You can still try it alone.';drawRealms()};
 if(!Net.ready()){offline=true;clearTimeout(slow);st.textContent=Net.why();return drawRealms()}
 Net.use('room').then(r=>{room=r;if(!r)return;r.onPeers(onRoom,()=>{room=null;peers=[]});if(my){say({r:me,n:my.name,x:pos.x,z:pos.z,a:pos.a,w:guest?null:true});share()}}).catch(()=>{});
 try{db=await Net.use('db')}catch(e){}if(!db)return off();
 db.collection('realms').onSnapshot(s=>{if(offline)return;const p={};for(const d of s.docs){const i=+d.id.slice(1),b=d.data();if(REALMS[i]&&b?.name){stored[i]=Math.max(num(stored[i]),num(b.t));p[i]=num(players[i]?.t)>num(b.t)?players[i]:b}}for(const i in players)if(!p[i]&&others().some(q=>q.presence.r==i))p[i]=players[i];if(me>=0)p[me]=my;players=p;REALMS.forEach((_,i)=>refreshBase(i));
  if(!s.metadata.fromCache&&!loaded){loaded=true;clearTimeout(slow);st.textContent='Connected. Everyone who opens this page plays in the same world.';if(REALMS[pick]&&p[pick]?.name)$('nm').value=p[pick].name;}if(view=='start')drawRealms()},()=>{if(loaded)return toast('Lost the shared world. Reload the page to reconnect.');clearTimeout(slow);st.textContent='That family code did not work. Check it and try again.';$('codebox').hidden=false})}
{const r=ls.get('tr-realm');if(r!=null&&REALMS[+r])pick=+r}
drawRealms();
try{if(!T)throw 0;initWorld();setSeason();requestAnimationFrame(loop);$('join').onclick=()=>{Net.setCode($('code').value);location.reload()};$('code').onkeydown=e=>{if(e.key=='Enter')$('join').click()};$('code').value=Net.code();$('codebox').hidden=!Net.configured()||!!Net.code();connect()}catch(e){console.error(e);$('status').textContent='This device could not start the 3D world. Try another browser or device.'}
