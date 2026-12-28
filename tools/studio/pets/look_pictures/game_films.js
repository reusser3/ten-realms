/* Films the mini games while the computer plays them, for the buttons in "Choose a mini game".
     node game_films.js versus|clash <folder made by tools/studio/versus_page.py or clash_page.py> <folder for the films> <port> [part of parts, like 0/4] [only these numbers, 3,17]
   Writes <kind>-<number>.jpg for each game: 24 pictures of 640 x 400 below each other, a tenth of a second apart, and a .json with where the players are. ../pack_previews.py makes the previews of them. AT has another moment (part of the game), zoom and tilt for games that need it. */
const G = require('./game'), fs = require('fs'), path = require('path'), [, , kind, from, out, port = 8890, part = '0/1', only] = process.argv, AT = { ...Object.fromEntries([6, 7, 9, 10, 16, 18, 26, 31, 49].map(n => [n, [.4, .92]])), S11: [.4, 1], S16: [.4, .8] }; (async () => {
  const s = await G.serve(path.resolve(from), +port), { b, p } = await G.open(640, 400); fs.mkdirSync(out, { recursive: true }); await p.goto(`http://localhost:${port}/#frames`); await p.waitForFunction(k => window[k] && (window[k].ready ?? true) && typeof R != 'undefined' && R, kind, { timeout: 40000 }); const [i, n] = part.split('/').map(Number), all = await p.evaluate(k => window[k].games.map(g => String(g.no)), kind);
  for (const no of all.filter((g, j) => only ? only.split(',').includes(g) : j % n == i)) {
    try {
      const u = await p.evaluate(async ([k, no, at, zoom, tilt]) => {
        const W = window[k], X = k == 'clash' ? ClashStage : VersusStage, g = W.games.find(g => String(g.no) == no), c = document.createElement('canvas'), q = c.getContext('2d'), wait = ms => new Promise(r => setTimeout(r, ms)); c.width = 640; c.height = 9600; let t = 100, last = null;
        /* A moment where most players are still in, and nobody has won yet */
        for (const [part, seed] of [[at, 7], [at, 21], [at * .7, 7], [at * .7, 33], [at * .45, 7], [at * .3, 21], [.1, 7], [.04, 7]]) {
          W.set({ level: 1, seed }); await W.choose(g); await W.start(true); W.skip(3 + W.G.len * part); const N = W.G.players.length, inn = () => W.G.players.filter(p => !p.out).length; if (W.G.over || inn() < Math.ceil(N * .6)) continue;
          X.look.zoom = zoom; X.look.tilt = tilt; X.cut(); W.frame(t += .02, .001); if (!last) await wait(900); for (let f = 0; f < 22; f++) { W.frame(t += .1, .1); if (f % 7 == 0) await wait(20); } X.cut(); W.frame(t += .02, .001); if (W.G.over) continue;
          const box = [], v = new THREE.Vector3(), see = (o, h) => { const L = []; for (const y of [0, h]) { v.set(o.x, ARENA_Y + (o.y || 0) + y, o.z).project(cam); L.push(+((v.x + 1) / 2).toFixed(3), +((1 - v.y) / 2).toFixed(3)); } return L; };
          for (let f = 0; f < 24; f++) { W.frame(t += .1, .1); q.drawImage(R.domElement, 0, f * 400); if (f % 4 == 0) box.push({ me: see(W.G.human, .9), all: W.G.players.filter(p => !p.out && p !== W.G.human).map(p => see(p, .9)), foe: (Array.isArray(W.G.foes) ? W.G.foes : []).slice(0, 1).filter(f => Number.isFinite(f.x)).map(f => see(f, X.top?.(f) || 2)) }); }
          last = [c.toDataURL('image/jpeg', .88).split(',')[1], +W.G.t.toFixed(1), W.G.over, `${inn()}/${N}`, box]; if (!W.G.over) break;
        } return last;
      }, [kind, no, AT[no]?.[0] ?? .4, AT[no]?.[1] ?? .66, AT[no]?.[2] ?? 0]); fs.writeFileSync(path.join(out, `${kind}-${no}.jpg`), Buffer.from(u[0], 'base64')); fs.writeFileSync(path.join(out, `${kind}-${no}.json`), JSON.stringify(u[4])); console.log(no, u[1], u[2] ? 'OVER' : '', u[3], u[0].length >> 10);
    } catch (e) { console.log(no, 'failed', e.message.slice(0, 300)); }
  } await b.close(); s.close();
})().catch(e => { console.error(e); process.exit(1); });
