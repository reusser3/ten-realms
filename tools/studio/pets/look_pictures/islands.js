/* node islands.js 0,1,2 8811 [ph-]: writes cap/<realm>-day.png and -night.png. With ph- in phone size. */
const G=require('./game');(async()=>{const s=await G.serve(G.GAME,+process.argv[3]),{b,p}=await G.open(...(process.argv[4]?[390,760,2]:[]));
await p.route('**/js/config.js',r=>r.fulfill({contentType:'text/javascript',body:'const CONFIG={databaseURL:""};'}));
const list=(process.argv[2]||'2').split(',').map(Number);
await p.goto('http://localhost:'+process.argv[3]+'/');await p.waitForFunction(()=>typeof offline!='undefined'&&offline&&!document.getElementById('load'),0,{timeout:120000});
for(const i of list){ if(i!=list[0]){await p.evaluate(()=>localStorage.clear());await p.reload();await p.waitForFunction(()=>offline&&!document.getElementById('load'),0,{timeout:120000});}
 const t=Date.now();await p.evaluate(async i=>{choose(i);$('nm').value='Ethan';await enter();close();my.credits=256;my.rk=5;my.q=99;my.met=0xffffffff|0;Object.assign(my.plots,{0:{t:'hall',l:3},1:{t:'market',l:3},2:{t:'work',l:2},3:{t:'yard',l:2}});refreshBase(me);save();document.querySelectorAll('#hud,#side,#acts,#goal,#toast,#labels,#hearts,#fps,#bjump,#brun,#beat,#call,#start').forEach(e=>e.style.visibility='hidden')},i);
 await p.addStyleTag({content:'#fps{display:none}'});await p.evaluate(()=>{try{Quest.set(false)}catch(e){console.log(e)}Day.clock=600000;Day.k=0});await p.waitForTimeout(6000);await p.screenshot({path:`cap/${process.argv[4]||''}${i}-day.png`});
 await p.evaluate(()=>{Day.clock=3300000;Day.k=1});await p.waitForTimeout(2500);await p.screenshot({path:`cap/${process.argv[4]||''}${i}-night.png`});
 console.log(i,Date.now()-t);
}
await b.close();s.close()})();
