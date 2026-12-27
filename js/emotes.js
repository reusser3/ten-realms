/* Emotes: arms that really bend, simple faces, and a wheel to choose one. Approved by Ethan; the poses come from tools/studio/pets/page/pets.js on the pet-ideas branch.
     Emote.play('wave')     yours: it stops by itself after 6 seconds, or when you walk. Others get `em`: [name, when it began]
     Emote.wear(g, em, t)   puts a character in the pose of an emote, or back to normal without one
   A character normally has one bone in each arm. While it does an emote it borrows a copy of its own shape with five bones in each arm and three in the face. */
const Emote = (() => {
  const T = THREE, S = Math.sin, TAU = Math.PI * 2, LAST = 6, hex = c => Kit.col(c), ball = new T.SphereGeometry(1, 10, 7);
  const ALL = { wave: 'Wave', cheer: 'Cheer', clap: 'Clap', laugh: 'Laugh', bow: 'Bow', point: 'Point', dance: 'Dance', spin: 'Spin', flex: 'Flex', cry: 'Cry', faint: 'Faint', sit: 'Sit down' };
  /* Every realm has one of its own, in the order of REALMS */
  const OWN = [['spores', 'Spore dance'], ['hero', 'Hero pose'], ['petals', 'Petal swirl'], ['beat', 'Chest beat'], ['snake', 'Snake charm'], ['stomp', 'War stomp'], ['jig', 'Pirate jig'], ['fire', 'Fire burst'], ['cloud', 'Cloud seat'], ['bubbles', 'Bubble swim']];
  const KNOWN = new Set([...Object.keys(ALL), ...OWN.map(o => o[0])]), name = id => ALL[id] || OWN.find(o => o[0] == id)?.[1], mine = () => [...Object.keys(ALL), OWN[me][0]];

  /* ---------- Bending arms ---------- */
  const EFX = { cry: ['#7fd0ff', '#c8ecff'], spores: ['#8fd86a', '#f8e08a'], fire: ['#ff6a1f', '#ffd23a', .7], bubbles: ['#d8f8ff', '#8fe0f0'], petals: ['#f58ab4', '#ffd84a'], cloud: ['#ffffff', '#dcecfa'], cheer: ['#ffc83d', '#4fd0b0', .3], snake: ['#e2a93a', '#7fae3f'] };
  const ARM0 = [.235, .46, .0], ARM1 = [.356, .247, .04], GIRTH = [[.10, .20], [.22, .25], [.30, .285], [.52, .29], [.60, .265], [.70, .245], [.80, .23], [.90, .205], [1.0, .195], [1.08, .15], [1.16, 0]], girth = y => { for (let i = 1; i < GIRTH.length; i++) if (y < GIRTH[i][0]) { const [a, p] = GIRTH[i - 1], [b, q] = GIRTH[i]; return y < a ? p : p + (q - p) * (y - a) / (b - a); } return 0; };
  const v0 = new T.Vector3(), v1 = new T.Vector3(), v2 = new T.Vector3(), v3 = new T.Vector3(), m0 = new T.Matrix4(), m1 = new T.Matrix4(), frame = (m, d, h) => { v1.copy(d).normalize(); v2.copy(h).addScaledVector(v1, -h.dot(v1)); if (v2.lengthSq() < 1e-4) v2.set(v1.y, -v1.x, .01); v2.normalize(); v3.crossVectors(v1, v2); return m.makeBasis(v1, v2, v3); };
  /* side -1 or 1. hand and elbow are [out, up, forward]; thumb is where the thumb points. mix 0 leaves the arm hanging. */
  function curve(side, hand, elbow, out) { const e = elbow || [(ARM0[0] + hand[0]) / 2 + .07, (ARM0[1] + hand[1]) / 2, (ARM0[2] + hand[2]) / 2]; for (let k = 0; k < 5; k++) { const t = k / 4, a = (1 - t) * (1 - t), b = 2 * t * (1 - t), c = t * t, p = out[k]; p.set(a * ARM0[0] + b * e[0] + c * hand[0], a * ARM0[1] + b * e[1] + c * hand[1], a * ARM0[2] + b * e[2] + c * hand[2]); const r = Math.hypot(p.x, p.z), w = girth(p.y); if (k && w) { const q = w + [0, .035, .066, .070, .070][k]; if (r < q) { const z = r < .001 ? 0 : q / r; p.x = z ? p.x * z : q; p.z *= z; } } p.x *= side; } return out; }
  const tmp = [0, 1, 2, 3, 4].map(() => new T.Vector3()), tmp2 = tmp.map(v => v.clone()), hint = new T.Vector3(), dir = new T.Vector3();
  function reach(rig, side, hand, elbow, thumb, mix = 1) { const bones = rig.arm[side < 0 ? 0 : 1], P = curve(side, hand, elbow, tmp), Z = mix < 1 ? curve(side, ARM1, null, tmp2) : null; if (Z) P.forEach((p, k) => p.lerp(Z[k], 1 - mix)); for (let k = 0; k < 5; k++) { dir.copy(P[Math.min(4, k + 1)]).sub(P[Math.max(0, k - 1)]); const h = thumb || [0, 0, 1], f = k / 4 * mix; hint.set(h[0] * side * f, h[1] * f, h[2] * f + 1 - f); frame(m0, dir, hint); v0.set((ARM1[0] - ARM0[0]) * side, ARM1[1] - ARM0[1], ARM1[2]); hint.set(0, 0, 1); frame(m1, v0, hint); m0.multiply(m1.transpose()); bones[k].quaternion.setFromRotationMatrix(m0); bones[k].position.copy(P[k]); } }
  function emote(G, n, t, F, amt = n == 'idle' ? 1 : Math.min(1, t / .22)) {
    const rig = G.userData.rig, { B } = rig, [l, r] = rig.legs, P = F ? F.children : [], put = (i, x, y, z, q) => { if (P[i]) { P[i].visible = q > .002; P[i].position.set(x, y, z); P[i].scale.setScalar(Math.max(q * amt, .001)); } }, rnd = i => Math.abs((S(i * 91.7) * 43758.5) % 1), C = Math.cos, u = (t / 2) % 1, w = t * TAU, k = (a, b) => { const q = Math.min(1, Math.max(0, (u - a) / (b - a))); return q * q * (3 - 2 * q); }, mx = (a, b, q) => a.map((v, i) => v + (b[i] - v) * q);
    P.forEach(m => m.visible = false); G.position.y = 0; const A = { l: [ARM1, null, null], r: [ARM1, null, null] }, X = { y: 0, x: 0, z: 0, rx: 0, ry: 0, rz: 0, bx: 0, bz: 0, sy: 1, s: 1, l: [0, 0, 0], r: [0, 0, 0] };
    /* L, R and both set the arms. X.bx and X.bz bend at the hips so the feet stay down; X.rx, ry and rz turn the whole body. */
    const L = (...a) => { A.l = a; }, R = (...a) => { A.r = a; }, both = (...a) => { A.l = A.r = a; }, IN = [-1, 0, 0], UP = [0, 1, 0], HIP = [[.352, .315, .075], [.50, .40, -.05], [0, 0, 1]], hop = (h, f = 1) => { const a = Math.abs(S(w * f / 2)); X.y = h * a; X.sy = 1 + .06 * (a - .5); };
    const E = {
      idle() { const a = S(t * 2.4); X.sy = 1 + .012 * a; both([ARM1[0] + .008 + .008 * a, ARM1[1] + .004 * a, ARM1[2]]); },
      wave() { const a = .42 + .42 * S(w * 1.5); R([.45 + .20 * S(a), .57 + .20 * C(a), .10], [.46, .45, .04], IN); X.bz = -.05; },
      cheer() { hop(.20, 2); const a = .04 * S(w * 2); both([.44 + a, .74 - a * .5, .07], [.44, .50, .02], IN); P.forEach((m, i) => { const q = (u + i / 26) % 1, z = i * 2.4; put(i, S(z) * (.3 + q * .5), 1.0 + 1.1 * q - 1.5 * q * q, C(z) * (.3 + q * .5), .026 * (1 - q)); }); },
      clap() { const a = Math.abs(S(w * 1.5)); both([.068 + .15 * a, .49, .39 - .02 * a], [.42, .42, .26], UP); X.y = .012 * (1 - a); X.bx = .04; },
      laugh() { X.bx = -.16 + .05 * S(w * 4); X.sy = 1 + .03 * S(w * 4); both([.14, .37 + .012 * S(w * 4), .33], [.43, .38, .20], UP); },
      bow() { const a = k(.05, .32) * (1 - k(.68, .95)); X.bx = .72 * a; R(...[[.05, .42, .37], [.42, .38, .24], UP].map((v, i) => i < 2 ? mx(i ? [.36, .35, .02] : ARM1, v, a) : v)); L(mx(ARM1, [.42, .36, -.14], a), mx([.36, .35, .02], [.38, .46, -.10], a)); },
      point() { const a = u < .55 ? S(u / .55 * TAU * 2) * .03 : 0; R([.27, .52 + a * .4, .43 + a], [.40, .47, .16], UP); L(...HIP); X.ry = -.25; X.bx = .06; },
      dance() { hop(.05, 4); const a = S(w); X.bz = .13 * a; X.ry = .30 * S(w * .5); L([.50, .52 + .19 * a, .10], [.42, .43, .03], UP); R([.50, .52 - .19 * a, .10], [.42, .43, .03], UP); X.l = [.45 * S(w * 2), 0, 0]; X.r = [-.45 * S(w * 2), 0, 0]; },
      spin() { const a = k(.15, .75), q = S(Math.PI * a); X.ry = TAU * 2 * a; X.y = .22 * q; both(mx(ARM1, [.52, .50, .02], q), mx([.36, .35, .02], [.38, .48, .01], q)); },
      flex() { const a = u < .5 ? 1 : -1, q = S((u * 2 % 1) * Math.PI) ** .5, up = [[.41, .70, .11], [.56, .42, .03], IN], dn = [[.44, .40, .16], [.46, .42, .0], UP]; L(...(a > 0 ? up.map((v, i) => i < 2 ? mx(dn[i], v, q) : v) : dn)); R(...(a < 0 ? up.map((v, i) => i < 2 ? mx(dn[i], v, q) : v) : dn)); X.bz = .10 * a * q; X.s = 1 + .03 * q; },
      cry() { X.bx = .10 + .025 * S(w * 3); both([.125 + .012 * S(w * 2), .665, .30], [.46, .50, .27], UP); P.forEach((m, i) => { const q = (u * 1.5 + i / 26) % 1, s = i % 2 ? 1 : -1; put(i, s * (.17 + .28 * q), .76 + .25 * q - 1.15 * q * q, .27 + .18 * q, .022 * (1 - q * .4)); }); },
      faint() { const a = k(.12, .40) * (1 - k(.88, .99)), h = S(Math.PI * k(0, .2)); X.rx = -1.5 * a; X.y = .27 * a; X.ry = 1.15 * a; X.x = .30 * a; X.z = .12 * a; const z = mx(ARM1, [.50, .60, .06], a); both(z, mx([.36, .35, .02], [.42, .46, .04], a)); if (h > .02 && a < .9) R(mx(z, [.24, .80, .24], h * (1 - a)), mx([.42, .42, .03], [.46, .52, .16], h * (1 - a)), UP); X.l = [0, 0, -.22 * a]; X.r = [0, 0, .22 * a]; },
      sit() { X.y = -.17; X.l = [-1.5, 0, -.25]; X.r = [-1.5, 0, .25]; X.sy = 1 + .012 * S(t * 2); both([.43, .235, -.10], [.42, .40, -.08]); },
      spores() { hop(.12, 2); const a = S(w * .5); L([.50, .54 + .16 * a, .08], [.42, .44, .03], UP); R([.50, .54 - .16 * a, .08], [.42, .44, .03], UP); X.bz = .10 * a; P.forEach((m, i) => { const q = (u + rnd(i)) % 1, z = i * 2.4 + q * 2; put(i, S(z) * (.25 + .5 * q), .3 + 1.1 * q, C(z) * (.25 + .5 * q), .030 * S(Math.PI * q)); }); },
      hero() { L(...HIP); R([.40, .80 + .01 * S(w), .10], [.46, .50, .05], IN); X.ry = -.25; X.l = [-.12, 0, -.20]; X.r = [.06, 0, .14]; X.sy = 1 + .012 * S(w); },
      petals() { X.ry = t * 1.6; const a = .05 * S(w); both([.51, .53 + a, .05], [.40, .46, .02], UP); P.forEach((m, i) => { const q = i / 26 * TAU * 2 + t * 3; put(i, S(q) * (.66 + .06 * S(i)), .2 + i / 26 * 1.0, C(q) * (.66 + .06 * S(i)), .024); }); },
      beat() { const a = S(w * 3), h = q => [[.12, .47, .34 + .10 * q], [.45, .42, .24], UP]; X.y = .02 * Math.abs(a); L(...h(a > 0 ? a : 0)); R(...h(a < 0 ? -a : 0)); X.bx = -.10; X.bz = .04 * a; },
      snake() { X.bz = .09 * S(w * .5); X.bx = .06; R([.05, .555, .385], [.43, .44, .26], UP); L([.05, .50, .455], [.45, .40, .28], UP); for (let i = 0; i < 8; i++) put(i, 0, .605 - i * .021, .285 + i * .034, i == 7 ? .030 : .019); for (let i = 0; i < 18; i++) { const q = i / 17, y = Math.max(0, q - .25) / .75; put(8 + i, (y > 0 ? .07 * S(w * .5 - q * 3) * y : 0) + (q < .25 ? .09 * C(q * 25) : .09 * C(6.25) * (1 - y)), .03 + .40 * y, .80 + (q < .25 ? .09 * S(q * 25) : 0) - (i == 17 ? .035 : 0), i == 17 ? .046 : .024 + .014 * S(Math.PI * Math.min(1, q + .2))); } },
      stomp() { const a = u < .5 ? 1 : -1, q = S((u * 2 % 1) * Math.PI); (a > 0 ? X.l : X.r)[0] = -1.0 * q; X.y = .03 * q; X.bz = -.10 * a * q; both([.45, .62 + .10 * q, .14], [.52, .42, .04], IN); },
      jig() { hop(.12, 4); X.ry = .45 * S(w * .5); const up = [[.40, .78, .10], [.46, .50, .04], IN]; if (u < .5) { L(...HIP); R(...up); } else { R(...HIP); L(...up); } const a = S(w * 2); X.l = [a > 0 ? -.9 * a : 0, 0, a > 0 ? -.3 * a : 0]; X.r = [a < 0 ? .9 * a : 0, 0, a < 0 ? .3 * -a : 0]; },
      fire() { const a = k(.05, .33), q = 1 - k(.82, 1), b = k(.34, .46) * q, c = a * (1 - k(.34, .42)); X.sy = 1 - .12 * c; X.y = .26 * S(Math.PI * k(.36, .85)); const z = mx(ARM1, [.36, .36, .20], c), e = mx([.36, .35, .02], [.48, .40, .06], c); both(mx(z, [.47, .72, .06], b), mx(e, [.46, .48, .02], b), UP); if (u > .38) { const v = (u - .38) / .62; P.forEach((m, i) => { const z = i / 26 * TAU; put(i, S(z) * (.25 + v), .08 + .5 * S(Math.PI * v) * rnd(i), C(z) * (.25 + v), .065 * (1 - v)); }); } },
      cloud() { X.y = .32 + .07 * S(w * .5); X.l = [-1.5, 0, -.45]; X.r = [-1.5, 0, .45]; both([.27, .37, .29], [.46, .38, .10], UP); P.forEach((m, i) => { const a = i * 2.4, q = Math.sqrt(i / 26) * .34; put(i, S(a) * q, X.y - .02 + .02 * S(t * 2 + i), C(a) * q, .10 - q * .10); }); },
      bubbles() { X.y = .12 + .06 * S(w); X.rx = .30; const c = u * TAU, a = .5 - .5 * C(c), o = S(c); both([.10 + .40 * a, .50 - .05 * o, .42 - .36 * a], [.42, .45, .24 - .18 * a], UP); X.l = [.35 * S(w * 2), 0, 0]; X.r = [-.35 * S(w * 2), 0, 0]; P.forEach((m, i) => { const q = (u + rnd(i)) % 1; put(i, (rnd(i + 9) - .5) * .8 + .04 * S(q * 14), .5 + 1.0 * q, .35 + (rnd(i + 5) - .5) * .4, .034 * S(Math.PI * q) * (.5 + rnd(i))); }); } };
    (E[n] || E.idle)();
    /* Faces: eyes 1 open, 0 closed. brow 1 as drawn, -1 worried, up lifts it. mouth 1 smile, -1 sad. */
    const down = k(.12, .40) * (1 - k(.88, .99)), bent = k(.05, .32) * (1 - k(.68, .95)), [eye, brow, up, mouth] = { laugh: [0, 1, .022, 1.5], cheer: [1, 1, .022, 1.5], clap: [1, 1, .016, 1.2], cry: [.28, -1, .012, -1], faint: [1 - down, down > .1 ? -1 : 1, .01, down > .1 ? -.6 : 1], bow: [1 - bent, 1, .01 * bent, 1], cloud: [0, 1, .014, 1], petals: [0, 1, .016, 1.2], wave: [1, 1, .018, 1.3], spores: [1, 1, .018, 1.3], dance: [1, 1, .014, 1.3], jig: [1, 1, .016, 1.4], bubbles: [1, 1, .014, .7], snake: [.55, 1, .012, .7] }[n] || [t % 3.7 < .13 && n == 'idle' && t > 1 ? 0 : 1, 1, 0, 1], [fe, fb, fm] = rig.face, base = rig.fy = rig.fy || rig.face.map(b => b.position.y), on = amt > .5; fe.scale.y = Math.max(.10, 1 + (eye - 1) * amt); fb.scale.y = on ? brow : 1; fb.position.y = base[1] + up * amt; fm.scale.y = on ? mouth : 1; fm.scale.x = n == 'snake' && on ? .35 : 1;
    const a = amt, by = X.bx * a, bz = X.bz * a, ry = X.ry - TAU * Math.round(X.ry / TAU), H = .25;
    B.rotation.set(X.rx * a + by, ry * a, X.rz * a + bz, 'YXZ'); const z0 = -H * S(by), x0 = H * S(bz); B.position.set((X.x + x0 * C(ry * a) + z0 * S(ry * a)) , X.y * a + H * (2 - C(by) - C(bz)), X.z * a + z0 * C(ry * a) - x0 * S(ry * a)); B.scale.set(1 + (X.s - 1) * a, 1 + (X.sy - 1) * a, 1 + (X.s - 1) * a);
    l.rotation.set(X.l[0] * a - by, X.l[1] * a, X.l[2] * a - bz); r.rotation.set(X.r[0] * a - by, X.r[1] * a, X.r[2] * a - bz); reach(rig, -1, ...[A.l[0], A.l[1], A.l[2]], a); reach(rig, 1, A.r[0], A.r[1], A.r[2], a);
  }
  /* The bones for one character. It keeps its own shape and colors. */
  function rig(g) {
    const u = g.userData, src = u.mesh.geometry, G = new T.Group(), mk = (x, y, z = 0) => { const b = new T.Bone(); b.position.set(x, y, z); return b; }, B = new T.Bone(), legs = [mk(-.092, .25), mk(.092, .25)], arm = [-1, 1].map(q => [0, 1, 2, 3, 4].map(k => mk(q * (ARM0[0] + (ARM1[0] - ARM0[0]) * k / 4), ARM0[1] + (ARM1[1] - ARM0[1]) * k / 4, ARM1[2] * k / 4))), face = [mk(0, .75), mk(0, .84), mk(0, .62)], all = [B, ...legs, ...arm[0], ...arm[1], ...face];
    const ax = ARM1.map((v, i) => v - ARM0[i]), al = ax.reduce((a, v) => a + v * v, 0), P = src.attributes.position, I0 = src.attributes.skinIndex, W0 = src.attributes.skinWeight, F = src.userData.face || [], n = P.count, I = new Uint8Array(n * 4), W = new Float32Array(n * 4), lim = [1, 2, 3].map(() => [9, -9, 0]);
    for (let i = 0; i < n; i++) {
      const b = I0.getX(i), w = W0.array[i * 4] / 255, q4 = i * 4, f = F[i] || 0, y = P.getY(i);
      if (f && (f != 2 || y > .74)) { I[q4] = 12 + f; W[q4] = 1; const l = lim[f - 1]; l[0] = Math.min(l[0], y); l[1] = Math.max(l[1], y); l[2] = Math.max(l[2], P.getZ(i)); }
      else if (b > 2) { I[q4] = b - 2; W[q4] = w; W[q4 + 1] = 1 - w; }
      else if (b) { const q = b < 2 ? -1 : 1, t = Math.max(0, Math.min(3.999, 4 * ((P.getX(i) * q - ARM0[0]) * ax[0] + (y - ARM0[1]) * ax[1] + P.getZ(i) * ax[2]) / al)), k = Math.floor(t), o = b < 2 ? 3 : 8; I[q4] = o + k; I[q4 + 1] = o + k + 1; W[q4] = w * (1 - t + k); W[q4 + 1] = w * (t - k); W[q4 + 2] = 1 - w; }
      else W[q4] = 1;
    }
    lim.forEach((l, k) => { if (l[1] > l[0]) face[k].position.set(0, (l[0] + l[1]) / 2, l[2]); }); for (const b of all) if (b != B) B.add(b); G.add(B); B.updateMatrixWorld(true); const sk = new T.Skeleton(all);
    const geo = new T.BufferGeometry(); for (const a of ['position', 'normal', 'color']) geo.setAttribute(a, src.attributes[a]); geo.setIndex(src.index); geo.setAttribute('skinIndex', new T.BufferAttribute(I, 4)); geo.setAttribute('skinWeight', new T.BufferAttribute(W, 4)); const mat = u.mat.clone(); mat.side = T.DoubleSide;
    const m = new T.SkinnedMesh(geo, mat); m.castShadow = u.mesh.castShadow; m.receiveShadow = true; m.frustumCulled = false; m.bind(sk, new T.Matrix4()); G.add(m); const own = [geo, mat];
    /* Bare hands need the piece of arm that a hanging sleeve hides */
    if (src.userData.hands) { const skin = new T.MeshStandardMaterial({ roughness: .62, skinning: true, color: hex('#' + src.userData.skin), side: T.DoubleSide }); own.push(skin); for (const q of [0, 1]) { const c = new T.CylinderGeometry(.036, .040, 1, 12, 6, true), p = c.attributes.position, k0 = p.count, ci = new Uint8Array(k0 * 4), cw = new Float32Array(k0 * 4), sd = q ? 1 : -1; v0.set(ax[0] * sd, ax[1], ax[2]); hint.set(0, 0, 1); frame(m0, v0, hint); for (let i = 0; i < k0; i++) { const t = 2.7 + 1.2 * (p.getY(i) + .5), k = Math.min(3, Math.floor(t)), o = q ? 8 : 3; v1.set(0, p.getX(i), p.getZ(i)).applyMatrix4(m0); p.setXYZ(i, sd * (ARM0[0] + ax[0] * t / 4) + v1.x, ARM0[1] + ax[1] * t / 4 + v1.y, ax[2] * t / 4 + v1.z); ci[i * 4] = o + k; ci[i * 4 + 1] = o + k + 1; cw[i * 4] = 1 - t + k; cw[i * 4 + 1] = t - k; } c.computeVertexNormals(); c.setAttribute('skinIndex', new T.BufferAttribute(ci, 4)); c.setAttribute('skinWeight', new T.BufferAttribute(cw, 4)); const o = new T.SkinnedMesh(c, skin); o.frustumCulled = false; o.bind(sk, new T.Matrix4()); G.add(o); own.push(c); } }
    G.userData.rig = { B, legs, arm, face }; return { G, src, own, sk, F: null, id: '' };
  }
  function balls(a, b, glow) { const g = new T.Group(), M = [a, b].map(c => new T.MeshStandardMaterial({ color: hex(c), roughness: .5, emissive: hex(c), emissiveIntensity: glow || .12 })); for (let i = 0; i < 26; i++) { const m = new T.Mesh(ball, M[i % 2]); m.visible = false; g.add(m); } g.userData.M = M; return g; }
  function drop(u) { const e = u.em; if (!e) return; u.em = null; if (u.mesh) u.mesh.visible = true; e.G.parent?.remove(e.G); e.own.forEach(o => o.dispose()); e.sk.dispose(); e.F?.userData.M.forEach(m => m.dispose()); }
  function wear(g, id, t) {
    const u = g.userData; if (!id || !u.mesh) return drop(u); if (u.em && u.em.src !== u.mesh.geometry) drop(u); const e = u.em = u.em || rig(g); if (!e.G.parent) u.mesh.parent.add(e.G); u.mesh.visible = false;
    if (e.id != id) { e.id = id; if (e.F) { e.G.remove(e.F); e.F.userData.M.forEach(m => m.dispose()); e.F = null; } if (EFX[id]) e.G.add(e.F = balls(...EFX[id])); }
    emote(e.G, id, t, e.F, Math.max(.01, Math.min(1, t / .22, id == 'sit' ? 1 : (LAST - t) / .25)));
  }

  /* A character frozen in a pose, made of one material: for a monument */
  function statue(g, id, t, mat) { const u = g.userData, e = rig(g); u.em = e; e.id = id; e.G.traverse(o => { if (o.isMesh) { o.material = mat; o.castShadow = true; o.renderOrder = mat.transparent ? 2 : 0; } }); u.mesh.parent.add(e.G); u.mesh.visible = false; emote(e.G, id, t, null, 1); }

  /* ---------- Who does what ---------- */
  let now = null; const time = v => (Net.now() - v) / 1000;
  /* Checks what another player sent. Nothing unknown gets through. */
  const read = q => { const e = q?.em; if (!Array.isArray(e) || !KNOWN.has(e[0]) || typeof e[1] != 'number') return null; const t = time(e[1]); return t > -1 && (e[0] == 'sit' ? t < 3600 : t < LAST) ? [e[0], Math.max(0, t)] : null; };
  function play(id, free) { if (!my || !KNOWN.has(id) || rest || Pet.riding || Lift.on || view == 'game' || !free && !has(id)) return; now = [id, Net.now()]; if (!free) my.met |= 4194304; say({ em: now }); target.on = false; }
  function stop() { if (!now) return; now = null; say({ em: null }); }
  function drawMe(g) { if (now && (pos.moving || hop.on || rest || Lift.on || view == 'game' || now[0] != 'sit' && time(now[1]) >= LAST)) stop(); now ? wear(g, now[0], time(now[1])) : g.userData.em && drop(g.userData); }
  function drawOther(g, q, still) { const e = still ? read(q) : null; e ? wear(g, e[0], e[1]) : g.userData.em && drop(g.userData); }
  const has = id => mine().includes(id) && my.rk >= Ranks.forEmote(id);

  /* ---------- The wheel: hold the button, slide to an emote, let go. Or tap the button and then an emote. ---------- */
  const box = $('wheel'), btn = $('bemo'); let items = [], hot = -1, slid = false;
  function open() {
    if (!my || view != 'play' || far) return; box.textContent = ''; items = []; hot = -1; const L = mine(), R = Math.min(142, innerWidth / 2 - 48);
    L.forEach((id, i) => { const own = i == L.length - 1, a = own ? 0 : -Math.PI / 2 + i / (L.length - 1) * TAU, r = own ? 0 : R, x = innerWidth / 2 + Math.cos(a) * r, y = innerHeight * .46 + Math.sin(a) * r * 1.15, b = el('button', name(id), own ? 'own' : ''); if (!has(id)) b.append(el('small', 'Rank ' + Ranks.forEmote(id))); b.style.left = x + 'px'; b.style.top = y + 'px'; b.disabled = !has(id); b.onclick = () => { shut(); play(id); }; box.append(b); items.push({ id, x, y, b }); }); box.hidden = false;
  }
  const shut = () => { box.hidden = true; }, aim = e => { let d = 46; hot = -1; items.forEach((q, i) => { const v = Math.hypot(e.clientX - q.x, (e.clientY - q.y) * 1.3); if (v < d && !q.b.disabled) { d = v; hot = i; } }); items.forEach((q, i) => q.b.classList.toggle('hot', i == hot)); };
  btn.addEventListener('pointerdown', e => { e.preventDefault(); if (!box.hidden) return shut(); slid = false; open(); try { btn.setPointerCapture(e.pointerId); } catch (x) {} btn.dataset.x = e.clientX; btn.dataset.y = e.clientY; });
  btn.addEventListener('pointermove', e => { if (box.hidden || !e.buttons && e.pointerType == 'mouse') return; if (Math.hypot(e.clientX - btn.dataset.x, e.clientY - btn.dataset.y) > 16) slid = true; if (slid) aim(e); });
  btn.addEventListener('pointerup', () => { if (box.hidden || !slid) return; const q = items[hot]; shut(); if (q) play(q.id); }); btn.addEventListener('pointercancel', shut); box.addEventListener('pointerdown', e => { if (e.target === box) shut(); });
  return { play, stop, statue, wear, drop, drawMe, drawOther, open, shut, mine, name, has, ALL, OWN, get on() { return !!now; } };
})();
