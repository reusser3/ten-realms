/* Made by tools/studio/pets/pack_menu_pets.py from js/critters.js. Do not edit by hand. */
const PetKit = (() => {
  const T = THREE, S = Math.sin, PI = Math.PI, TAU = PI * 2, { Kit } = Shop;
  const shapes = {};
  function shape(b, d) {
    if (shapes[d.id]) return shapes[d.id]; const [at, n, t] = d.at, o1 = at + t * 6, o2 = o1 + n * 6, I = new Uint16Array(b, at, t * 3), P = new Int16Array(b, o1, n * 3), N = new Int8Array(b, o2, n * 3), C = new Uint8Array(b, o2 + n * 3, n), B = new Uint8Array(b, o2 + n * 4, n * 2), W = new Uint8Array(b, o2 + n * 6, n);
    const p = new Float32Array(n * 3), c = new Float32Array(n * 3), si = new Uint8Array(n * 4), sw = new Uint8Array(n * 4), pal = d.pal.map(h => Kit.col(h)); for (let i = 0; i < n * 3; i++) p[i] = P[i] / 32767 * d.q; for (let i = 0; i < n; i++) { pal[C[i]].toArray(c, i * 3); si[i * 4] = B[i * 2]; si[i * 4 + 1] = B[i * 2 + 1]; sw[i * 4] = W[i]; sw[i * 4 + 1] = 255 - W[i]; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3, true)); g.setAttribute('color', new T.BufferAttribute(c, 3)); g.setAttribute('skinIndex', new T.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(sw, 4, true)); g.setIndex(new T.BufferAttribute(I, 1)); return shapes[d.id] = g;
  }
  function model(b, d) {
    const G = new T.Group(), k = d.bones.map(() => new T.Bone()), u = G.userData; u.K = {}; u.h = d.size[4]; d.bones.forEach(([nm, par, x, y, z], i) => { const o = par < 0 ? [0, 0, 0] : d.bones[par].slice(2); k[i].position.set(x - o[0], y - o[1], z - o[2]); k[i].userData.y = k[i].position.y; if (par >= 0) k[par].add(k[i]); u.K[nm] = k[i]; });
    G.add(k[0]); G.updateMatrixWorld(true); const m = u.m = new T.SkinnedMesh(shape(b, d), new T.MeshStandardMaterial({ vertexColors: true, roughness: .62, skinning: true })); m.frustumCulled = false; m.bind(new T.Skeleton(k), new T.Matrix4()); G.add(m); return G;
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
  /* o is "p-pet" of data/m3-<realm>-bag.json, c its color */
  const make = (o, c) => { const b = Uint8Array.from(atob(o.b), q => q.charCodeAt(0)).buffer, t = o.tints[c] || {}, G = model(b, { ...o.d, id: o.d.id + o.d.q + o.gait + c, pal: o.d.pal.map((h, i) => t[o.d.slots[i]] || h) }); G.userData.d = o.d; G.userData.gait = o.gait; return G; };
  return { make, pose };
})();
