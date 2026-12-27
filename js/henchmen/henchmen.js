/* The henchmen of the mini games: every realm has five, and each one stars in one Player vs NPC game. All of them are menacing.
   (The henchmen you meet in the open world are in js/island/beasts.js and js/foes.js.)
   A realm is only loaded when it is needed. A mini game uses them like this:
     await Henchmen.load('volcano', 'kilnguard');             one henchman: body, moves and lines. Without a name: the whole realm
     const h = Henchmen.make('kilnguard'); scene.add(h.g);    a henchman, facing +z, feet at y = 0, 4 to 7 times as tall as a player
     h.play('strike', { hit: () => boom() });                 do a move. `hit` runs at the moment it lands, `end` when it is over
     h.tick(dt);                                              every frame, in seconds
     load and make 'vineviper_long' for a snake that is stretched out, and call h.slither(track) every frame, see make()
     h.say('win');                                            the next line of that kind, as plain text
     Henchmen.plan('kilnguard', 1, seed);                     everything they will do in a 45 second game: level 0 easy, 1 normal, 2 hard
   The same seed gives the same plan, so every player gets the same challenge.
   Bodies are sculpted in tools/studio/henchmen (assets/henchmen, never edit those by hand). They never squash or stretch: only joints turn.

   How moves are written: a move is a row of beats with | between them. A beat is its seconds, marks, and the pose it goes to:
     '.5 crouch cockR twR|.14! fwd1.5 reachR1.2 twL|.3 =|.5 -'
   Marks: ! strikes (starts slow, lands hard, counts as a hit)   ^ shoots out and slows down   > steady   ~ trembles, eyes burn
   A pose is a row of words from BODY and SIDE below, each with L or R behind it if it has a side, and a number for how much (1 if there is none).
   = keeps the last pose (more words are added to it), - stands at rest. spin, flip and roll count whole turns and carry on from beat to beat. */
const Henchmen = (() => {
  const T = THREE, PI = Math.PI, TAU = PI * 2, sin = Math.sin, cos = Math.cos, all = {}, LEN = 45, LEVELS = ['Easy', 'Normal', 'Hard'], base = document.currentScript.src.replace(/[^/]*$/, ''), bin = base + '../../assets/henchmen/';
  const REALMS = { mushroom: 'Mushroom forest', greek: 'Greek and Roman', china: 'Chinese temple', jungle: 'Jungle', desert: 'Desert', viking: 'Viking', pirate: 'Pirate cove', volcano: 'Volcano forge', sky: 'Sky islands', sea: 'Undersea' };
  const clamp = x => Math.max(0, Math.min(1, x)), smooth = x => x * x * (3 - 2 * x), fract = x => x - Math.floor(x);
  const lots = seed => () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

  /* ---------- The words of a pose. Each one turns some joints; angles in radians, distances in the units of the body ---------- */
  const BODY = {
    crouch: { cy: -.34, bend: .16 }, press: { cz: .4 }, shift: { cx: .32 }, lean: { rx: .4 }, rear: { rx: -.72, ff: 1 }, bank: { rz: -.32 }, tw: { ry: .3, tw: .5 }, face: { ry: 1 }, bend: { bend: .55 },
    nod: { nk: .28, hd: .36 }, low: { nk: .72, hd: -.5 }, look: { hy: .65 }, tilt: { hz: -.42 }, jaw: { jaw: .62 }, up: { up: 1 }, fwd: { gz: 1 }, go: { gx: 1 },
    fall: { fz: -1.42 }, drop: { fx: 1.42 }, keel: { fx: -1.42 }, tail: { tx: .3 }, lash: { ty: .42 }, curl: { tx: .62 }, wave: { wv: 1 }, dark: { lit: -1 }, burn: { lit: 1 }, flap: { fl: 1 }, beat: { fr: 1 },
    gun: { gun: -.5 }, kickback: { gun: -.3, gk: 1 }, bell: { bell: .28 }, bag: { bag: .25 }, lure: { lure: .8 }, fuse: { fuse: .5 }, shield: { shield: .6 }, grip: { cv: .55 }, whirl: { ky: .6 }, spine: { sp: 1 }
  };
  const SIDE = {
    raise: { ax: -2.5, e: -.3 }, wide: { az: 1.25, e: -.25 }, reach: { ax: -1.45, e: .15 }, guard: { ax: -.75, e: -1.5 }, cock: { ax: .75, az: .6, e: -1.35 }, cross: { ax: -1.15, ay: -.95, e: -.35 }, drag: { ax: .55, az: .2 }, grab: { ax: -1.2, az: .25, e: -.8 }, pound: { ax: -.7, az: .1, e: -.15 }, flex: { az: 1.1, e: -1.9 },
    wup: { wz: .8 }, wdn: { wz: -.75 }, wfwd: { wy: -.75 }, wback: { wy: .7, wf: -.35 }, cloak: { wy: -.55, wf: 1, wz: -.2 },
    paw: { fy: .95, fz: .5 }, swipe: { fy: .5, fz: 1, fx: -1 }, claws: { fy: .7, fz: 1.1 }, plant: { fz: .55 }, dig: { fz: -.6, fy: .12 }, stomp: { by: .95, bz: .35 }, step: { bz: .6 }, kick: { by: .8, bz: -1.1 }, talon: { by: .25, bz: 1.3 }, trail: { by: .45, bz: -.8 },
    fore: { l0y: 1.5, l0z: .7 }, mid: { l1y: 1.1, l1x: .3 }, hind: { l2y: 1, l2z: -.4 }, stab: { l0y: .3, l0z: 1.3, l0x: -.4 }, claw: { c: .55 },
    tf: { k0: 1.5 }, ts: { k1: 1.3 }, tb: { k2: 1.3 }, tr: { k3: 1.4 }, tall: { k0: .8, k1: .8, k2: .8, k3: .8 }, hyd: { yx: .5 }, hup: { yx: -.4, yy: .25 }, hin: { yy: -.5 }, hj: { yj: .7 }
  };
  const CH = [...new Set(Object.values(BODY).flatMap(Object.keys)), 'spin', 'flip', 'roll', 'shake']; for (const s of 'LR') for (const c of new Set(Object.values(SIDE).flatMap(Object.keys))) CH.push(c + s);
  const N = CH.length, I = Object.fromEntries(CH.map((c, i) => [c, i])), TURNS = { spin: I.spin, flip: I.flip, roll: I.roll }, MIRROR = { bank: 1, tw: 1, shift: 1, look: 1, tilt: 1, go: 1, fall: 1, lash: 1, face: 1, whirl: 1, spin: 1, roll: 1 };
  function pose(words, last, put) {
    const p = words[0] == '=' ? last.slice() : new Float32Array(N); if (words[0] != '=') for (const k in TURNS) p[TURNS[k]] = last[TURNS[k]]; p[I.shake] = 0;
    for (const w of words) {
      if (w == '=' || w == '-' || !w) continue; const m = /^([a-z]+)([LR]?)(-?[\d.]*)$/.exec(w), n = m && m[1]; if (!m || !(BODY[n] || SIDE[n] || TURNS[n])) throw Error('No such pose word: ' + w); let k = m[3] ? +m[3] : 1;
      if (TURNS[n]) p[TURNS[n]] += k * TAU * (m[2] == 'R' ? -1 : 1); else if (BODY[n]) { if (m[2] && !MIRROR[n]) throw Error(w + ' has no sides'); if (m[2] == 'R') k = -k; for (const c in BODY[n]) p[I[c]] += BODY[n][c] * k; } else for (const s of m[2] || 'LR') for (const c in SIDE[n]) p[I[c + s]] += SIDE[n][c] * k;
    }
    return put ? put(p) || p : p;
  }
  function compile(text, tempo = 1, stay) {
    const out = []; let last = new Float32Array(N), t = 0; const beat = s => { const m = /^\s*([\d.]+)([!^>~]*)\s*(.*?)\s*$/.exec(s); if (!m) throw Error('Not a beat: ' + s); const d = +m[1] * tempo, p = pose(m[3].split(/\s+/), last); if (m[2].includes('~')) p[I.shake] = 1; out.push({ t, d, k: m[2].replace('~', ''), a: last, b: p }); last = p; t += d; };
    text.split('|').forEach(beat); if (!stay && last.some((x, i) => x && !Object.values(TURNS).includes(i))) beat('.45 -');
    return { beats: out, d: Math.round(t * 1000) / 1000, hits: out.filter(b => b.k == '!').map(b => b.t + b.d).filter((x, i, l) => !i || x - l[i - 1] > .13).map(x => x / t) };
  }
  const EASE = { '': smooth, '!': x => .12 * x + .88 * x * x * x, '^': x => 1 - (1 - x) ** 2.6, '>': x => x };
  function sample(beats, t, out) { let i = 0; while (i < beats.length - 1 && t >= beats[i].t + beats[i].d) i++; const b = beats[i], x = (EASE[b.k] || smooth)(clamp((t - b.t) / b.d)); for (let c = 0; c < N; c++) out[c] = b.a[c] + (b.b[c] - b.a[c]) * x; return out; }

  /* ---------- Loading ---------- */
  const got = {}, geos = {}, data = {}; let index = null;
  const once = (k, f) => got[k] = got[k] || f().catch(e => { delete got[k]; throw e; });
  const script = f => once(f, () => new Promise((ok, no) => { const s = document.createElement('script'); s.src = base + f + (typeof VER == 'string' ? VER : ''); s.onload = ok; s.onerror = () => no(Error('Could not load ' + f)); document.head.append(s); }));
  const file = async (f, how) => { const r = await fetch(bin + f + (typeof VER == 'string' ? VER : '')); if (!r.ok) throw Error('Could not load ' + f); return r[how](); };
  const LIN = Float32Array.from({ length: 256 }, (_, i) => (i / 255) ** 2.2);
  async function body(id) {
    const m = index[id], b = await file(id + '.bin', 'arrayBuffer'), n = m.v, g = new T.BufferGeometry(); let o = 0; const take = (A, k) => { const a = new A(b, o, k); o += a.byteLength; return a; }, set = (name, a, k, norm) => g.setAttribute(name, new T.BufferAttribute(a, k, norm));
    g.setIndex(new T.BufferAttribute(take(Uint16Array, m.t * 3), 1)); set('position', Float32Array.from(take(Int16Array, n * 3), x => x / 32767 * m.s), 3); set('normal', take(Int8Array, n * 3), 3, true); set('color', Float32Array.from(take(Uint8Array, n * 3), x => LIN[x]), 3);
    set('skinIndex', Uint16Array.from(take(Uint8Array, n * 4)), 4); set('skinWeight', take(Uint8Array, n * 4), 4, true); const shine = take(Uint8Array, n), glow = take(Uint8Array, n), fx = new Uint8Array(n * 2); for (let i = 0; i < n; i++) { fx[i * 2] = shine[i]; fx[i * 2 + 1] = glow[i]; } set('fx', fx, 2, true);
    geos[id] = g; data[id] = m;
  }
  const load = async (realm, ...only) => { index = await once('index', () => file('index.json', 'json')); await script(realm + '.js'); await Promise.all(list(realm).flatMap(c => only.length ? [c.id, c.id + '_long'].filter(i => only.includes(i)) : [c.id]).map(i => { const c = i.replace('_long', ''); data[c] = data[c] || index[c]; return once('body ' + i, () => body(i)); })); return list(realm); };

  /* ---------- A body: skin over a skeleton ---------- */
  function skinOf(lit) {
    const m = new T.MeshStandardMaterial({ vertexColors: true, roughness: .78, skinning: true });
    m.onBeforeCompile = s => { s.uniforms.lit = lit; s.vertexShader = 'attribute vec2 fx;varying vec2 vF;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvF=fx;'); s.fragmentShader = 'varying vec2 vF;uniform float lit;\n' + s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb*=mix(1.,min(1.,.1+lit),smoothstep(.2,.5,vF.y));').replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(roughness,.22,vF.x);').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=diffuseColor.rgb*vF.y*1.6*lit;'); };
    m.customProgramCacheKey = () => 'henchman'; return m;
  }
  let glowTex = null; const soft = () => { if (glowTex) return glowTex; const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), q = x.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, '#fff'); q.addColorStop(.25, '#ffffffa0'); q.addColorStop(1, '#ffffff00'); x.fillStyle = q; x.fillRect(0, 0, 64, 64); return glowTex = new T.CanvasTexture(c); };
  const v1 = new T.Vector3(), v2 = new T.Vector3(), v3 = new T.Vector3(), pole = new T.Vector3(), q1 = new T.Quaternion(), q2 = new T.Quaternion(), eu = new T.Euler(), X = new T.Vector3(1, 0, 0), Y = new T.Vector3(0, 1, 0), ID = new T.Quaternion(), q4 = new T.Matrix4();
  function rig(c, n, id) {
    const m = data[id], lit = { value: 1 }, pivot = new T.Group(), names = m.b.map(b => b[0]), at = m.b.map(b => new T.Vector3(b[2], b[3], b[4])), par = m.b.map(b => b[1]), J = Object.fromEntries(names.map((x, i) => [x, i]));
    const bones = m.b.map((b, i) => { const o = new T.Bone(); o.name = b[0]; if (par[i] >= 0) { bones0[par[i]].add(o); o.position.copy(at[i]).sub(at[par[i]]); } bones0[i] = o; return o; }); bones0.length = 0;
    const mesh = new T.SkinnedMesh(geos[id], skinOf(lit)); mesh.castShadow = mesh.receiveShadow = true; mesh.frustumCulled = false; mesh.add(bones[0]); mesh.bind(new T.Skeleton(bones, at.map(p => new T.Matrix4().makeTranslation(-p.x, -p.y, -p.z))), new T.Matrix4()); pivot.add(mesh);
    const glow = (m.eyes || []).map(([b, x, y, z, r, col]) => { const s = new T.Sprite(new T.SpriteMaterial({ map: soft(), color: new T.Color(col), transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending })); s.position.set(x, y, z + r * .6).sub(at[J[b]]); s.scale.setScalar(r * 4.6); s.visible = false; bones[J[b]].add(s); return s; });
    const P = at.map(p => p.clone()), Q = at.map(() => new T.Quaternion()), hips = at[J.hips], legs = {}, order = m.legs.map(l => l[0]);
    m.legs.forEach((l, i) => { const [a, b, f] = l.map(x => J[x]), up = at[b].clone().sub(at[a]), dn = at[f].clone().sub(at[b]), line = at[f].clone().sub(at[a]).normalize(), pl = up.clone().addScaledVector(line, -up.dot(line)); if (pl.length() < .02) pl.set(0, 0, 1); const side = l[0].includes('R') ? 'R' : 'L', kind = /^l/.test(l[0]) ? l[0].slice(0, 2) : l[0][0], bug = kind[0] == 'l';
      legs[a] = { a, b, f, la: up.length(), lb: dn.length(), ud: up.normalize(), ld: dn.normalize(), pole: pl.normalize(), kind, side, s: side == 'L' ? 1 : -1, bug, n: i, wq: [new T.Quaternion(), new T.Quaternion(), new T.Quaternion()], off: bug ? ((+kind[1] + (side == 'L' ? 0 : 1)) % 2) * .5 : kind == 'f' ? (side == 'L' ? .25 : .75) : side == 'L' ? 0 : .5 }; });
    const joint = {}; for (const l of Object.values(legs)) [l.a, l.b, l.f].forEach((j, k) => joint[j] = [l, k]);
    const tails = names.filter(x => /^tail\d/.test(x)), rad = i => { const d = v1.copy(at[J[`t${i}L2`]]).sub(at[J[`t${i}L1`]]); return new T.Vector3(d.x, 0, d.z).normalize(); }, tent = [0, 1, 2, 3].filter(i => J[`t${i}L1`] != null).map(i => { const d = rad(i), e = new T.Vector3(-d.x, 0, d.z); return [d.clone().cross(new T.Vector3(0, -1, 0)).negate(), e.clone().cross(new T.Vector3(0, -1, 0)).negate()]; });
    const wide = Math.max(m.hi[0], -m.lo[0]), mid = (Math.max(0, m.lo[1]) + m.h) / 2;
    return { c, m, n, pivot, mesh, bones, names, at, par, J, P, Q, hips, legs, joint, tails, tent, glow, lit, mid, low: m.lo[1], wide, dist: 0, step: 0, wing: n * 2, last: [0, 0], free() { mesh.material.dispose(); mesh.skeleton.dispose(); for (const s of glow) s.material.dispose(); } };
  }
  const bones0 = [];

  /* Puts a body in a pose. p: the channels now. lag(s): the channels s seconds ago, so that tails, elbows and wing tips follow through */
  function strikePose(b, p, lag, t, dt, walking, place, lie) {
    const { J, bones, at, par, P, Q, c } = b, st = c.style, g = n => p[I[n]], set = (n, x, y = 0, z = 0) => { const j = J[n]; if (j != null) bones[j].quaternion.setFromEuler(eu.set(x, y, z, 'YZX')); }, air = c.air, br = sin(t * st.breath + b.n), sh = g('shake'), trem = sh ? sh * sin(t * 61 + b.n) : 0;
    /* the whole body: where it is, whole turns, and falling over */
    const gx = g('gx'), gz = g('gz'), speed = dt > 0 ? Math.hypot(gx - b.last[0], gz - b.last[1]) / dt : 0; b.last[0] = gx; b.last[1] = gz; const go = walking ? st.pace : Math.min(14, speed), want = Math.min(1, go / 1.2) * (g('up') > .25 ? 0 : 1); b.dist += go * dt * (walking || g('gz') >= 0 ? 1 : -1); b.step += (want - b.step) * Math.min(1, dt * 14);
    const hover = air ? c.hover + .13 * sin(t * st.bob + b.n * 2) * (1 - Math.min(1, lie)) : 0, up = g('up') * (air && g('up') > 0 ? .7 : 1), spin = g('spin'), flip = g('flip'), roll = g('roll');
    q1.setFromEuler(eu.set(flip, spin, roll, 'YXZ')); v1.set(0, b.mid, 0); v2.copy(v1).applyQuaternion(q1); const fx = g('fx'), fz = g('fz'), r = Math.min(1.2, b.wide * .6); q2.setFromEuler(eu.set(fx, 0, fz, 'XYZ'));
    b.pivot.position.copy(v1).sub(v2); v3.set(-Math.sign(fz) * r, 0, Math.sign(fx) * .8); v1.copy(b.pivot.position).sub(v3).applyQuaternion(q2).add(v3); b.pivot.quaternion.copy(q2).multiply(q1); b.pivot.position.copy(v1); b.pivot.position.x += gx + trem * .025; b.pivot.position.y += up + hover * (1 - lie) + b.lie * lie; b.pivot.position.z += gz; b.pivot.position.multiplyScalar(b.pivot.scale.x); if (place) { b.pivot.position.x += place[0]; b.pivot.position.y += place[1]; b.pivot.position.z += place[2]; }
    /* walking: every foot stands still on the ground while the body passes over it */
    const w = b.step, S = st.stride, ph = b.dist / (2 * S), sway = sin(ph * TAU) * w, bob = Math.abs(cos(ph * TAU)) * w;
    const root = bones[0], rx = g('rx') + trem * .012 + .012 * br, ry = g('ry') + sway * st.sway, rz = g('rz') + sway * st.sway * .5; root.quaternion.setFromEuler(eu.set(rx, ry, rz, 'YXZ')); v1.copy(b.hips).applyQuaternion(root.quaternion); root.position.copy(b.hips).sub(v1); root.position.x += g('cx') + sway * st.sway * .35; root.position.y += g('cy') * b.hips.y * .8 + (air ? 0 : .012 * br - .045) - st.bounce * (1 - bob) * w; root.position.z += g('cz');
    /* back, neck and head. The eyes stay on whoever is in front */
    const bend = g('bend'), tw = g('tw'), hold = .55 * (rx + bend * .8), turn = .6 * (ry + tw); set('hips', 0); set('spine', bend * .4 + .02 * br + st.hunch * .3, tw * .45); set('chest', bend * .5 + .025 * br + st.hunch * .4, tw * .55 - sway * st.sway * .8);
    const e1 = lag(.05), nk = e1[I.nk], hy = g('hy') + st.scan * sin(t * .8 + b.n) - turn; set('neck', nk - hold * .45 - st.hunch * .3, hy * .4, g('hz') * .4); set('head', g('hd') - hold * .5 - st.hunch * .3 + bob * .04, hy * .6, g('hz') * .6 + trem * .02); const jaw = Math.max(0, g('jaw') + .03 + .03 * br + trem * .05); set('jaw', jaw); set('mouth', jaw * .8);
    /* arms */
    for (const s of ['L', 'R']) { const k = s == 'L' ? 1 : -1, A = n => p[I[n + s]], sw = sin(ph * TAU + (k > 0 ? PI : 0)) * w * st.swing, el = e1[I['e' + s]]; set('a' + s + '1', A('ax') + sw + .03 * br, k * A('ay'), k * (A('az') + .03 * br + st.open)); set('a' + s + '2', el - Math.max(0, -sw) * .5 - st.open * .4, 0, 0); set('a' + s + '3', el * .25 - A('ax') * .06, 0, trem * .05); set('a' + s + '4', 0, k * -A('c'), 0); }
    /* wings */
    if (J.wL1 != null) { const f = Math.max(0, st.flap + p[I.fl]); b.wing += dt * st.wing * Math.max(.1, 1 + p[I.fr]); const fw = sin(b.wing), fl = sin(b.wing - .75), ft = sin(b.wing - 1.5); for (const s of ['L', 'R']) { const k = s == 'L' ? 1 : -1, W = n => p[I[n + s]], W1 = n => e1[I[n + s]], fold = W1('wf') - st.fold; set('w' + s + '1', st.wingx * fw * f, k * (W('wy') + st.fold * .5), k * (W('wz') + .5 * fw * f + st.lift)); set('w' + s + '2', 0, k * -fold * 1.05, k * (.42 * fl * f + W1('wz') * .25)); set('w' + s + '3', 0, k * -fold * .85, k * (.5 * ft * f + W1('wz') * .3)); } b.pivot.position.y += air ? -.1 * fw * f * b.pivot.scale.x : 0; }
    /* tail: a wave runs down it, and it trails behind every turn of the body */
    const nt = b.tails.length; if (nt) { const now = spin + ry + tw * .5; b.tails.forEach((n, i) => { const l = lag(.045 * (i + 1)), drag = Math.max(-.5, Math.min(.5, (l[I.spin] + l[I.ry] + l[I.tw] * .5 - now) * .35)), a = st.tail * (.5 + i / nt) * (1 + p[I.wv] * 2.2), W = sin(t * st.tailspeed - i * st.kink + b.n) * a; if (c.serpent) set(n, l[I.tx] * .12, W * .35 + l[I.ty] * .2, 0); else set(n, l[I.tx] * (i ? 1 : .8) + (st.upright ? W : 0), l[I.ty] + drag + (st.upright ? 0 : W) + sway * .1, 0); }); if (c.serpent) for (const [n, k] of [['spine', .5], ['chest', .8], ['neck', .6]]) { q1.setFromEuler(eu.set(0, 0, sin(t * st.tailspeed + k * 3) * .05 * (1 + p[I.wv] * 3))); bones[J[n]].quaternion.multiply(q1); } }
    /* tentacles */
    b.tent.forEach((ax, i) => { ['L', 'R'].forEach((s, k) => { const l = lag(.06), l2 = lag(.12), n = 'k' + i + s, wv = sin(t * st.tailspeed + i * 1.7 + k * 2.6); [p[I[n]] + .07 * wv, l[I[n]] * .45 - l[I.cv] * .9 + .12 * sin(t * st.tailspeed + i * 1.7 + k * 2.6 - .8), l2[I[n]] * .5 - l2[I.cv] * 1.2 + .18 * sin(t * st.tailspeed + i * 1.7 + k * 2.6 - 1.6)].forEach((a, j) => { const o = bones[J[`t${i}${s}${j + 1}`]]; if (!o) return; o.quaternion.setFromAxisAngle(ax[k], -a); if (!j) o.quaternion.premultiply(q1.setFromAxisAngle(Y, p[I.ky] + .05 * wv)); }); }); });
    /* parts that only some have */
    set('gun', g('gun'), 0, 0); if (J.gun != null) bones[J.gun].position.z = at[J.gun].z - at[par[J.gun]].z - .35 * g('gk'); set('bell', -g('bell') - .03 * br, 0, .03 * sin(t * 1.3)); set('bag', g('bag'), 0, .04 * sin(t * 1.1)); set('lure1', lag(.05)[I.lure] * .8 + .08 * sin(t * 1.4), .1 * sin(t * .9)); set('lure2', lag(.12)[I.lure] * .9 + .1 * sin(t * 1.4 - .9)); set('fuse', g('fuse') + .1 * sin(t * 9), 0, .12 * sin(t * 7)); set('shield', 0, g('shield'), 0); set('barb', 0, .2 * sin(t * 5)); set('fang', jaw * .3);
    for (const s of ['L', 'R']) if (J['h' + s + '1'] != null) { const k = s == 'L' ? 1 : -1, l = lag(.06), y = p[I['yx' + s]], wv = sin(t * 1.25 + k * 1.4); set('h' + s + '1', y * .8 + .05 * wv, k * p[I['yy' + s]] * .5, 0); set('h' + s + '2', l[I['yx' + s]] * .5 + .06 * wv, k * l[I['yy' + s]] * .5 + .08 * sin(t * .9 + k), 0); set('h' + s + '3', -l[I['yx' + s]] * 1.05 - .08 * wv - hold * .5, k * l[I['yy' + s]] * .3 - turn * .5, 0); set('h' + s + '4', jaw * .75 + p[I['yj' + s]]); }
    /* legs: from the hips to where each foot stands */
    const free = air ? 1 : clamp((up - .3) * 2);
    for (let i = 0; i < bones.length; i++) {
      const o = bones[i], pi = par[i]; if (pi < 0) { P[i].copy(o.position); Q[i].copy(o.quaternion); continue; }
      P[i].copy(o.position).applyQuaternion(Q[pi]).add(P[pi]); const jo = b.joint[i];
      if (jo) { const [l, k] = jo;
        if (!k) {
          const A = P[i], qp = Q[pi], L = n => { const j = I[l.kind + n + l.side]; return j == null ? 0 : p[j]; }, f = Math.max(free, l.kind == 'f' ? clamp(g('ff')) : l.kind == 'l0' ? clamp(g('ff')) : 0), F = at[l.f], ox = L('x') * l.s, oy = L('y'), oz = L('z');
          const cyc = fract(ph + l.off), a = cyc < .5 ? .5 - 2 * cyc : smooth((cyc - .5) * 2) - .5, sy = cyc < .5 ? 0 : sin((cyc - .5) * TAU) * st.step, dl = Math.hypot(gx, gz) && !walking ? Math.atan2(gx, gz) * (Math.abs(gx) > Math.abs(gz) ? 1 : 0) : 0;
          v1.set(F.x + ox + sin(dl) * a * S * w, F.y + oy + sy * w, F.z + oz + cos(dl) * a * S * w); v2.copy(F).sub(at[l.a]).applyQuaternion(qp).add(A); v2.x += ox; v2.y += oy + .22 * free; v2.z += oz - (air ? .3 : 0); v1.lerp(v2, f);
          v1.sub(A); const reach = l.la + l.lb, d = Math.max(reach * .32, Math.min(reach * .998, v1.length())); v1.normalize(); pole.copy(l.pole).applyQuaternion(qp); pole.addScaledVector(v1, -pole.dot(v1)); if (pole.lengthSq() < 1e-4) pole.set(0, 0, 1).addScaledVector(v1, -v1.z); pole.normalize();
          const ca = Math.max(-1, Math.min(1, (l.la * l.la + d * d - l.lb * l.lb) / (2 * l.la * d))), sa = Math.sqrt(1 - ca * ca); v2.copy(v1).multiplyScalar(ca).addScaledVector(pole, sa); v3.copy(v1).multiplyScalar(d).addScaledVector(v2, -l.la).normalize();
          pole.copy(l.ud).applyQuaternion(qp); l.wq[0].setFromUnitVectors(pole, v2).multiply(qp); pole.copy(l.ld).applyQuaternion(qp); l.wq[1].setFromUnitVectors(pole, v3).multiply(qp); q2.setFromAxisAngle(X, l.bug ? 0 : Math.min(.9, .55 * Math.max(0, oy) + sy * w * .8)); l.wq[2].copy(ID).slerp(qp, f).multiply(q2); if (l.bug) l.wq[2].copy(l.wq[1]);
        }
        Q[i].copy(l.wq[k]); o.quaternion.copy(q1.copy(Q[pi]).invert()).multiply(Q[i]);
      } else Q[i].copy(Q[pi]).multiply(o.quaternion);
    }
    const L = g('lit'); b.lit.value = Math.max(0, 1 + (L > 0 ? L * .8 : L)); const k = Math.max(0, .16 + .06 * sin(t * 1.7) + L + sh * .55); for (const s of b.glow) { s.visible = k > .02; s.material.opacity = Math.min(1, k); }
  }
  /* Where the underside of the body is in this pose, to lay it down on the ground. Horns and spines may stick into it */
  function lowest(b) {
    b.pivot.updateMatrixWorld(true); const k = b.mesh.skeleton, g = b.mesh.geometry.attributes, inv = new T.Matrix4().copy(b.pivot.parent.matrixWorld).invert(); k.update(); const ys = [];
    for (let i = 0; i < g.position.count; i += 5) { v2.set(0, 0, 0); for (let j = 0; j < 4; j++) { const w = g.skinWeight.array[i * 4 + j] / 255; if (w) v2.addScaledVector(v1.fromBufferAttribute(g.position, i).applyMatrix4(q4.fromArray(k.boneMatrices, g.skinIndex.array[i * 4 + j] * 16)), w); } ys.push(v2.applyMatrix4(inv).y); }
    return ys.sort((a, b) => a - b)[ys.length * .07 | 0] / b.pivot.scale.x;
  }

  /* Rubble that flies up, and a shock wave over the ground */
  function extras(g) {
    const puff = new T.MeshStandardMaterial({ color: new T.Color('#6d6156').convertSRGBToLinear(), roughness: 1, flatShading: true }), ball = new T.DodecahedronGeometry(.13, 0), wave = new T.MeshBasicMaterial({ color: new T.Color('#fff1d0').convertSRGBToLinear(), transparent: true, side: T.DoubleSide, depthWrite: false });
    const dust = [...Array(16)].map(() => new T.Mesh(ball, puff)), ring = new T.Mesh(new T.RingGeometry(.9, 1, 48).rotateX(-PI / 2), wave), list = [...dust, ring]; g.add(...list); const hide = () => { for (const o of list) o.visible = false; }; hide();
    return { hide, free() { ball.dispose(); puff.dispose(); wave.dispose(); ring.geometry.dispose(); },
      /* u runs from 0 to 1 after the moment of impact */
      dust(u, x = 0, z = 0, k = 1) { if (u <= 0 || u >= 1) return; dust.forEach((o, i) => { const a = i * 2.4, r = (.9 + (i % 3) * .3) * k * (.5 + 1.3 * Math.sqrt(u)); o.visible = true; o.position.set(x + sin(a) * r, .05 + (.35 + (i % 4) * .3) * k * sin(PI * u), z + cos(a) * r); o.rotation.set(i + u * 6, i * 2, u * 5); o.scale.set(1, .7, 1.25).multiplyScalar(k * Math.min(1, 3 - 3 * u) * (.55 + (i % 3) * .4)); }); },
      ring(u, x = 0, z = 0, r = 4) { if (u <= 0 || u >= 1) return; ring.visible = true; ring.position.set(x, .04, z); ring.scale.setScalar(.5 + r * Math.sqrt(u)); wave.opacity = .75 * (1 - u); } };
  }

  /* ---------- Who they are ----------
     m       their moves, written as above. idle, enter, threat, roar, strike, combo, heavy, sig, fury, win, lose, and more for their own game
     style   how they hold themselves: breath, bob, stride, step (how high a foot lifts), pace, sway, bounce, swing (arms), hunch, scan (how much they look around), open (arms), tail, tailspeed, kink, wing, flap, fold, lift
     air     floats or flies, hover high.   tempo  how long everything takes.   plan  their own game pattern.   mix  how much they like each move.   place  where each one stands if there are several */
  const STYLE = { breath: 1.7, bob: 1.6, stride: .8, step: .4, pace: 1.5, sway: .1, bounce: .08, swing: .35, hunch: .1, scan: .1, open: .08, tail: .16, tailspeed: 1.6, kink: .7, wing: 5, flap: 0, wingx: 0, fold: 0, lift: 0 }, FLY = { flap: 1, wing: 5.5, wingx: .12 };
  const NAMES = { idle: 'Stand', walk: 'Stalk', enter: 'Enter', threat: 'Threaten', roar: 'Roar', hurt: 'Get hit', stun: 'Staggered', win: 'Win', lose: 'Fall' }, LOOP = { idle: 1, walk: 1, win: 1, sleep: 1, hidden: 1 };
  /* Being hit and staggering: everyone reels in their own way, always the same for one henchman */
  function reel(c) {
    let s = 7; for (const x of c.id) s = Math.imul(s, 31) + x.charCodeAt(0) | 0; const r = lots(s), n = (a, b) => (a + (b - a) * r()).toFixed(2), a = r() < .5 ? 'L' : 'R', b = a == 'L' ? 'R' : 'L', m = data[c.id], has = x => m.b.some(q => q[0] == x), limb = has('aL1') ? [`wide${a}${n(.3, .9)} drag${b}${n(.2, .9)}`, `drag${n(.1, .5)}`] : has('t0L1') ? [`ts${a}${n(.3, .8)} tf${b}${n(.2, .6)}`, `grip${n(.3, .8)}`] : has('wL1') ? [`wup${a}${n(.3, .8)} wfwd${b}${n(.2, .7)}`, `wdn${n(.3, .8)}`] : has('fL1') ? [`paw${a}${n(.2, .6)}`, `plant${b}${n(.2, .6)}`] : ['', ''], tl = b2 => has('tail1') ? `lash${b2}${n(.3, 1)}` : '';
    c.m.hurt = c.m.hurt || `.09^ lean-${n(.5, .95)} fwd-${n(.3, .8)} bank${a}${n(.1, .6)} look${b}${n(.3, .9)} tilt${a}${n(.1, .7)} jaw${n(.4, 1)} ${limb[0]} ${tl(a)}|${n(.18, .3)} = tw${a}${n(.1, .5)}|${n(.3, .45)}~ low${n(.4, .9)} crouch${n(.2, .6)} look${a}${n(-.2, .3)} ${limb[1]}|.35 -`;
    const up = `|.3^ rear${has('fL1') ? n(.1, .3) : 0} look${a}${n(.1, .5)} tilt${b}${n(0, .7)} jaw${n(.5, 1)} burn|.4 -`, way = Math.floor(r() * 4);
    c.m.stun = c.m.stun || [
      /* sways on the spot */
      `.3 crouch${n(.5, 1)} nod${n(.8, 1.4)} bank${a}${n(.3, .8)} ${limb[1]} dark.6|${n(.45, .7)} crouch${n(.6, 1.1)} nod${n(.7, 1.2)} bank${b}${n(.3, .8)} shift${b}${n(.2, .7)} jaw${n(.2, .6)} dark.7 ${tl(b)}|${n(.45, .7)} crouch${n(.7, 1.1)} nod${n(1, 1.5)} bank${a}${n(.2, .7)} tw${b}${n(.1, .5)} dark.7 ${tl(a)}|${n(.4, .6)} crouch${n(.5, .9)} nod1.2 look${b}${n(.2, .6)} dark.5`,
      /* sinks down on one side and pushes itself up again */
      `.35 crouch${n(.8, 1.2)} bank${a}${n(.7, 1.2)} go${a}${n(.2, .5)} nod${n(.5, 1)} dark.5 ${limb[0]}|${n(.8, 1.1)} = nod.3 jaw${n(.2, .6)} dark.2 ${tl(b)}|.25 crouch.6 bank${a}.3 go${a}.2 dark.4|.2 crouch1.2 bank${a}${n(.8, 1.2)} go${a}.3 nod.9 dark.6|${n(.5, .8)}~ = nod-.4`,
      /* stumbles backwards and shakes its head clear */
      `.3 lean-${n(.4, .8)} fwd-${n(.5, .9)} nod-${n(.3, .7)} ${limb[0]} dark.4|.3 crouch${n(.5, .9)} fwd-${n(1, 1.4)} nod${n(.6, 1)} dark.6 ${tl(a)}|${n(.6, .9)} = nod.4 bank${b}${n(.2, .5)}|.16 crouch.5 fwd-1 look${a}.8 nod.6 dark.4|.16 crouch.5 fwd-1 look${b}.8 nod.6 dark.4|.16 crouch.4 fwd-.9 look${a}.7 nod.4 dark.3|.16 crouch.4 fwd-.8 look${b}.5 dark.2`,
      /* folds up, twitches, and is suddenly back */
      `.4 crouch${n(1, 1.3)} bend${n(.5, .9)} nod${n(.7, 1.2)} ${limb[1]} dark.8|${n(.6, .9)} = tilt${a}${n(.5, 1)}|.07^ = look${b}.5 dark-.3|.4 = look${b}-.5 dark.3|.07^ = tilt${b}1 dark-.4 ${tl(a)}|${n(.4, .7)} = nod.2 dark.4`][way] + up;
  }
  const add = (realm, list) => list.forEach(c => {
    c.realm = realm; const m = data[c.id] || index[c.id]; data[c.id] = m; c.serpent = m.arch == 'serpent'; c.style = { ...STYLE, ...(['bird', 'ray'].includes(m.arch) ? FLY : {}), ...c.style }; c.size = m.size; c.hover = c.hover || 0; reel(c); c.moves = {};
    c.m.walk = c.m.walk || c.stalk || 'low.3'; for (const k of ['idle', 'walk', ...Object.keys(c.m)]) { if (c.moves[k]) continue; const text = k == 'walk' ? (/^\d|^\./.test(c.m.walk) ? c.m.walk : '3 ' + c.m.walk) : c.m[k], extra = (c.set || {})[k] || {}, stay = k == 'lose' || LOOP[k] || k == 'walk' || extra.open; try { c.moves[k] = compile(text, ['idle', 'walk'].includes(k) || (c.exact || []).includes(k) ? 1 : c.tempo || 1, stay); } catch (e) { throw Error(c.id + ' ' + k + ': ' + e.message); } const o = c.moves[k]; if (LOOP[k]) { o.loop = 1; o.hits = []; const z = o.beats[0].a = o.beats[o.beats.length - 1].b.slice(); for (const x of Object.values(TURNS)) z[x] = 0; } if (k == 'walk') o.walk = 1; if (k == 'lose') o.stay = 1; Object.assign(o, extra); }
    c.names = { ...NAMES, ...c.names }; c.plan = c.plan || pattern; all[c.id] = c;
  });

  function make(id) {
    const c = all[id.replace('_long', '')], g = new T.Group(), k = data[id].size / data[id].h, bodies = Array.from({ length: data[id].many || 1 }, (_, i) => rig(c, i, id)), fxg = new T.Group(), fx = extras(fxg), said = {}; g.name = c.n; for (const b of bodies) { b.pivot.scale.setScalar(k * (c.place ? c.place[b.n][3] : 1)); b.lie = 0; g.add(b.pivot); } fxg.scale.setScalar(k); g.add(fxg);
    let t = 0, act = 'idle', at = 0, on = c.moves.idle, opts = {}, fired = 0, from = null; const h = { g, id, cast: c, bodies, fx, size: data[id].size, get act() { return act; } }, bufs = {}, now = new Float32Array(N), idle = new Float32Array(N);
    const snap = () => bodies.map(b => [b.pivot.position.clone(), b.pivot.quaternion.clone(), b.bones[0].position.clone(), b.bones.map(o => o.quaternion.clone())]);
    const put = (b, time, dt, lie, solo) => {
      const m = solo ? c.moves.idle : on, tt = solo ? t : time, cache = {}; sample(m.beats, tt, now); const lag = s => cache[s] || (cache[s] = sample(m.beats, m.loop ? (tt - s + m.d) % m.d : Math.max(0, tt - s), bufs[s] = bufs[s] || new Float32Array(N)));
      /* A blow that lands sends a shudder through the body */
      if (!solo && !m.loop) for (const x of m.beats) if (x.k == '!') { const s = tt - x.t - x.d; if (s > 0 && s < .45) { const a = Math.exp(-s * 9) * sin(s * 42); now[I.rx] += .05 * a; now[I.hd] += .09 * a; now[I.cy] += .1 * a; } }
      strikePose(b, now, lag, t, dt, !!m.walk, c.place && c.place[b.n], lie);
    };
    h.play = (name, o = {}) => { if (!c.moves[name]) throw Error(c.n + ' has no move called ' + name); from = act == name && c.moves[name].loop || name == 'enter' ? null : snap(); act = name; at = t; on = c.moves[name]; opts = o; fired = 0; if (name == 'lose' && !c.sinks) for (const b of bodies) { b.lie = 0; put(b, on.d, 0, 1); b.lie = -lowest(b); } return h; };
    h.time = name => timing(id, name);
    h.say = kind => { const l = c.lines[kind] || []; said[kind] = (said[kind] ?? -1) + 1; return l[said[kind] % l.length] || ''; };
    h.tick = dt => {
      t += dt; let u = (t - at) / (opts.d || on.d); const hits = on.hits;
      while (fired < hits.length && u >= hits[fired]) { fired++; opts.hit && opts.hit(fired - 1); }
      if (u >= 1 && !(on.loop && !opts.d)) { if (on.stay) { u = 1; if (!opts.done) { opts.done = 1; opts.end && opts.end(); } } else { const end = opts.end; h.play(on.next || 'idle'); end && end(); u = 0; } } else u %= 1;
      const time = u * on.d; let lie = 0; if (act == 'lose' && !c.sinks) { const x = on.beats.filter(x => x.k == '!').reduce((a, b) => b.d > a.d ? b : a); lie = EASE['!'](clamp((time - x.t) / x.d)); }
      bodies.forEach(b => { const off = on.wave ? b.n * on.wave : 0; put(b, on.loop ? time : Math.max(0, Math.min(on.d, (time - off) / (on.wave ? 1 - on.wave * (bodies.length - 1) / on.d : 1))), dt, lie, on.solo && b.n != (opts.who || 0)); on.f && on.f(b, u, t, opts); });
      fx.hide(); if (!on.loop && !on.quiet) { sample(on.beats, time, now); for (const x of on.beats) if (x.k == '!' && x.d >= .13) { const s = time - x.t - x.d; if (s > 0 && s < .55) { fx.dust(s / .55, now[I.gx], now[I.gz] + 1, 1.2); fx.ring(s / .45, now[I.gx], now[I.gz] + 1, 4.6); } } if (on.dust) { const q = (u - on.dust[0]) / (on.dust[1] - on.dust[0]); if (q > 0 && q < 1) fx.dust(fract(q * on.dust[2]), 0, 0, 1.3); } }
      if (from) { const k = (t - at) / .15; if (k >= 1) from = null; else bodies.forEach((b, i) => { const [p, r, q, l] = from[i], x = smooth(clamp(k)); b.pivot.position.lerpVectors(p, v1.copy(b.pivot.position), x); b.pivot.quaternion.copy(q1.copy(r).slerp(b.pivot.quaternion, x)); b.bones[0].position.lerpVectors(q, v1.copy(b.bones[0].position), x); b.bones.forEach((o, j) => o.quaternion.copy(q1.copy(l[j]).slerp(o.quaternion, x))); }); }
    };
    /* Snakes, dragons and eels: stretches the body out along a track instead of keeping it in a coil. Call it every frame after tick, once h.g stands where the head is.
       track(u, out): the point of the track u behind the head, in the space h.g is in. lift: how high the front rises (0 flat). belly: how high the middle of the body is above the track.
       Every joint keeps its distance to the next one, so the body bends but never stretches. */
    if (data[id].long) {
      const b = bodies[0], tick = h.tick, C = ['head', 'neck', 'chest', 'spine', 'hips', ...b.tails].map(n => b.J[n]), n = C.length, B = C.map(i => b.at[i]), L = B.slice(1).map((p, i) => p.distanceTo(B[i])), V = () => new T.Vector3(), W = B.map(V), R = B.map(() => new T.Quaternion()), rest = b.bones.map((o, i) => b.par[i] < 0 ? null : o.position.clone()), m4 = new T.Matrix4(), side = V(), up = V(), fw = V(), qa = new T.Quaternion(), qb = new T.Quaternion(), PITCH = [.2, .75, 1, .5], u = []; let was = null, push = 0, high = 0, last = t;
      h.long = L.reduce((x, y) => x + y, 0) * k;
      const frame = (f, out) => { fw.copy(f).normalize(); up.set(0, 1, 0).addScaledVector(fw, -fw.y); if (up.lengthSq() < .01) up.set(0, 0, -1).addScaledVector(fw, fw.z); up.normalize(); side.crossVectors(up, fw); return out.setFromRotationMatrix(m4.makeBasis(side, up, fw)); };
      const along = (P, i, out) => out.copy(P[i - 1]).sub(P[i]), home = B.map((p, i) => i ? frame(along(B, i, v1), new T.Quaternion()).invert() : new T.Quaternion());
      h.tick = dt => { if (was) { b.pivot.position.copy(was[0]); b.pivot.quaternion.copy(was[1]); b.bones.forEach((o, i) => { o.quaternion.copy(was[2][i]); if (rest[i]) o.position.copy(rest[i]); else o.position.copy(was[3]); }); } tick(dt); };
      h.slither = (track, { lift = 1, belly = .4 } = {}) => {
        const S = k * g.scale.x || 1, dt = Math.min(.1, t - last); last = t; was = [b.pivot.position.clone(), b.pivot.quaternion.clone(), b.bones.map(o => o.quaternion.clone()), b.bones[0].position.clone()];
        /* a blow of the head becomes a lunge: the raised neck stretches forward and the whole body slides after it */
        const hd = C[0]; v1.copy(b.P[hd]).applyQuaternion(b.pivot.quaternion).addScaledVector(b.pivot.position, 1 / k).sub(B[0]); const e = 1 - Math.exp(-dt * 22); push += (Math.max(-1, Math.min(1.6, v1.z)) - push) * e; high += (Math.max(-1, Math.min(1, v1.y)) - high) * e; qa.copy(b.pivot.quaternion).multiply(b.Q[hd]); const ang = 2 * Math.acos(Math.min(1, Math.abs(qa.w)));
        const rise = Math.max(0, Math.min(1.5, lift * (1 - .55 * push + .4 * high))); let x = 0; for (let i = 0; i < 4; i++) x += L[i] * cos(PITCH[i] * lift); u[4] = x - push * .9; let y = belly; const ys = [0, 0, 0, 0, y]; for (let i = 3; i >= 0; i--) { u[i] = u[i + 1] - L[i] * cos(PITCH[i] * rise); y += L[i] * sin(PITCH[i] * rise); ys[i] = y; } for (let i = 5; i < n; i++) { u[i] = u[i - 1] + L[i - 1]; ys[i] = belly * (1 - .7 * ((i - 4) / (n - 5)) ** 2); }
        const a = -g.rotation.y, ca = cos(a), sa = sin(a), put = i => { track(u[i] * S, v2); v2.sub(g.position).multiplyScalar(1 / S); W[i].set(v2.x * ca + v2.z * sa, v2.y + ys[i], -v2.x * sa + v2.z * ca); };
        /* a bend in the track makes the straight line between two joints shorter: move on until it fits */
        for (let i = 0; i < n; i++) put(i); for (let i = 5; i < n; i++) { u[i] = Math.max(u[i], u[i - 1] + L[i - 1]); put(i); for (let q = 0; q < 3; q++) { u[i] += Math.max(-.2, Math.min(.5, L[i - 1] - W[i].distanceTo(W[i - 1]))); put(i); } if (i < n - 1) u[i + 1] = u[i] + L[i]; }
        for (let i = 3; i >= 0; i--) { v1.copy(W[i]).sub(W[i + 1]); W[i].copy(W[i + 1]).addScaledVector(v1.normalize(), L[i]); }
        for (let i = 1; i < n; i++) frame(along(W, i, v1), R[i]).multiply(home[i]);
        v1.copy(W[0]).sub(W[2]).setY(0).normalize().multiplyScalar(.5); v1.z += .8; frame(v1, R[0]).multiply(ang > .01 ? qa.slerp(ID, 1 - Math.min(.8, .7 / ang)) : ID);
        b.pivot.position.set(0, 0, 0); b.pivot.quaternion.copy(ID); b.bones[0].position.set(0, 0, 0); b.bones[0].quaternion.copy(ID);
        for (let i = 0; i < n; i++) { const o = b.bones[C[i]], p = i == 4 ? -1 : i < 4 ? i + 1 : i - 1; if (p < 0) { o.position.copy(W[i]); o.quaternion.copy(R[i]); } else { qb.copy(R[p]).invert(); o.position.copy(W[i]).sub(W[p]).applyQuaternion(qb); o.quaternion.copy(qb).multiply(R[i]); } }
      };
    }
    h.free = () => { g.parent && g.parent.remove(g); fx.free(); for (const b of bodies) b.free(); };
    h.tick(0); return h;
  }

  /* ---------- What they do in a game ----------
     Attacks aim at one of 12 directions around them (0 is straight ahead). Two attacks in a row are at most 3 apart, so there is always time to get away.
     mix: how much a henchman likes each move. rest: attacks between two moments in which it is staggered and open to a hit. The long fury only comes on harder levels. */
  function pattern(L, r, LEN, c) {
    const o = [], M = c.moves, gap = [1.4, .85, .4][L] * (c.pace || 1), mix = { strike: 3, sig: 2, heavy: 1, combo: L, fury: [0, .5, 1][L], ...(c.mix || {}) }, bag = Object.entries(mix).filter(m => m[1]), sum = bag.reduce((s, m) => s + m[1], 0), rest = [3, 4, 6][L]; let t, n = 0, aim = 0, was = '';
    o.push({ t: 0, act: 'threat' }); t = M.threat.d + .2;
    while (t < LEN - 1) {
      let act; if (n && n % rest == 0 && was != 'stun') act = 'stun'; else if (L && was != 'threat' && r() < [0, .1, .18][L]) act = 'threat'; else { let x = r() * sum; act = bag[0][0]; for (const [a, k] of bag) if ((x -= k) <= 0) { act = a; break; } n++; }
      if (t + M[act].d > LEN) { act = 'strike'; if (t + M.strike.d > LEN) break; } was = act; const e = { t, act }; if (act != 'stun') { aim = (aim + Math.floor(r() * 7) - 3 + 12) % 12; e.aim = aim; } o.push(e); t += M[act].d + (act == 'stun' || act == 'threat' ? .2 : gap * (1 - .35 * t / LEN));
    }
    return o;
  }
  const timing = (id, name) => { const a = all[id].moves[name]; return { d: a.d, hits: a.hits.map(x => x * a.d) }; };
  const plan = (id, level = 1, seed = 1) => all[id].plan(Math.max(0, Math.min(2, level | 0)), lots(seed), LEN, all[id]).map(m => ({ ...m, t: Math.round(m.t * 100) / 100 }));
  const list = realm => Object.values(all).filter(c => !realm || c.realm == realm);
  return { REALMS, CH, load, add, make, plan, timing, list, get: id => all[id], LEN, LEVELS };
})();
