/* Three Mushroom forest mini games acted out by computer players on the real Arena stage.
   What a henchman does and when comes from Henchmen.plan, the same as in the game. The players here really run, jump and miss: nothing about
   the result is written down in advance, and the same seed always gives the same game.
   During a mini game everyone stands bigger than when walking around the Arena (BEAN), so the game can be read on a phone. */
{
const LEN = 45, INTRO = 4.4, STEP = 1 / 60, SEED = 11, BEAN = 1.2, FLOOR = ARENA_Y, PI = Math.PI, LANE = TAU / 12, HEX = .42, W = HEX * Math.sqrt(3);
const wrap = a => Math.atan2(Math.sin(a), Math.cos(a)), near = (v, to, by) => v < to ? Math.min(to, v + by) : Math.max(to, v - by), C = c => Kit.col(c);

/* ---------- The three games ---------- */
/* Whack-a-Truffle: one hole in the middle and six around it, each on a tile of the stage */
const HOLES = [[0, 0], [5, 0], [0, 5], [-5, 5], [-5, 0], [0, -5], [5, -5]].map(([i, j]) => ({ x: W * (i + j / 2), z: HEX * 1.5 * j }));
const burrow = p => HOLES.some(h => Math.hypot(p.x - h.x, p.z - h.z) < .8) ? [-1.15, '#24140c'] : [0, p.r < .16 ? '#7da33f' : p.r < .55 ? '#5d4326' : '#4c371f'];
const GAMES = [
  { id: 'puffbell', n: 'Puffbell Panic', stage: 'comb', S: .8, tip: 'Puffbell lets go of rings of spores. The gap in each ring glows green first, so run there. Stay clean longest.' },
  { id: 'snapbud', n: 'Root Stomp', stage: 'temple', S: .8, tip: 'Every stomp sends a wave across the tiles. Jump over it. Three hits and you are out.' },
  { id: 'tunneler', n: 'Whack-a-Truffle', stage: burrow, S: .58, tip: 'Bonk the mole before he ducks to win a truffle back. Backwards counts double. Leave the baby mushrooms alone.' }];
const CUE = { stomp: ['Jump!'], double: ['Jump, jump!'], taunt: ['He bows: safe!', 1], puff: ['Run to the green gap!'], hiccup: ['Hiccup! Step aside'], pop: ['Bonk him!'], wrong: ['Backwards! Counts double'], fake: ['Fake! Wait', 1] };
const WHO = [['You', 0, { h: 0, f: 0 }], ['Olive Picker', 1, { sk: Folk.SKINS[2], hc: Folk.HAIRC[0], h: 5, f: 4 }], ['Rice Farmer', 2, { sk: Folk.SKINS[0], hc: Folk.HAIRC[0], h: 6, f: 2 }], ['Fruit Gatherer', 3, { sk: Folk.SKINS[4], hc: Folk.HAIRC[0], h: 8, f: 1 }]];
/* How long each player needs to react, and how often they make a mistake on easy, normal and hard */
const SKILL = [[.2, .02, .05, .1], [.26, .05, .12, .2], [.3, .08, .15, .24], [.36, .1, .2, .3]];

let game = GAMES[0], level = 1, group = false, behind = false, paused = calm, h = null, T0 = -INTRO, plan = [], at = 0, rand, events = [], kept = 0, over = false, sayFor = 0, cueFor = 0, ready = false, clock = 0;
const team = [], agents = () => group ? team : team.slice(0, 1);

/* ---------- People ---------- */
function mallet() { const g = new T.Group(), a = new T.Mesh(new T.CylinderGeometry(.03, .03, .5, 8), new T.MeshStandardMaterial({ color: C('#8a5a30') })), b = new T.Mesh(new T.CylinderGeometry(.15, .15, .36, 16).rotateX(PI / 2), new T.MeshStandardMaterial({ color: C('#d93a22'), roughness: .5 })), r = new T.Mesh(new T.CylinderGeometry(.158, .158, .07, 16).rotateX(PI / 2), new T.MeshStandardMaterial({ color: C('#ffc83d') })); a.position.y = -.45; b.position.y = r.position.y = -.72; g.add(a, b, r); return g; }
function buildTeam() {
  WHO.forEach(([n, r, look], i) => {
    const g = Folk.person(r, Folk.pack({ ...Folk.fresh(), ...look }), !i), s = blob(.9, .9), m = mallet(), dirt = new T.Group(); g.scale.setScalar(BEAN); scene.add(g); g.userData.A[0].add(m);
    const mat = new T.MeshStandardMaterial({ color: C('#a06bff'), emissive: C('#5a2bc0'), emissiveIntensity: .5 }); for (let k = 0; k < 11; k++) { const o = new T.Mesh(new T.SphereGeometry(.05 + .02 * (k % 3), 8, 6), mat), a = k * 2.4; o.position.set(Math.cos(a) * .24, .2 + k * .05, Math.sin(a) * .22); dirt.add(o); } g.add(dirt);
    let ring = null; if (!i) { ring = new T.Mesh(new T.RingGeometry(.4, .47, 36).rotateX(-PI / 2), new T.MeshBasicMaterial({ color: C('#ffc83d'), transparent: true, depthWrite: false })); ring.renderOrder = 3; scene.add(ring); }
    team.push({ i, n, g, s, m, dirt, ring });
  });
}
const spot = (a, r) => [Math.cos(a) * r, -Math.sin(a) * r], angleOf = p => Math.atan2(-p.z, p.x);
function seat(p) {
  const k = p.i, a = game.id == 'tunneler' ? -PI / 2 + [0, 1, -1, 2][k] * PI / 3 + (k ? 0 : 0) : -PI / 2 + [0, .55, -.55, 1.1][k], r = game.id == 'tunneler' ? 2.1 : [2.9, 3.2, 3.05, 3.4][k];
  [p.x, p.z] = spot(a, r); Object.assign(p, { ang: a, r, want: a, f: Math.atan2(-p.x, -p.z), jump: -1, jumps: [], stun: 0, dirty: 0, clean: 0, hearts: 3, score: 0, went: 0, swing: -1, plan: null, out: false, at: 0, hitT: 0, y: 0 });
}

/* ---------- Things on the stage: glowing tiles, spores, baby mushrooms, truffles ---------- */
const tiles = []; let glow, spores, babies = [], rims = [], truffles = [];
function buildStage() {
  for (let i = -11; i <= 11; i++) for (let j = -11; j <= 11; j++) { const x = W * (i + j / 2), z = HEX * 1.5 * j, r = Math.hypot(x, z); if (r < 7) tiles.push({ x, z, r, a: Math.atan2(-z, x) }); }
  glow = new T.InstancedMesh(new T.CylinderGeometry(.385, .385, .5, 6).translate(0, -.25, 0), new T.MeshStandardMaterial({ roughness: .5, emissive: 0xffffff, emissiveIntensity: .0 }), tiles.length); glow.material.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*.3;'); }; glow.frustumCulled = false; scene.add(glow); tiles.forEach((_, i) => glow.setColorAt(i, new T.Color()));
  spores = new T.InstancedMesh(new T.SphereGeometry(.13, 10, 8), new T.MeshStandardMaterial({ color: C('#b78cff'), emissive: C('#7a45e8'), emissiveIntensity: .7, roughness: .5 }), 400); spores.frustumCulled = false; scene.add(spores);
  const m = (g, c, x, y, z, p) => { const o = new T.Mesh(g, new T.MeshStandardMaterial({ color: C(c), roughness: .7 })); o.position.set(x, y, z); p.add(o); return o; };
  HOLES.forEach((q, i) => {
    const rim = new T.Group(), prof = [[.72, -.55], [.76, .06], [.88, .17], [1.05, .13], [1.24, .0]].map(p => new T.Vector2(...p)); m(new T.LatheGeometry(prof, 36), '#7a4a2c', 0, 0, 0, rim).material.side = T.DoubleSide; for (let k = 0; k < 9; k++) { const a = k * .7 + i; m(new T.IcosahedronGeometry(.07 + .03 * (k % 3), 0), k % 2 ? '#8f5a36' : '#5f3821', Math.cos(a) * 1.1, .1, Math.sin(a) * 1.1, rim); } rim.position.set(q.x, FLOOR, q.z); rim.visible = false; scene.add(rim); rims.push(rim);
    const b = new T.Group(); m(new T.CylinderGeometry(.2, .26, .5, 16), '#fbeccb', 0, .25, 0, b); m(new T.SphereGeometry(.42, 20, 10, 0, TAU, 0, PI / 2), '#e7443d', 0, .45, 0, b).scale.y = .8; for (let k = 0; k < 5; k++) { const a = k * 1.26 + .4; m(new T.SphereGeometry(.08, 8, 6), '#fff6e2', Math.cos(a) * .27, .7, Math.sin(a) * .27, b).scale.y = .5; } for (const s of [-1, 1]) m(new T.SphereGeometry(.04, 8, 6), '#17120f', s * .09, .3, .22, b).scale.y = 1.4; b.position.set(q.x, FLOOR - 1.5, q.z); b.visible = false; scene.add(b); babies.push({ g: b, from: -9, to: -9, hit: 0 });
  });
  for (let i = 0; i < 6; i++) { const o = new T.Mesh(new T.IcosahedronGeometry(.17, 1), new T.MeshStandardMaterial({ color: C('#4a2d1c'), roughness: .9 })); o.visible = false; scene.add(o); truffles.push({ o, t: 9 }); }
}

/* ---------- One game ---------- */
const talk = k => { const s = h.say(k); $('say').textContent = s; sayFor = 2.8; }, cue = (t, c, d = 1.5) => { $('cue').textContent = t; $('cue').className = c || ''; $('cue').hidden = !t; cueFor = d; };
function start() {
  T0 = -INTRO; at = 0; events = []; kept = 0; over = false; sayFor = 0; rand = rng(SEED * 97 + level); plan = Henchmen.plan(game.id, level, SEED);
  h && h.free(); h = Henchmen.make(game.id); h.g.scale.setScalar(game.S); flat(h.g); scene.add(h.g); h.g.visible = false; if (!h.shadow) { bossShade.scale.setScalar(game.S); }
  h.g.position.set(0, FLOOR + (game.id == 'tunneler' ? 0 : .03), 0); h.g.rotation.y = 0;
  Colosseum.stage(game.stage); team.forEach(seat); babies.forEach(b => { b.from = b.to = -9; b.hit = 0; }); truffles.forEach(q => q.t = 9);
  $('end').hidden = true; cue(game.tip, 'plain', INTRO); ui(); hud();
}
/* A move of the henchman begins */
function move(m) {
  const S = game.S, wave = k => { if (game.id == 'puffbell') events.push({ k: m.lane != null ? 'hic' : 'ring', t: T0, r: .45 * S, v: (m.speed || 3.4) * S, gap: m.gap, wide: m.wide, lane: m.lane }); else events.push({ k: 'wave', t: T0, r: .5 * S, v: m.speed * S }); };
  if (game.id == 'tunneler') {
    const q = HOLES[m.hole], tm = Henchmen.timing('tunneler', m.act), hidden = () => { h.play('hidden'); h.g.visible = false; }; m.done = false; m.up = T0 + m.d * (m.act == 'pop' ? .2 : m.act == 'wrong' ? .12 : .3); m.down = T0 + m.d * (m.act == 'wrong' ? .9 : .84); m.end = T0 + m.d;
    h.g.position.set(q.x, FLOOR, q.z); h.g.visible = true; h.play(m.act, { d: m.d, end: () => { if (!m.done && m.worth) { kept += m.worth; hud(); } hidden(); } }); game.now = m; for (const b of m.baby) Object.assign(babies[b], { from: T0 + .1, to: T0 + m.d, hit: 0 });
    for (const p of team) { const bad = rand() < SKILL[p.i][level + 1], go = p.i && m.baby.length && bad ? m.baby[0] : m.hole; p.plan = { m, hole: go, go: T0 + SKILL[p.i][0] + (bad ? .45 : 0) + rand() * .12, baby: go != m.hole }; }
  } else {
    h.play(m.act, { hit: wave }); const tm = h.time(m.act);
    if (m.act == 'puff') { events.push({ k: 'gap', t: T0, to: T0 + tm.hits[0] + 3.2 / (m.speed * S), gap: m.gap, wide: m.wide }); for (const p of team) { const f = group ? [.5, .24, .76, .38][p.i] : .5, bad = rand() < SKILL[p.i][level + 1], n = m.wide * LANE; p.next = { t: T0 + SKILL[p.i][0] + (bad ? .35 : 0) + rand() * .15, a: (m.gap * LANE) + n * (bad ? (rand() < .5 ? -.3 : 1.3) : f) }; } }
    if (m.act == 'hiccup') { events.push({ k: 'lane', t: T0, to: T0 + 1.1, lane: m.lane }); for (const p of team) { const mid = (m.lane + .5) * LANE, off = wrap(p.ang - mid); if (Math.abs(off) < LANE * .95) { const bad = rand() < SKILL[p.i][level + 1] * 1.5; p.next = { t: T0 + SKILL[p.i][0] * .8 + (bad ? 1 : 0), a: mid + (off < 0 ? -1 : 1) * LANE * 1.05 }; } } }
  }
  const c = CUE[m.act]; if (c) cue(m.act == 'taunt' ? 'Bowing: you are safe' : c[0], c[1] ? 'safe' : '', m.d || 1.4); if (m.act == 'taunt') talk('taunt'); if (m.act == 'wrong') talk('oops');
}
function hurt(p) { if (p.stun > 0) return; p.stun = .7; p.hitT = T0; if (game.id == 'puffbell') p.dirty = 2.5; else if (--p.hearts <= 0) { p.out = true; } hud(); }

function simulate(dt) {
  T0 += dt; const S = game.S, live = T0 >= 0 && T0 < LEN;
  if (!h.g.visible && T0 > -2.5 && T0 < -.05 && !h.here) { h.here = true; h.g.visible = true; h.play('enter', { end: () => { if (game.id == 'tunneler') { h.play('fake', { d: .4, end: () => { h.g.visible = false; h.play('hidden'); } }); } } }); talk('enter'); }
  while (live && !over && at < plan.length && plan[at].t <= T0) move(plan[at++]);
  h.tick(dt);
  /* Waves and rings move outward and touch whoever stands in the way */
  for (const e of events) if (e.v) { const r0 = e.r; e.r += e.v * dt; for (const p of agents()) { if (p.out || !(p.r > r0 && p.r <= e.r)) continue; if (e.k == 'wave') { if (p.y < .16) hurt(p); } else { const u = ((p.ang / LANE - (e.k == 'hic' ? e.lane : e.gap)) % 12 + 12) % 12; if (e.k == 'hic' ? u < 1 : u > e.wide) hurt(p); } } }
  events = events.filter(e => e.v ? e.r < 6.9 : T0 < e.to);
  for (const p of team) act(p, dt, live);
  if (!over && (T0 >= LEN || T0 > 0 && agents().every(p => p.out))) finish();
}
function act(p, dt, live) {
  const ox = p.x, oz = p.z; p.stun = Math.max(0, p.stun - dt); if (live) { if (p.dirty <= 0 && !p.out) p.clean += dt; } p.dirty = Math.max(0, p.dirty - dt); let face = null, speed = 0;
  if (game.id == 'tunneler') whack(p, dt); else {
    if (p.next && T0 >= p.next.t) { p.want = p.next.a; p.next = null; }
    if (game.id == 'snapbud' && live) { /* wander a little, and jump when a wave comes close */
      if (T0 > p.at) { p.at = T0 + 1.6 + rand() * 1.6; p.want = p.ang + (rand() - .5) * 1.5; if (group) for (const q of team) if (q != p && !q.out && Math.abs(wrap(q.ang - p.want)) < .3) p.want += .4; }
      for (const e of events) if (e.k == 'wave' && !(e.seen || (e.seen = {}))[p.i] && e.r < p.r) { const eta = (p.r - e.r) / e.v; if (e.late == null) e.late = {}; if (e.late[p.i] == null) e.late[p.i] = rand() < SKILL[p.i][level + 1] ? .3 : rand() * .05; if (eta <= .27 - e.late[p.i]) { e.seen[p.i] = 1; if (p.stun <= 0 && p.jump < 0 && !p.out) p.jump = 0; } }
    }
    if (group && game.id == 'snapbud' && !p.out) for (const q of team) if (q != p && !q.out && Math.abs(wrap(q.ang - p.ang)) < .32) p.want = p.ang - Math.sign(wrap(q.ang - p.ang) || p.i - q.i) * .3;
    if (p.out) { p.r = near(p.r, 6.45, dt * 2.4); p.want = p.ang; } const v = p.stun > .35 || p.out ? 0 : game.id == 'puffbell' ? 3.3 : 1.1, d = wrap(p.want - p.ang), s = v / p.r * dt; p.ang += Math.abs(d) < s ? d : Math.sign(d) * s; if (Math.abs(d) < s) p.want = p.ang = wrap(p.ang); [p.x, p.z] = spot(p.ang, p.r); face = Math.atan2(-p.x, -p.z);
  }
  if (p.jump >= 0) { p.jump += dt / .54; if (p.jump >= 1) p.jump = -1; } const u = Math.max(0, p.jump); p.y = p.swing >= 0 ? .95 * Math.sin(Math.min(1, p.swing) * PI) : 3 * u * (1 - u);
  speed = Math.hypot(p.x - ox, p.z - oz) / dt; p.speed = speed; if (speed > .5) face = Math.atan2(p.x - ox, p.z - oz); if (p.swing >= 0) face = Math.atan2(p.aim.x - p.x, p.aim.z - p.z); if (over && !p.out) face = Math.atan2(cam.position.x - p.x, cam.position.z - p.z); if (face != null) p.f += wrap(face - p.f) * Math.min(1, dt * 12);
}
function whack(p, dt) {
  const base = spot(-PI / 2 + [0, 1, -1, 2][p.i] * PI / 3, 2.1), q = p.plan; let to = base, v = 3.9; if (p.stun > .2) return;
  if (p.swing >= 0) { p.swing += dt / .46; if (p.swing > .55 && !p.struck) { p.struck = true; strike(p); } if (p.swing >= 1) { p.swing = -1; p.plan = null; } return; }
  if (q && T0 >= q.go && T0 < LEN) { const m = q.m, o = HOLES[q.hole], gone = q.baby ? babies[q.hole].hit || T0 > babies[q.hole].to - .3 : m.done || T0 > m.down - .15; if (gone) p.plan = null; else { const dx = p.x - o.x, dz = p.z - o.z, d = Math.hypot(dx, dz) || 1, R = 1.34; if (d < R + .06 && (q.baby || T0 > m.up - .1)) { if (m.act != 'fake' || q.baby) { p.swing = 0; p.struck = false; p.aim = o; return; } to = [p.x, p.z]; } else to = [o.x + dx / d * R, o.z + dz / d * R]; } }
  const dx = to[0] - p.x, dz = to[1] - p.z, d = Math.hypot(dx, dz), s = Math.min(d, v * dt); if (d > .02) { p.x += dx / d * s; p.z += dz / d * s; }
  /* Around the holes and each other, not through them */
  for (const o of HOLES) { const ex = p.x - o.x, ez = p.z - o.z, e = Math.hypot(ex, ez) || .01, R = 1.3; if (e < R) { p.x = o.x + ex / e * R; p.z = o.z + ez / e * R; const side = Math.sign(ex * dz - ez * dx) || 1; if (d > .3) { p.x -= side * -ez / e * v * dt * .8; p.z -= side * ex / e * v * dt * .8; } } }
  if (group) for (const o of team) if (o != p && d > .1) { const ex = p.x - o.x, ez = p.z - o.z, e = Math.hypot(ex, ez); if (e < .5 && e > 0) { p.x += ex / e * dt * 1.5; p.z += ez / e * dt * 1.5; } }
}
function strike(p) {
  const q = p.plan; if (!q) return; const m = q.m;
  if (q.baby) { const b = babies[q.hole]; if (!b.hit && T0 < b.to) { b.hit = T0; p.score = Math.max(0, p.score - 1); p.stun = .7; cue('Oops! ' + (p.i ? p.n + ' bonked a baby' : 'That was a baby'), '', 1.2); } }
  else if (!m.done && T0 >= m.up && T0 <= m.down + .1) { m.done = true; p.score += m.worth; const next = plan[at] ? plan[at].t - T0 - .03 : 1.3; h.play('bonk', { d: Math.max(.45, Math.min(1.3, next)), end: () => { h.g.visible = false; h.play('hidden'); } }); if (!sayFor) talk('hurt'); for (let k = 0; k < m.worth; k++) { const f = truffles.find(f => f.t > 1 && f != truffles[k - 1]) || truffles[k]; f.t = -.12 * k; f.a = HOLES[m.hole]; f.p = p; } }
  hud();
}
function finish() {
  over = true; events = []; game.now = null; const A = agents(), key = p => game.id == 'puffbell' ? Math.round(p.clean) : game.id == 'snapbud' ? p.hearts : p.score, best = Math.max(...A.map(key)), top = A.filter(p => key(p) == best), all = A.reduce((s, p) => s + p.score, 0), won = game.id == 'puffbell' ? best >= 32 : game.id == 'snapbud' ? best > 0 : (group ? all : best) > kept;
  if (game.id == 'tunneler') { h.g.position.set(0, FLOOR, 0); h.g.visible = true; } h.play(won ? 'lose' : 'win'); talk(won ? 'lose' : 'win'); cue('');
  const y = A[0], names = top.map(p => p.i ? p.n : 'You').join(' and '), one = top.length == 1 && top[0].i; $('end').querySelector('b').textContent = !won ? h.cast.n + ' wins!' : !group ? 'You win!' : names + (one ? ' wins!' : ' win!');
  $('end').querySelector('p').textContent = game.id == 'puffbell' ? 'Clean for ' + best + ' of 45 seconds.' : game.id == 'snapbud' ? (best > 0 ? 'Lasted all 45 seconds with ' + best + (best == 1 ? ' heart' : ' hearts') + ' left.' : 'Nobody lasted the full 45 seconds.') : (group ? 'Together you won back ' + all : 'You won back ' + best) + ' truffles. The mole kept ' + kept + '.';
  $('end').hidden = false; for (const p of A) p.cheer = won && top.includes(p); hud();
}

/* ---------- Drawing ---------- */
const M = new T.Matrix4(), P = new T.Vector3(), Q = new T.Quaternion(), S3 = new T.Vector3(), col = new T.Color(), GAP = new T.Color(), PUR = new T.Color(), RED = new T.Color(), SUNNY = new T.Color(); let bossShade;
function drawStage(t) {
  let n = 0; const list = events.filter(e => T0 - e.t < 9);
  tiles.forEach((q, i) => {
    let up = 0; col.setRGB(0, 0, 0);
    for (const e of list) {
      if (e.k == 'gap' || e.k == 'lane') { const lane = ((q.a / LANE - (e.k == 'lane' ? e.lane : e.gap)) % 12 + 12) % 12; if (lane < (e.k == 'lane' ? 1 : e.wide) && q.r > .9 && q.r < 6.3) { const k = Math.min(1, (T0 - e.t) * 6, (e.to - T0) * 5) * (.75 + .25 * Math.sin(t * 9 - q.r * 2)); if (up < .05) { up = .05; col.copy(e.k == 'lane' ? RED : GAP).multiplyScalar(Math.max(.15, k)); } } }
      else { const w = 1 - Math.abs(q.r - e.r + .1) / .55; if (w <= 0) continue; if (e.k != 'wave') { const u = ((q.a / LANE - (e.k == 'hic' ? e.lane : e.gap)) % 12 + 12) % 12; if (e.k == 'hic' ? u >= 1 : u < e.wide) continue; } const lift = (e.k == 'wave' ? .42 : .17) * w * Math.min(1, (6.9 - e.r) * 1.2) + .05; if (lift > up) { up = lift; col.copy(e.k == 'wave' ? SUNNY : PUR).multiplyScalar(.35 + .75 * w); } }
    }
    if (up > 0) { S3.set(1, 1, 1); P.set(q.x, FLOOR + .02 + up, q.z); glow.setColorAt(i, col); } else { S3.set(0, 0, 0); P.set(0, 0, 0); } glow.setMatrixAt(i, M.compose(P, Q, S3));
  }); glow.instanceMatrix.needsUpdate = glow.instanceColor.needsUpdate = true;
  for (const e of list) if (e.k == 'ring' || e.k == 'hic') { const N = e.k == 'hic' ? 6 : 84; for (let i = 0; i < N && n < 400; i++) { const a = e.k == 'hic' ? (e.lane + (i + .5) / N) * LANE : (e.gap + e.wide + (12 - e.wide) * (i + .5) / N) * LANE, k = Math.sin(i * 12.9) * .5 + .5, r = e.r - .22 + k * .3, y = .32 + .22 * Math.sin(i * 2.7 + t * 7) + k * .3, z = Math.min(1, (6.9 - e.r) * 1.5) * (.75 + k * .8); P.set(Math.cos(a) * r, FLOOR + y, -Math.sin(a) * r); spores.setMatrixAt(n++, M.compose(P, Q, S3.setScalar(z))); } } spores.count = n; spores.instanceMatrix.needsUpdate = true;
  const mole = game.id == 'tunneler', open = mole && T0 > -2.7; rims.forEach((o, i) => { o.visible = open; const m = game.now, near1 = m && !over && m.hole == i && T0 < m.up + .1; o.position.y = FLOOR + (near1 && !calm ? .03 * Math.sin(t * 60) : 0); o.scale.setScalar(open ? Math.min(1, (T0 + 2.7) * 3) || .01 : 1); });
  babies.forEach((b, i) => { const u = T0 - b.from, w = b.to - T0, k = mole && !over ? Math.max(0, Math.min(1, u * 6, w * 6)) : 0; b.g.visible = k > 0; if (!k) return; b.g.position.y = FLOOR - 1.15 + 1.15 * k; b.g.rotation.z = b.hit ? .25 * Math.sin((T0 - b.hit) * 30) * Math.max(0, 1 - (T0 - b.hit) * 1.5) : .08 * Math.sin(t * 5 + i); b.g.scale.y = b.hit ? .6 + Math.min(.4, (T0 - b.hit) * .8) : 1; });
}
function drawPeople(t, dt) {
  for (const p of team) {
    const on = p.i == 0 || group, g = p.g, u = g.userData, fl = FLOOR + stageLift(p.x, p.z); p.fl = p.fl == null || Math.abs(fl - p.fl) > .5 ? Math.max(FLOOR, fl) : p.fl + (Math.max(FLOOR, fl) - p.fl) * Math.min(1, dt * 14); g.visible = p.s.visible = on; if (p.ring) { p.ring.visible = true; p.ring.position.set(p.x, p.fl + .11, p.z); } if (!on) continue;
    const cheer = over && p.cheer, hop = cheer && !calm ? Math.abs(Math.sin(t * 7 + p.i)) * .35 : 0, run = p.speed > .5 && p.y < .02, w = run ? Math.sin(t * 16 + p.i) * .85 : 0, dizzy = p.stun > 0 ? Math.sin(t * 34) * .22 * Math.min(1, p.stun * 2) : 0; g.position.set(p.x, p.fl + p.y + hop + (run ? Math.abs(Math.sin(t * 16)) * .05 : 0), p.z); g.rotation.set(0, p.f, dizzy);
    const flatK = p.stun > .4 ? 1 - (p.stun - .4) * .8 : 1; g.scale.set(BEAN * (2 - flatK), BEAN * flatK, BEAN * (2 - flatK)); u.L[0].rotation.x = p.y > .05 ? -.6 : w; u.L[1].rotation.x = p.y > .05 ? .5 : -w; const mole = game.id == 'tunneler'; p.m.visible = mole; let a0 = -w * .8, a1 = w * .8; if (p.y > .05 || cheer) a0 = a1 = -2.7; if (p.out) a0 = a1 = -.2; if (mole) { a0 = -1.9 + w * .15; if (p.swing >= 0) a0 = p.swing < .4 ? -1.9 - 1.2 * p.swing / .4 : -3.1 + 2.3 * Math.min(1, (p.swing - .4) / .16); if (cheer) a0 = -2.9; } u.A[0].rotation.x = a0; u.A[1].rotation.x = a1; if (p.out) g.position.y -= .1;
    p.dirt.visible = p.dirty > 0; p.dirt.scale.setScalar(Math.min(1, p.dirty * 1.5) || .01); p.s.position.set(p.x, p.fl + .06, p.z); p.s.scale.setScalar(Math.max(.4, 1 - p.y * .5));
  }
  for (const f of truffles) { f.t += paused ? 0 : dt * 1.7; f.o.visible = f.t > 0 && f.t < 1; if (f.o.visible) { const k = f.t; f.o.position.set(f.a.x + (f.p.x - f.a.x) * k, FLOOR + 1.5 + 1.4 * Math.sin(k * PI) - .8 * k, f.a.z + (f.p.z - f.a.z) * k); f.o.rotation.set(t * 6, t * 4, 0); } }
  bossShade.visible = h.g.visible && game.id != 'tunneler'; bossShade.position.set(0, FLOOR + .065, 0);
}
const eye = { p: new T.Vector3(0, 30, 30), l: new T.Vector3(0, FLOOR, 0), yaw: 0, tilt: 0, zoom: 1, ang: -PI / 2, jump: true }, EP = new T.Vector3(), EL = new T.Vector3();
function look(dt) {
  const p = team[0], asp = cam.aspect; let yaw, tilt, d;
  if (behind) { if (game.id == 'tunneler') { EL.set(p.x * .85, FLOOR + .75, p.z * .85 - .9); yaw = 0; tilt = .55; d = asp < .8 ? 8.6 : 6.6; } else { eye.ang += wrap(p.ang - eye.ang) * (eye.jump ? 1 : Math.min(1, dt * 5)); const [x, z] = spot(eye.ang, p.r * .42); EL.set(x, FLOOR + 1.0, z); yaw = eye.ang + PI / 2; tilt = .4; d = asp < .8 ? 8.8 : 7; } }
  else { EL.set(0, FLOOR + (asp < .8 ? .3 : .5), asp < .8 ? .4 : .3); yaw = 0; tilt = asp < .8 ? .98 : .8; d = Math.max(12, (game.id == 'tunneler' ? 4.9 : 4.5) / (.4245 * asp)); }
  yaw += eye.yaw; tilt = Math.max(.08, Math.min(1.5, tilt + eye.tilt)); d *= eye.zoom; EP.set(EL.x + Math.sin(yaw) * Math.cos(tilt) * d, EL.y + Math.sin(tilt) * d, EL.z + Math.cos(yaw) * Math.cos(tilt) * d); const k = eye.jump ? 1 : Math.min(1, dt * (behind ? 7 : 4)); eye.jump = false; eye.p.lerp(EP, k); eye.l.lerp(EL, k); { const s = $('stage'), w = s.clientWidth, H = s.clientHeight; cam.setViewOffset(w, H, 0, H * (behind ? .07 : .06), w, H); } cam.position.copy(eye.p); cam.lookAt(eye.l); cam.updateMatrixWorld(); shadows(0, 0, 14); pos.x = 0; pos.z = 3;
}
function bubble(dt) {
  sayFor = Math.max(0, sayFor - dt); const e = $('say'); e.hidden = !(sayFor > 0 && h.g.visible); if (e.hidden) return; const y = { puffbell: 3.5, snapbud: 3.1, tunneler: 3 }[game.id] * game.S; P.set(h.g.position.x, FLOOR + y, h.g.position.z).project(cam); const w = $('stage').clientWidth, H = $('stage').clientHeight, x = Math.max(e.offsetWidth / 2 + 8, Math.min(w - e.offsetWidth / 2 - 8, (P.x + 1) / 2 * w)), top = $('top').offsetHeight + 4; e.style.transform = `translate(${x - e.offsetWidth / 2}px,${Math.max(top, (1 - P.y) / 2 * H - e.offsetHeight - 10)}px)`;
}

/* ---------- Buttons ---------- */
function hud() {
  const b = $('hud'), left = Math.max(0, Math.min(LEN, Math.ceil(LEN - Math.max(0, T0)))); b.textContent = ''; b.append(el('span', T0 < 0 ? 'Get ready' : left + ' s', 'time'));
  for (const p of agents()) b.append(el('span', p.n + ' ' + (game.id == 'puffbell' ? 'clean ' + Math.round(p.clean) + ' s' : game.id == 'snapbud' ? (p.out ? 'out' : '♥'.repeat(p.hearts)) : p.score), p.i ? '' : 'me')); if (game.id == 'tunneler') b.append(el('span', 'Mole kept ' + kept, 'foe'));
}
function ui() { [...$('games').children].forEach((b, i) => b.setAttribute('aria-pressed', GAMES[i] == game)); [...$('lv').children].forEach((b, i) => b.setAttribute('aria-pressed', i == level)); $('play').textContent = paused ? 'Play' : 'Pause'; $('cam').textContent = behind ? 'View: behind the bean' : 'View: whole Arena'; $('many').textContent = group ? 'Players: you and 3' : 'Players: just you'; }
const go = g => { game = g; paused = false; start(); };
GAMES.forEach(g => { const b = el('button', g.n); b.onclick = () => ready && go(g); $('games').append(b); }); [...$('lv').children].forEach((b, i) => b.onclick = () => { level = i; ready && go(game); });
$('play').onclick = () => { if (over) return go(game); paused = !paused; ui(); }; $('restart').onclick = $('again').onclick = () => go(game); $('next').onclick = () => go(GAMES[(GAMES.indexOf(game) + 1) % 3]); $('cam').onclick = () => { behind = !behind; Object.assign(eye, { yaw: 0, tilt: 0, zoom: 1 }); if (behind) eye.ang = team[0]?.ang ?? 0; ui(); }; $('many').onclick = () => { group = !group; ready && go(game); };
const cv = $('c'), ptr = {}; let gapWas = 0; const zoom = f => eye.zoom = Math.max(.35, Math.min(2.4, eye.zoom * f));
cv.addEventListener('pointerdown', e => { cv.setPointerCapture(e.pointerId); ptr[e.pointerId] = { x: e.clientX, y: e.clientY }; gapWas = 0; });
cv.addEventListener('pointermove', e => { const q = ptr[e.pointerId]; if (!q) return; const dx = e.clientX - q.x, dy = e.clientY - q.y; q.x = e.clientX; q.y = e.clientY; const L = Object.values(ptr); if (L.length > 1) { const g = Math.hypot(L[0].x - L[1].x, L[0].y - L[1].y); if (gapWas) zoom(gapWas / g); gapWas = g; return; } eye.yaw -= dx * .007; eye.tilt = Math.max(-.7, Math.min(1.2, eye.tilt + dy * .005)); });
for (const n of ['pointerup', 'pointercancel']) cv.addEventListener(n, e => { delete ptr[e.pointerId]; gapWas = 0; }); cv.addEventListener('wheel', e => { e.preventDefault(); zoom(Math.exp(Math.max(-60, Math.min(60, e.deltaY)) * .002)); }, { passive: false });

/* ---------- The scene: same light, sea and sky as in the game ---------- */
let sharp = Math.min(2, devicePixelRatio || 1), last = 0, acc = 0, sum = 0, count = 0, tick = 0;
function fit() { const s = $('stage'); R.setPixelRatio(sharp); R.setSize(s.clientWidth, s.clientHeight, false); cam.aspect = s.clientWidth / s.clientHeight; cam.updateProjectionMatrix(); }
function build() {
  R = new T.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' }); R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = .93; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.shadowMap.autoUpdate = false;
  scene = new T.Scene(); scene.fog = new T.Fog(C(DAY.back), 60, 150); cam = new T.PerspectiveCamera(46, 1, .05, 2600); sun = new T.DirectionalLight(C('#ffe2b8'), DAY.light); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.camera.near = 5; sun.shadow.bias = -.0006; sun.shadow.radius = 3; scene.add(sun, sun.target, new T.HemisphereLight(C('#c4ad98'), C('#6b4a30'), .9));
  GAP.copy(C('#3fe07a')); PUR.copy(C('#8a4dff')); RED.copy(C('#ff3a22')); SUNNY.copy(C('#ffb52e'));
  buildArena(arena); buildSea(); Setting.build(); buildStage(); buildTeam(); bossShade = blob(3, 3); new ResizeObserver(fit).observe($('stage')); fit();
}
/* Moves everything on by dt seconds and draws it */
function draw(t, dt) {
  Kit.time.value = calm ? 0 : t; if (!paused) { acc += dt; while (acc >= STEP) { acc -= STEP; simulate(STEP); } if (cueFor > 0 && (cueFor -= dt) <= 0) $('cue').hidden = true; if (Math.floor(clock * 4) != tick) { tick = Math.floor(clock * 4); if (!over) hud(); } $('bar').firstChild.style.width = Math.max(0, Math.min(100, T0 / LEN * 100)) + '%'; clock += dt; }
  drawStage(clock); drawPeople(clock, dt); look(dt); bubble(paused ? 0 : dt); Colosseum.frame(t, dt); Setting.frame(0, t, false); R.render(scene, cam);
}
function loop(ms) { requestAnimationFrame(loop); const t = ms / 1000, real = t - last; last = t; draw(t, Math.min(.1, real || 0)); if (real < .5) { sum += real; if (++count, sum > 2) { if (count / sum < 32 && sharp > 1) { sharp = Math.max(1, sharp - .25); fit(); } sum = count = 0; } } }
(async () => { try { $('wbar').style.width = '25%'; await Promise.all([Kit.load(), Folk.load()]); $('wbar').style.width = '70%'; await new Promise(r => setTimeout(r, 40)); build(); ready = true; start(); $('wait').remove(); if (!location.hash.includes('frames')) requestAnimationFrame(loop); } catch (e) { console.error(e); $('wtext').textContent = 'The Arena could not be built. Reload the page, or try another browser.'; } })();
/* For checking single frames: open with #frames */
window.preview = { draw, go: i => go(GAMES[i]), set(o) { if ('level' in o) level = o.level; if ('group' in o) group = o.group; if ('behind' in o) behind = o.behind; ui(); }, run(s) { for (let i = 0; i < s * 60; i++) { simulate(STEP); clock += STEP; Colosseum.frame(clock, STEP); cueFor -= STEP; sayFor = Math.max(0, sayFor - STEP); } eye.jump = true; draw(clock, STEP); }, get ready() { return ready; }, get state() { return { T0, over, kept, n: game.n, team: agents().map(p => [p.n, +p.clean.toFixed(1), p.hearts, p.score, +p.x.toFixed(2), +p.z.toFixed(2)]), end: $('end').innerText }; } };
}
