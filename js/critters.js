/* Critters: three kinds on every home island, more at night. Everybody on an island sees the same ones, at the same spot and doing the same. Only the player of that realm can fight them; for a guest they are peaceful.
   Where they walk follows from the shared clock (`stroll`). The device of the player they belong to works out their fights and tells the others (`tellAll`, `follow`).
   They are peaceful until you come close or hit them. Every attack shows a red shape on the ground first: step out of it, or be in the air when it goes off.
   A beaten critter gives its food (js/food.js) and some of the special good of the realm, and comes back later.
   The shapes come from tools/studio/pets and are packed in assets/critters by pack_critters.py. */
const Critters = (() => {
  const DIR = 'assets/critters/', S = Math.sin, PI = Math.PI, files = {}, HP = [9, 16, 26], GOOD = [1, 2, 3], SIZE = [.4, .44, .52], BACK = 300, LEASH = 5.5, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), dist = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
  /* mv: how it moves in a fight. near: how close it wants to be. a: its attack, T: seconds of warning, r: size of the circle, len and w: size of a stripe, hit: health it takes (1 if not said).
     guard: only open to hits right after its own attack (the number is how much still gets through). hi: what players read when they meet it. */
  const K = {
    hopcap: { mv: 'chase', sp: .4, near: 1.1, a: 'leap', T: .8, r: .3, h: .7, hi: 'Hopcaps jump on your head. Step out of the red circle, then strike.' },
    hedgehog: { mv: 'circle', sp: .6, near: 1.7, a: 'charge', T: .9, len: 2.2, v: 2.7, roll: 1, hi: 'The hedgehog rolls right at you. Step off the red stripe.' },
    truffle: { mv: 'chase', sp: .5, near: 2, a: 'charge', T: .9, len: 3, v: 3.2, hit: 2, hi: 'A truffle hog hits hard. Step aside when it charges, then strike while it is tired.' },
    artichoke: { mv: 'chase', sp: .4, near: .5, a: 'ring', T: .95, r: .5, shield: 1, hi: 'The artichoke closes its leaves and nothing gets through. Strike when it opens.' },
    goat: { mv: 'circle', sp: .7, near: 1.4, a: 'charge', T: .7, len: 1.7, v: 3, n: 2, hi: 'Goats always headbutt twice. Dodge both, then strike.' },
    boar: { mv: 'circle', sp: .7, near: 2.4, a: 'charge', T: 1.05, len: 3.8, v: 4.4, hit: 2, late: .38, hi: 'The boar keeps aiming at you until the last moment. Dodge late!' },
    bao: { mv: 'bounce', sp: 1.15, near: 1.6, a: 'leap', T: .65, r: .28, h: .6, hi: 'Bao buns bounce all over the place. Strike when one lands.' },
    radish: { mv: 'flee', sp: .85, near: 2.2, a: 'charge', T: .65, len: 2.2, v: 3.1, slow: 1.8, hi: 'The radish runs away, then turns around and trips you. Watch for the red stripe.' },
    duck: { mv: 'circle', sp: .55, near: 1.6, a: 'fan', T: 1, n: 1, len: 1.9, w: .46, hit: 2, c: ['#ff6a1f', '#ffd23a'], hi: 'This duck quacks flames. Get out of the red stripe.' },
    pineapple: { mv: 'chase', sp: .62, near: .5, a: 'ring', T: .8, r: .52, spin: 1, hi: 'The pineapple spins with its spikes out. Step back, or use a weapon for far away.' },
    coconut: { mv: 'circle', sp: .5, near: 1.3, a: 'charge', T: .8, len: 1.5, v: 2.2, shell: 1.3, hi: 'The coconut hides in its shell after every hit. Wait until it comes out.' },
    banana: { mv: 'chase', sp: .5, near: 1.2, a: 'charge', T: .6, len: 1.5, v: 5, hit: 2, back: 1, hi: 'Banana snakes strike very fast. Move as soon as you see red.' },
    beetle: { mv: 'chase', sp: .45, near: 1.2, a: 'charge', T: .85, len: 1.7, v: 2.2, hi: 'Crunchy beetles run into you. Step aside, then strike.' },
    lizard: { mv: 'circle', sp: .7, near: 2.4, a: 'dive', T: 1.15, r: .34, hi: 'The sand lizard dives and pops up under you. Leave the red circle.' },
    cactus: { mv: 'chase', sp: .5, near: .5, a: 'ring', T: .95, r: .6, hit: 2, touch: 1, hi: 'A hug from a cactus hurts! Stay away from it and use a weapon for far away.' },
    cod: { mv: 'chase', sp: .42, near: .5, a: 'ring', T: .9, r: .48, spin: 1, hi: 'The walking cod slaps with its tail. Step back when the circle turns red.' },
    grouse: { mv: 'circle', sp: .65, near: 1.4, a: 'fan', T: .9, n: 1, len: 1.7, w: .5, fog: 'snow', c: ['#ffffff', '#dcecfa'], hi: 'Snow grouse kick snow in your face. Do not stand in front of them.' },
    turnip: { mv: 'chase', sp: .34, near: .95, a: 'slam', T: 1.2, r: .62, hit: 2, hi: 'The turnip troll is slow, but its punch is huge. Get far out of the circle.' },
    clam: { mv: 'chase', sp: .4, near: 1, a: 'leap', T: .8, r: .32, h: .35, guard: .001, hi: 'The clam is shut tight. Let it snap at you, then strike while it is open.' },
    shrimp: { mv: 'chase', sp: .6, near: .9, a: 'fan', T: .6, n: 1, len: 1.15, w: .2, times: 3, c: ['#ffffff'], hi: 'The sword shrimp stabs three times in a row. Keep moving.' },
    gull: { mv: 'circle', sp: .95, near: 1.8, alt: .3, a: 'leap', T: .75, r: .34, h: .5, steal: 1, hi: 'That gull wants your credits! If it takes one, beat it to get it back.' },
    chili: { mv: 'circle', sp: 1.35, near: 1.5, a: 'charge', T: .65, len: 1.8, v: 3.2, c: ['#ff6a1f', '#ffd23a'], hi: 'Chili imps run in circles around you. Strike when one stops.' },
    chicken: { mv: 'circle', sp: .8, near: 2.6, a: 'egg', T: 1.3, r: .42, times: 2, hi: 'Smoke chickens lay eggs that go bang. Do not stand near them.' },
    lavacrab: { mv: 'circle', sp: .55, near: .95, a: 'slam', T: 1, r: .55, hit: 2, guard: .3, hi: 'The rock shell of the lava crab stops most hits. Strike while its cracks glow, right after it slams.' },
    moth: { mv: 'circle', sp: .6, near: 1.6, alt: .5, a: 'leap', T: .85, r: .3, h: .2, hi: 'The sky moth flutters out of reach. Strike when it comes down, or shoot it.' },
    puff: { mv: 'chase', sp: .45, near: 1.1, a: 'leap', T: .75, r: .32, h: .6, split: 1, hi: 'The cloud puff splits into two small ones. Beat them both.' },
    chick: { mv: 'chase', sp: .5, near: 1.6, a: 'leap', T: 1.15, r: .46, h: 1.1, hit: 2, swell: 1, hi: 'The balloon chick puffs up and drops on you. Get out from under it.' },
    urchin: { mv: 'chase', sp: .35, near: 1.4, a: 'fan', T: .95, n: 6, len: 1.8, w: .16, all: 1, c: ['#6a3f9a', '#c58be0'], hi: 'The urchin shoots spikes all around. Stand between the red stripes.' },
    squid: { mv: 'circle', sp: .6, near: 2, a: 'spit', T: .95, r: .36, fog: 'ink', c: ['#241a3a', '#3a2a5a'], hi: 'The squid squirts ink on your screen. Leave the red circle.' },
    lobster: { mv: 'chase', sp: .42, near: .9, a: 'slam', T: .95, r: .52, hit: 2, guard: .001, hi: 'The lobster blocks with one claw and hits with the other. Strike right after it hits.' } };
  let data = null, all = {}, list = [], own = -1, zones = [], bombs = [], slowT = 0, foe = null, tick = 0, fogT = 0, prey = pos /* who they fight: you, or on the island of somebody else its player */;
  const load = async () => { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('critters'); return r.json(); }); data.realms.forEach((q, r) => q.list.forEach((d, i) => all[d.id] = Object.assign(d, { r, lv: i }))); };
  const get = r => { const n = data.realms[r].id; if (files[n]) return files[n]; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return files[n] = go(1); };

  /* ---------- Their coat: fur, feathers, scales or leaves on the parts that have it (js/island/look.js), approved by Ethan. The number is the color in the list of the critter ---------- */
  const B = (bit, d, l, w, lift, out) => ({ bit, d, l, w, lift, out }), FEA = B('round', .030, .060, .062, .22), FUR = B('fur', .024, .062, .075, .34), LEAF = B('round', .032, .055, .062, .30), SCA = B('round', .026, .034, .044, .10), NUB = B('stud', .030, .018, .018, 0, 1), NEE = B('spike', .040, .058, .10, 3), PUF = B('puff', .036, .045, .050, 0, 1), GRA = B('needle', .020, .058, .08, .7);
  const CRIT = [[{ 0: B('stud', .05, .02, .02, 0, 1), 3: LEAF, 1: B('stud', .05, .03, .03, 0, 1) }, { 0: NEE, 1: FUR, 3: NEE }, { 0: FUR, 1: FUR, 4: LEAF }], [{ 0: LEAF, 1: LEAF, 3: LEAF, 4: LEAF }, { 0: FUR, 1: FUR, 2: FUR }, { 0: FUR, 1: FUR, 5: LEAF }], [{ 0: B('stud', .06, .010, .010, 0, 1), 1: 0 }, { 2: LEAF, 3: LEAF, 0: 0 }, { 0: FEA, 1: FEA, 5: FEA, 6: FEA, 7: FEA }], [{ 0: NEE, 2: LEAF, 3: LEAF }, { 0: GRA, 1: GRA }, { 0: SCA, 1: SCA }], [{ 0: NUB, 1: SCA, 2: SCA }, { 0: SCA, 2: SCA, 1: 0 }, { 0: NEE, 3: LEAF }], [{ 0: SCA, 2: SCA, 7: SCA }, { 0: FEA, 1: FEA, 2: FEA }, { 2: LEAF, 3: LEAF, 0: 0 }], [{ 0: SCA, 1: SCA }, { 0: NUB, 1: SCA }, { 0: FEA, 3: FEA, 4: FEA }], [{ 0: SCA, 1: LEAF }, { 0: FEA, 1: FEA, 4: FEA }, { 0: NUB, 1: B('stud', .07, .018, .018, 0, 1), 2: 0 }], [{ 0: FUR, 1: FUR, 3: FEA, 4: FEA }, { 0: PUF, 1: PUF }, { 0: FEA, 1: FEA, 3: FEA }], [{ 0: NUB, 1: 0 }, { 0: SCA, 1: NUB }, { 0: NUB, 1: SCA, 2: SCA }]];
  const fine = {}; function dressed(g, d) {
    return fine[d.id] = fine[d.id] || (() => { const P = g.attributes.position.array, k = g.userData.k, dark = d.pal.indexOf('#17120f'), near = d.size[4] * .062, eyes = []; for (let i = 0; i < k.length; i++) if (k[i] == dark) { const e = [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]]; if (!eyes.length || Math.hypot(...e.map((v, a) => v - eyes[eyes.length - 1][a])) > near * .4) eyes.push(e); }
      /* nothing in front of the eyes and the mouth */ const skip = p => eyes.some(e => Math.abs(e[0] - p.x) < near && Math.abs(e[1] - p.y) < near * 1.1 && p.z > e[2] - near * .8 && Math.hypot(e[0] - p.x, e[1] - p.y, e[2] - p.z) < near * 1.7);
      return Look.dress(g, k, d.pal.map((_, i) => 'p' + i), { unit: 1, rich: 1, coat: Object.fromEntries(Object.entries(CRIT[d.r][d.lv]).map(([i, v]) => ['p' + i, v])), skip, most: 420 }).catch(e => { delete fine[d.id]; throw e; }); })();
  }

  /* ---------- Shapes: one mesh each, bent by bones ---------- */
  const shapes = {};
  function shape(b, d) {
    if (shapes[d.id]) return shapes[d.id]; const [at, n, t] = d.at, o1 = at + t * 6, o2 = o1 + n * 6, I = new Uint16Array(b, at, t * 3), P = new Int16Array(b, o1, n * 3), N = new Int8Array(b, o2, n * 3), C = new Uint8Array(b, o2 + n * 3, n), B = new Uint8Array(b, o2 + n * 4, n * 2), W = new Uint8Array(b, o2 + n * 6, n);
    const p = new Float32Array(n * 3), c = new Float32Array(n * 3), si = new Uint8Array(n * 4), sw = new Uint8Array(n * 4), pal = d.pal.map(h => Kit.col(h)); for (let i = 0; i < n * 3; i++) p[i] = P[i] / 32767 * d.q; for (let i = 0; i < n; i++) { pal[C[i]].toArray(c, i * 3); si[i * 4] = B[i * 2]; si[i * 4 + 1] = B[i * 2 + 1]; sw[i * 4] = W[i]; sw[i * 4 + 1] = 255 - W[i]; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3, true)); g.setAttribute('color', new T.BufferAttribute(c, 3)); g.setAttribute('skinIndex', new T.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(sw, 4, true)); g.setIndex(new T.BufferAttribute(I, 1)); g.userData.k = C; return shapes[d.id] = g;
  }
  function model(b, d) {
    const G = new T.Group(), k = d.bones.map(() => new T.Bone()), u = G.userData; u.K = {}; u.h = d.size[4]; d.bones.forEach(([nm, par, x, y, z], i) => { const o = par < 0 ? [0, 0, 0] : d.bones[par].slice(2); k[i].position.set(x - o[0], y - o[1], z - o[2]); k[i].userData.y = k[i].position.y; if (par >= 0) k[par].add(k[i]); u.K[nm] = k[i]; });
    G.add(k[0]); G.updateMatrixWorld(true); const m = u.m = new T.SkinnedMesh(shape(b, d), all[d.id] === d ? Look.mat({ skin: 1 }) : new T.MeshStandardMaterial({ vertexColors: true, roughness: .62, skinning: true })); if (all[d.id] === d) dressed(m.geometry, d).then(q => m.geometry = q).catch(() => {}); m.frustumCulled = false; m.bind(new T.Skeleton(k), new T.Matrix4()); G.add(m); return G;
  }
  /* The same movements as in the studio (tools/studio/pets/page/pets.js). go runs from 0 (standing) to 1 (moving). Gives back how high it hops. */
  function pose(G, gait, t, go) {
    const K0 = G.userData.K, h = G.userData.h, w = t * TAU, r = (n, x = 0, y = 0, z = 0) => { const b = K0[n]; if (b) b.rotation.set(x, y, z); }, up = (n, y) => { const b = K0[n]; if (b) b.position.y = b.userData.y + y; }, both = (n, f) => { r(n + 'l', ...f(1, 0)); r(n + 'r', ...f(-1, PI)); }, br = S(t * 2.2), sway = S(t * 1.7); let y = 0;
    r('tail', .06 * sway, .25 * S(t * 2.3) + go * .12 * S(w)); r('tip', 0, .3 * S(t * 2.3 - .8)); r('head', .035 * br + go * .05 * S(w * 2), .16 * S(t * .6) * (1 - go)); r('body'); up('body', 0);
    if (gait == 'walk' || gait == 'low') { const a = (gait == 'low' ? .42 : .52) * go, W = w * 1.15; both('f', (s, o) => [a * S(W + o)]); both('b', (s, o) => [a * S(W + o + PI * .85)]); up('body', go * .022 * h * Math.abs(S(W)) + .004 * br); r('body', go * .03 * S(W * 2), gait == 'low' ? go * .1 * S(W) : 0, go * .025 * S(W)); }
    else if (gait == 'hop') { const q = t * .8 % 1, air = q < .55 ? S(q / .55 * PI) : 0; y = go * air * h * .75; r('body', go * (air > 0 ? -.28 * Math.cos(q / .55 * PI) : 0)); up('body', .008 * br); }
    else if (gait == 'snail') { r('body', 0, .05 * sway, .02 * S(w * .5)); r('head', .07 * br, .12 * S(t * .8)); }
    else if (gait == 'crab') { const W = w * 1.5; for (let i = 1; i < 5; i++) both('l' + i, (s, o) => [0, go * .28 * S(W + i * 1.7 + o), go * .16 * S(W + i * 1.7 + o + 1.5)]); up('body', go * .015 * S(W * 2) + .006 * br); r('body', 0, 0, go * .03 * S(W)); both('f', (s, o) => [-.08 + .07 * S(t * 2 + o), s * .06 * S(t * 1.3)]); both('st', (s, o) => [.08 * S(t * 1.8 + o), 0, .07 * S(t * 1.3 + o)]); for (let i = 1; i < 6; i++) r('s' + i, .05 * S(t * 1.8 - i * .5), .03 * sway); }
    else if (gait == 'bird') { const a = .5 * go, W = w * 1.2; both('b', (s, o) => [a * S(W + o)]); if (!K0.wl) both('f', (s, o) => [-a * .7 * S(W + o), 0, s * .1 * br]); up('body', go * .02 * h * Math.abs(S(W)) + .005 * br); r('body', 0, 0, go * .05 * S(W)); r('head', -go * .08 * S(W * 2), .22 * S(t * .7) * (1 - go)); }
    else { y = h * .05 * S(t * 1.5); r('body', .05 * S(t * 1.5 + 1), 0, .04 * sway); both('f', (s, o) => [0, .1 * S(t * 2), s * (.22 + .2 * go) * S(t * 2.4 * (1 + go))]); r('tail', (.12 + .22 * go) * S(t * 2.4 * (1 + go))); for (let i = 1; i < 6; i++) r('s' + i, .07 * S(t * 2 - i * .7), .07 * S(t * 1.5 - i * .6)); }
    if (K0.wl) { const fl = gait == 'float' || G.userData.fly, f = t * (fl ? 1.5 : .45 + 1.05 * go) * TAU, a = fl ? .42 : .05 + .37 * go, k = fl ? 0 : 1 - go; both('w', s => [0, s * .8 * k, s * (a * S(f) + .22 * k)]); both('w2', s => [0, s * .55 * k, s * (a * 1.1 * S(f - .8) - .45 * k)]); }
    return y;
  }

  /* ---------- Where they live ---------- */
  /* Open places on the island, away from roads, building spots and trees, that you can walk to */
  function places(l) {
    /* Without what players built or put down, so it is the same list on every device and at every moment */
    const keep = [l.built, l.grid]; l.built = []; l.grid = null; const r = rng(l.id * 131 + 7), P = [], [dx, dz] = toWorld(l, .3, 5.2); for (const [gap, pad] of [[2.6, .8], [2.6, .45], [2, .3]]) for (let k = 0; k < 700 && P.length < 7; k++) { const a = r() * TAU, d = l.R0 * (.3 + .6 * r()), x = Math.cos(a) * d, z = Math.sin(a) * d; if (localHeight(l, x, z) < .42 || roadAt(x, z) < 1.15 || PLOTS.some(p => Math.hypot(p.x - x, p.z - z) < p.r + 1.1)) continue; const [X, Z] = toWorld(l, x, z); if (Math.hypot(Pet.spots(l).home[0] - X, Pet.spots(l).home[1] - Z) < 3.4 || P.some(q => Math.hypot(q[0] - X, q[1] - Z) < gap * l.S) || !free(X, Z, pad) || Math.abs(ground(X + .4, Z) - ground(X, Z)) + Math.abs(ground(X, Z + .4) - ground(X, Z)) > .28 || !Paths.reach(l, X, Z, dx, dz)) continue; P.push([X, Z, roadAt(x, z)]); }
    [l.built, l.grid] = keep; return P;
  }
  const free = (x, z, pad = .1) => ground(x, z) > .06 && solidsAt(x, z).every(s => Math.hypot(s[0] - x, s[1] - z) > s[2] + pad);
  /* When a beaten critter comes back, by realm and place. Kept on this device, so sailing away or reloading does not bring it back sooner. */
  const beat = (() => { try { return JSON.parse(ls.get('ten-critters')) || {}; } catch (e) { return {}; } })(), gonefor = c => { const o = c.of || c; beat[o.at] = Net.now() + BACK * 1000; for (const k in beat) if (!(beat[k] > Net.now())) delete beat[k]; ls.set('ten-critters', JSON.stringify(beat)); };
  async function settleIn(r) {
    own = r; clearZones(); for (const c of list) gone(c); list = []; const l = homeOf(r); let b; try { b = await get(r); } catch (e) { if (own === r) own = -1; return; } if (r !== own || list.length) return;
    /* The first three are always there, the others only at night */
    places(l).forEach(([x, z], n) => add(b, data.realms[r].list[[0, 1, 2, 0, 1, 0, 2][n]], x, z, n > 2, false, me + '-' + r + '-' + n, n));
  }
  /* ---------- The walk of a calm critter: the same on every device, worked out from the clock ---------- */
  const LEG = 7, PACE = .26, dice = (r, n, k, i) => { let h = Math.imul(r * 31 + n * 7 + i + 1, 0x9E3779B1) ^ Math.imul(k | 0, 0x85EBCA6B); h = Math.imul(h ^ h >>> 15, 0x2C1B3C6D); h = Math.imul(h ^ h >>> 12, 0x297A2D39); return ((h ^ h >>> 15) >>> 0) / 4294967296; };
  /* How far it can walk in a straight line, up to n */
  function line(x, z, a, n) { let d = 0, g = ground(x, z); while (d < n) { const e = Math.min(n, d + .06), X = x + S(a) * e, Z = z + Math.cos(a) * e, h = ground(X, Z); if (!free(X, Z, .08) || Math.abs(h - g) > .1) break; d = e; g = h; } return d; }
  /* Where it is now. Every 7 seconds it goes on to another place near its home, around what stands in the way by way of home. */
  function stroll(c) {
    const l = homeOf(own); if (c.map !== l.built) { /* something was built or put down: maybe right on its home */ c.map = l.built; c.legs = {}; [c.hx, c.hz] = c.home; if (!free(c.hx, c.hz, .12)) find: for (let r = .2; r < 2.6; r += .2) for (let i = 0; i < 12; i++) { const x = c.home[0] + S(i * TAU / 12) * r, z = c.home[1] + Math.cos(i * TAU / 12) * r; if (free(x, z, .15)) { c.hx = x; c.hz = z; break find; } } }
    const T0 = Net.now() / 1000 / LEG + c.no * .37, k = Math.floor(T0), stop = k => { const a = dice(own, c.no, k, 0) * TAU, d = line(c.hx, c.hz, a, .25 + .55 * dice(own, c.no, k, 1)); return [c.hx + S(a) * d, c.hz + Math.cos(a) * d]; };
    if (!c.legs[k]) { const A = stop(k), B = stop(k + 1), D = Math.hypot(B[0] - A[0], B[1] - A[1]); c.legs = { [k]: line(...A, Math.atan2(B[0] - A[0], B[1] - A[1]), D) < D ? [A, [c.hx, c.hz], B] : [A, B] }; }
    const P = c.legs[k]; let s = (T0 - k) * LEG * PACE; for (let i = 1; i < P.length; i++) { const [x, z] = P[i - 1], X = P[i][0] - x, Z = P[i][1] - z, d = Math.hypot(X, Z), a = Math.atan2(X, Z); if (s < d) return { x: x + X * s / d, z: z + Z * s / d, a, on: true }; s -= d; if (i == P.length - 1) return { x: x + X, z: z + Z, a: d > .01 ? a : c.a, on: false }; }
  }
  function add(b, d, x, z, night, mini, at, no) {
    const g = model(b, d), s = SIZE[d.lv] * (mini ? .68 : 1), left = at && beat[at] ? (beat[at] - Net.now()) / 1000 : 0, c = { at, no, home: [x, z], fresh: true, atk: 0, buf: b, id: d.id, d, k: K[d.id], g, s, mini, night, hx: x, hz: z, x, z, y: 0, alt: 0, a: x * 7 % TAU, hp: mini ? 4 : HP[d.lv], max: mini ? 4 : HP[d.lv], st: 'idle', t: 1 + x % 2, go: 0, cd: 0, wx: x, wz: z, flash: 0, back: left > 0 ? Math.min(BACK, left) : 0, sq: 1, shT: 0, spinA: 0, key: 'cr' + list.length + (mini ? 'm' + tick : ''), sh: blob(.62 * s, .62 * s), rad: Math.max(.09, (d.size[3] - d.size[0]) * .36 * s) }; g.userData.fly = !!c.k.alt; g.scale.setScalar(s); g.visible = c.sh.visible = false; scene.add(g); list.push(c); return c;
  }
  function gone(c) { scene.remove(c.g); c.g.userData.m.material.dispose(); bin(c.sh); }

  /* ---------- Red shapes on the ground. They lie on the hills and fill up. ---------- */
  function zone(z) {
    const mk = o => { const m = new T.Mesh(new T.BufferGeometry(), new T.MeshBasicMaterial({ color: 0xff2a18, transparent: true, opacity: o, depthWrite: false, depthTest: false, side: T.DoubleSide })); m.frustumCulled = false; m.renderOrder = 6; scene.add(m); return m; }; z.t = 0; z.m = [mk(.95), mk(.36)]; zones.push(z); lay(z); return z;
  }
  function strip(m, pts) { const n = pts.length / 2, P = new Float32Array(n * 6), I = []; pts.forEach((p, i) => { P[i * 3] = p[0]; P[i * 3 + 1] = Math.max(.04, ground(p[0], p[1])) + .025; P[i * 3 + 2] = p[1]; }); for (let i = 0; i < n - 1; i++) I.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); m.geometry.setAttribute('position', new T.BufferAttribute(P, 3)); m.geometry.setIndex(I); }
  function lay(z) {
    const u = clamp(z.t / z.life, .03, 1);
    if (z.r) { const ring = (a, b) => { const p = []; for (let i = 0; i <= 28; i++) { const q = i / 28 * TAU, c = Math.cos(q), s = S(q); p.push([z.x + c * a, z.z + s * a], [z.x + c * b, z.z + s * b]); } return p; }; strip(z.m[0], ring(z.r * .92, z.r)); strip(z.m[1], ring(0, z.r * u)); }
    else { const dx = S(z.a), dz = Math.cos(z.a), at = (d, w) => [z.x + dx * d + dz * w, z.z + dz * d - dx * w], w = z.w / 2, band = (a, b, d) => { const p = []; for (let i = 0; i <= 12; i++) p.push(at(i / 12 * d, a), at(i / 12 * d, b)); return p; }, p = band(-w, -w + .025, z.len), e = [at(z.len, -w), at(z.len - .025, -w), at(z.len, w), at(z.len - .025, w)], o = band(w - .025, w, z.len).reverse(); strip(z.m[0], [...p, ...e, ...o]); strip(z.m[1], band(-w, w, z.len * u)); }
  }
  const within = z => { const x = pos.x - z.x, y = pos.z - z.z; if (z.r) return Math.hypot(x, y) < z.r + .03; const d = x * S(z.a) + y * Math.cos(z.a), w = x * Math.cos(z.a) - y * S(z.a); return d > -.05 && d < z.len + .05 && Math.abs(w) < z.w / 2 + .05; };
  const high = () => (hop.on || hop.up) && hop.y - ground(pos.x, pos.z) > (hop.on ? .1 : 1.5), drop = z => { z.m.forEach(bin); if (z.egg) bin(z.egg); z.egg = null; z.dead = true; };
  const clearZones = c => { zones = zones.filter(z => { if (c && z.c !== c) return true; drop(z); return false; }); };
  function bite(c, n) { if (own !== me || view != 'play' || aboard || pos.x > 500 || !Foes.hurtMe(n)) return false; const q = c.k; if (q.slow) { slowT = q.slow; Armory.pop(V(pos.x, ground(pos.x, pos.z) + .5, pos.z), 'You tripped!', ''); } if (q.fog) blind(q.fog); if (q.steal && my.credits > 0 && !(c.loot > 2)) { my.credits--; c.loot = (c.loot || 0) + 1; hud(); Armory.pop(V(pos.x, ground(pos.x, pos.z) + .5, pos.z), 'It took a credit!', ''); } return true; }
  const V = (x, y, z) => new T.Vector3(x, y, z);
  /* Snow or ink on the screen */
  function blind(k) { const e = $('splat'); e.className = k; e.textContent = ''; for (let i = 0; i < 10; i++) { const b = el('i'), s = 13 + (i * 37 % 22); b.style.cssText = `left:${(i * 29 + 7) % 100}%;top:${(i * 43 + 11) % 92}%;width:${s}vmin;height:${s * .9}vmin`; e.append(b); } fogT = 2.6; }

  /* ---------- What they do ---------- */
  /* A step toward a place, around walls and water. Gives back false when it is stuck. */
  function step(c, x, z, v, dt) { if (c.slow > 0) v *= .45; const d = Math.hypot(x - c.x, z - c.z); if (d < .03) return true; const a = Math.atan2(x - c.x, z - c.z), n = Math.min(d, v * dt); for (const o of [0, .6, -.6, 1.2, -1.2]) { const X = c.x + S(a + o) * n, Z = c.z + Math.cos(a + o) * n; if (free(X, Z, .07) && Math.abs(ground(X, Z) - ground(c.x, c.z)) < .03 + n * 2) { c.x = X; c.z = Z; c.a = turnTo(c.a, a + o, Math.min(1, dt * 9)); c.go = Math.min(1, v * 1.6); return true; } } c.go = 0; return false; }
  /* How far it can go in a direction before something is in the way */
  function reach(c, a, n) { let d = 0; while (d < n && free(c.x + S(a) * (d + .1), c.z + Math.cos(a) * (d + .1), .05)) d += .1; return Math.max(.3, d); }
  const spark = (x, z, y, col, n = 10, v = 1, s = .09) => Arms.burst(x, ground(x, z) + y, z, col, n, v, s);
  const face = (c, dt, k = 8) => c.a = turnTo(c.a, Math.atan2(prey.x - c.x, prey.z - c.z), Math.min(1, dt * k)), toYou = c => Math.atan2(prey.x - c.x, prey.z - c.z);
  function start(c) {
    if (c.dizzy) { c.dizzy = 0; c.st = 'fight'; c.cd = 1.4; Armory.pop(middle(c), 'It missed!', ''); return; }
    const q = c.k, hit = q.hit || 1, a = toYou(c); c.st = 'tell'; c.t = c.T = q.T; c.hitYet = false; if (own === me) { c.atk++; c.from = [c.x, c.z, a, prey.x, prey.z, Net.now()]; }
    if (q.a == 'charge') c.z0 = zone({ c, x: c.x, z: c.z, a, len: reach(c, a, q.len), w: Math.max(.24, c.rad * 1.7), life: q.T, hold: 1 });
    else if (q.a == 'leap') { const D = Math.min(Math.hypot(prey.x - c.x, prey.z - c.z), 2.2), e = Math.min(D, reach(c, a, D)); c.x0 = c.x; c.z0x = c.z; c.lx = c.x + S(a) * e; c.lz = c.z + Math.cos(a) * e; if (D - e > .3) { c.lx = prey.x; c.lz = prey.z; } zone({ c, x: c.lx, z: c.lz, r: q.r, life: q.T, hit }); }
    else if (q.a == 'ring') zone({ c, x: c.x, z: c.z, r: q.r, life: q.T, hit });
    else if (q.a == 'slam') { const d = Math.min(.75, Math.hypot(prey.x - c.x, prey.z - c.z)); zone({ c, x: c.x + S(a) * d, z: c.z + Math.cos(a) * d, r: q.r, life: q.T, hit, dust: 1 }); }
    else if (q.a == 'spit') { zone({ c, x: prey.x, z: prey.z, r: q.r, life: q.T, hit }); c.lx = prey.x; c.lz = prey.z; }
    else if (q.a == 'fan') for (let i = 0; i < q.n; i++) zone({ c, x: c.x, z: c.z, a: a + i * TAU / q.n, len: q.len, w: q.w, life: q.T, hit, blow: q.c });
    else if (q.a == 'dive') { zone({ c, x: prey.x, z: prey.z, r: q.r, life: q.T, hit, dust: 1 }); c.lx = prey.x; c.lz = prey.z; c.x0 = c.x; c.z0x = c.z; spark(c.x, c.z, .05, ['#efcb84', '#c98f4e'], 12, 1, .12); }
    else if (q.a == 'egg') { const m = new T.Mesh(new T.SphereGeometry(.07, 12, 9).scale(.85, 1.1, .85), new T.MeshStandardMaterial({ color: 0xfff2d8, emissive: 0xff5a1f, emissiveIntensity: 0, roughness: .5 })); m.position.set(c.x, ground(c.x, c.z) + .07, c.z); scene.add(m); zone({ c, x: c.x, z: c.z, r: q.r, life: q.T, hit, egg: m }); c.t = .5; }
  }
  /* After its attack a critter is tired for a moment. That is the time to strike. */
  function rest0(c, s) { const q = c.k; if (own !== me) { c.st = 'rest'; c.t = 9; return; } c.n = (c.n || 0) + 1; if (q.n && q.a == 'charge' && c.n < q.n || q.times && c.n < q.times) { if (q.a != 'egg') return start(c); c.st = 'fight'; c.cd = .7; return; } c.n = 0; c.st = 'rest'; c.t = s ?? (c.d.lv == 2 ? 1.5 : 1.25); }
  function act(c, dt) {
    const q = c.k, u = 1 - c.t / c.T;
    if (c.st == 'tell') {
      if (q.a == 'leap') { c.a = turnTo(c.a, Math.atan2(c.lx - c.x0, c.lz - c.z0x), Math.min(1, dt * 9)); const f = clamp((u - .5) / .5, 0, 1); c.x = c.x0 + (c.lx - c.x0) * f; c.z = c.z0x + (c.lz - c.z0x) * f; c.y = f > 0 ? (q.h || .5) * 4 * f * (1 - f) + (1 - f) * c.alt : c.alt; c.sq = f > 0 ? 1.08 : 1 - .22 * S(u * 2 * PI * .5); if (q.swell) c.big = 1 + .45 * Math.min(1, u * 3); }
      else if (q.a == 'charge') { const z = c.z0; if (q.late && c.t > q.late) { z.a = toYou(c); z.len = reach(c, z.a, q.len); } c.a = turnTo(c.a, z.a, Math.min(1, dt * 14)); c.sq = 1 - .12 * u; c.shake = u; if (q.roll) c.spinA += dt * 14 * u; }
      else if (q.a == 'dive') { const f = clamp(u / .18, 0, 1), g = clamp((u - .2) / .6, 0, 1); c.x = c.x0 + (c.lx - c.x0) * g; c.z = c.z0x + (c.lz - c.z0x) * g; c.sink = u > .93 ? (1 - u) / .07 : f; if (g > 0 && g < 1 && S(last * 30) > .3) spark(c.x, c.z, .03, '#efcb84', 1, .5, .1); }
      else { if (q.a != 'fan') face(c, dt, 3); c.sq = 1 - .16 * u; c.shake = u; if (q.spin) c.spinA += dt * (4 + 26 * u * u); c.lift = q.a == 'slam' ? u : 0; if (q.a == 'spit' && u > .62 && !c.shot) { c.shot = true; ball(c, c.lx, c.lz, c.t, q.c[0]); } }
      if (c.t <= 0) { c.shot = false; c.shake = c.lift = c.sink = 0; c.big = c.sq = 1; if (q.a == 'charge') { c.st = 'run'; c.left = c.z0.len; if (q.back) { c.x0 = c.x; c.z0x = c.z; } } else { c.y = 0; if (q.a == 'leap') spark(c.x, c.z, .04, ['#f2e6c8', '#ffffff'], 10, .9, .09); rest0(c); } }
    } else if (c.st == 'run') {
      const v = q.v * dt, z = c.z0; c.x += S(z.a) * v; c.z += Math.cos(z.a) * v; c.left -= v; c.go = 1; if (q.roll) c.spinA += dt * 22; if (q.c && S(last * 40) > 0) spark(c.x, c.z, .06, q.c, 2, .5, .1); if (!c.hitYet && Math.hypot(pos.x - c.x, pos.z - c.z) < c.rad + .11 && !high()) { c.hitYet = true; bite(c, q.hit || 1); }
      if (c.left <= 0) { z.done = true; if (q.back) { c.x = c.x0; c.z = c.z0x; } rest0(c); }
    }
  }
  function ball(c, x, z, life, col) { const m = new T.Mesh(new T.SphereGeometry(.06, 10, 8), new T.MeshStandardMaterial({ color: col, roughness: .4 })); scene.add(m); bombs.push({ m, x0: c.x, z0: c.z, y0: ground(c.x, c.z) + c.y + .16, x, z, y: ground(x, z), t: 0, life: Math.max(.2, life) }); }
  /* Is it open to hits right now? 1 is fully open. */
  const open = c => c.shT > 0 ? 0 : c.k.guard && c.st != 'rest' ? c.k.guard : 1;
  function calmDown(c) { c.st = 'idle'; c.slow = c.dizzy = c.burn = c.tossT = 0; c.hp = c.max; c.t = 2; c.n = 0; c.y = 0; c.shake = c.lift = c.sink = 0; c.big = c.sq = 1; c.shT = 0; c.wx = c.hx; c.wz = c.hz; clearZones(c); }
  function anger(c) { if (c.st != 'idle') return; c.began = last; c.st = 'fight'; c.cd = .8; c.n = 0; const b = 1 << 17 + c.d.lv; if (!(my.met & b)) { my.met |= b; save(); toast(c.k.hi); } }
  function hit(c, n, w) {
    if (c.back || c.st == 'down') return; const y = ground(c.x, c.z) + c.y + c.g.userData.h * c.s, o = w?.pet ? Math.max(.5, open(c)) : open(c), v = +(n * o * Shops.strong).toFixed(2); anger(c); if (v < .5) { Armory.pop(V(c.x, y + .1, c.z), 'Blocked!', ''); spark(c.x, c.z, c.y + .15, ['#ffffff', '#c8d4e0'], 6, 1, .07); return; }
    c.hp -= v; c.flash = 1; Armory.pop(V(c.x, y + .1, c.z), String(Math.max(1, Math.round(v))), 'gold'); if (!w.far && !w.pet) Blow.hit(me, c.x, ground(c.x, c.z) + c.y + .15, c.z); else if (!w.far) spark(c.x, c.z, c.y + .15, ['#ffe08a', '#ffffff'], 9, 1, .08); if (c.k.shell) c.shT = c.k.shell; if (c.st != 'tell' && c.st != 'run') { const a = Math.atan2(c.x - pos.x, c.z - pos.z), X = c.x + S(a) * .1, Z = c.z + Math.cos(a) * .1; if (free(X, Z, .07)) { c.x = X; c.z = Z; } }
    if (c.hp > 0 && c.k.split && !c.mini && c.hp <= c.max / 2) return split(c); if (c.hp <= 0) beaten(c);
  }
  /* What the trick of a mastered skill does to it (js/training.js) */
  function effect(c, fx) {
    if (c.back || c.dead || c.st == 'down') return; const a = Math.atan2(c.x - pos.x, c.z - pos.z), push = n => { if (c.st == 'tell' || c.st == 'run') return; for (let i = 0; i < 8; i++) { const X = c.x + S(a) * n / 8, Z = c.z + Math.cos(a) * n / 8; if (!free(X, Z, .07) || Math.hypot(X - pos.x, Z - pos.z) < c.rad + .2) break; c.x = X; c.z = Z; } };
    if (fx == 'slow') { c.slow = 2.5; spark(c.x, c.z, c.y + .2, ['#a7d86a', '#7a43c4'], 8, .6, .1); } else if (fx == 'dizzy') { c.dizzy = 1; spark(c.x, c.z, c.y + .25, '#efcb84', 14, 1, .1); } else if (fx == 'shove') { push(.8); spark(c.x, c.z, .05, '#ffffff', 12, 1, .1); } else if (fx == 'pull') push(-.4);
    else if (fx == 'burn') { c.burn = 3; c.burnT = .8; } else if (fx == 'toss' && c.st != 'tell' && c.st != 'run') { c.st = 'rest'; c.t = 1.1; c.tossT = .7; spark(c.x, c.z, .05, ['#ffffff', '#cfe2f2'], 14, 1.2, .1); }
  }
  /* The cloud puff turns into two small ones. The food comes when both are beaten. */
  function split(c) { clearZones(c); spark(c.x, c.z, .15, '#ffffff', 18, 1.2, .14); hide(c); c.back = 1e9; const both = [-1, 1].map(s => { const b = add(c.buf, c.d, c.hx, c.hz, false, true); b.x = c.x + s * .22; b.z = c.z; if (!free(b.x, b.z)) b.x = c.x; b.st = 'fight'; b.cd = 1 + s * .4; b.of = c; b.no = c.no + (s < 0 ? 10 : 20); return b; }); c.minis = both; }
  function hide(c) { c.g.visible = c.sh.visible = false; c.fresh = true; }
  function beaten(c) { clearZones(c); c.st = 'down'; c.t = .95; c.y = 0; c.sink = c.shake = c.lift = 0; c.big = c.sq = 1; c.spinA = 0; if (c.of) { const o = c.of; o.minis = o.minis.filter(m => m !== c); if (o.minis.length) return; o.back = BACK; prize(o, c); } else prize(c, c); }
  function prize(c, at) {
    const n = GOOD[c.d.lv]; Ranks.add('critter', [5, 12, 25][c.d.lv]); if (c.d.lv == 2 && c.d.r === me) Monument.trophy(4); Daily.did('critter'); if (c.d.lv == 1 && Daily.hurtAt < (c.began ?? 1e9)) Daily.did('clean'); if (c.d.lv == 2 && Day.dark) Daily.did('night'); gonefor(c); Food.get(c.id); my.res[2] += n; if (c.loot) { my.credits += c.loot; c.loot = 0; } my.beat = num(my.beat) + 1; if (!(my.met & 16384)) my.met |= 16384; save(); const y = ground(at.x, at.z); Armory.pop(V(at.x, y + .42, at.z), '+1 ' + c.d.food, 'gold'); setTimeout(() => Armory.pop(V(at.x, y + .34, at.z), '+' + n + ' ' + RES[2].toLowerCase(), 'gold'), 450);
  }
  function brain(c, dt, D, play) {
    const q = c.k; c.t -= dt; c.go = Math.max(0, c.go - dt * 4); c.flash = Math.max(0, c.flash - dt * 5); if (c.shT > 0) c.shT -= dt; if (c.slow > 0) c.slow -= dt; if (c.burn > 0 && c.st != 'down' && (c.burnT -= dt) <= 0) { c.burn--; c.burnT = .8; c.hp--; c.flash = .6; spark(c.x, c.z, c.y + .15, ['#ff6a1f', '#ffd23a'], 6, .8, .09); if (c.hp <= 0) return beaten(c); }
    if (c.st == 'down') { if (c.t <= 0) { spark(c.x, c.z, .1, ['#ffffff', '#ffe08a'], 16, 1.1, .1); if (c.mini) { gone(c); c.dead = true; } else { hide(c); c.st = 'idle'; if (!c.back) c.back = BACK; } } return; }
    if (c.st == 'idle') {
      c.alt += ((q.alt ? .22 : 0) - c.alt) * Math.min(1, dt * 2); c.y = c.alt; const w = stroll(c), off = Math.hypot(w.x - c.x, w.z - c.z);
      /* On its walk, or on the way back to it after a fight */
      if (c.fresh || off < .06 || (c.lost = (c.lost || 0) + dt) > 5 || !step(c, w.x, w.z, .7, dt)) { c.x = w.x; c.z = w.z; c.a = c.fresh ? w.a : turnTo(c.a, w.a, Math.min(1, dt * 6)); if (w.on) c.go = Math.max(c.go, .4); c.fresh = false; c.lost = 0; }
      if (play && D < 1.35 && !list.some(o => o !== c && !o.of && o.st != 'idle' && o.st != 'down' && !o.back)) anger(c); return;
    }
    if (!play && (aboard || pos.x > 500 || far) || Math.hypot(pos.x - c.hx, pos.z - c.hz) > LEASH + 2 || Math.hypot(c.x - c.hx, c.z - c.hz) > LEASH) { if (c.mini) { const o = c.of; if (o.minis) for (const m of o.minis) { gone(m); m.dead = true; clearZones(m); } o.minis = null; o.back = 0; calmDown(o); o.x = o.hx; o.z = o.hz; return; } return calmDown(c); }
    if (q.touch && D < c.rad + .12 && !high()) bite(c, 1); if (c.st == 'tell' || c.st == 'run') return act(c, dt);
    if (c.st == 'rest') { c.alt += (0 - c.alt) * Math.min(1, dt * 6); c.y = c.alt; if (c.tossT > 0) { c.tossT -= dt; c.y += S(Math.max(0, c.tossT) / .7 * PI) * .45; } if (c.t <= 0) { c.st = 'fight'; c.cd = [1.1, .9, .75][c.d.lv]; if (q.shield) c.shT = 1.9; } return; }
    /* Getting into place for the next attack */
    c.cd -= dt; c.alt += ((q.alt || 0) - c.alt) * Math.min(1, dt * 3); c.y = c.alt; if (c.shT > 0) { c.go = 0; return; } const a = Math.atan2(c.x - pos.x, c.z - pos.z);
    if (q.mv == 'flee' && c.cd > 0) { if (D < 2.4) step(c, pos.x + S(a + .5) * 3, pos.z + Math.cos(a + .5) * 3, q.sp, dt); else face(c, dt); }
    else if (q.mv == 'circle' && D < q.near + .5) step(c, pos.x + S(a + .7) * q.near * .8, pos.z + Math.cos(a + .7) * q.near * .8, q.sp, dt); else if (q.mv == 'bounce') { if (!(c.bT > 0)) { c.bT = .55; const b = Math.random() * TAU; c.wx = pos.x + S(b) * 1; c.wz = pos.z + Math.cos(b) * 1; } c.bT -= dt; step(c, c.wx, c.wz, q.sp, dt); c.y = .3 * Math.max(0, S((1 - c.bT / .55) * PI)); }
    else if (D > q.near * .75) step(c, pos.x, pos.z, q.sp, dt); else face(c, dt);
    if (c.cd <= 0 && D < (q.a == 'ring' ? q.r * .95 : q.near + .25) && play && (q.mv != 'bounce' || c.y < .05)) { c.y = c.alt; start(c); }
  }
  function draw(c, dt, t) {
    const G = c.g, u = G.userData, q = c.k, kk = u.K, still = c.st == 'rest' || c.st == 'down', y0 = pose(G, c.d.gait, t + c.hx, still ? 0 : c.go), gy = ground(c.x, c.z), shut = c.shT > 0 || q.guard && q.guard < .1 && !still; c.shut = (c.shut || 0) + ((shut ? 1 : 0) - (c.shut || 0)) * Math.min(1, dt * 14);
    const s = c.s * (c.big || 1), f = c.flash; let ry = c.a, rx = 0, rz = 0, y = gy + c.y + y0 * s; if (c.shake) rz = S(t * 55) * .05 * c.shake; if (q.roll && (c.st == 'tell' || c.st == 'run')) { kk.body.rotation.x = c.spinA; } else if (q.spin && c.st == 'tell') ry += c.spinA; if (c.st == 'rest') { rz = S(t * 7) * .1; rx = .08; } if (c.lift && kk.fl) { kk.fl.rotation.x = kk.fr.rotation.x = -2.1 * c.lift; }
    /* Shut: the clam, the lobster's claws, the artichoke's leaves and the coconut */
    if (c.id == 'clam') kk.head.rotation.x = -.55 * (1 - c.shut); else if (c.id == 'lobster' && !c.lift) { kk.fl.rotation.x -= .5 * c.shut; } else if (q.shield || q.shell) c.sq = Math.min(c.sq || 1, 1 - .3 * c.shut); if (c.sink) y -= u.h * s * 1.15 * c.sink;
    let k = 1; if (c.st == 'down') { const v = 1 - c.t / .95; rz = Math.min(1, v * 2.6) * PI * .96; y += S(Math.min(1, v * 2.6) * PI) * .16 + u.h * s * .8 * Math.min(1, v * 2.6); k = v > .75 ? Math.max(.01, (1 - v) * 4) : 1; } const w = 1 + .22 * f, sq = (c.sq || 1) * (1 - .22 * f);
    G.position.set(c.x, y, c.z); G.rotation.set(rx, ry, rz, 'YXZ'); G.scale.set(s * k * w * (2 - sq > 1 ? Math.sqrt(1 / sq) : 1), s * k * sq, s * k * w); u.m.material.emissive.setRGB(f * .5 + (c.id == 'lavacrab' && c.st == 'rest' ? .5 + .2 * S(t * 9) : 0), f * .35 + (c.id == 'lavacrab' && c.st == 'rest' ? .12 : 0), f * .25);
    c.sh.position.set(c.x, gy + .014, c.z); c.sh.scale.setScalar(Math.max(.3, 1 - c.y * .5) * (c.sink > .5 ? .01 : 1));
  }
  /* ---------- The same fights on every screen ---------- */
  const STATE = ['idle', 'fight', 'tell', 'run', 'rest', 'down', 'split']; let sentAt = 0, sentF = 'null', sentB = 'null';
  /* What the others need to know. `cr`: every critter that is not calm: [number, state, x, z, direction, health, height, shut, attack, and where that attack began: x, z, player x, player z, when].
     `cb`: the ones that are beaten: [number, when it comes back]. */
  function tellAll() {
    if (last - sentAt < .12) return; sentAt = last; if (!others().length) { sentF = sentB = ''; return; } const f = v => +v.toFixed(2), F = [], B = [], k0 = me + '-' + me + '-', t = Net.now();
    if (own === me && others().some(Visit.here)) for (const c of list) { const st = c.back > 1e6 ? 6 : c.dead || c.back && c.st != 'down' ? 0 : STATE.indexOf(c.st); if (st < 1) continue; const o = c.from || [c.x, c.z, c.a, c.x, c.z, 0], air = st == 2 || st == 3; F.push([c.no, st, f(air ? o[0] : c.x), f(air ? o[1] : c.z), f(st == 3 ? c.z0.a : air ? o[2] : wrap(c.a)), f(Math.max(0, c.hp)), air ? 0 : f(c.y), c.shT > 0 ? 1 : 0, c.atk, f(o[3]), f(o[4]), Math.round(o[5])]); }
    for (const k in beat) if (k.startsWith(k0) && beat[k] > t) B.push([+k.slice(k0.length), Math.round(beat[k])]);
    const a = JSON.stringify(F.length ? F : null), b = JSON.stringify(B.length ? B : null); if (a !== sentF) { sentF = a; say({ cr: JSON.parse(a) }); } if (b !== sentB) { sentB = b; say({ cb: JSON.parse(b) }); }
  }
  /* A page in the background stands still, so its fights are over for the others */
  document.addEventListener('visibilitychange', () => { if (document.hidden && my && sentF != 'null') { sentF = 'null'; say({ cr: null }); } });
  /* On the island of somebody else: what its player tells. Gives back the fights by number, and when beaten ones come back. */
  function news() {
    const q = others().find(p => p.presence.r === own)?.presence, F = {}, B = {}, near = (x, z) => { const l = homeOf(own); return Math.hypot(x - l.x, z - l.z) < l.R + 9; };
    if (Array.isArray(q?.cr)) for (const e of q.cr.slice(0, 21)) if (Array.isArray(e) && e.length == 12 && e.every(v => typeof v == 'number' && isFinite(v)) && STATE[e[1]] && near(e[2], e[3]) && near(e[9], e[10])) F[e[0]] = e; if (Array.isArray(q?.cb)) for (const e of q.cb.slice(0, 7)) if (Array.isArray(e)) B[e[0]] = Math.min(BACK, (num(e[1]) - Net.now()) / 1000);
    for (const n in F) { const c = list.find(c => c.no === n % 10); if (n > 9 && n < 30 && F[n][1] != 5 && c?.k.split && !list.some(c => c.no === +n)) { const b = add(c.buf, c.d, F[n][2], F[n][3], false, true, null, +n); b.st = 'fight'; b.atk = F[n][8]; b.fresh = false; } }
    return { F, B, q };
  }
  function follow(c, e, q, dt) {
    const st = STATE[e[1]], y0 = c.y; c.t -= dt; c.go = Math.max(0, c.go - dt * 4); c.flash = Math.max(0, c.flash - dt * 5); const hp = clamp(e[5], 0, c.max); if (c.g.visible && hp < c.hp - .01) { c.flash = 1; Armory.pop(V(c.x, ground(c.x, c.z) + c.y + c.g.userData.h * c.s + .1, c.z), String(Math.max(1, Math.round(c.hp - hp))), ''); Blow.hit(nearLand(c.x, c.z).l.i, c.x, ground(c.x, c.z) + c.y + .15, c.z); } c.hp = hp;
    if (st == 'split') { if (c.st != 'split') { clearZones(c); if (c.g.visible) spark(c.x, c.z, .15, '#ffffff', 18, 1.2, .14); c.st = 'split'; } return hide(c); }
    if (st == 'down') { if (c.st != 'down') { clearZones(c); c.st = 'down'; c.t = .95; c.y = 0; c.sink = c.shake = c.lift = 0; c.big = c.sq = 1; c.spinA = 0; } c.x += (e[2] - c.x) * Math.min(1, dt * 9); c.z += (e[3] - c.z) * Math.min(1, dt * 9); if (c.t <= 0) hide(c); return; }
    prey = c.k.late ? { x: num(q.x), z: num(q.z) } : { x: e[9], z: e[10] };
    if (st == 'tell' && c.atk !== e[8]) { if (c.k.a != 'egg') clearZones(c); /* an egg goes off later */ c.sink = c.shake = c.lift = 0; c.shT = 0; c.shot = false; c.big = c.sq = 1; c.dizzy = 0; c.x = e[2]; c.z = e[3]; start(c); const ago = clamp((Net.now() - e[11]) / 1000, 0, c.T); c.t -= ago; for (const z of zones) if (z.c === c) z.t += ago; }
    c.atk = e[8]; c.fresh = false; if (c.st == 'tell' || c.st == 'run') { if (st == 'run' && c.z0) c.z0.a = e[4]; return act(c, dt); }
    const k = Math.min(1, dt * 9), d = Math.hypot(e[2] - c.x, e[3] - c.z); if (d > 3) { c.x = e[2]; c.z = e[3]; } else { c.x += (e[2] - c.x) * k; c.z += (e[3] - c.z) * k; } if (st == 'tell' || st == 'run') return; c.st = st; c.a = turnTo(c.a, e[4], k); c.y = y0 + (clamp(e[6], 0, 2) - y0) * Math.min(1, dt * 14); c.alt = c.y; c.shT = e[7] ? 1 : 0; if (d > .02) c.go = Math.max(c.go, Math.min(1, d * 6)); c.shake = c.lift = c.sink = 0; c.big = c.sq = 1;
  }
  function frame(dt, t) {
    slowT = Math.max(0, slowT - dt); if (fogT > 0) { fogT -= dt; $('splat').style.opacity = Math.min(1, fogT); if (fogT <= 0) $('splat').className = $('splat').textContent = ''; }
    if (!my || view == 'start' || !data) return; const q = pos.x < 500 && !far ? nearLand(pos.x, pos.z) : null, home = q?.l.kind == 'home' && q.d < 16 && own === q.l.i; if (q?.l.kind == 'home' && q.d < 16 && own !== q.l.i) settleIn(q.l.i); const play = view == 'play' && !aboard && home && own === me && !rest && !Lift.on, armed = play && !Pet.riding; /* as a guest you only look. While you ride they leave you alone, until your pet attacks them */ foe = null; let fd = 3.2; tick++; prey = pos; tellAll(); const N = home && own !== me ? news() : null, clock = Net.now() / 1000 % 36000; /* so they breathe and hop at the same moment too */
    for (const c of list) {
      if (c.dead) continue; const e = N?.F[c.no], D = Math.hypot(c.x - pos.x, c.z - pos.z);
      if (N) { /* somebody else's island */
        if (c.mini && !e) { clearZones(c); gone(c); c.dead = true; continue; } if (!e) { if (c.st == 'down' && c.t > 0) { c.t -= dt; draw(c, dt, clock); continue; } if (c.st != 'idle') calmDown(c); c.back = N.B[c.no] > 0 ? N.B[c.no] : 0; if (c.back) { hide(c); continue; } }
      } else if (c.back && !(c.st == 'down')) { const b = c.at && beat[c.at] > Net.now() ? (beat[c.at] - Net.now()) / 1000 : 0; if ((c.back = b || c.back - dt) <= 0) { c.back = 0; c.minis = null; calmDown(c); } hide(c); continue; }
      const on = home && (!c.night || Day.dark || c.st != 'idle' || e); if (!on || D > 20) { if (c.st != 'idle' && c.st != 'down') calmDown(c); if (c.st == 'down') { c.st = 'idle'; c.back = c.back || BACK; } hide(c); if (D > 20 && c.st == 'idle' && !c.back) [c.x, c.z] = e ? [e[2], e[3]] : [c.hx, c.hz]; continue; }
      if (e) { follow(c, e, N.q, dt); if (c.st == 'split' || c.st == 'down' && c.t <= 0) continue; } else if (view == 'play' || c.st == 'down' || c.st == 'idle') brain(c, dt, D, armed || play && c.st != 'idle'); if (c.dead || c.back && c.st != 'down') continue; c.g.visible = c.sh.visible = true; draw(c, dt, clock); const war = c.st != 'idle' && c.st != 'down'; if (armed && c.st != 'down' && D - (war ? 1 : 0) < fd) { fd = D - (war ? 1 : 0); foe = c; }
      if (D < 3.4 && view == 'play' && c.st != 'down') label(c.key, c.d.name + (war ? '  ' + Math.ceil(c.hp) + ' of ' + c.max : ''), c.x, ground(c.x, c.z) + c.y + c.g.userData.h * c.s * (c.big || 1) + .1, c.z, war ? 'foe' : '');
    }
    if (list.some(c => c.dead)) list = list.filter(c => !c.dead);
    if (view == 'play') for (const z of zones) { z.t += dt; if (z.egg) { const u = z.t / z.life; z.egg.scale.setScalar(1 + .12 * u * S(t * (10 + 30 * u))); z.egg.material.emissiveIntensity = u * .9; } if (z.hold) { if (z.done || z.c.st != 'tell' && z.c.st != 'run') drop(z); else if (z.t < z.life + .1) lay(z); continue; } if (z.t < z.life) { lay(z); continue; }
      if (within(z) && !high()) bite(z.c, z.hit); if (z.dust) spark(z.x, z.z, .04, ['#d8c49a', '#ffffff'], 16, 1.3, .11); if (z.blow) for (let i = 1; i < 9; i++) spark(z.x + S(z.a) * z.len * i / 9, z.z + Math.cos(z.a) * z.len * i / 9, .1, z.blow, z.w > .3 ? 5 : 2, .5, z.w > .3 ? .17 : .09); if (z.egg) { bin(z.egg); spark(z.x, z.z, .1, ['#ff6a1f', '#ffd23a', '#555555'], 22, 1.5, .15); z.egg = null; } drop(z); }
    zones = zones.filter(z => !z.dead);
    for (let i = bombs.length - 1; i >= 0; i--) { const b = bombs[i]; b.t += dt; const u = b.t / b.life; if (u >= 1) { spark(b.x, b.z, .06, '#3a2a5a', 14, 1, .12); bin(b.m); bombs.splice(i, 1); continue; } b.m.position.set(b.x0 + (b.x - b.x0) * u, b.y0 + (b.y - b.y0) * u + S(u * PI) * .35, b.z0 + (b.z - b.z0) * u); }
  }
  /* What a weapon would hit: the best one in reach and more or less in front of you */
  function aim(reach0) { let best = null, bs = 1e9; if (own !== me) return null; /* only their own player can fight them */ for (const c of list) { if (c.dead || c.back || c.st == 'down' || !c.g.visible || c.sink > .5) continue; const d = Math.hypot(c.x - pos.x, c.z - pos.z) - c.rad, off = Math.abs(wrap(Math.atan2(c.x - pos.x, c.z - pos.z) - pos.a)), s = d + off * .25 - (c.st != 'idle' ? .6 : 0); if (d < reach0 && s < bs) { bs = s; best = c; } } return best && { c: best, d: Math.hypot(best.x - pos.x, best.z - pos.z) - best.rad }; }
  const middle = c => V(c.x, ground(c.x, c.z) + c.y + c.g.userData.h * c.s * .5, c.z);
  /* The place of the closest one, for the guide */
  const nearest = () => { const q = list.filter(c => !c.back && !c.dead && (!c.night || Day.dark)).sort((a, b) => dist(a, pos) - dist(b, pos))[0]; return q ? [q.x, q.z] : null; };
  /* The toughest critter of a realm, for the monument */
  const boss = r => data.realms[r].list[2], shapeOf = r => get(r).then(b => ({ b, d: { slots: boss(r).pal.map(() => ''), ...boss(r) } })), nameOf0 = r => boss(r).name;
  const modelOf = id => get(all[id].r).then(b => model(b, all[id]));
  return { shapeOf, modelOf, model, pose, nameOf: nameOf0, load, frame, aim, hit, effect, middle, nearest, get all() { return all; }, get list() { return list; }, get foe() { return foe; }, get fighting() { return !!foe && foe.st != 'idle'; }, get slow() { return slowT > 0; }, K, /* for testing */ start, anger, places, stroll, get own() { return own; } };
})();
