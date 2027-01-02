/* How the upgraded four legged pets move: feet that stay where they are put, knees that bend by themselves, wings that fold.
   Rig.load(buffer, d) makes the model, Rig.pose(G, move, t) bends it. t is in seconds since the move began, so the same clock gives the same picture on every screen.
   Moves: stand, walk, run, attack, trick, trick2, and fly for those with wings. Rig.play does the same, but flows from one move into the next. LONG holds the seconds of the last three. */
const Rig = (() => {
  const T = THREE, S = Math.sin, C = Math.cos, PI = Math.PI, W2 = PI * 2, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), mix = (a, b, k) => a + (b - a) * k, sm = u => { u = cl(u); return u * u * (3 - 2 * u); }, on = (t, a, b, c, d) => sm((t - a) / (b - a)) * (1 - sm((t - c) / (d - c)));
  const LONG = { attack: 2.3, trick: 2.7, trick2: 4 }, GLOW = new Set(['Rune', 'Star', 'Lava', 'Fire', 'Core', 'Glow', 'Bolt', 'Ice2']), v = new T.Vector3(), w = new T.Vector3(), m4 = new T.Matrix4();
  function load(b, d) {
    const [at, n, t] = d.at, o1 = at + t * 6, o2 = o1 + n * 6, I = new Uint16Array(b, at, t * 3), P = new Int16Array(b, o1, n * 3), N = new Int8Array(b, o2, n * 3), Cc = new Uint8Array(b, o2 + n * 3, n), B = new Uint8Array(b, o2 + n * 4, n * 2), Wt = new Uint8Array(b, o2 + n * 6, n), Sh = new Uint8Array(b, o2 + n * 7, n);
    const p = new Float32Array(n * 3), c = new Float32Array(n * 3), si = new Uint8Array(n * 4), sw = new Uint8Array(n * 4), pal = d.pal.map(h => new T.Color(h).convertSRGBToLinear()), gl = d.slots.map(s => GLOW.has(s));
    for (let i = 0; i < n * 3; i++) p[i] = P[i] / 32767 * d.q;
    for (let i = 0; i < n; i++) { const q = pal[Cc[i]], k = gl[Cc[i]] ? 1 : (Sh[i] / 255 * 1.2) ** 1.5; c[i * 3] = q.r * k; c[i * 3 + 1] = q.g * k; c[i * 3 + 2] = q.b * k; si[i * 4] = B[i * 2]; si[i * 4 + 1] = B[i * 2 + 1]; sw[i * 4] = Wt[i]; sw[i * 4 + 1] = 255 - Wt[i]; }
    const a = [], e = [], J = d.tri || I; /* tri: the light version, fewer triangles on the same points */ for (let i = 0; i < J.length; i += 3) (gl[Cc[J[i]]] ? e : a).push(J[i], J[i + 1], J[i + 2]);
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3, true)); g.setAttribute('color', new T.BufferAttribute(c, 3)); g.setAttribute('skinIndex', new T.BufferAttribute(si, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(sw, 4, true)); g.setIndex([...a, ...e]); g.addGroup(0, a.length, 0); if (e.length) g.addGroup(a.length, e.length, 1);
    return assemble(g, d, e.length);
  }
  /* Bones, joints and legs for a shape. glowing: it has a second part that shines by itself */
  function assemble(g, d, glowing) {
    const G = new T.Group(), k = d.bones.map(() => new T.Bone()), u = G.userData; u.K = {}; u.R = {}; u.d = d; u.h = d.size[4]; u.sz = d.sz || 1; /* how much smaller than the heroic one */
    d.bones.forEach(([nm, par, x, y, z], i) => { const o = par < 0 ? [0, 0, 0] : d.bones[par].slice(2); k[i].position.set(x - o[0], y - o[1], z - o[2]); k[i].rotation.order = 'ZYX'; if (par >= 0) k[par].add(k[i]); u.K[nm] = k[i]; u.R[nm] = { a: new T.Vector3(x, y, z), p: k[i].position.clone() }; });
    G.add(k[0]); G.updateMatrixWorld(true); const M = [new T.MeshStandardMaterial({ vertexColors: true, roughness: .66, skinning: true }), new T.MeshBasicMaterial({ vertexColors: true, skinning: true, toneMapped: false })], m = u.m = new T.SkinnedMesh(g, glowing ? M : M[0]); u.glow = M[1]; m.frustumCulled = false; m.castShadow = true; m.bind(new T.Skeleton(k), new T.Matrix4()); G.add(m);
    const up = n => d.bones[d.bones.find(q => q[0] == n)[1]][0], feet = d.feet || { f: .095, b: .12 }; /* from the ankle to the ball of the foot */
    u.legs = [['f', 'l'], ['f', 'r'], ['b', 'l'], ['b', 'r']].filter(([n, s]) => u.K[n + '3' + s]).map(([n, s]) => { const par = up(n + s); const H = u.R[n + s].a, K = u.R[n + '2' + s].a, A = u.R[n + '3' + s].a, th = (a, b) => Math.atan2(b.z - a.z, a.y - b.y), ball = A.z + feet[n];
      return { n, s, par, H, A, x: A.x, z: ball, off: [A.y, A.z - ball], la: Math.hypot(K.y - H.y, K.z - H.z), lb: Math.hypot(A.y - K.y, A.z - K.z), ta: th(H, K), tb: th(K, A), side: Math.sign(th(H, K) - th(H, A)) || 1, b: [1, 2, 3].map(i => u.K[n + (i > 1 ? i : '') + s]) }; });
    return G;
  }
  /* Puts a foot on a spot: x, y, z of the ball of the foot in the space of the pet, pitch lifts the heel */
  function step(u, L, dx, y, dz, pitch = 0) {
    const par = u.K[L.par], c = C(pitch), s = S(pitch), [oy, oz] = L.off; v.set(L.x + dx, y + oy * c - oz * s, L.z + dz + oy * s + oz * c); m4.copy(par.matrixWorld).invert(); v.applyMatrix4(m4); w.copy(L.H).sub(u.R[L.par].a); v.sub(w);
    const side = Math.atan2(v.x - (L.A.x - L.H.x), -v.y), Y = Math.hypot(v.x - (L.A.x - L.H.x), v.y) * Math.sign(-v.y || 1), D = cl(Math.hypot(Y, v.z), Math.abs(L.la - L.lb) + .01, (L.la + L.lb) * .998), dir = Math.atan2(v.z, Y), A = dir + L.side * Math.acos(cl((L.la ** 2 + D * D - L.lb ** 2) / (2 * L.la * D), -1, 1)), kz = L.la * S(A), ky = L.la * C(A), Bt = Math.atan2(D * S(dir) - kz, D * C(dir) - ky);
    const r1 = -(A - L.ta), r2 = -(Bt - L.tb) - r1; L.b[0].rotation.set(r1, 0, side); L.b[1].rotation.set(r2, 0, 0); L.b[2].rotation.set(pitch - (u.pitch[L.par] || 0) - r1 - r2, 0, 0);
  }
  /* Legs in the air: k 0 hanging, 1 tucked in */
  const tuck = (u, k, kick = 0) => { for (const L of u.legs) { const f = L.n == 'f'; L.b[0].rotation.set(f ? -.9 * k + kick : .55 * k - kick * .6, 0, 0); L.b[1].rotation.set(f ? 1.5 * k : -.9 * k + .3, 0, 0); L.b[2].rotation.set(f ? .7 * k + .4 : .8 * k + .5, 0, 0); } };
  function wings(K, raise, fold, curl = 0, tw = 0, d = 0) { const q = K.wl.userData; /* the first pets fold their wings less, and their arms already point up */ fold *= q.fold ?? 1; raise += q.raise || 0; for (const [n, s] of [['l', 1], ['r', -1]]) { K['w' + n].rotation.set(tw, s * fold * 1.02, s * (raise + d * s)); K['w2' + n].rotation.set(0, -s * fold * 1.25, s * curl); K['w3' + n].rotation.set(0, s * fold * 1.75, s * curl * 1.25); } }
  function tail(K, x, y, lag, t, a = .2, up = 0) { ['tail', 't2', 't3', 'tip'].forEach((n, i) => K[n].rotation.set(x * (i ? .6 : 1) + up * (i > 1 ? 1 : 0) + .05 * S(t * 1.9 - i * .8), y + a * S(t * lag - i * .75) * (.6 + .25 * i), 0)); }
  const blink = (K, k) => { for (const s of ['l', 'r']) K['lid' + s].scale.set(1, Math.max(.02, k), k < .03 ? .02 : 1); }, blinkAt = t => { const u = t % 3.7; return Math.max(1 - Math.abs(u - .9) / .09, 1 - Math.abs(u - 1.22) / .08 * ((Math.floor(t / 3.7) % 2) ? 1 : 99), 0); };
  const LOOK = [.0, .55, .5, -.15, -.6, -.55, .1, .35], look = t => { const i = Math.floor(t / 1.5), u = sm((t / 1.5 - i) / .28); return mix(LOOK[i % 8], LOOK[(i + 1) % 8], u); };
  const bodyAt = (u, y, z, px, pz = 0, yaw = 0, chest = 0) => { const K = u.K, B = K.body, R = u.R.body.p; B.position.set(R.x, R.y + y * u.sz, R.z + z * u.sz); B.rotation.set(px, yaw, pz); K.chest.rotation.set(chest, 0, 0); u.pitch = { body: px, chest: px + chest }; u.K.root.updateMatrixWorld(true); }, stand = (u, k = 0) => { for (const L of u.legs) step(u, L, 0, 0, 0); };
  /* neck and head together: x nods, y turns, z tilts. The head stays level when the body leans */
  const head = (u, x, y, z = 0, neck = 0, jaw = 0) => { const K = u.K, p = u.pitch.chest; K.neck.rotation.set(neck - p * .5, y * .45, z * .3); K.head.rotation.set(x - neck * .7 - p * .5, y * .6, z * .8); K.jaw.rotation.set(jaw, 0, 0); };
  const ears = (K, t, back = 0) => { for (const [n, s, q] of [['l', 1, 0], ['r', -1, 1.3]]) { const f = Math.max(0, S(t * 1.1 + q * 2) - .93) * 8; K['ear' + n].rotation.set(-back * .7 + .25 * f * S(t * 30), 0, s * (.05 * S(t * 1.3 + q) - back * .15)); } };
  /* walking and running: g is 0 for a walk and 1 for a run */
  function gait(u, t, g) {
    const K = u.K, len = u.legs[0].la + u.legs[0].lb, hz = mix(1.02, 1.95, g), A = len * mix(.27, .46, g), duty = mix(.62, .38, g), up = len * mix(.15, .30, g), ph = t * hz, w1 = ph * W2, P = g > .5 ? { bl: 0, br: .13, fl: .50, fr: .64 } : { bl: 0, fl: .25, br: .5, fr: .75 };
    if (g > .5) bodyAt(u, .035 * S(w1 - .6) + .01, 0, .10 * S(w1 + 1.0), .02 * S(w1), 0, -.13 * S(w1 + 2.2)); else bodyAt(u, -.008 + .010 * S(w1 * 2 + .7), 0, .018 * S(w1 * 2), .035 * S(w1), .035 * C(w1), .015 * S(w1 * 2 + 1));
    for (const L of u.legs) { const p = ((ph + P[L.n + L.s]) % 1 + 1) % 1, st = p < duty, q = st ? p / duty : (p - duty) / (1 - duty), z = st ? A * (1 - 2 * q) : A * (-1 + 2 * sm(q * .92 + .04)), lift = st ? 0 : up * S(PI * Math.pow(q, .8)), pi = st ? .75 * sm((q - .72) / .28) : mix(.75, 0, sm(q * 1.5)) + .55 * S(PI * q) - .12 * S(PI * cl(q * 3 - 2)); step(u, L, -L.x * .16 * (1 + g * .4), lift, z, Math.max(-.1, pi)); }
    if (g > .5) { head(u, .10 + .07 * S(w1 + 2.4), 0, 0, .34 + .07 * S(w1 + 1.6)); wings(K, .86 + .09 * S(w1 - .4), .92, .05 * S(w1 - 1.2)); tail(K, .30 + .12 * S(w1), 0, 6, t, .14); ears(K, t, 1); } else { head(u, .04 * S(w1 * 2 + .5), .10 * S(t * .9), 0, .05 + .045 * S(w1 * 2)); wings(K, .92 + .03 * S(w1 * 2), .95, .02 * S(w1 * 2 - .6)); tail(K, .1, 0, 3.2, t, .22); ears(K, t); }
    blink(K, blinkAt(t)); u.speed = 2 * A / duty * hz;
  }
  function idle(u, t) {
    const K = u.K, q = t % 17, br = S(t * 2.1), pre = on(q, 3.6, 4.3, 6.4, 7.1), str = on(q, 7.8, 8.8, 9.9, 10.8), sh = on(q, 11.5, 11.7, 12.4, 12.8), dig = on(q, 13.9, 14.2, 15.9, 16.2), wob = S(t * 34) * sh, free = 1 - Math.max(pre, str, sh);
    bodyAt(u, .005 * br - .035 * str, -.05 * str, .23 * str, .09 * wob, .03 * S(t * .5), .06 * str + .012 * br); for (const L of u.legs) { const f = L.n == 'f'; let y = 0, z = f ? .13 * str : 0, p = 0; if (dig && L.n + L.s == 'fr') { const k = (q - 13.9) * 1.55 % 1; y = dig * .10 * S(PI * cl(k * 1.8)); z += dig * .12 * (k < .55 ? sm(k / .55) : 1 - 1.9 * sm((k - .55) / .45)) ; p = dig * .4 * S(PI * cl(k * 1.8)); } step(u, L, 0, y, z, p); }
    const nib = S(t * 15) * pre; head(u, .035 * br + .32 * pre + .05 * nib - .62 * str + .2 * dig, look(t) * free * (1 - dig) + 2.0 * pre + .03 * nib, .42 * pre + .4 * wob + .14 * S(t * .7) * free, .10 * pre + .10 * str + .16 * dig, .55 * on(q, 8.6, 9.2, 9.8, 10.3) + .10 * Math.max(0, nib));
    if (pre) K.head.rotation.y += .35 * pre; wings(K, .95 + .02 * br + .22 * str + .16 * sh + .06 * wob, .97 - .80 * str - .30 * sh, .12 * str + .08 * wob, 0, .16 * pre); tail(K, .06 - .5 * str, 0, 1.7, t, .30, .1); ears(K, t, str * .8); blink(K, Math.max(blinkAt(t), .85 * on(q, 8.7, 9.1, 9.9, 10.3), .6 * pre, sh));
  }
  const crouch = (u, k, px = 0) => { bodyAt(u, -.17 * k * u.h * .75, -.02 * k, px, 0, 0, 0); stand(u); };
  function attack(u, G, t) {
    const K = u.K, h = u.h; let y = 0; const land = 1.36;
    if (t < .34) { const k = sm(t / .3); crouch(u, k, .05 * k); head(u, -.18 * k, 0, 0, .28 * k); wings(K, mix(.95, 1.28, k), mix(.97, .15, k), .1 * k); tail(K, -.2 * k, 0, 9, t, .15); }
    else if (t < land) { const a = t - .34, r = sm(a / .46), dv = sm((t - .86) / .2), fall = cl((t - 1.0) / (land - 1.0)); y = h * 1.18 * (t < 1.0 ? 1 - (1 - cl(a / .62)) ** 2.2 : 1 - fall ** 2); const flare = sm((t - 1.24) / .1), px = mix(mix(-.75 * S(PI * cl(a / .62) * .5 + .25), 1.12, dv), -.12, flare);
      bodyAt(u, 0, 0, px, 0, 0, mix(-.1 * (1 - dv), 0, flare)); tuck(u, mix(mix(.15, .9, sm(a / .3)), .05, flare), -.75 * flare); const f = S(a * 21 - .4); wings(K, mix(mix(.85 * f, .5, dv), 1.15, flare), mix(mix(.12 + .15 * Math.max(0, -f), 1.0, dv), .05, flare), mix(-.35 * C(a * 21 - .4) * (1 - dv), .12, flare)); head(u, mix(-.1, -.12, dv), 0, 0, mix(-.1, .30, dv), .55 * on(t, .55, .68, 1.2, 1.36)); tail(K, mix(.25, -.05, dv), 0, 10, t, .08); }
    else { const a = t - land, k = (1 - sm((a - .10) / .55)) * sm(a / .06); crouch(u, k * 1.05, .06 * k); for (const L of u.legs) step(u, L, L.x * .22 * k, 0, (L.n == 'f' ? .07 : -.05) * k); head(u, .12 * k, 0, 0, .15 * k, .3 * k); wings(K, mix(.95, .42, k), mix(.97, .02, k), .10 * S(a * 24) * k); tail(K, -.35 * k, 0, 6, t, .2); }
    ears(K, t, 1); blink(K, t < .34 ? .35 : t > 1.7 ? blinkAt(t) : 0); G.position.y = y; u.hit = t - land;
  }
  function loop(u, G, t) {
    const K = u.K, h = u.h, a = .36, b = 2.12, r = h * .62; if (t < a) { const k = sm(t / .32); crouch(u, k, -.05 * k); head(u, -.3 * k, 0, 0, 0); wings(K, mix(.95, 1.3, k), mix(.97, .08, k)); tail(K, -.2 * k, 0, 6, t); }
    else if (t < b) { const q = (t - a) / (b - a), e = q < .5 ? .5 * Math.pow(q * 2, 1.25) : 1 - .5 * Math.pow((1 - q) * 2, 1.25), A = e * W2, f = S(t * 17), k = S(PI * q); bodyAt(u, 0, 0, -.12 * k, 0, 0, -.22 * k); tuck(u, sm(q * 7) * (1 - sm((q - .86) / .14)) * .85, -.5 * sm((q - .86) / .14)); head(u, -.25 * k, 0, 0, -.18 * k, .3 * on(q, .2, .3, .6, .75)); wings(K, .25 + .62 * f * (1 - .5 * k), .06 + .12 * Math.max(0, -f), -.30 * C(t * 17)); tail(K, .28 * k, 0, 8, t, .12); G.rotation.x = -A; const c = h * .45; G.position.set(0, r * (1 - C(A)) + c - (c * C(A)), r * S(A) + c * S(A)); }
    else { const c = t - b, k = (1 - sm((c - .06) / .42)) * sm(c / .07); crouch(u, k * .8, .04 * k); head(u, -.2 * (1 - k) * on(c, .1, .3, .4, .58), 0, 0, .1 * k); wings(K, mix(.95, .6, k), mix(.97, .1, k)); tail(K, .1, 0, 7, t, .3); } ears(K, t, .7); blink(K, 0);
  }
  function bow(u, G, t) {
    const K = u.K, k = on(t, .25, 1.0, 2.75, 3.35), up = on(t, .3, .9, 3.0, 3.7), pr = on(t, 3.2, 3.5, 3.75, 3.98), br = S(t * 2.6); bodyAt(u, -.045 * k, -.03 * k, .30 * k - .04 * pr, 0, 0, .13 * k); for (const L of u.legs) { const r = L.n + L.s; step(u, L, 0, r == 'fl' ? .035 * k : 0, r == 'fr' ? .21 * k : r == 'fl' ? -.15 * k : 0, r == 'fl' ? 1.15 * k : 0); }
    head(u, .52 * k - .35 * pr + .02 * br, 0, .10 * k * br, .42 * k - .12 * pr, .35 * pr); wings(K, .95 + .22 * up + .03 * S(t * 9) * up, mix(.97, -.02, up), .10 * up + .05 * S(t * 9 - .8) * up, -.22 * up); tail(K, -.12 * k, 0, 2.4, t, .25, -.2 * k); ears(K, t, k * .6); blink(K, Math.max(.95 * on(t, .9, 1.2, 2.6, 2.9), 0));
  }
  /* In the air: legs tucked in, wings beating */
  function flying(u, t) { const K = u.K, f = S(t * 15); bodyAt(u, .02 * f, 0, -.10, 0, 0, -.05); tuck(u, .6 + .06 * f, 0); head(u, .04 * f, 0, 0, .06); wings(K, .28 + .72 * f, .05 + .14 * Math.max(0, -f), -.34 * C(t * 15)); tail(K, .16, 0, 7, t, .1); ears(K, t, .8); blink(K, blinkAt(t)); }
  function pose(G, move, t) {
    const u = G.userData, K = u.K; G.position.set(0, 0, 0); G.rotation.set(0, 0, 0); u.speed = 0; u.hit = -1; K.root.position.set(0, 0, 0); const p = G.parent; if (p) p.remove(G); G.updateMatrixWorld(true);
    const kind = kinds[u.d.kind]; if (kind) kind.pose(u, G, move, t); else move == 'walk' ? gait(u, t, 0) : move == 'run' ? gait(u, t, 1) : move == 'attack' ? attack(u, G, t) : move == 'trick' ? loop(u, G, t) : move == 'trick2' ? bow(u, G, t) : move == 'fly' ? flying(u, t) : idle(u, t);
    if (u.d.mouth) { G.updateMatrixWorld(true); const m = u.d.mouth, a = u.R.head.a; u.mouth = K.head.localToWorld(new T.Vector3(m[0] - a.x, m[1] - a.y, m[2] - a.z)); u.aim = new T.Vector3(0, 0, 1).transformDirection(K.head.matrixWorld); }
    if (kinds[u.d.kind]?.after) { G.updateMatrixWorld(true); kinds[u.d.kind].after(u, K); }
    if (K.eyel) for (const e of ['l', 'r']) K['eye' + e].scale.y = 1 - .9 * cl(K['lid' + e].scale.y); /* first pets have no lids: the eye itself gets narrow */
    if (p) p.add(G);
    if (!K.halo && u.m.material.length) u.glow.color.setScalar(1.0 + .18 * S(t * 2.2) + (move == 'attack' ? .25 : 0));
    if (K.halo) { K.halo.position.y = u.R.halo.p.y + .008 * S(t * 2); K.halo.rotation.z = .06 * S(t * 1.1); u.glow.color.setScalar(1.05 + .22 * S(t * 2.4) + (move == 'attack' ? .35 : 0)); for (let i = 0; i < 3; i++) { const a = t * (.9 + (move == 'attack' || move == 'trick' ? 2 : 0)) + i * W2 / 3, q = K['star' + i]; q.position.set(S(a) * .62, u.R['star' + i].p.y + .22 + .14 * S(t * 1.3 + i * 2) + G.position.y * 0, C(a) * .62); q.rotation.y = t * 2 + i; } }
  }
  /* Plays a move and flows into it from whatever the pet was doing. dt: seconds since the last picture. o.rate: how fast, o.at: exactly this moment of the move */
  function play(G, move, dt, o = {}) {
    const u = G.userData, K = u.K; let A = u.A; if (A?.m !== move) { const loop = m => m == 'walk' || m == 'run'; A = u.A = { m: move, t: A && loop(A.m) && loop(move) ? A.t : 0, f: 0, snap: A && Object.keys(K).map(n => [K[n], K[n].quaternion.clone(), K[n].position.clone()]) }; } else A.t += dt * (o.rate ?? 1); if (o.at != null) A.t = o.at;
    pose(G, move, A.t); A.f += dt; const k = sm(A.f / .24); if (A.snap && k < 1) for (const [b, q, p] of A.snap) { b.quaternion.slerp(q, 1 - k); b.position.lerp(p, 1 - k); } else A.snap = null; return A.t;
  }
  /* Rings, dust and feathers for the attack and the tricks. f is a group with the shapes of fx() */
  const ball = new T.SphereGeometry(1, 8, 6), ring = new T.RingGeometry(.86, 1, 48);
  function fx() { const f = new T.Group(), m = ['#ffffff', '#ffd45a', '#e9dcc0'].map(c => new T.MeshStandardMaterial({ color: new T.Color(c).convertSRGBToLinear(), emissive: new T.Color(c).convertSRGBToLinear(), emissiveIntensity: .35, roughness: .6 })); for (let i = 0; i < 30; i++) f.add(new T.Mesh(ball, m[i % 3])); for (let i = 0; i < 2; i++) { const o = new T.Mesh(ring, new T.MeshBasicMaterial({ color: new T.Color(i ? '#ffffff' : '#ffc42e').convertSRGBToLinear(), transparent: true, side: T.DoubleSide, depthWrite: false })); o.rotation.x = -PI / 2; f.add(o); } return f; }
  function show(f, G, move, t) {
    const kind = kinds[G.userData.d.kind]; if (kind) { for (const o of f.children) o.visible = false; return kind.show(f, G, move, t); }
    const h = G.userData.h, P = f.children, rnd = i => Math.abs((S(i * 91.7) * 43758.5) % 1); for (const o of P) o.visible = false; const put = (i, x, y, z, r) => { if (r < .002) return; P[i].visible = true; P[i].position.set(x, y, z); P[i].scale.setScalar(r); };
    if (move == 'attack') { const a = G.userData.hit; if (a > 0 && a < .75) { const k = a / .75, e = 1 - (1 - k) ** 3; for (let i = 0; i < 30; i++) { const q = i * 2.4, d = h * (.25 + (.55 + .6 * rnd(i)) * e); put(i, S(q) * d, h * (.03 + (.35 + .3 * rnd(i + 7)) * 4 * k * (1 - k) * .8), C(q) * d, h * (.045 + .03 * rnd(i + 3)) * (1 - k)); } for (let i = 0; i < 2; i++) { const o = P[30 + i], r = h * (.25 + (1.15 - i * .3) * e); o.visible = true; o.position.y = .015 + i * .004; o.scale.setScalar(r); o.material.opacity = .9 * (1 - k); } } if (t > .34 && t < .8) { const k = (t - .34) / .46; for (let i = 0; i < 12; i++) { const q = i / 12 * W2; put(i, S(q) * h * (.3 + .5 * k), h * .04, C(q) * h * (.3 + .5 * k), h * .045 * (1 - k)); } } }
    else if (move == 'trick') { const q = (t - .5) / 1.6, r = h * .62 + h * .45; for (let i = 0; i < 26; i++) { const w = i / 26, k = q * 1.15 - w; if (k > 0 && k < .55) { const A = w * W2; put(i, (rnd(i) - .5) * h * .5, r * (1 - C(A)) + h * .45 - k * h * .3, r * S(A), h * .024 * (1 - k / .55)); } } }
    else if (move == 'trick2') { const e = on(t, .8, 1.3, 2.9, 3.6); for (let i = 0; i < 30; i++) { const k = (t * .42 + i / 30) % 1, q = i * 2.4; put(i, S(q) * h * (.35 + .55 * rnd(i)), h * (1.35 - k * 1.3), C(q) * h * (.3 + .5 * rnd(i + 5)), h * .017 * e * S(PI * k)); } }
  }
  /* A bag of small shapes for effects: pool([[how many, geometry, shines by itself], ...]). put() shows number i at a place, r is one size or three */
  function pool(L) { const f = new T.Group(); for (const [n, g, lit, op] of L) for (let i = 0; i < n; i++) { const o = new T.Mesh(g, lit ? new T.MeshBasicMaterial({ transparent: true, toneMapped: false, opacity: op || 1, side: T.DoubleSide }) : new T.MeshStandardMaterial({ roughness: .4, transparent: !!op, opacity: op || 1 })); o.castShadow = !lit && !op; f.add(o); } return f; }
  const inks = {}, ink = c => inks[c] = inks[c] || new T.Color(c).convertSRGBToLinear(), put = (f, i, x, y, z, r, c, o) => { const m = f.children[i], big = Array.isArray(r) ? Math.max(...r) : r; if (!m || !(big > .003)) return null; m.visible = true; m.position.set(x, y, z); m.rotation.set(0, 0, 0); Array.isArray(r) ? m.scale.set(...r) : m.scale.setScalar(r); if (c) m.material.color.copy(ink(c)); if (o != null) m.material.opacity = o; return m; }, rnd = i => Math.abs((S(i * 91.7) * 43758.5) % 1);
  const kinds = {}; /* other animals: moves-<name>.js puts { pose, show, fx, LONG } here */
  return { load, assemble, pose, play, fx: d => (kinds[d?.kind]?.fx || fx)(), show, LONG, long: (d, m) => (kinds[d.kind]?.LONG || LONG)[m], kinds, h: { T, S, C, PI, W2, cl, mix, sm, on, step, wings, blink, blinkAt, look, ball, ring, pool, put, rnd } };
})();
