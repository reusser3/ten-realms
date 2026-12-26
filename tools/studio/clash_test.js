/* Lets computer players play the weapon games many times, without a screen: node tools/studio/clash_test.js [P02] [how often]
   Per level: the average length in seconds, how often player 1 wins, how often each side wins, and the lowest, middle and highest score. */
const path = require('path').join(__dirname, '../../js/minigames/clash/'); global.Clash = require(path + 'engine.js'); for (const f of ['all', 'duel', 'team', 'one', 'solo']) require(path + f + '.js');
const only = process.argv[2], N = +process.argv[3] || 20;
console.log('games',Clash.games.length);
for(const g of Clash.games){if(only&&only!='-'&&g.no!=only)continue;const out=[];for(const L of [0,1,2]){let win=0,T=0,sc=[],err=0,tie=0,one=0;const w=[0,0,0];for(let s=1;s<=N;s++){const G=Clash.create(g,{level:L,seed:s,watch:true,role:s%2?'one':'many',realm:s%10});let i=0;try{while(!G.over&&i++<60*200){G.step(1/60);for(const p of G.players)if(!isFinite(p.x+p.z+p.y))throw Error('NaN '+G.t)}}catch(e){err++;if(err<2)console.log(g.no,L,s,e.stack.split('\n').slice(0,3).join('|'));continue}
if(!G.over){err++;console.log(g.no,'never ends',L,s);continue}T+=G.t;if(G.w!=null)w[G.w+1]++;if(G.won)win++;if(G.tie)tie++;sc.push(g.kind=='solo'?G.human.score:Math.max(...G.players.map(p=>p.score)));}
sc.sort((a,b)=>a-b);out.push(`${['E','N','H'][L]} t${(T/N).toFixed(0)} win${(win/N*100).toFixed(0)}% tie${tie} ${g.kind=='all'||g.kind=='solo'?'':'L/R '+w[1]+'/'+w[2]} sc ${sc[0]}-${sc[sc.length>>1]}-${sc[sc.length-1]}${err?' ERR'+err:''}`)}console.log(g.no,g.n.padEnd(18),out.join(' | '))}
