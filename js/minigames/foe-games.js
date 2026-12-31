/* Mini games against a henchman, played on the stage of the Arena: Puffbell Panic, Root Stomp and Whack-a-Truffle.
   Everyone plays at the same moment. Each device runs the same henchman with the same plan (Henchmen.plan and the seed of the match),
   timed with the shared clock, so the challenge is the same for everyone and nobody races for the same thing. Only places and scores are shared.
   The one who starts sends `match` = {g: game, id, seed, l: level, at: when it begins, p: players}. Others answer with `m` (match), `s` (score) and `d` (done).
   S scales the henchman's waves to the stage, B the henchman.
   To add a game: a new entry in GAMES, and what it does in `begins`, `touch` and `score`. */
const FoeGames = (() => {
  const LEN = 45, INTRO = 5, BEAN = 1.2, FLOOR = ARENA_Y, PI = Math.PI, LANE = TAU / 12, HEX = .42, W = HEX * Math.sqrt(3), OUT = 6.3;
  const wrapA = a => Math.atan2(Math.sin(a), Math.cos(a)), C = c => Kit.col(c), mod = v => (v % 12 + 12) % 12;
  /* Whack-a-Truffle: one hole in the middle and six around it, each on a tile of the stage */
  const HOLES = [[0, 0], [5, 0], [0, 5], [-5, 5], [-5, 0], [0, -5], [5, -5]].map(([i, j]) => ({ x: W * (i + j / 2), z: HEX * 1.5 * j }));
  const burrow = p => HOLES.some(h => Math.hypot(p.x - h.x, p.z - h.z) < .8) ? [-1.15, '#24140c'] : [0, p.r < .16 ? '#7da33f' : p.r < .55 ? '#5d4326' : '#4c371f'];
  const secs = s => (s / 10).toFixed(1) + ' s';
  const GAMES = {
    puffbell: { n: 'Puffbell Panic together', stage: 'comb', S: .8, B: .74, v: 3.7, tip: 'Rings of spores come out of Puffbell. Run to the green gap in each ring. Stay clean longest.', d: 'Puffbell lets go of rings of spores. Run to the green gap, and stay clean longest.', show: s => 'clean ' + secs(s), won: s => s >= 320, goal: 'Stay clean for 32 of the 45 seconds to beat her.' },
    snapbud: { n: 'Root Stomp together', stage: 'temple', S: .8, B: .74, v: 3, jump: 1, tip: 'Every stomp sends a wave across the floor. Jump over it! Three hits and you are out.', d: 'Snapbud stomps, and a wave crosses the floor. Jump over it. Three hits and you are out.', show: s => s >= 1000 ? '●'.repeat(Math.min(3, Math.floor(s / 1000))) + ' ' + secs(s % 1000) : 'out, ' + secs(s), won: s => s >= 1450, goal: 'Last the full 45 seconds to beat him.' },
    tunneler: { n: 'Whack-a-Truffle together', stage: burrow, S: .58, B: .42, v: 4.1, bonk: 1, tip: 'Run to the shaking hole and bonk the mole before he ducks. When he comes all the way out he counts double. Leave the baby mushrooms alone!', d: 'Bonk the mole before he ducks to win your truffles back. Leave the baby mushrooms alone.', show: s => s + (s == 1 ? ' truffle' : ' truffles'), won: (s, k) => s > k, goal: 'Win back more truffles than he keeps to beat him.' } };
  const CUE = { stomp: 'Jump!', double: 'Jump, jump!', stun: 'Staggered. Catch your breath', puff: 'Run to the green gap!', lash: 'Leave the red lane!', pop: 'Bonk him!', surge: 'All the way out! Counts double', fake: 'Only a rumble. Wait' };
  const PAY = [4, 8, 14], NAMES = ['Easy', 'Normal', 'Hard'];
  let g = null, h = null, level = 1, plan = [], at = 0, events = [], kept = 0, T0 = 0, cue = 0, built = null, now = null;
  const me0 = { x: 0, z: 0, a: 0, r: 3, y: 0, f: 0, jump: -1, stun: 0, dirty: 0, clean: 0, hearts: 3, out: 0, score: 0, swing: -1, hits: 0 }, p = { ...me0 };
  const load = id => Henchmen.load('mushroom', id);
  const best = (id, l) => num(my.mg?.[id]?.[l]);

  /* ---------- Choosing and waiting ---------- */
  for (const id in GAMES) Games.add({ id, n: GAMES[id].n, kind: 'npc', d: GAMES[id].d, stage: GAMES[id].stage, open: () => lobbyFor(id) });
  function lobbyFor(id) {
    const G = GAMES[id]; inLobby = id; load(id).catch(() => toast('This game did not load. Check the connection and try again.')); Colosseum.stage(G.stage); say({ lobby: id }); const w = waiting(), bonus = lvl('yard') * 3; lobbyKey = w.map(p => p.peer).join(); const b = best(id, level);
    panel(G.n, q => {
      q.append(el('p', G.tip)); chips(q, 'How hard', NAMES, i => i == level, i => { level = i; lobbyFor(id); }); q.append(el('p', G.goal + (b ? ' Your best: ' + G.show(b) + '.' : '')));
      item(q, w.length ? 'Here now: ' + w.map(x => nameOf(x.presence.r)).join(', ') : 'Waiting for others to come to the Arena', 'Everyone faces the same attacks. The best one gets ' + (30 + bonus) + ' credits, the others ' + (15 + bonus) + '. Everyone who beats the henchman gets ' + PAY[level] + ' more.', 'Play together', () => launch(id, waiting().map(x => x.peer)), !w.length || !myPeer, 1);
      item(q, 'Play alone', (8 + bonus) + ' credits, plus ' + PAY[level] + ' if you beat the henchman, plus 4 for a new best.', 'Play alone', () => launch(id, []));
    }, [], ['game', id]);
  }
  const launch = (id, others0) => begin({ g: id, id: Math.random().toString(36).slice(2, 10), seed: Math.random() * 1e9 | 0, l: level, at: Net.now() + INTRO * 1000, p: others0.length ? [myPeer, ...others0] : [] }, others0.length > 0);

  /* ---------- One game ---------- */
  function begin(m, host) {
    if (g || match || !GAMES[m.g]) return; seen.add(m.id); const G = GAMES[m.g], t = Net.now(); g = { ...m, G, l: Math.max(0, Math.min(2, m.l | 0)), at: m.at > t - 2500 && m.at < t + 9000 ? m.at : t + INTRO * 1000, end: false }; level = g.l;
    $('panel').hidden = true; inLobby = false; lobbyKey = ''; Games.choosing = false; view = 'game'; target.on = false; hop.on = hop.up = false; $('goal').hidden = $('side').hidden = $('brun').hidden = true; $('acts').hidden = false; $('hint').hidden = $('act2').hidden = true; $('act1').hidden = !(G.bonk || G.jump) || thumbs; $('act1').textContent = G.bonk ? 'Bonk!' : 'Jump'; $('act1').disabled = false; a1 = jump; a2 = null; $('bjump').hidden = !((G.jump || G.bonk) && thumbs); $('bjump').textContent = G.bonk ? 'Bonk!' : 'Jump'; document.body.classList.add('foe'); $('mg').hidden = false; $('mgsay').hidden = true;
    const s = { lobby: null, m: m.id, s: 0, d: false }; if (host) s.match = m; say(s); Colosseum.stage(G.stage); if (!built) build();
    const order = [...(m.p.length ? m.p : [myPeer])].sort(), k = Math.max(0, order.indexOf(myPeer)), a = -PI / 2 + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * .42; Object.assign(p, me0); if (m.g == 'tunneler') { const b = -PI / 2 + (k * PI / 3) % TAU; set(Math.cos(b) * (2.1 + .25 * (k > 5)), -Math.sin(b) * 2.1); } else set(Math.cos(a) * 3.1, -Math.sin(a) * 3.1); p.f = Math.atan2(-p.x, -p.z);
    T0 = (Net.now() - g.at) / 1000; plan = []; at = 0; events = []; kept = 0; now = null; babies.forEach(b => { b.from = b.to = -9; b.hit = 0; }); truffles.forEach(q => q.t = 9); cam0.on = false; told0 = ''; setCue(''); Help.set('game', () => ({ t: G.n.replace(' together', ''), k: [thumbs ? ['Left thumb', 'Walk'] : ['W A S D', 'Walk'], (G.jump || G.bonk) && [thumbs ? G.bonk ? 'Bonk!' : 'Jump' : 'Space', G.bonk ? 'Bonk the hole next to you' : 'Jump over the wave']], p: [G.tip, G.goal] })); hudNow(true);
    const mine0 = g; load(g.g).then(() => { if (g !== mine0) return; plan = Henchmen.plan(g.g, g.l, num(g.seed, 1) | 0); h = Henchmen.make(g.g); h.g.scale.setScalar(G.B); flat(h.g); scene.add(h.g); h.g.visible = false; h.g.position.set(0, FLOOR + (G.bonk ? 0 : .03), 0); }).catch(() => { if (g === mine0) { stop(); toast('This game did not load. Check the connection and try again.'); } });
  }
  function set(x, z) { p.x = x; p.z = z; p.r = Math.hypot(x, z); p.a = Math.atan2(-z, x); }
  function setCue(t, c, d) { const e = $('mgcue'); e.textContent = t; e.className = c || ''; e.hidden = !t; cue = d || 1.5; }
  const line = k => { const t = h?.say(k); if (t) { $('mgsay').textContent = t; $('mgsay').hidden = false; talkT = 3; } }; let talkT = 0;
  const score = () => g.g == 'puffbell' ? Math.floor(p.clean * 10) : g.g == 'snapbud' ? (p.hearts > 0 ? Math.min(450, Math.max(0, Math.floor(T0 * 10))) + p.hearts * 1000 : Math.floor(p.out * 10)) : p.score;
  /* The henchman begins a move */
  function begins(m) {
    const S = g.G.S, wave = () => events.push(g.g == 'puffbell' ? { k: m.lane != null ? 'hic' : 'ring', t: T0, r: .45 * S, v: (m.speed || 3.4) * S, gap: m.gap, wide: m.wide, lane: m.lane } : { k: 'wave', t: T0, r: .5 * S, v: m.speed * S });
    if (g.g == 'tunneler') {
      const q = HOLES[m.hole], hide = () => { h.play('hidden'); h.g.visible = false; }; m.done = false; m.up = m.t + m.d * (m.act == 'pop' ? .2 : m.act == 'surge' ? .13 : .3); m.down = m.t + m.d * .84;
      h.g.position.set(q.x, FLOOR, q.z); h.g.visible = true; h.play(m.act, { d: m.d, end: () => { if (!m.done && m.worth) kept += m.worth; hide(); } }); now = m; for (const b of m.baby || []) Object.assign(babies[b], { from: m.t + .1, to: m.t + m.d, hit: 0 });
    } else { h.play(m.act, { hit: wave }); const tm = h.time(m.act); if (m.act == 'puff') events.push({ k: 'gap', t: T0, to: T0 + tm.hits[0] + 3.2 / ((m.speed || 3.4) * S), gap: m.gap, wide: m.wide }); if (m.act == 'lash') events.push({ k: 'lane', t: T0, to: T0 + 1.1, lane: m.lane }); }
    if (CUE[m.act]) setCue(CUE[m.act], /stun|fake/.test(m.act) ? 'safe' : '', m.d || 1.4); if (m.act == 'threat') line('threat');
  }
  function hurt() { if (p.stun > 0 || p.out) return; p.stun = .7; p.hits++; if (g.g == 'puffbell') p.dirty = 2.5; else if (--p.hearts <= 0) { p.out = Math.max(.1, T0); setCue('You are out. Watch the others', 'plain', 3); } $('dread').classList.remove('hit'); void $('dread').offsetWidth; $('dread').classList.add('hit'); }
  /* Waves and rings move outward and touch whoever they pass */
  function touch(e, r0) { if (!(p.r > r0 && p.r <= e.r)) return; if (e.k == 'wave') { if (p.y < .16) hurt(); return; } const u = mod(p.a / LANE - (e.k == 'hic' ? e.lane : e.gap)); if (e.k == 'hic' ? u < 1 : u > e.wide) hurt(); }
  function jump() { if (g?.G.bonk) return bonk(); if (!g?.G.jump || p.jump >= 0 || p.out || p.stun > .35) return; p.jump = 0; say({ j: ++jumps % 1000 }); }
  function bonk() { if (!g?.G.bonk || p.swing >= 0 || p.stun > .2) return; const o = HOLES.map((q, i) => ({ i, d: Math.hypot(q.x - p.x, q.z - p.z) })).sort((a, b) => a.d - b.d)[0]; p.swing = 0; p.struck = false; p.aim = o.d < 1.95 ? o.i : -1; say({ mb: ++swings % 1000 }); }
  let swings = 0; function strike() {
    if (p.aim < 0) return; const m = now, b = babies[p.aim]; if (m && !m.done && m.worth && m.hole == p.aim && T0 >= m.up - .05 && T0 <= m.down + .12) { m.done = true; p.score += m.worth; Crowd.cheer(.3, me); h.play('bonk', { d: Math.max(.45, Math.min(1.3, plan[at] ? plan[at].t - T0 - .03 : 1.3)), end: () => { h.g.visible = false; h.play('hidden'); } }); if (talkT <= 0) line('hurt'); for (let k = 0; k < m.worth; k++) { const f = truffles.find(f => f.t > 1 && !f.new) || truffles[k]; f.t = -.12 * k; f.new = true; f.a = HOLES[m.hole]; } truffles.forEach(f => f.new = false); }
    else if (!b.hit && T0 > b.from && T0 < b.to) { b.hit = T0; p.score = Math.max(0, p.score - 1); p.stun = .7; setCue('Oops! That was a baby', '', 1.2); }
  }
  function step(dt) {
    T0 += dt; const live = T0 >= 0 && T0 < LEN && !g.end; if (!h) return;
    if (!g.here && T0 > -2.5) { g.here = true; h.g.visible = true; h.play('enter', { end: () => { if (g?.G.bonk) h.play('fake', { d: .4, end: () => { h.g.visible = false; h.play('hidden'); } }); } }); line('enter'); }
    while (live && at < plan.length && plan[at].t <= T0) begins(plan[at++]);
    if (p.jump >= 0 && (p.jump += dt / .54) >= 1) p.jump = -1; p.y = p.swing >= 0 ? .55 * Math.sin(Math.min(1, p.swing) * PI) : p.jump >= 0 ? 3 * p.jump * (1 - p.jump) : 0;
    h.tick(dt); for (const e of events) if (e.v) { const r0 = e.r; e.r += e.v * dt; if (live) touch(e, r0); } events = events.filter(e => e.v ? e.r < 6.9 : T0 < e.to);
    p.stun = Math.max(0, p.stun - dt); if (live && p.dirty <= 0) p.clean += dt; p.dirty = Math.max(0, p.dirty - dt); 
    if (p.swing >= 0) { p.swing += dt / .42; if (p.swing > .5 && !p.struck) { p.struck = true; if (live) strike(); } if (p.swing >= 1) p.swing = -1; }
    const k = steer(), n = Math.hypot(k.x, k.z), on = n > .12 && !p.out && p.stun < .35 && !g.end && T0 > -INTRO + 1.2; p.go = on; if (on) { const v = g.G.v * Math.min(1, n) * dt; let x = p.x + k.x / n * v, z = p.z + k.z / n * v; p.f += wrapA(Math.atan2(k.x, k.z) - p.f) * Math.min(1, dt * 14);
      const keep = (ox, oz, R) => { const d = Math.hypot(x - ox, z - oz); if (d < R && d > 0) { x = ox + (x - ox) / d * R; z = oz + (z - oz) / d * R; } }; if (g.G.bonk) HOLES.forEach(o => keep(o.x, o.z, 1.3)); else keep(0, 0, 1.55); const d = Math.hypot(x, z); if (d > OUT) { x *= OUT / d; z *= OUT / d; } set(x, z); }
    if (p.swing >= 0 && p.aim >= 0) p.f += wrapA(Math.atan2(HOLES[p.aim].x - p.x, HOLES[p.aim].z - p.z) - p.f) * Math.min(1, dt * 18); else if (!on && !g.G.bonk) p.f += wrapA(Math.atan2(-p.x, -p.z) - p.f) * Math.min(1, dt * 5);
    if (!g.end && (T0 >= LEN || p.out && T0 > p.out + 2 && !rivals0().some(q => q.presence.d !== g.id && num(q.presence.s) >= 1000))) over();
  }
  const rivals0 = () => g.p.filter(x => x != myPeer).map(id => peers.find(q => q.peer == id)).filter(q => q && q.presence.m === g.id);
  function over() { g.end = true; g.t1 = Net.now(); g.won = g.G.won(score(), kept); if (g.won) Crowd.win(me); events = []; now = null; if (g.G.bonk) h.g.position.set(0, FLOOR, 0); h.g.visible = true; h.play(g.won ? 'lose' : 'win'); line(g.won ? 'lose' : 'win'); setCue(g.won ? 'You beat ' + h.cast.n + '!' : h.cast.n + ' wins', 'plain', 9); say({ s: score(), d: g.id }); }
  function finish() {
    const s = score(), rv = rivals0().map(q => ({ n: nameOf(q.presence.r), s: num(q.presence.s) })), G = g.G, id = g.g, bonus = lvl('yard') * 3, was = best(id, g.l), foe = h.cast.n; let pay, title = g.won ? 'You beat ' + foe + '!' : foe + ' was too strong'; if (rv.length) { const win = s > 0 && rv.every(r => s >= r.s); pay = (win ? 30 : 15) + bonus; if (win) my.wins++; title = win ? (rv.some(r => r.s == s) ? 'A tie for first!' : 'You win!') : 'Good try!'; } else pay = 8 + bonus; if (g.won) pay += PAY[g.l]; if (s > was) { if (!rv.length && was) pay += 4; my.mg = { ...my.mg, [id]: [0, 1, 2].map(i => i == g.l ? s : best(id, i)) }; } const keptNow = kept; my.games++; if (rv.length > 1) Daily.did('three'); my.credits += pay; const G0won = g.won, G0l = g.l, beat0 = g.won || rv.length && s > 0 && rv.every(r => s >= r.s); stop(); save(); Ranks.add('game', beat0 ? 50 : s > 0 ? 25 : 0); if (G0won && G0l == 2) Monument.trophy(1);
    panel(title, q => { [{ n: 'You', s }, ...rv].sort((a, b) => b.s - a.s).forEach(r => item(q, r.n, G.show(r.s))); if (G.bonk) item(q, foe, 'kept ' + keptNow); if (s > was) item(q, 'New best on ' + NAMES[level].toLowerCase(), G.show(s)); item(q, '+' + pay + ' credits', 'You now have ' + my.credits.toLocaleString('en-US') + '.'); }, [['Play again', () => lobbyFor(id), 'go'], ['Other games', () => Games.open()]], ['result', id]); Games.choosing = true; /* closing puts the floor back */
  }
  /* Puts everything back the way it was before the game */
  function stop() { if (h) { h.free(); h = null; } g = null; events = []; $('mg').hidden = $('mgsay').hidden = true; $('bjump').textContent = 'Jump'; document.body.classList.remove('foe'); for (const o of [glow, spores, ...rims, shade0, ...babies.map(b => b.g), ...truffles.map(t => t.o)]) o.visible = false; if (figs.me) figs.me.g.rotation.z = 0; for (const k in masks) { scene.remove(masks[k].g); masks[k].m.parent?.remove(masks[k].m); delete masks[k]; } view = 'play'; $('side').hidden = false; $('act1').hidden = $('bjump').hidden = true; hop.on = hop.up = false; hop.y = FLOOR; Colosseum.stage('temple'); eye.yaw = cam0.yaw; eye.pitch = .3; say({ match: null, mb: null }); tell(); acts(); }
  function quit() { if (!g) return; say({ d: g.id, s: 0, m: null }); stop(); }
  function frame(dt) {
    if (view != 'game') return stop(); /* something else took over */ const want = (Net.now() - g.at) / 1000; let k = 0; /* catches up when the game was in the background */ while (T0 < want - 1e-3 && k++ < 90 && g) step(Math.min(want - T0 > 2 ? .1 : .034, want - T0)); if (!g) return;
    if ((cue -= dt) <= 0) $('mgcue').hidden = true; if ((talkT -= dt) <= 0) $('mgsay').hidden = true; hudNow();
    pos.x = p.x; pos.z = p.z; pos.a = p.f; pos.moving = !!p.go; pos.gait = 1; hop.y = FLOOR + Math.max(0, stageLift(p.x, p.z)) + p.y; hop.on = p.y > .05; tell();
    if (g.end) { const w = rivals0().filter(q => q.presence.d !== g.id); if (Net.now() - g.t1 > 3200 && (!w.length || Net.now() - g.t1 > 9000)) finish(); else if (w.length && Net.now() - g.t1 > 3200) setCue('Waiting for the other scores', 'plain', 1); }
  }
  let sentS = -1, told0 = '', sentT = 0; function hudNow(first) {
    const s = score(), t = T0 < 0 ? 'Starts in ' + Math.ceil(-T0) : g.end ? 'Time!' : Math.max(0, Math.ceil(LEN - T0)) + ' s', list = [[t, ''], ['You: ' + g.G.show(s) + (g.G.bonk ? ', mole ' + kept : ''), 'me'], ...rivals0().map(q => [nameOf(q.presence.r) + ': ' + g.G.show(Math.max(0, num(q.presence.s))), ''])], key = JSON.stringify(list); if (key != told0) { told0 = key; const b = $('mgtop'); b.textContent = ''; for (const [x, c] of list) b.append(el('span', x, c)); }
    if (g.p.length && !g.end && (first || s != sentS && last - sentT > .5)) { sentS = s; sentT = last; say({ s }); }
  }

  /* ---------- Drawing ---------- */
  let glow, spores, shade0; const babies = [], rims = [], truffles = [], floor = [], masks = {};
  const M = T && new T.Matrix4(), P = T && new T.Vector3(), Q = T && new T.Quaternion(), S3 = T && new T.Vector3(), col = T && new T.Color(); let GAP, PUR, RED, SUN;
  function build() {
    built = true; GAP = C('#3fe07a'); PUR = C('#8a4dff'); RED = C('#ff3a22'); SUN = C('#ffb52e'); shade0 = blob(2.4, 2.4);
    for (let i = -11; i <= 11; i++) for (let j = -11; j <= 11; j++) { const x = W * (i + j / 2), z = HEX * 1.5 * j, r = Math.hypot(x, z); if (r < 7) floor.push({ x, z, r, a: Math.atan2(-z, x) }); }
    glow = new T.InstancedMesh(new T.CylinderGeometry(.385, .385, .5, 6).translate(0, -.25, 0), new T.MeshStandardMaterial({ roughness: .5 }), floor.length); glow.material.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*.4;'); }; glow.frustumCulled = false; scene.add(glow); floor.forEach((_, i) => glow.setColorAt(i, new T.Color()));
    spores = new T.InstancedMesh(new T.SphereGeometry(.13, 10, 8), new T.MeshStandardMaterial({ color: C('#b78cff'), emissive: C('#7a45e8'), emissiveIntensity: .7, roughness: .5 }), 400); spores.frustumCulled = false; scene.add(spores);
    const m = (q, c, x, y, z, o0) => { const o = new T.Mesh(q, new T.MeshStandardMaterial({ color: C(c), roughness: .7 })); o.position.set(x, y, z); o0.add(o); return o; };
    HOLES.forEach((q, i) => {
      const rim = new T.Group(), prof = [[.72, -.55], [.76, .06], [.88, .17], [1.05, .13], [1.24, 0]].map(v => new T.Vector2(...v)); m(new T.LatheGeometry(prof, 36), '#7a4a2c', 0, 0, 0, rim).material.side = T.DoubleSide; for (let k = 0; k < 9; k++) { const a = k * .7 + i; m(new T.IcosahedronGeometry(.07 + .03 * (k % 3), 0), k % 2 ? '#8f5a36' : '#5f3821', Math.cos(a) * 1.1, .1, Math.sin(a) * 1.1, rim); } rim.position.set(q.x, FLOOR, q.z); rim.visible = false; scene.add(rim); rims.push(rim);
      const b = new T.Group(); m(new T.CylinderGeometry(.2, .26, .5, 16), '#fbeccb', 0, .25, 0, b); m(new T.SphereGeometry(.42, 20, 10, 0, TAU, 0, PI / 2), '#e7443d', 0, .45, 0, b).scale.y = .8; for (let k = 0; k < 5; k++) { const a = k * 1.26 + .4; m(new T.SphereGeometry(.08, 8, 6), '#fff6e2', Math.cos(a) * .27, .7, Math.sin(a) * .27, b).scale.y = .5; } for (const s of [-1, 1]) m(new T.SphereGeometry(.04, 8, 6), '#17120f', s * .09, .3, .22, b).scale.y = 1.4; b.position.set(q.x, FLOOR - 1.5, q.z); b.visible = false; scene.add(b); babies.push({ g: b, from: -9, to: -9, hit: 0 });
    });
    for (let i = 0; i < 6; i++) { const o = new T.Mesh(new T.IcosahedronGeometry(.17, 1), new T.MeshStandardMaterial({ color: C('#4a2d1c'), roughness: .9 })); o.visible = false; scene.add(o); truffles.push({ o, t: 9 }); }
  }
  function drawStage(t) {
    let n = 0, live = 0; const list = events.filter(e => T0 - e.t < 9);
    floor.forEach((q, i) => {
      let up = 0; for (const e of list) {
        if (e.k == 'gap' || e.k == 'lane') { const u = mod(q.a / LANE - (e.k == 'lane' ? e.lane : e.gap)); if (u < (e.k == 'lane' ? 1 : e.wide) && q.r > .9 && q.r < 6.5) { const k = Math.min(1, (T0 - e.t) * 6, (e.to - T0) * 5) * (.75 + .25 * Math.sin(t * 9 - q.r * 2)); if (up < .05) { up = .05; col.copy(e.k == 'lane' ? RED : GAP).multiplyScalar(Math.max(.15, k)); } } continue; }
        const w = 1 - Math.abs(q.r - e.r + .1) / .55; if (w <= 0) continue; if (e.k != 'wave') { const u = mod(q.a / LANE - (e.k == 'hic' ? e.lane : e.gap)); if (e.k == 'hic' ? u >= 1 : u < e.wide) continue; } const lift = (e.k == 'wave' ? .42 : .17) * w * Math.min(1, (6.9 - e.r) * 1.2) + .05; if (lift > up) { up = lift; col.copy(e.k == 'wave' ? SUN : PUR).multiplyScalar(.35 + .75 * w); }
      }
      if (up > 0) { live++; S3.set(1, 1, 1); P.set(q.x, FLOOR + .06 + up, q.z); glow.setColorAt(i, col); } else { S3.set(0, 0, 0); P.set(0, 0, 0); } glow.setMatrixAt(i, M.compose(P, Q, S3));
    }); glow.visible = live > 0; glow.instanceMatrix.needsUpdate = glow.instanceColor.needsUpdate = true;
    for (const e of list) if (e.k == 'ring' || e.k == 'hic') { const N = e.k == 'hic' ? 6 : 84; for (let i = 0; i < N && n < 400; i++) { const a = e.k == 'hic' ? (e.lane + (i + .5) / N) * LANE : (e.gap + e.wide + (12 - e.wide) * (i + .5) / N) * LANE, k = Math.sin(i * 12.9) * .5 + .5, r = e.r - .22 + k * .3, y = .32 + .22 * Math.sin(i * 2.7 + t * 7) + k * .3, z = Math.min(1, (6.9 - e.r) * 1.5) * (.75 + k * .8); P.set(Math.cos(a) * r, FLOOR + y, -Math.sin(a) * r); spores.setMatrixAt(n++, M.compose(P, Q, S3.setScalar(z))); } } spores.count = n; spores.visible = n > 0; spores.instanceMatrix.needsUpdate = true;
    const mole = g.G.bonk && T0 > -2.7; rims.forEach((o, i) => { o.visible = !!mole; const near1 = now && !g.end && now.hole == i && T0 < now.up + .1; o.position.y = FLOOR + (near1 && !calm ? .03 * Math.sin(t * 60) : 0); o.scale.setScalar(Math.max(.01, Math.min(1, (T0 + 2.7) * 3))); });
    babies.forEach((b, i) => { const u = T0 - b.from, w = b.to - T0, k = mole && !g.end ? Math.max(0, Math.min(1, u * 6, w * 6)) : 0; b.g.visible = k > 0; if (!k) return; b.g.position.y = FLOOR - 1.15 + 1.15 * k; b.g.rotation.z = b.hit ? .25 * Math.sin((T0 - b.hit) * 30) * Math.max(0, 1 - (T0 - b.hit) * 1.5) : .08 * Math.sin(t * 5 + i); });
    shade0.visible = !!h?.g.visible && !g.G.bonk; shade0.position.set(0, FLOOR + .07, 0);
  }
  function mallet() { const o = new T.Group(), q = (a, c, y) => { const m = new T.Mesh(a, new T.MeshStandardMaterial({ color: C(c), roughness: .55 })); m.position.y = y; o.add(m); }; q(new T.CylinderGeometry(.03, .03, .5, 8), '#8a5a30', -.45); q(new T.CylinderGeometry(.15, .15, .36, 16).rotateX(PI / 2), '#d93a22', -.72); q(new T.CylinderGeometry(.158, .158, .07, 16).rotateX(PI / 2), '#ffc83d', -.72); return o; }
  /* Players stand bigger during a game, so it can be read on a phone. They get a mallet, spores on their clothes, and wobble when hit. */
  function dress(id, f, o, t) {
    f.k = BEAN; f.s.scale.setScalar(BEAN * Math.max(.4, 1 - o.y * .5)); const u = f.g.userData; if (o.stun > 0) f.g.rotation.z = Math.sin(t * 34) * .22 * Math.min(1, o.stun * 2); else f.g.rotation.z = 0; if (o.cheer) u.A[0].rotation.x = u.A[1].rotation.x = -2.7;
    let q = masks[id]; if (!q || q.f !== f.g) { if (q) { scene.remove(q.g); q.m.parent?.remove(q.m); } q = masks[id] = { f: f.g, g: new T.Group(), m: mallet(), dirt: new T.Group() }; const mat = new T.MeshStandardMaterial({ color: C('#a06bff'), emissive: C('#5a2bc0'), emissiveIntensity: .5 }); for (let k = 0; k < 11; k++) { const b = new T.Mesh(new T.SphereGeometry(.05 + .02 * (k % 3), 8, 6), mat), a = k * 2.4; b.position.set(Math.cos(a) * .24, .2 + k * .05, Math.sin(a) * .22); q.dirt.add(b); } q.g.add(q.dirt); scene.add(q.g); u.A[0].add(q.m); }
    q.m.visible = !!g.G.bonk; if (g.G.bonk) { let a = -1.9; if (o.swing >= 0) a = o.swing < .4 ? -1.9 - 1.2 * o.swing / .4 : -3.1 + 2.3 * Math.min(1, (o.swing - .4) / .16); if (o.cheer) a = -2.9; u.A[0].rotation.x = a; }
    q.dirt.visible = o.dirty > 0; q.g.position.copy(f.g.position); q.g.rotation.y = f.g.rotation.y; q.g.scale.setScalar(BEAN * Math.min(1, (o.dirty || 0) * 1.5 + .01));
  }
  const swing = {}; function draw(dt, t) {
    if (!g) return; drawStage(t); if (figs.me) dress('me', figs.me, { y: p.y, stun: p.stun, swing: p.swing, dirty: p.dirty, cheer: g.end && g.won }, t);
    for (const q of rivals0()) { const f = figs[q.peer], n = num(q.presence.mb), w = swing[q.peer] = swing[q.peer] || { n, t: -9 }; if (!f) continue; if (w.n !== n) { w.n = n; w.t = t; } const u = (t - w.t) / .42; dress(q.peer, f, { y: 0, stun: 0, swing: u < 1 ? u : -1, dirty: 0, cheer: false }, t); }
    for (const f of truffles) { f.t += dt * 1.7; f.o.visible = f.t > 0 && f.t < 1; if (f.o.visible) { const k = f.t; f.o.position.set(f.a.x + (p.x - f.a.x) * k, FLOOR + 1.5 + 1.4 * Math.sin(k * PI) - .8 * k, f.a.z + (p.z - f.a.z) * k); f.o.rotation.set(t * 6, t * 4, 0); } }
  }
  /* The camera: behind you and facing the henchman. In Whack-a-Truffle it always looks the same way. */
  const cam0 = { on: false, a: 0, x: 0, z: 0, yaw: 0, d: 9 }; function look(A0, P0, dt) {
    const thin = cam.aspect < .8, k = cam0.on ? Math.min(1, dt * 6) : 1, mole = g.G.bonk; cam0.a += wrapA(p.a - cam0.a) * k; const q = mole ? [p.x * .85, p.z * .85 - .6] : [Math.cos(cam0.a) * p.r * .42, -Math.sin(cam0.a) * p.r * .42]; cam0.x += (q[0] - cam0.x) * k; cam0.z += (q[1] - cam0.z) * k; cam0.on = true; const yaw = mole ? 0 : cam0.a + PI / 2, tilt = mole ? .72 : .44, d = mole ? thin ? 12 : 8 : thin ? 9.4 : 7.4; cam0.yaw = eye.yaw = yaw;
    A0[0] = cam0.x; A0[1] = FLOOR + (mole ? .6 : 1); A0[2] = cam0.z; P0[0] = A0[0] + Math.sin(yaw) * Math.cos(tilt) * d; P0[1] = A0[1] + Math.sin(tilt) * d; P0[2] = A0[2] + Math.cos(yaw) * Math.cos(tilt) * d; }
  $('mgquit').onclick = quit;
  return { GAMES, begin, frame, draw, look, jump, bonk, lobby: lobbyFor, playing: id => !!g && rivals0().some(q => q.peer == id), arc: u => u < .54 ? 3 * u / .54 * (1 - u / .54) : 0, get on() { return !!g; }, get now() { return g; }, /* for testing */ get state() { return { T0, p: { ...p }, kept, plan, events, now, h, score: g && score() }; } };
})();
