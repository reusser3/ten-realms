/* The river dragon: a long body that moves in waves, from the head to the tip of the tail */
(() => {
  const { T, S, C, PI, W2, cl, mix, sm, on, step, blink, blinkAt, look, ball } = Rig.h, BACK = ['s1', 's2', 's3', 's4', 's5', 'tip'], none = () => [0, 0];
  /* back(i) bends the parts behind, i from 0 to 5: [up, sideways] */
  function body(u, { y = 0, z = 0, px = 0, yaw = 0, roll = 0, chest = 0, cy = 0 }, back = none) {
    const K = u.K, R = u.R.body.p; K.body.position.set(R.x, R.y + y * u.sz, R.z + z * u.sz); K.body.rotation.set(px, yaw, roll); K.chest.rotation.set(chest, cy, 0); let p = px; BACK.forEach((n, i) => { const [a, b] = back(i); K[n].rotation.set(a, b, 0); if (i < 2) p += a; }); u.pitch = { body: px, chest: px + chest, s2: p }; K.root.updateMatrixWorld(true);
  }
  /* The neck is an S; a stretches it forward (+) or pulls it back (-). The head stays level */
  function head(u, a, x, y, z = 0, jaw = 0) { const K = u.K, p = u.pitch.chest; K.neck.rotation.set(a - p * .4, y * .3, 0); K.neck2.rotation.set(a * .6 - p * .3, y * .35, z * .3); K.head.rotation.set(x - a * 1.6 - p * .3, y * .5, z * .7); K.jaw.rotation.set(jaw, 0, 0); }
  function bits(K, t, wind = 0) { for (const [n, s, q] of [['l', 1, 0], ['r', -1, .9]]) { K['wh' + n].rotation.set(.10 * S(t * 1.7 + q), s * (.12 * S(t * 1.3 + q) + .35 * wind), .12 * S(t * 1.9 + q)); K['wh2' + n].rotation.set(.16 * S(t * 1.7 + q - .8), s * (.18 * S(t * 1.3 + q - .8) + .3 * wind), 0); K['wh3' + n].rotation.set(.22 * S(t * 1.7 + q - 1.6), s * .25 * S(t * 1.3 + q - 1.6), 0); const f = Math.max(0, S(t * 1.1 + q * 2) - .93) * 8; K['ear' + n].rotation.set(0, s * (.25 * wind + .2 * f * S(t * 30)), s * .06 * S(t * 1.2 + q)); } }
  const stand = u => { for (const L of u.legs) step(u, L, 0, 0, 0); };
  const air = (u, k, t) => { for (const L of u.legs) { const f = L.n == 'f', q = .16 * S(t * 7 + (L.s == 'l' ? 0 : 2) + (f ? 0 : 1.4)); L.b[0].rotation.set((f ? .75 : .85) * k + q, 0, L.x > 0 ? .1 : -.1); L.b[1].rotation.set((f ? -.2 : -.5) * k + q, 0, 0); L.b[2].rotation.set(.75 * k, 0, 0); } };
  function gait(u, t, g) {
    const len = u.legs[0].la + u.legs[0].lb, hz = mix(1.05, 1.95, g), A = len * mix(.30, .52, g), duty = mix(.62, .38, g), up = len * mix(.17, .30, g), ph = t * hz, w = ph * W2, P = g ? { bl: 0, br: .13, fl: .50, fr: .64 } : { bl: 0, fl: .25, br: .5, fr: .75 };
    if (g) body(u, { y: .05 * S(w - .6) + .02, px: .13 * S(w + 1), chest: -.12 * S(w + 2.2), roll: .02 * S(w) }, i => [.20 * S(w + 3.4 - i * .85) + (i > 2 ? .05 : 0), .05 * S(w * .5 - i * .7)]); else body(u, { y: .010 * S(w * 2), yaw: .10 * S(w), cy: -.13 * S(w - .3), roll: .03 * S(w + 1) }, i => [.025 * S(w * 2 - i), (i > 2 ? .24 : .15) * S(w + 2.6 - i * .85)]);
    for (const L of u.legs) { const p = ((ph + P[L.n + L.s]) % 1 + 1) % 1, st = p < duty, q = st ? p / duty : (p - duty) / (1 - duty), z = st ? A * (1 - 2 * q) : A * (-1 + 2 * sm(q * .92 + .04)), pi = st ? .7 * sm((q - .72) / .28) : mix(.7, 0, sm(q * 1.5)) + .5 * S(PI * q); step(u, L, -L.x * .10, st ? 0 : up * S(PI * Math.pow(q, .8)), z, pi); }
    if (g) head(u, .26 + .08 * S(w + 1.6), .04 * S(w + 2.4), 0, 0, .12); else head(u, .05 + .04 * S(w * 2), .03 * S(w * 2), .12 * S(w + .8) + .12 * S(t * .7)); bits(u.K, t, g ? 1 : .3); blink(u.K, blinkAt(t)); u.speed = 2 * A / duty * hz;
  }
  function idle(u, t) {
    const K = u.K, q = t % 17, br = S(t * 1.9), back = on(q, 3.8, 5.0, 6.8, 7.8), yawn = on(q, 8.8, 9.8, 11, 11.8), sh = on(q, 13, 13.3, 14.1, 14.6), wob = S(t * 30) * sh, free = 1 - Math.max(back, yawn, sh);
    body(u, { y: .006 * br - .04 * yawn, z: -.05 * yawn, px: .10 * yawn, roll: .06 * wob, yaw: .05 * S(t * .6) + .10 * back, chest: .015 * br, cy: .22 * back }, i => [.02 * S(t * 1.9 - i * .7) + (i > 2 ? .10 * yawn : 0) + (i > 3 ? .12 * back : 0), .10 * S(t * 1.2 - i * .75) * (i > 1 ? 1.3 : .5) + .05 * S(t * 30 - i) * sh - (i > 1 ? .26 * back : 0)]);
    for (const L of u.legs) step(u, L, 0, 0, L.n == 'f' ? .10 * yawn : 0); head(u, .04 * br - .35 * yawn + .20 * back, .03 * br - .10 * yawn + .10 * back, look(t) * .9 * free + 2.1 * back, .12 * S(t * .7) * free + .35 * wob, .75 * on(q, 9.3, 9.9, 10.7, 11.3)); bits(K, t, .15 + sh * S(t * 25) * .6); blink(K, Math.max(blinkAt(t), .9 * on(q, 9.2, 9.7, 10.8, 11.2), sh)); u.puff = q - 10.0;
  }
  /* Dragon fire: it breathes in, then throws its neck forward and sweeps the flames from side to side */
  function fire(u, t) {
    const K = u.K, inn = on(t, .05, .55, .58, .76), out = on(t, .60, .76, 1.95, 2.35), sw = .42 * S((t - .7) * 4.6) * out, sk = .012 * S(t * 60) * out;
    body(u, { y: .03 * inn - .05 * out, z: -.10 * inn + .07 * out, px: -.12 * inn + .07 * out + sk, chest: -.10 * inn, yaw: sw * .15, cy: sw * .25 }, i => [.05 * inn + (i > 2 ? .16 * out + .06 * S(t * 9 - i) * out : 0), .16 * S(t * 5 - i * .8) * (i > 1 ? 1 : .3) - sw * .12]);
    for (const L of u.legs) step(u, L, L.x * .22 * out, 0, (L.n == 'f' ? .06 : -.05) * out); head(u, -.42 * inn + .40 * out, .12 * inn + .16 * out, sw * 1.3, 0, .20 * inn + .85 * out + .05 * S(t * 40) * out); bits(K, t, .4 * inn - .2 + 1.4 * out); blink(K, .25 * inn);
  }
  /* Dragon dance: off the ground, two rounds behind its own tail while it climbs and sinks in waves */
  function dance(u, G, t) {
    const h = u.h, a = .35, b = 3.05, r = .74; if (t < a || t > b) { const k = t < a ? sm(t / .3) : (1 - sm((t - b - .05) / .3)) * sm((t - b) / .05); body(u, { y: -.12 * k, px: t < a ? -.06 * k : .04 * k }, i => [.05 * k, .08 * S(t * 4 - i)]); stand(u); head(u, -.25 * k, 0, 0, 0, t < a ? 0 : .3 * k); bits(u.K, t, .3); blink(u.K, 0); return; }
    const q = (t - a) / (b - a), A = 2 * W2 * sm(q), k = sm(q * 6) * (1 - sm((q - .86) / .14)), w = t * 8, bend = [.24, .32, .34, .32, .28, .30], L = [.30, .32, .32, .30, .28, .2];
    body(u, { px: .12 * S(w) * k, roll: -.30 * k, chest: .10 * S(w + 1) * k, cy: .16 * k }, i => [.22 * S(w - 1 - i * .9) * k, -L[i] / r * .95 * k + (1 - k) * .1 * S(w - i)]); air(u, k, t); head(u, .12 * k, .10 * S(w + 2) * k, .45 * k, 0, .35 * on(q, .3, .4, .6, .7)); bits(u.K, t, 1); blink(u.K, 0);
    G.rotation.y = A; G.position.set(r * (1 - C(A)) - r * k * .9, h * .52 * S(PI * cl(q * 1.02)) ** .6 + .10 * S(A * 1.5) * k, r * S(A));
  }
  /* Pearl juggle: it sits up and bounces a pearl on its nose five times */
  const N = 5, JA = .55, JB = 3.45;
  function juggle(u, t) {
    const K = u.K, k = on(t, .05, .6, 3.4, 3.9), v = cl((t - JA) / (JB - JA)) * N, f = v % 1, side = S(Math.floor(v) * 2.1), hit = t > JA && t < JB ? Math.max(0, 1 - Math.min(f, 1 - f) * 7) : 0;
    body(u, { y: .10 * k + .02 * hit, z: -.10 * k, px: -.52 * k, chest: -.12 * k, yaw: .06 * side * k }, i => i == 0 ? [.34 * k, 0] : i == 1 ? [.22 * k, 0] : [.06 * k, .16 * S(t * 3 - i * .8)]);
    for (const L of u.legs) if (L.n == 'b') step(u, L, L.x * .15 * k, 0, 0); else if (k < .02) step(u, L, 0, 0, 0); else { const s = L.s == 'l' ? 0 : 1.6; L.b[0].rotation.set(-.55 * k + .16 * S(t * 9 + s) * k, 0, 0); L.b[1].rotation.set(-.55 * k, 0, 0); L.b[2].rotation.set(1.0 * k, 0, 0); }
    head(u, -.10 * k, -.30 * k - .22 * hit * k, .12 * side * k, .14 * S(t * 4) * k, .12 * hit); bits(K, t, .2); blink(K, t > 3.5 ? blinkAt(t) : 0); u.pearl = t < JA ? -1 + t / JA : t > JB ? 9 : f; u.pk = k;
  }
  const pal = ['#fff3a6', '#ffcf2e', '#ff8f1f', '#ee4313', '#6b5a58', '#fff9ff', '#9fe6ff'].map(c => new T.Color(c).convertSRGBToLinear());
  function fx() { const f = new T.Group(); for (let i = 0; i < 120; i++) f.add(new T.Mesh(ball, new T.MeshBasicMaterial({ color: pal[0].clone(), transparent: true, toneMapped: false }))); const p = new T.Mesh(new T.SphereGeometry(1, 20, 14), new T.MeshStandardMaterial({ color: pal[5], emissive: pal[6], emissiveIntensity: .25, roughness: .12 })); p.castShadow = true; f.add(p); return f; }
  function show(f, G, move, t) {
    const u = G.userData, P = f.children, m = u.mouth, d = u.aim, rnd = i => Math.abs((S(i * 91.7) * 43758.5) % 1), put = (i, x, y, z, r, c, o = 1) => { if (r < .003) return; P[i].visible = true; P[i].position.set(x, y, z); P[i].scale.setScalar(r); P[i].material.color.copy(pal[c]); P[i].material.opacity = o; };
    if (move == 'attack') for (let i = 0; i < 120; i++) { const T0 = .74 + i / 120 * .42, age = ((t - T0) % .42 + .42) % .42, born = t - age; if (t < T0 || born > 1.95) continue; const q = age / .42, L = 1.75 * (1 - (1 - q) ** 1.6), s = .05 + .34 * q, a = i * 2.4, rr = Math.sqrt(rnd(i)) * s; put(i, m.x + d.x * L + C(a) * rr * d.z, m.y + d.y * L + S(a) * rr * .8 + .18 * q * q, m.z + d.z * L - C(a) * rr * d.x, (.028 + .085 * q) * (.6 + .8 * rnd(i + 11)) * (q > .7 ? (1 - q) * 3.3 : 1), Math.min(3, Math.max(0, Math.floor(q * 3.4 + rnd(i + 5) * 1.3 - .3 + Math.sqrt(rnd(i)) * .6))), .92); }
    else if (move == 'stand' && u.puff > 0 && u.puff < 1.4) for (let i = 0; i < 9; i++) { const q = u.puff / 1.4 - i * .05; if (q > 0) put(i, m.x + (rnd(i) - .5) * .2 * q * 2, m.y + .42 * q + .05 * rnd(i + 3), m.z + .15 * q, .05 * q + .02, 4, .55 * (1 - q)); }
    else if (move == 'trick') for (let i = 0; i < 60; i++) { const q = (t * .55 + i / 60) % 1, a = i / 60 * W2 * 3 + t * 2, e = on(t, .5, .9, 2.8, 3.3); put(i, S(a) * (.95 + .2 * rnd(i)), .1 + q * u.h * 1.35, C(a) * (.95 + .2 * rnd(i)), .024 * e * S(PI * q), 1 + i % 3); }
    else if (move == 'trick2' && u.pearl < 5) { const p = P[120], v = u.pearl, y = v < 0 ? .10 + (-v) * .9 : .10 + 4 * v * (1 - v) * .62; p.visible = u.pk > .3; p.position.set(m.x, m.y + y, m.z - .06); p.scale.setScalar(.095 * cl((u.pk - .3) * 2.5)); for (let i = 0; i < 16; i++) { const a = i / 16 * W2 + t * 5; put(i, m.x + S(a) * .2, m.y + y + C(a) * .2 * S(t * 2), m.z - .06 + C(a) * .2 * C(t * 2), .014 * u.pk, 5 + i % 2); } }
  }
  Rig.kinds.dragon = { fx, show, LONG: { attack: 2.45, trick: 3.4, trick2: 4 }, pose(u, G, m, t) { m == 'walk' ? gait(u, t, 0) : m == 'run' ? gait(u, t, 1) : m == 'attack' ? fire(u, t) : m == 'trick' ? dance(u, G, t) : m == 'trick2' ? juggle(u, t) : idle(u, t); } };
})();
