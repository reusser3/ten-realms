/* Plays games together on 2 to 4 pretend devices with a slow connection, and checks that everyone ends up with exactly the same game.
   node tools/studio/together_test.js [part of a name or number, or -] [how often] [1/4 for the first quarter of the list] */
const dir = require('path').join(__dirname, '../../js/minigames/'); global.Exact = require(dir + 'exact.js'); const Rewind = require(dir + 'rewind.js');
global.Versus = require(dir + 'versus/engine.js'); for (const f of ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea']) require(dir + 'versus/' + f + '.js');
global.Clash = require(dir + 'clash/engine.js'); for (const f of ['all', 'duel', 'team', 'one', 'solo']) require(dir + 'clash/' + f + '.js');
const [part, parts] = (process.argv[4] || '1/1').split('/').map(Number); const only = (process.argv[2] || '-').toLowerCase(), N = +process.argv[3] || 2; let bad = 0, all = 0;
const list = [...Versus.games.map(g => ({ g, E: Versus, n: g.vs[0] })), ...Clash.games.map(g => ({ g, E: Clash, n: Clash.create(g, {}).players.length }))].filter(q => q.n > 1 && (only == '-' || (q.g.no + ' ' + q.g.n).toLowerCase().includes(only))).filter((_, i) => i % parts == part - 1);
for (const { g, E, n } of list) {
  let worst = 0, most = 0, len = 0, over = 0; const said = new Set();
  for (let s = 1; s <= N; s++) {
    const seed = s * 7919, lots = E.lots(seed), people = Math.min(n, 2 + s % 3), order = Array.from({ length: n }, (_, i) => i), seats = [0, ...order.slice(1).sort(() => lots() - .5)].slice(0, people), o = { level: s % 3, seed, seats, realm: 2 }, dev = seats.map(me => { const G = E.create(g, { ...o, me }); return { G, T: Rewind.together(G, { seats, me }), box: [], in: {}, bot: E.create(g, { ...o, seats: [] }) }; });
    const quit = s % 2 == 0 && people > 2 ? 500 + Math.floor(lots() * 600) : 1e9; let i = 0; const cap = 60 * (g.len || 60) + 60 * 45;
    try {
      for (; i < cap && !dev.every((d, k) => k == dev.length - 1 && i > quit || d.G.over && d.T.steady > d.n0 + 5); i++) dev.forEach((d, k) => {
        if (k == dev.length - 1 && i > quit) { if (i == quit + 90) for (const e of dev) if (e !== d) e.T.leave(d.T.me, Math.min(...dev.filter(x => x !== d).map(x => x.T.known[d.T.me]))); return; }
        for (let q = 0; q < d.box.length; q++) if (d.box[q].at <= i) { const m = d.box.splice(q--, 1)[0]; d.T.hear(m.s, m.f, m.d); d.T.heard(m.s, m.a); } d.T.mend();
        if (i % 9 == k) { const a = lots() * 6.28, go = lots(); d.in = { x: go < .2 ? 0 : Math.cos(a), z: go < .2 ? 0 : Math.sin(a), a: lots() < .4, b: lots() < .2, aim: E == Clash && lots() < .5 ? a - 3.14 : null, tap: E == Versus && lots() < .2 ? { x: Math.cos(a) * 3, z: Math.sin(a) * 3, hold: false } : null }; } else d.in = { ...d.in, tap: null };
        d.T.play(d.in); if (d.G.over && d.n0 == null) d.n0 = d.T.n; if (!d.G.over) d.n0 = null;
        if (i % 6 == k % 6) { const m = d.T.tell(); for (const e of dev) if (e !== d) e.box.push({ at: i + 6 + Math.floor(lots() * 14), s: d.T.me, ...m, a: d.T.known[e.T.me] }); } });
    } catch (e) { said.add(e.stack.split('\n').slice(0, 3).join(' ')); }
    const live = dev.filter((d, k) => !(k == dev.length - 1 && i > quit)); for (const d of live) { const e = live[0]; if (Rewind.mark(d.G) != Rewind.mark(e.G) && d.T.n == e.T.n) { let why = ''; for (const p of d.G.players) { const q = e.G.players[p.i]; if (p.x != q.x || p.z != q.z || p.score != q.score) { why = ['x', 'z', 'score', 'f'].filter(k => p[k] !== q[k]).map(k => p.i + k + ' ' + p[k] + ' ' + q[k]).join(', '); break; } } said.add('different at ' + d.G.t.toFixed(1) + ' ' + why); } if (d.T.lost) said.add('lost'); if (!d.G.over) said.add('never ends'); worst = Math.max(worst, d.T.replayed / d.T.n); } len += live[0].G.t; all++;
  }
  if (said.size) bad++; if (said.size || only != '-') console.log(g.no, g.n, 'seconds', (len / N).toFixed(0), 'played again per step', worst.toFixed(1), [...said].join(' | ') || 'same everywhere');
}
console.log(list.length + ' games, ' + all + ' played, ' + bad + ' with a problem');
