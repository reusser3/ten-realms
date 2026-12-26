/* Draws the pets and makes them move. One mesh per pet, colored per corner, bent by bones. */
const Pets = (() => {
  const T = THREE, hex = h => new T.Color(h).convertSRGBToLinear();
  const un = (s, A) => { const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return new A(u.buffer); };
  const mat = new T.MeshStandardMaterial({ vertexColors: true, roughness: .62, skinning: true }), GLOW = new Set(['#5ff0d4']);
  function make(d, tint) {
    const P = un(d.p, Int16Array), N = un(d.n, Int8Array), C = un(d.c, Uint8Array), B = un(d.b, Uint8Array), W = un(d.w, Uint8Array), I = un(d.i, Uint16Array), n = C.length;
    const p = new Float32Array(n * 3), q = new Float32Array(n * 3), c = new Float32Array(n * 3), si = new Uint16Array(n * 4), sw = new Float32Array(n * 4), pal = d.pal.map((h, i) => hex(tint?.[d.slots?.[i]] || h));
    for (let i = 0; i < n * 3; i++) { p[i] = P[i] / 32767 * d.q; q[i] = N[i] / 127; }
    for (let i = 0; i < n; i++) { pal[C[i]].toArray(c, i * 3); si[i * 4] = B[i * 2]; si[i * 4 + 1] = B[i * 2 + 1]; sw[i * 4] = W[i] / 255; sw[i * 4 + 1] = 1 - W[i] / 255; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(q, 3)); g.setAttribute('color', new T.BufferAttribute(c, 3)); g.setAttribute('skinIndex', new T.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(sw, 4)); g.setIndex(new T.BufferAttribute(I, 1));
    const b = d.bones.map(() => new T.Bone()), K = {}; d.bones.forEach(([nm, par, x, y, z], i) => { const o = par < 0 ? [0, 0, 0] : d.bones[par].slice(2); b[i].position.set(x - o[0], y - o[1], z - o[2]); b[i].userData.at = b[i].position.clone(); if (par >= 0) b[par].add(b[i]); K[nm] = b[i]; });
    const G = new T.Group(); G.add(b[0]); G.updateMatrixWorld(true); const m = new T.SkinnedMesh(g, mat); m.frustumCulled = false; m.castShadow = m.receiveShadow = true; m.bind(new T.Skeleton(b), new T.Matrix4()); G.add(m);
    const sit = new T.Group(); K.body.add(sit); const by = d.bones.find(x => x[0] == 'body'); sit.position.set(-by[2], d.seat[0] - by[3], d.seat[1] - by[4]);
    G.userData = { K, sit, d, free: () => g.dispose() }; return G;
  }
  const S = Math.sin, TAU = Math.PI * 2;
  /* t in seconds, go from 0 (standing) to 1 (moving) */
  function pose(G, gait, t, go, baby) {
    const K = G.userData.K, sp = baby ? 1.5 : 1, w = t * sp * TAU, r = (n, x = 0, y = 0, z = 0) => { const b = K[n]; if (b) b.rotation.set(x, y, z); }, up = (n, y) => { const b = K[n]; if (b) b.position.y = b.userData.at.y + y; }, both = (n, f) => { r(n + 'l', ...f(1, 0)); r(n + 'r', ...f(-1, Math.PI)); };
    const br = S(t * 2.2), sway = S(t * 1.7), h = G.userData.d.size[4];
    G.position.set(0, 0, 0); G.rotation.set(0, 0, 0); for (const n of ['head', 'stl', 'str']) K[n]?.scale.setScalar(1);
    if (gait == 'egg') { const k = (t % 3.2) / 1.3, q = k < 1 ? S(k * Math.PI) * S(k * TAU * 3) : 0; r('body', .05 * q * go, 0, (.03 * S(t * 1.5) + .16 * q) * go); return; }
    r('tail', .06 * sway, .25 * S(t * 2.3) + go * .12 * S(w), 0); r('tip', 0, .3 * S(t * 2.3 - .8), 0); r('head', .035 * br + go * .05 * S(w * 2), .16 * S(t * .6) * (1 - go), 0);
    if (gait == 'walk' || gait == 'low') {
      const a = (gait == 'low' ? .42 : .52) * go, W = w * 1.15; both('f', (s, o) => [a * S(W + o), 0, 0]); both('b', (s, o) => [a * S(W + o + Math.PI * .85), 0, 0]); up('body', go * .022 * h * Math.abs(S(W)) + .004 * br); r('body', go * .03 * S(W * 2), gait == 'low' ? go * .10 * S(W) : 0, go * .025 * S(W));
      for (let i = 1; i < 6; i++) r('s' + i, 0, .20 * S(w * .8 - i * .9) * (.35 + go), 0);
    } else if (gait == 'hop') {
      const q = (t * sp * .8) % 1, air = q < .55 ? S(q / .55 * Math.PI) : 0; G.position.y = go * air * h * .75; r('body', go * (air > 0 ? -.28 * Math.cos(q / .55 * Math.PI) : 0), 0, 0); both('b', () => [go * air * .9, 0, 0]); both('f', () => [-go * air * .5, 0, 0]); up('body', .008 * br);
    } else if (gait == 'snail') { r('body', 0, .05 * sway, .02 * S(w * .5)); r('head', .07 * br, .12 * S(t * .8), 0); both('st', (s, o) => [.10 * S(t * 1.6 + o), 0, .10 * S(t * 1.2 + o)]); r('tail', .10 * go * S(w * .8), .1 * sway, 0); }
    else if (gait == 'crab') { const W = w * 1.5; for (let i = 1; i < 5; i++) both('l' + i, (s, o) => [0, go * .28 * S(W + i * 1.7 + o), go * .16 * S(W + i * 1.7 + o + 1.5)]); up('body', go * .015 * S(W * 2) + .006 * br); r('body', 0, 0, go * .03 * S(W)); both('f', (s, o) => [-.08 + .07 * S(t * 2 + o), s * .06 * S(t * 1.3), 0]); both('st', (s, o) => [.08 * S(t * 1.8 + o), 0, .07 * S(t * 1.3 + o)]); for (let i = 1; i < 6; i++) r('s' + i, .05 * S(t * 1.8 - i * .5), .03 * sway, 0); }
    else if (gait == 'bird') { const a = .5 * go, W = w * 1.2; both('b', (s, o) => [a * S(W + o), 0, 0]); if (!K.wl) both('f', (s, o) => [-a * .7 * S(W + o), 0, s * .10 * br]); up('body', go * .02 * h * Math.abs(S(W)) + .005 * br); r('body', 0, 0, go * .05 * S(W)); r('head', -go * .08 * S(W * 2), .22 * S(t * .7) * (1 - go), 0); }
    else if (gait == 'swim' || gait == 'float') { G.position.y = h * .05 * S(t * 1.5); r('body', .05 * S(t * 1.5 + 1) , 0, .04 * sway); both('f', (s, o) => [0, .1 * S(t * 2), s * (.22 + .2 * go) * S(t * 2.4 * (1 + go))]); both('b', (s, o) => [0, 0, s * .22 * S(t * 2.4 * (1 + go) + 1)]); r('tail', (.12 + .22 * go) * S(t * 2.4 * (1 + go)), 0, 0); r('tip', (.18 + .28 * go) * S(t * 2.4 * (1 + go) - .9), 0, 0); for (let i = 1; i < 6; i++) r('s' + i, .07 * S(t * 2 - i * .7), .07 * S(t * 1.5 - i * .6), 0); }
    if (K.wl && gait != 'float') { const f = t * (.45 + 1.05 * go) * TAU, a = .05 + .37 * go, k = 1 - go; both('w', s => [0, s * .80 * k, s * (a * S(f) + .12 * go + .22 * k)]); both('w2', s => [0, s * .55 * k, s * (a * 1.1 * S(f - .8) - .45 * k)]); }
    else if (K.wl) { const f = t * (go ? .9 : .5) * TAU; both('w', s => [0, 0, s * (.12 + .22 * go) * S(f)]); both('w2', s => [0, 0, s * (.16 + .30 * go) * S(f - .9)]); }
  }
  /* The game's own character, sitting down */
  const FACE = { Eyes: '#17120f', Shine: '#ffffff', Shine2: '#8f7a70', Mouth: '#7a2f28', Teeth: '#ffffff', Skin: '#f0b58c', Hair: '#5a2f1a' };
  function shape(d) { const P = un(d.p, Int16Array), N = un(d.m, Int8Array), S0 = un(d.s, Uint8Array), W = un(d.w, Uint8Array), B = un(d.b, Uint8Array), I = un(d.i, Uint16Array), n = S0.length, p = new Float32Array(n * 3), q = new Float32Array(n * 3), si = new Uint16Array(n * 4), sw = new Float32Array(n * 4); for (let i = 0; i < n * 3; i++) { p[i] = P[i] / 32767 * 1.6; q[i] = N[i] / 127; } for (let i = 0; i < n; i++) { si[i * 4] = B[i]; sw[i * 4] = W[i] / 255; sw[i * 4 + 1] = 1 - W[i] / 255; } const by = d.slots.map(() => []); for (let i = 0; i < I.length; i += 3) by[S0[I[i]]].push(I[i], I[i + 1], I[i + 2]); return by.map((L, k) => { const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(q, 3)); g.setAttribute('skinIndex', new T.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(sw, 4)); g.setIndex(L); return { slot: d.slots[k], g }; }); }
  function rider(R, realm, stand) {
    const f = R[realm], s = R.shared, G = new T.Group(), mk = (x, y) => { const b = new T.Bone(); b.position.set(x, y, 0); return b; }, b = [new T.Bone(), mk(-.19, .465), mk(.19, .465), mk(-.092, .25), mk(.092, .25)]; for (let i = 1; i < 5; i++) b[0].add(b[i]); G.add(b[0]); b[0].updateMatrixWorld(true); const sk = new T.Skeleton(b), C = { ...FACE, ...f.colors }, M = {};
    for (const d of [s.head, s.face, f.mesh, f.hat ? s.under : s.hair, f.hands ? s.hands : null]) if (d && f.hat < 2 || d && d != s.under) for (const { slot, g } of shape(d)) { const m = M[slot] = M[slot] || new T.MeshStandardMaterial({ roughness: .62, skinning: true, color: hex(C[slot] || '#888888') }), o = new T.SkinnedMesh(g, m); o.frustumCulled = false; o.castShadow = o.receiveShadow = true; o.bind(sk, new T.Matrix4()); G.add(o); }
    if (stand) { b[1].rotation.z = -.05; b[2].rotation.z = .05; return G; }
    b[3].rotation.set(-.95, 0, -.72); b[4].rotation.set(-.95, 0, .72); b[1].rotation.set(-.85, 0, .12); b[2].rotation.set(-.85, 0, -.12); G.position.y = -.215; return G;
  }
  /* One trick for each pet. u goes from 0 to 1. Call it after pose(). Sparks, snow and bubbles are little balls whose place follows from u. */
  const ease = u => u * u * (3 - 2 * u), ball = new T.SphereGeometry(1, 12, 9), FX = { dragon: ['#ffd23a', '#ff7a3a'], toucan: ['#e8483a', '#e8483a'], scorpion: ['#efcb84', '#c98f4e'], mammoth: ['#ffffff', '#dcecfa'], rhino: ['#ff6a1f', '#ffd23a'], seahorse: ['#d8f8ff', '#ffffff'], snail: ['#8fbf63', '#c58be0'] };
  function fx(id) { const g = new T.Group(); if (FX[id]) for (let i = 0; i < 26; i++) { const c = FX[id][i % 2], m = new T.Mesh(ball, new T.MeshStandardMaterial({ color: hex(c), roughness: .5, emissive: hex(c), emissiveIntensity: id == 'rhino' || id == 'dragon' ? .6 : .12, transparent: id == 'seahorse', opacity: id == 'seahorse' ? .6 : 1 })); m.visible = false; m.userData.keep = true; g.add(m); } return g; }
  function trick(G, id, u, F) {
    const K = G.userData.K, h = G.userData.d.size[4], L = G.userData.d.size[5], e = S(Math.PI * u), P = F.children, put = (i, x, y, z, r) => { P[i].visible = r > .002; P[i].position.set(x, y, z); P[i].scale.setScalar(Math.max(r, .001)); }, rnd = i => (S(i * 91.7) * 43758.5) % 1; P.forEach(m => m.visible = false);
    if (id == 'snail') { const q = Math.min(1, Math.min(u, 1 - u) * 6); G.rotation.y = TAU * 5 * ease(u); K.head.scale.setScalar(1 - .82 * q); P.forEach((m, i) => { const a = i * 2.4 + u * 9, k = (u * 3 + i / 26) % 1; put(i, S(a) * h * (.7 + k * .7), h * .12 + k * h * .25, Math.cos(a) * h * (.7 + k * .7), h * .035 * (1 - k) * q); }); }
    else if (id == 'griffin') { const a = TAU * ease(u), r = h * .75; G.position.set(0, r * (1 - Math.cos(a)), r * S(a)); G.rotation.x = -a; }
    else if (id == 'dragon') { G.position.y = h * .55 * e; G.rotation.y = TAU * ease(u); for (let i = 1; i < 5; i++) if (K['s' + i]) K['s' + i].rotation.set(.35 * e * S(u * 22 - i), .42 * e * S(u * 22 - i * 1.1), 0); P.forEach((m, i) => { const a = i / 26 * TAU * 2 + u * 10; put(i, S(a) * h * .95, h * (.2 + i / 26 * 1.5) , Math.cos(a) * h * .95, h * .028 * e); }); }
    else if (id == 'toucan') { const v = (u * 2) % 1; K.head.rotation.x = -.55 * e; put(0, 0, h * .95 + 4 * v * (1 - v) * h * .75, h * .42, h * .075); }
    else if (id == 'scorpion') { const d = u < .3 ? ease(u / .3) : u < .62 ? 1 : u < .8 ? 1 - ease((u - .62) / .18) * 1.35 : -.35 * (1 - ease((u - .8) / .2)); G.position.y = -d * h * 1.08; G.rotation.y = TAU * ease(Math.min(1, Math.max(0, (u - .3) / .32))); const k = u < .34 ? u / .34 : u > .6 && u < .9 ? (u - .6) / .3 : -1; if (k >= 0) P.forEach((m, i) => { const a = i * 2.4, q = .35 + Math.abs(rnd(i)) * .5; put(i, S(a) * h * (.35 + q * k), Math.max(0, h * (1.9 * k - 2.1 * k * k) * (.4 + q * .7)), Math.cos(a) * h * (.35 + q * k), h * .04 * (1 - k * .6)); }); }
    else if (id == 'mammoth') { const q = Math.min(1, Math.min(u, 1 - u) * 5); K.head.rotation.set(-.38 * q, .2 * S(u * 14) * q, 0); if (K.s1) K.s1.rotation.set(-1.1 * q, 0, 0); P.forEach((m, i) => { const k = (u * 2.6 + i / 26) % 1; put(i, (rnd(i) * .55 * k + .12 * S(u * 14)) * h, h * (.78 + 1.0 * k - 1.35 * k * k), L * .85 + h * .75 * k, h * .035 * q * (1.1 - k * .5)); }); }
    else if (id == 'parrot') { K.head.rotation.set(-.12 * e, .5 * S(u * 13) * e, .35 * S(u * 26) * e); G.position.y = h * .07 * Math.abs(S(u * 26)) * e; }
    else if (id == 'rhino') { const a = u < .45 ? ease(u / .45) : Math.max(0, 1 - (u - .45) / .08); G.rotation.x = -.55 * a; G.position.y = .28 * h * a; if (u > .52) { const k = (u - .52) / .48; P.forEach((m, i) => { const q = i / 26 * TAU; put(i, S(q) * h * (.4 + 1.1 * k), h * .07 + h * .22 * S(k * Math.PI) * (.6 + .4 * Math.abs(rnd(i))), Math.cos(q) * h * (.4 + 1.1 * k), h * .15 * (1 - k)); }); } }
    else if (id == 'manta') { G.rotation.z = TAU * 2 * ease(u); G.position.y = h * .7 * e; }
    else if (id == 'seahorse') { G.rotation.y = .7 * S(u * 9) * e; G.position.y += h * .06 * S(u * 25) * e; P.forEach((m, i) => { const k = u * 2.1 - i / 26, q = k > 0 && k < 1 && u < .98; put(i, (rnd(i) * .45 * k + .05 * S(k * 14 + i)) * h, h * (.80 + .75 * k), h * (.24 + .35 * k), q ? h * (.022 + .05 * k) * (.6 + Math.abs(rnd(i))) * (k > .9 ? (1 - k) * 10 : 1) : 0); }); }
  }
  return { make, pose, rider, hex, fx, trick, mat };
})();
if (typeof module != 'undefined') module.exports = Pets;
