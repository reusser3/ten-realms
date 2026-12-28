/* Mini game: Hex Rush. Copy its shape for new mini games. */
let inLobby=false,lobbyKey='',match=null,seen=new Set();const LEN=30000;
/* inLobby is the id of the game you are waiting for. Others see it as `lobby`. */
const waiting=(id=inLobby)=>others().filter(p=>id&&p.presence.lobby===id);
Games.add({id:'hexrush',n:'Hex Rush',kind:'all',d:'Tap the gems, leave the mines. Same board for everyone, 30 seconds.',stage:'comb',open:()=>lobby()});
function lobby(){inLobby='hexrush';Colosseum.stage('comb');say({lobby:'hexrush'});const w=waiting(),f=Math.max(0,...Object.entries(players).filter(([i])=>i!=me).map(([,p])=>num(p?.best)));const bonus=lvl('yard')*3;lobbyKey=w.map(p=>p.peer).join();
 panel('Hex Rush',p=>{item(p,'Same board, 30 seconds','Everyone gets the exact same gems in the same order, so it is all skill. Faster taps score more. Mines cost 10.');
 item(p,w.length?'Here now: '+w.map(x=>nameOf(x.presence.r)).join(', '):'Waiting for others to come to the Arena',`Winner gets ${30+bonus} credits, everyone else gets ${15+bonus}.`,'Play together',()=>begin({id:Math.random().toString(36).slice(2,10),seed:Math.random()*1e9|0,p:[myPeer,...waiting().map(x=>x.peer)]},true),!w.length||!myPeer,1);
 item(p,'Play alone',`${8+bonus} credits, plus 8 if you beat your best (${my.best}), plus 8 if you beat the family's best (${f}).`,'Play alone',()=>begin({id:'solo'+Date.now(),seed:Math.random()*1e9|0,p:[]},false))},[],['game','hexrush'])}
function schedule(seed){const f=rng(seed),o=[],busy={};let t=0;while(t<LEN-900){const k=t/LEN,h=1500-650*k;let c,n=0;do c=Math.floor(f()*19);while(busy[c]>t&&n++<40);busy[c]=t+h+150;o.push({t,c,h,bad:f()<.22,id:o.length});t+=820-430*k}return o}
const CELLS=[];for(let q=-2;q<3;q++)for(let r=-2;r<3;r++)if(Math.abs(q+r)<3)CELLS.push({x:50*Math.sqrt(3)*(q+r/2),y:75*r});
const NS='http://www.w3.org/2000/svg',sv=(n,a)=>{const e=document.createElementNS(NS,n);for(const k in a)e.setAttribute(k,a[k]);return e};
const poly=(n,r,r2,o=0)=>[...Array(n)].map((_,i)=>{const a=i/n*TAU+o,q=i%2&&r2?r2:r;return(Math.sin(a)*q).toFixed(1)+','+(-Math.cos(a)*q).toFixed(1)}).join(' ');
function begin(m,host){if(match||Games.live())return;seen.add(m.id);match={...m,score:0,on:{},ev:schedule(m.seed),i:0,start:performance.now()+3000,end:false};$('panel').hidden=true;inLobby=false;view='rush';$('rush').hidden=false;
 const p={lobby:null,m:m.id,s:0,d:false};if(host)p.match=m;say(p);const s=$('rsvg');s.textContent='';match.cells=CELLS.map((c,i)=>{const g=sv('g',{transform:`translate(${c.x} ${c.y})`});g.append(sv('polygon',{points:poly(6,47),class:'cell'}));g.addEventListener('pointerdown',e=>{e.preventDefault();hit(i)});s.append(g);return g});scores();requestAnimationFrame(rushLoop)}
function hit(c){const o=match?.on[c];if(!o||match.end)return;const k=1-(performance.now()-match.start-o.t)/o.h;match.score=Math.max(0,match.score+(o.bad?-10:10+Math.round(Math.max(0,k)*10)));o.e.remove();delete match.on[c];const p=match.cells[c].firstChild;p.style.fill=o.bad?'#e8432a':'#3fd6c5';setTimeout(()=>p.style.fill='',140);say({s:match.score});scores()}
const rivals=()=>match.p.filter(x=>x!=myPeer).map(id=>({id,o:peers.find(p=>p.peer==id)}));
function scores(){const b=$('rscores');b.textContent='';b.append(el('span','You '+match.score,'me'));for(const{o}of rivals())if(o)b.append(el('span',nameOf(o.presence.r)+' '+(o.presence.m==match.id?num(o.presence.s):0)));if(!match.p.length)b.append(el('span','Your best '+my.best))}
function rushLoop(){if(!match)return;const n=performance.now()-match.start;if(n<0)$('rcount').textContent='Starts in '+Math.ceil(-n/1000);else if(n<LEN){$('rcount').textContent=Math.ceil((LEN-n)/1000)+' seconds';
  while(match.i<match.ev.length&&match.ev[match.i].t<=n){const o={...match.ev[match.i++]};o.e=sv('g',{});if(o.bad)o.e.append(sv('polygon',{points:poly(16,34,20),fill:'#ff6a4d'}),sv('circle',{r:9,fill:'#083e52'}));else o.e.append(sv('polygon',{points:poly(6,32),fill:'#ffc83d'}),sv('polygon',{points:poly(6,18),fill:'#fff3c4'}));match.on[o.c]?.e.remove();match.on[o.c]=o;match.cells[o.c].append(o.e)}
  for(const c in match.on){const o=match.on[c],k=(n-o.t)/o.h;if(k>=1){o.e.remove();delete match.on[c]}else o.e.setAttribute('transform',`scale(${(1.05-.5*k).toFixed(3)})`)}}
 else{if(!match.end){match.end=true;for(const c in match.on)match.on[c].e.remove();match.on={};$('rcount').textContent='Time!';say({s:match.score,d:match.id})}
  const wait=rivals().filter(({o})=>o&&o.presence.m==match.id&&o.presence.d!=match.id);if(!wait.length&&n>LEN+700||n>LEN+8000)return finish();$('rcount').textContent=wait.length?'Waiting for the other scores':'Time!'}
 requestAnimationFrame(rushLoop)}
/* Leaving early pays nothing. Others do not wait for you */
$('rquit').onclick=()=>{if(!match)return;say({match:null,m:null,s:0,d:match.id});match=null;$('rush').hidden=true;Games.choosing=true;close()};
function finish(){const m=match,rv=rivals().filter(({o})=>o&&o.presence.m==m.id).map(({o})=>({n:nameOf(o.presence.r),s:num(o.presence.s)})),bonus=lvl('yard')*3;let pay,title;
 const fam=Math.max(0,...Object.entries(players).filter(([i])=>i!=me).map(([,p])=>num(p?.best)));
 if(rv.length){const win=rv.every(r=>m.score>=r.s);pay=(win?30:15)+bonus;title=win?(rv.some(r=>r.s==m.score)?'A tie for first!':'You win!'):'Good try!';if(win)my.wins++}else{pay=8+bonus;title='Nice run';if(m.score>my.best){pay+=8;title='New personal best!'}if(m.score>fam&&fam){pay+=8;title='You beat the family best!'}}
 if(title!='Good try!'&&title!='Nice run')Crowd.win(me);my.games++;if(rv.length>1)Daily.did('three');Ranks.add('game',m.score?rv.length&&rv.every(r=>m.score>=r.s)?50:25:0);my.best=Math.max(my.best,m.score);my.credits+=pay;match=null;say({match:null});$('rush').hidden=true;save();
 panel(title,p=>{[{n:'You',s:m.score},...rv].sort((a,b)=>b.s-a.s).forEach(r=>item(p,r.n,r.s+' points'));item(p,'+'+pay+' credits','You now have '+my.credits+'. Spend them on land to gather resources.')},[['Play again',()=>lobby(),'go'],['Other games',()=>Games.open()]],['result','hexrush'])}
