/* The giant toucan: two strong legs, a head that keeps still while the body walks under it, and a very big beak */
(() => {
  const { T, S, C, PI, W2, cl, mix, sm, on, step, blink, blinkAt, look, ball } = Rig.h;
  function body(u, { x = 0, y = 0, z = 0, px = 0, yaw = 0, roll = 0, chest = 0 }) { const K = u.K, R = u.R.body.p; K.body.position.set(R.x + x * u.sz, R.y + y * u.sz, R.z + z * u.sz); K.body.rotation.set(px, yaw, roll); K.chest.rotation.set(chest, 0, 0); u.pitch = { body: px, chest: px + chest }; K.root.updateMatrixWorld(true); }
  function head(u, a, x, y = 0, z = 0, jaw = 0) { const K = u.K, p = u.pitch.chest; K.neck.rotation.set(a - p * .5, y * .4, z * .4); K.head.rotation.set(x - a * .85 - p * .5, y * .6, z * .6); K.jaw.rotation.set(jaw, 0, 0); }
  /* Folded they hang down at its sides like a cloak; raise 0 is straight out */
  function wing1(K, n, s, raise, fold, curl, d = 0) { const q = K.wl.userData; fold *= q.fold ?? 1; raise += q.raise || 0; K['w' + n].rotation.set(-.10 * fold, s * fold * .50, s * (raise + d * s)); K['w2' + n].rotation.set(0, -s * fold * .30, s * (curl - .10 * fold)); K['w3' + n].rotation.set(0, s * fold * .85, s * (curl * 1.25 - .12 * fold)); }
  const wings = (K, raise, fold, curl = 0, tw = 0, d = 0) => { wing1(K, 'l', 1, raise, fold, curl, d); wing1(K, 'r', -1, raise, fold, curl, d); };
  const tail = (K, x, y = 0, t = 0) => { K.tail.rotation.set(x + .03 * S(t * 2), y, 0); K.tip.rotation.set(x * .6 + .04 * S(t * 2 - .7), y * .8, 0); }, REST = -1.16, rest = (K, d = 0, t = 0) => wings(K, REST + d + .015 * S(t * 2.1), .94), feet = (u, dx = 0, dz = 0) => { for (const L of u.legs) step(u, L, L.x * dx, 0, dz); };
  function gait(u, t, g) {
    const K = u.K, len = u.legs[0].la + u.legs[0].lb, hz = mix(1.15, 2.15, g), A = len * mix(.46, .72, g), duty = mix(.60, .40, g), up = len * mix(.32, .52, g), ph = t * hz, w = ph * W2, st = S(w * 2);
    body(u, { x: .022 * S(w + .4) * (1 - g * .6), y: mix(.014, .045, g) * S(w * 2 + 1) - .015, px: mix(.05, .26, g) + .03 * st, roll: mix(.07, .04, g) * S(w + .4), yaw: .06 * C(w) });
    for (const L of u.legs) { const p = ((ph + (L.s == 'l' ? 0 : .5)) % 1 + 1) % 1, s = p < duty, q = s ? p / duty : (p - duty) / (1 - duty), z = s ? A * (1 - 2 * q) : A * (-1 + 2 * sm(q * .9 + .05)); step(u, L, -L.x * .30, s ? 0 : up * S(PI * Math.pow(q, .85)), z + .02, s ? .7 * sm((q - .7) / .3) : mix(.7, 0, sm(q * 1.6)) + .8 * S(PI * q)); }
    /* pigeon step: the head waits, then jumps forward */ const b = (ph * 2) % 1, bob = b < .3 ? mix(-1, 1, sm(b / .3)) : mix(1, -1, (b - .3) / .7);
    if (g) { head(u, .16 + .05 * st, .02 * st, 0, 0, .10); wings(K, .12 + .42 * S(w * 2), .42, -.22 * C(w * 2)); tail(K, .22, .1 * S(w), t); } else { head(u, .13 * bob, 0, .10 * S(t * .8)); rest(K, .05 * Math.abs(S(w)), t); tail(K, .05, .14 * S(w), t); } blink(K, blinkAt(t)); u.speed = 2 * A / duty * hz;
  }
  function idle(u, t) {
    const K = u.K, q = t % 17, br = S(t * 2.1), pre = on(q, 3.7, 4.4, 6.3, 7), str = on(q, 8, 8.8, 9.9, 10.7), clk = on(q, 11.6, 11.9, 12.7, 13), sh = on(q, 14, 14.2, 15, 15.4), wob = S(t * 34) * sh, free = 1 - Math.max(pre, str, sh, clk), one = on(q, 8.2, 8.9, 9.8, 10.5);
    body(u, { x: .05 * one, y: .006 * br, px: .015 * br - .07 * str + .03 * clk, roll: .08 * wob - .05 * one, yaw: .05 * S(t * .5) }); for (const L of u.legs) step(u, L, 0, L.s == 'r' ? .12 * one : 0, L.s == 'r' ? -.16 * one : 0, L.s == 'r' ? .9 * one : 0);
    const nib = S(t * 15) * pre, tk = Math.max(0, S(t * 26)) * clk; head(u, .10 * pre + .10 * str, .03 * br + .42 * pre + .05 * nib - .28 * clk, look(t) * 1.5 * free + 2.1 * pre, .35 * pre + .45 * wob + .30 * S(t * .7) * free, .08 * Math.max(0, nib) + .34 * tk + .5 * on(q, 8.9, 9.3, 9.8, 10.1));
    wings(K, mix(REST, .55, str) + .015 * br + .22 * sh + .08 * wob, mix(.94, .02, str) - .2 * sh, .12 * str, 0, .12 * pre); tail(K, .10 * str + .12 * wob, .12 * S(t * 1.1), t); blink(K, Math.max(blinkAt(t), .6 * pre, sh));
  }
  /* Fruit cannon: it leans back, then fires five fruits, with a kick for each one */
  const F0 = .55, FD = .20;
  function cannon(u, t) {
    const K = u.K, wind = on(t, .05, .45, .5, .6), aim = on(t, .48, .58, 1.55, 1.95), n = (t - F0) / FD, kick = n > 0 && n < 5.4 ? Math.exp(-(n % 1) * 3.2) * (n < 5 ? 1 : .3) : 0;
    body(u, { y: -.07 * aim - .02 * wind, z: -.05 * wind - .05 * kick, px: -.26 * wind + .10 * aim - .13 * kick }); for (const L of u.legs) step(u, L, L.x * .25 * aim, 0, L.s == 'l' ? .10 * aim : -.10 * aim); head(u, -.28 * wind + .16 * aim - .16 * kick, -.38 * wind + .02 * aim - .10 * kick, 0, 0, .12 * wind + .22 * aim + .42 * kick); wings(K, mix(REST, .30, Math.max(aim, wind * .7)) + .18 * kick, mix(.94, .22, Math.max(aim, wind * .7)), .15 * kick); tail(K, -.25 * aim + .15 * kick, 0, t); blink(K, .3 * wind);
  }
  /* Fruit toss: up, catch, higher, catch, gulp */
  const TOSS = [[.42, 1.12, .5], [1.32, 2.22, .68]];
  function toss(u, t) {
    const K = u.K; let y = 0, up = 0, jaw = 0; for (const [a, b, H] of TOSS) { const f = on(t, a - .22, a - .05, a - .03, a + .12); up += -on(t, a - .02, a + .1, b - .02, b + .12); y += -.10 * f + .05 * on(t, a - .02, a + .05, a + .08, a + .2); jaw += .5 * on(t, b - .3, b - .12, b - .01, b + .05); }
    const g = on(t, 2.24, 2.34, 2.5, 2.75), hop = Math.max(0, S((t - 2.62) / .3 * PI)) * (t > 2.62 && t < 2.92 ? 1 : 0); body(u, { y: y + .02 * g, px: .10 * up + .05 * -y * 5 }); feet(u); head(u, .22 * up - .15 * g, .62 * up - .55 * g, 0, 0, jaw + .10 * g * S(t * 22)); wings(K, mix(REST, -.1, Math.max(-up * .35, hop)) + .5 * hop, mix(.94, .3, Math.max(-up * .35, hop))); tail(K, .12 * up + .2 * hop, .25 * S(t * 16) * on(t, 2.4, 2.5, 2.8, 3), t); u.K.root.position.y = 0; blink(K, g > .3 ? .9 : 0); u.lift = hop;
  }
  /* Beak drum: a roll on the ground with its beak, wings slapping along */
  const HZ = 3.1;
  function drum(u, t) {
    const K = u.K, k = on(t, .15, .7, 3.2, 3.75), b = (t * HZ) % 1, d = b < .35 ? 1 - sm(b / .35) : sm((b - .35) / .65) ** 2, lift = 1 - d, fin = on(t, 3.35, 3.55, 3.8, 3.98); body(u, { y: -.24 * k, z: -.10 * k, px: (.84 - .07 * lift) * k - .12 * fin, roll: .05 * S(t * HZ * PI) * k }); for (const L of u.legs) step(u, L, L.x * .35 * k, 0, L.s == 'l' ? .06 * k : -.04 * k);
    const K1 = u.K, s = Math.floor(t * HZ) % 2; head(u, .20 * k, (.62 - .34 * lift) * k - .35 * fin, 0, .05 * S(t * HZ * PI) * k, .10 * lift * k + .4 * fin); for (const [n, q] of [['l', 0], ['r', 1]]) { const a = q == s ? d : .25, m = n == 'l' ? 1 : -1, ra = mix(REST, -.05 + .65 * a, k), fo = mix(.94, .30, k); wing1(K1, n, m, ra, fo, .15 * a * k); } tail(K, (.45 + .08 * d) * k, 0, t); blink(K, .25 * k); u.beat = b; u.k = k;
  }
  const pal = ['#ff8a2a', '#e8483a', '#ffc83d', '#7ac043', '#c9a46a', '#8a6a42', '#fff0bc'].map(c => new T.Color(c).convertSRGBToLinear());
  function fx() { const f = new T.Group(); for (let i = 0; i < 64; i++) { const o = new T.Mesh(ball, new T.MeshStandardMaterial({ color: pal[0].clone(), roughness: .45 })); o.castShadow = i < 6; f.add(o); } return f; }
  function show(f, G, move, t) {
    const u = G.userData, P = f.children, m = u.mouth, h = u.h, rnd = i => Math.abs((S(i * 91.7) * 43758.5) % 1), put = (i, x, y, z, r, c) => { if (r < .003) return; P[i].visible = true; P[i].position.set(x, y, z); P[i].scale.setScalar(r); P[i].material.color.copy(pal[c]); };
    if (move == 'attack') for (let i = 0; i < 5; i++) { const my = u.d.mouth[1], mz = u.d.mouth[2] - .08, a = t - F0 - i * FD, q = a / .46, X = (i - 2) * .26, Z = 1.55 + .16 * (i % 2); if (a > 0 && q < 1) put(i, X * q, mix(my - .13, .09, q) + .42 * 4 * q * (1 - q) * .6, mz + Z * q, .085 * u.sz, i % 3); else if (q >= 1 && q < 2) for (let j = 0; j < 11; j++) { const b = j * 2.4, e = q - 1; put(6 + i * 11 + j, X + S(b) * .34 * e * (.5 + rnd(j)), .06 + 1.5 * e * (1 - e) * (.4 + rnd(j + 4)), mz + Z + C(b) * .34 * e * (.5 + rnd(j)), .042 * (1 - e), j % 4 == 3 ? 6 : i % 3); } }
    else if (move == 'trick') { let y = null; if (t < TOSS[0][0]) y = .05; for (const [a, b, H] of TOSS) if (t >= a && t <= b) { const v = (t - a) / (b - a); y = .05 + 4 * H * u.sz * v * (1 - v); } if (t > TOSS[0][1] && t < TOSS[1][0]) y = .03; if (y != null && t < TOSS[1][1]) put(0, m.x, m.y + y, m.z - .02, .085 * cl(t * 6), 0); if (t > 2.5 && t < 2.95) for (let j = 0; j < 14; j++) { const e = (t - 2.5) / .45, b = j / 14 * W2; put(6 + j, S(b) * h * .32 * (1 + e), h * .95 + C(b) * h * .30 * (1 + e), .35, .026 * (1 - e), j % 4); } }
    else if (move == 'trick2' && u.k > .6) for (let j = 0; j < 22; j++) { const e = u.beat, b = j * 2.4; put(6 + j, m.x + S(b) * .42 * e * (.4 + rnd(j)), .03 + 1.1 * e * (1 - e) * (.3 + rnd(j + 4)), m.z + C(b) * .34 * e * (.4 + rnd(j)), .032 * (1 - e) * u.k, 4 + j % 2); }
  }
  /* In the air: feet back, wings beating */
  function fly(u, t) { const K = u.K, f = S(t * 17); body(u, { y: .02 * f, px: .30 }); for (const L of u.legs) { L.b[0].rotation.set(.75, 0, 0); L.b[1].rotation.set(-.25, 0, 0); L.b[2].rotation.set(.9, 0, 0); } head(u, .20, .02 * f, 0, 0, .06); wings(K, .16 + .66 * f, .16 + .12 * Math.max(0, -f), -.30 * C(t * 17)); tail(K, .10, 0, t); blink(K, blinkAt(t)); }
  Rig.bird = { fly, body, head, tail, wings, rest, feet, gait, idle, REST }; /* the parrot walks and stands like this too */
  Rig.kinds.toucan = { fx, show, LONG: { attack: 2.1, trick: 3, trick2: 4 }, pose(u, G, m, t) { u.lift = 0; m == 'walk' ? gait(u, t, 0) : m == 'run' ? gait(u, t, 1) : m == 'attack' ? cannon(u, t) : m == 'trick' ? toss(u, t) : m == 'trick2' ? drum(u, t) : m == 'fly' ? fly(u, t) : idle(u, t); if (u.lift) G.position.y = u.lift * .14; } };
})();
