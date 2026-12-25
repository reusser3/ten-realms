/* Buttons, panels, gathering, building and visiting. */
let tt;function toast(m,btns){const t=$('toast');t.textContent=m;if(btns){t.append(el('br'));for(const[b,f]of btns){const x=el('button',b);x.onclick=()=>{t.hidden=true;f()};t.append(x)}}t.hidden=false;clearTimeout(tt);tt=setTimeout(()=>t.hidden=true,btns?20000:3600)}
function hud(){const h=$('hud');h.textContent='';const chip=(k,v,c)=>{const s=el('span','',c);s.append(el('b',k),String(v));h.append(s)};chip('Credits',my.credits,'cr');RES.forEach((r,i)=>chip(r,my.res[i]));if(season>=0)chip('Season',SEASONS[season].n)}
const cost=()=>Math.max(2,5-lvl('market')),gain=t=>3+lvl('work')+(t.ring==4?1:0);
const can=(c,k)=>c.every((n,i)=>my.res[i]>=n*k),costTxt=(c,k)=>c.map((n,i)=>n?n*k+' '+RES[i].toLowerCase():'').filter(Boolean).join(', ');
let a1=null,a2=null,gathers=0;$('act1').onclick=()=>a1?.();$('act2').onclick=()=>a2?.();
function acts(){let h='',t1='',t2='';a1=a2=null;let dis=false;const b=baseOf(pos.x);
 if(b>=0){a2=()=>leave(b);t2='Back to the map';if(b==me){const lx=pos.x-BX-b*200,i=PLOTS.findIndex(p=>Math.hypot(p.x-lx,p.z-pos.z)<4);if(i>=0){const q=my.plots[i];t1=q?BUILD[q.t].n+' (level '+q.l+')':'Build here';a1=()=>plotPanel(i)}else h='Walk to a circle to build on it.'}else h='You are visiting '+nameOf(b)+'.'}
 else{const t=tileAt(pos.x,pos.z);if(!t)h='';else if(t.kind=='arena'){t1='Play Hex Rush';a1=lobby;h='Win credits here.'}
  else if(t.kind=='wild'){const n=Math.ceil((t.rest-Date.now())/1000);h=LAND[t.i]+(t.ring==4?' (new land)':'');if(n>0){t1='Regrowing, '+n+'s';dis=true;a1=()=>{}}else if(my.credits<cost()){h+='. You need '+cost()+' credits. Win some at the Arena in the middle.'}else{t1='Gather '+gain(t)+' '+RES[t.i].toLowerCase()+' for '+cost()+' credits';a1=()=>gather(t)}}
  else if(t.i==me){t1='Enter your base';a1=()=>enterBase(me)}
  else if(!players[t.i]?.name)h=REALMS[t.i].n+' realm. Nobody lives here yet.';
  else if((players[t.i].invites||[]).includes(me)){t1='Visit '+nameOf(t.i);a1=()=>enterBase(t.i)}
  else{h=nameOf(t.i)+"'s base is invite only.";if(others().some(p=>p.presence.r==t.i)){t1='Ask to visit';a1=()=>{say({ask:{to:t.i,k:Date.now()}});toast('Asked '+nameOf(t.i)+' to let you in.')}}}}
 $('hint').textContent=h;$('hint').hidden=!h;$('act1').hidden=!t1;if($('act1').textContent!=t1)$('act1').textContent=t1;$('act1').disabled=dis;$('act2').hidden=!t2;$('act2').textContent=t2;$('bmap').hidden=b>=0;$('bmap').textContent=far?'Follow me':'Whole map'}
function gather(t){if(t.rest>Date.now()||my.credits<cost())return;const n=gain(t);my.credits-=cost();my.res[t.i]+=n;t.rest=Date.now()+REST;say({g:{k:t.id,n:++gathers}});save();toast('+'+n+' '+RES[t.i].toLowerCase());acts()}
function jump(x,z){pos.x=x;pos.z=z;target.on=false;pos.a=x>500?Math.PI:0;say({x,z,a:pos.a})}
function enterBase(b){far=false;jump(BX+b*200,BR-6.5);acts()}
function leave(b){const t=tiles.find(t=>t.kind=='home'&&t.i==b);jump(t.x,t.z);acts()}
function panel(title,fill,foot=[]){const p=$('panel');p.textContent='';p.append(el('h2',title));fill(p);const f=el('div','','foot');for(const[t,fn,c]of foot){const b=el('button',t,c);b.onclick=fn;f.append(b)}const x=el('button','Close');x.onclick=close;f.append(x);p.append(f);p.hidden=false;p.scrollTop=0;view='panel';target.on=false;$('acts').hidden=true}
function close(){$('panel').hidden=true;view='play';$('acts').hidden=false;inLobby=false;lobbyKey='';say({lobby:null});acts()}
function item(p,t,d,b,f,off,go){const i=el('div','','item'),l=el('div');l.append(el('div',t),el('p',d));i.append(l);if(b){const x=el('button',b,go?'go':'');x.disabled=!!off;x.onclick=f;i.append(x)}p.append(i)}
function plotPanel(i){const q=my.plots[i];const pay=(c,k)=>c.forEach((n,j)=>my.res[j]-=n*k),done=()=>{save();refreshBase(me);close()};
 if(!q)return panel('Build',p=>{for(const t in BUILD){const b=BUILD[t];item(p,b.n,b.d+'. Costs '+costTxt(b.c,1)+'.','Build',()=>{if(!can(b.c,1))return;pay(b.c,1);my.plots[i]={t,l:1};done()},!can(b.c,1),1)}});
 const b=BUILD[q.t],k=q.l+1;panel(b.n,p=>{if(q.l<3)item(p,'Upgrade to level '+k,b.d+'. Costs '+costTxt(b.c,k)+'.','Upgrade',()=>{if(!can(b.c,k))return;pay(b.c,k);q.l=k;done()},!can(b.c,k),1);else item(p,'Level 3',b.d+'. This is the top level.');
  item(p,'Take it down','You get back what level 1 cost and the plot is free again.','Take down',()=>{b.c.forEach((n,j)=>my.res[j]+=n);delete my.plots[i];done()})})}
function family(){panel('Family',p=>{const on=others().map(o=>o.presence.r),list=REALMS.map((_,i)=>i).filter(i=>i==me||players[i]?.name).sort((a,b)=>rank(b==me?my:players[b])-rank(a==me?my:players[a]));
 for(const i of list){const q=i==me?my:players[i],inv=my.invites.includes(i);item(p,nameOf(i)+(i==me?' (you)':on.includes(i)?' (playing now)':''),REALMS[i].n+'. Rank '+rank(q)+', wins '+num(q.wins)+', best Hex Rush '+num(q.best)+'.',i==me?'':inv?'Remove invite':'Invite to base',()=>{invite(i,!inv);family()})}
 if(list.length<2)item(p,'Nobody else has joined yet','Open this page on a second device and pick a different realm.')},[['Switch realm',()=>{save();rememberRealm('');setTimeout(()=>location.reload(),400)}]])}
function invite(i,yes){my.invites=my.invites.filter(x=>x!=i);if(yes)my.invites.push(i);save()}
function help(){panel('How to play',p=>{const o=el('ol');for(const t of['Tap or hold the ground to walk. On a computer, W A S D works too. Pinch or scroll to zoom.','Go to the Arena in the middle and play Hex Rush to win credits. Play together for the best pay, or alone against saved scores.','Walk to a forest, quarry, farm or crystal field and spend credits to gather. The land then rests for 15 seconds, so get there first.','Enter your base, stand on a circle and build. Buildings make everything else better.','When the family has '+GROW+' building levels in total, new land rises around the island.','Bases are invite only. Use Family to invite someone in.'])o.append(el('li',t));p.append(o)})}
$('bmap').onclick=()=>{far=!far;acts()};$('bfam').onclick=()=>{$('panel').hidden?family():close()};$('bhelp').onclick=()=>{$('panel').hidden?help():close()};
