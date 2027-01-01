/* Player characters. The shapes come from tools/studio and are packed in assets/beans.
   A look is { sk, hc, h, f, o, c, x }: skin color, hair color, hair, face, costume, changed colors for each costume, and the bought pieces that are worn (js/island/finery.js).
   Hair, fur, feathers and leaves are made of many small pieces (js/island/coat.js).
   Everyone else gets it as one line of text (`lk`), made by pack() and checked by read(). Nothing from another player is used unchecked. */
const Folk = (() => {
  const T = THREE, SIZE = .6, DIR = 'assets/beans/', hexOk = h => /^[0-9a-f]{6}$/.test(h), idOk = i => /^[a-z]{2,14}$/.test(i), files = {};
  /* Hair comes from js/island/hair.js, faces from js/island/faces.js. Only add at the end of their lists, because saves keep the number */
  const HAIR = Hair.NAMES, /* the faces of the people in the stands (crowd.js) */ FACES = ['Smirk', 'Big smile', 'Lashes', 'Freckles', 'Happy', 'Moustache', 'Big beard'];
  const SKINS = ['fbdcc2', 'f0b58c', 'd99a6c', 'a96b42', '7a4a2e', '4f2f1e', 'b9d48a', 'c9b4ea'], HAIRC = ['1f1712', '5a2f1a', '8a5230', 'c8722e', 'e8c56a', 'c9c9cc', 'c8372f', 'd86a9a', '8a5ac0', '3f7ac0', '3f8a4a'], CLOTH = ['f1e2c2', 'ffffff', 'd63a2c', 'e2933a', 'f2c84a', '5f8a45', '2f9c94', '3f6fb0', '6a3fb0', 'd86a9a', '7a5a3a', '2c2a30'];
  const COST = [0, 100, 250, 600, 1500], TIER = ['Starter', 'Common', 'Rare', 'Epic', 'Legendary'];
  const FACE = { Eyes: '17120f', Shine: 'ffffff', Shine2: '8f7a70', Mouth: '7a2f28', Teeth: 'ffffff', Freckles: 'b0704a', Cheeks: 'f0917e', Pupil: '17120f', Tongue: 'e8746a', Lips: 'c8554f', Star: 'ffd34a', Heart: 'f0476a', Frame: '2a2530', Patch: '1d1a20', Scar: 'c9705f', Paint: 'c8372f', Paint2: 'f7efdc', Plaster: 'e6b98c', Plaster2: 'f6dcb8', Band: 'e8b53a' }, BRIGHT = { Glow: 1.5, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.25, Spark: 1.5 };
  const MADE = /^(Locks|Beard0|Brow|Lid|Iris|Pupil|Eyes|Shine2?|Teeth|Tongue|Lips|Mouth|Star|Heart|Frame|Patch|Band)$/, dim = h => '#'.slice(1) + [0, 2, 4].map(i => Math.round(parseInt(h.slice(i, i + 2), 16) * .9).toString(16).padStart(2, '0')).join('');
  let data = null;
  async function load() { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('characters'); return r.json(); }); get('shared-s').catch(() => {}); }
  /* Files are fetched once. A failed one is tried again a few times. */
  function get(n) { const f = files[n]; if (f) return f.p; const o = files[n] = { b: null }; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).then(b => o.b = b).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return o.p = go(1); }
  const fits = r => data.realms[r].fits, fit = (r, id) => fits(r).find(f => f.id === id) || fits(r)[0];
  const fresh = () => ({ sk: SKINS[1], hc: HAIRC[1], h: 0, f: Faces.clean(0), o: 'starter', c: {}, x: [] }), int = (v, n) => Number.isInteger(v) && v >= 0 && v < n ? v : 0;
  /* Checks a saved look. Older saves had a text here; those start with a new look. */
  function clean(l) { const o = fresh(); if (!l || typeof l != 'object') return o; if (hexOk(l.sk)) o.sk = l.sk; if (hexOk(l.hc)) o.hc = l.hc; o.h = int(l.h, HAIR.length); o.f = Faces.clean(l.f); if (idOk(l.o)) o.o = l.o; o.x = Finery.clean(l.x); for (const [k, m] of Object.entries(l.c && typeof l.c == 'object' ? l.c : {}).slice(0, 30)) if (idOk(k) && m && typeof m == 'object') { const q = Object.entries(m).filter(([s, h]) => /^\w{2,12}$/.test(s) && hexOk(h)).slice(0, 20); if (q.length) o.c[k] = Object.fromEntries(q); } return o; }
  const owned = a => ['starter', ...new Set((Array.isArray(a) ? a : []).filter(i => typeof i == 'string' && idOk(i) && i != 'starter').slice(0, 40))];
  const pack = l => [l.sk, l.hc, l.h, Faces.pack(l.f), l.o, Object.entries(l.c[l.o] || {}).map(q => q.join(':')).join(), ...(l.x?.length ? [l.x.join()] : [])].join('|');
  const read = s => { const a = typeof s == 'string' && s.length < 700 ? s.split('|') : []; if (a.length != 6 && a.length != 7) return fresh(); const l = clean({ sk: a[0], hc: a[1], h: +a[2], f: Faces.read(a[3]), o: a[4], c: { [a[4]]: Object.fromEntries(a[5].split(',').map(q => q.split(':'))) }, x: a[6]?.split(',') }); return l; };
  const stand = id => [ 'c9a77c', '1f1712', HAIR.indexOf('Bald'), '-1', id, ''].join('|');
  /* What a character is made of: [slots, place in the file, points, triangles, file] */
  function parts(r, l, fine) {
    const f = fit(r, l.o), S = data.shared, L = [S.head]; if (f.hands) L.push(S.hands);
    const n = data.realms[r].id + '-' + f.id; return [...L.map(d => fine ? [d.s, 0, ...d.b, d.f] : [d.s, ...d.l, 'shared-s']), fine ? [f.s, 0, ...f.b, n] : [f.s, 0, ...f.l, n + '-s']];
  }
  /* Hair and face: shapes that are made here, not loaded */
  const extra = (r, l, fine) => { const f = fit(r, l.o), hat = f.hat || r == 6 && l.x.includes('head'); /* the captain's hat is a real hat */ return [...Faces.make(l.f, fine), ...(f.hat < 2 ? Hair.make(l.h, fine, !!hat) : [])]; };
  /* One mesh for the whole character, so it is drawn in one go. Arms and legs bend with bones. Everything but the colors is kept, because the same shape is often needed again. */
  const kept = new Map();
  function body(key, P, D, flat, f, r, X0, rich) {
    if (kept.has(key)) { const o = kept.get(key); kept.delete(key); kept.set(key, o); return o; }
    let n = 0, t = 0; for (const p of P) { n += p[2]; t += p[3]; } for (const d of D) { n += d.X.length / 3; t += d.I.length / 3; } const own = new Float32Array(n).fill(1), names = [], X = new Float32Array(n * 3), M = new Int8Array(n * 3), Z = new Uint8Array(n), B = new Uint8Array(n * 4), F = new Uint8Array(n), W = new Uint8Array(n * 4), I = new Uint32Array(t * 3); let a = 0, b = 0;
    for (const [slots, at, v, tri, file] of P) {
      const buf = files[file].b, o1 = at + tri * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, ix = new Uint16Array(buf, at, tri * 3), x = new Int16Array(buf, o1, v * 3), s = new Uint8Array(buf, o3, v), w = new Uint8Array(buf, o3 + v, v), bn = new Uint8Array(buf, o3 + v * 2, v), nr = slots.map(k => { let i = names.indexOf(k); if (i < 0) i = names.push(k) - 1; return i; });
      for (let i = 0; i < v * 3; i++) X[a * 3 + i] = x[i] / 32767 * 1.6; M.set(new Int8Array(buf, o2, v * 3), a * 3); for (let i = 0; i < v; i++) { const q = (a + i) * 4; Z[a + i] = nr[s[i]]; B[q] = bn[i]; W[q] = w[i]; W[q + 1] = 255 - w[i]; } for (let i = 0; i < tri * 3; i++) I[b + i] = a + ix[i]; if (flat && file == P[0][4] && slots === P[0][0]) Faces.flatten(X, M, v); a += v; b += tri * 3;
    }
    for (const d of D) { const v = d.X.length / 3; let k = names.indexOf(d.slot); if (k < 0) k = names.push(d.slot) - 1; X.set(d.X, a * 3); for (let i = 0; i < v * 3; i++) M[a * 3 + i] = d.M[i] * 127; Z.fill(k, a, a + v); F.fill(d.F || 0, a, a + v); own.set(d.G, a); for (let i = a; i < a + v; i++) W[i * 4 + 1] = 255; for (let i = 0; i < d.I.length; i++) I[b + i] = a + d.I[i]; a += v; b += d.I.length; }
    const ao = Coat.shade(X, Float32Array.from(M, m => m / 127), I), add = Coat.grow({ X, M, Z, B, W, I, names }, rich, ao), wall = Coat.lining({ X, M, Z, B, W, I, names }), wn = wall ? wall.Z.length : 0, wi = wall ? wall.I.length : 0, E0 = X0.flatMap(id => id == 'head' && f.hat ? [] : Finery.wear(id, r, rich)), more = add.Z.length, N = n + more + wn + E0.reduce((c, e) => c + e.K.length, 0);
    const o = { X: new Float32Array(N * 3), M: new Int8Array(N * 3), B: new Uint8Array(N * 4), W: new Uint8Array(N * 4), F: new Uint8Array(N), Z: new Uint8Array(N).fill(255), E: new Float32Array(N * 3), K: new Uint8Array(N), I: new Uint32Array(t * 3 + add.I.length + wi + E0.reduce((c, e) => c + e.I.length, 0)), names };
    o.X.set(X); o.X.set(add.X, n * 3); o.M.set(M); o.M.set(add.M, n * 3); o.B.set(B); o.B.set(add.B, n * 4); o.W.set(W); o.W.set(add.W, n * 4); o.F.set(F); o.Z.set(Z); o.Z.set(add.Z, n); o.I.set(I); o.I.set(add.I, t * 3); const kinds = names.map(k => MADE.test(k) ? 9 : Coat.kind(k));
    for (let i = 0; i < n; i++) { const s = ao.out[i] / 255, w = own[i]; o.E[i * 3] = (.50 + .50 * s) * w; o.E[i * 3 + 1] = (.42 + .58 * s) * w; o.E[i * 3 + 2] = (.50 + .50 * s) * w; o.K[i] = kinds[Z[i]]; } for (let i = 0; i < more; i++) { o.E.fill(add.E[i], (n + i) * 3, (n + i) * 3 + 3); o.K[n + i] = 9; }
    let c = n + more, k = t * 3 + add.I.length; if (wall) { o.X.set(wall.X, c * 3); o.M.set(wall.M, c * 3); o.Z.set(wall.Z, c); o.E.fill(.72, c * 3, (c + wn) * 3); for (let i = 0; i < wn; i++) { o.K[c + i] = kinds[wall.Z[i]]; o.W[(c + i) * 4] = 255; } wall.I.forEach((v, i) => o.I[k + i] = v + c); c += wn; k += wi; }
    for (const e of E0) { o.X.set(e.X, c * 3); o.M.set(e.M, c * 3); o.E.set(e.C, c * 3); o.K.set(e.K, c); for (let i = 0; i < e.K.length; i++) { o.B[(c + i) * 4] = e.bone; o.W[(c + i) * 4] = 255; } for (let i = 0; i < e.I.length; i++) o.I[k + i] = e.I[i] + c; c += e.K.length; k += e.I.length; }
    kept.set(key, o); if (kept.size > 14) kept.delete(kept.keys().next().value); return o;
  }
  const HSL = {}, tone = (h, k) => { const c = Kit.col('#' + h); if (BRIGHT[k]) return c.multiplyScalar(BRIGHT[k]); c.getHSL(HSL); return c.setHSL(HSL.h, Math.min(1, HSL.s * 1.1), HSL.l * .97); };
  function shape(r, l, P, rich) {
    const f = fit(r, l.o), C = { ...FACE, Skin: l.sk, Lid: dim(l.sk), Hair: l.hc, Locks: l.hc, Beard0: l.hc, Brow: l.hc, Iris: Faces.PARTS[6][2][l.f?.[6] || 9] }; for (const k in f.colors) C[k] = f.colors[k].slice(1); Object.assign(C, Object.fromEntries(Object.entries(l.c[f.id] || {}).filter(([k]) => k in f.colors)));
    const o = body([r, f.id, l.h, Faces.pack(l.f), l.x.join(), rich].join('/'), P, extra(r, l, rich), l.f !== -1 && l.f[2] > 0, f, r, l.x, rich), n = o.K.length, pal = o.names.map(k => tone(C[k] || '888888', k)), K = Float32Array.from(o.E); for (let i = 0; i < n && o.Z[i] < 255; i++) { const c = pal[o.Z[i]]; K[i * 3] *= c.r; K[i * 3 + 1] *= c.g; K[i * 3 + 2] *= c.b; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(o.X, 3)); g.setAttribute('normal', new T.BufferAttribute(o.M, 3, true)); g.setAttribute('color', new T.BufferAttribute(K, 3)); g.setAttribute('aK', new T.BufferAttribute(o.K, 1)); g.setAttribute('skinIndex', new T.BufferAttribute(o.B, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(o.W, 4, true)); g.setIndex(new T.BufferAttribute(o.I, 1)); g.userData = { face: o.F, hands: !!f.hands, skin: C.Skin }; return g;
  }
  /* Makes a character. It appears as soon as its files are there: first the light version, then the sharp one if `fine`. */
  function person(r, key, fine, then) {
    const g = new T.Group(), body = new T.Group(), l = read(key), bone = (x, y) => { const b = new T.Bone(); b.position.set(x, y, 0); return b; }, b = [new T.Bone(), bone(-.19, .465), bone(.19, .465), bone(-.092, .25), bone(.092, .25)]; for (let i = 1; i < 5; i++) b[0].add(b[i]); b[0].updateMatrixWorld(true); const sk = new T.Skeleton(b), mat = Coat.skin(new T.MeshStandardMaterial({ vertexColors: true, roughness: .66, skinning: true, side: T.DoubleSide })), u = g.userData = { A: [b[1], b[2]], L: [b[3], b[4]], mesh: null, dead: false, sk, mat, level: 0 };
    body.add(b[0]); body.scale.setScalar(SIZE); g.add(body);
    const show = lv => { if (u.dead || u.level >= lv) return; u.level = lv; const m = new T.SkinnedMesh(shape(r, l, parts(r, l, lv > 1), lv > 1), mat); m.castShadow = !!then; m.receiveShadow = true; m.bind(sk, new T.Matrix4()); if (u.mesh) { body.remove(u.mesh); u.mesh.geometry.dispose(); } body.add(u.mesh = m); then && then(); };
    const want = lv => { const N = [...new Set(parts(r, l, lv > 1).map(p => p[4]))]; if (N.every(n => files[n]?.b)) show(lv); else Promise.all(N.map(get)).then(() => show(lv)).catch(() => {}); };
    if (fine) want(2); want(1); return g;
  }
  const free = g => { const u = g.userData; u.dead = true; if (u.em) Emote.drop(u); u.mesh?.geometry.dispose(); u.mat?.dispose(); u.sk?.dispose(); };
  /* Parts of a costume that can change color: [slot, name, original color] */
  const slots = (r, id) => Object.entries(fit(r, id).colors).filter(([k]) => data.parts[k]).map(([k, h]) => [k, data.parts[k], h.slice(1)]);
  return { load, HAIR, FACES, SKINS, HAIRC, CLOTH, COST, TIER, fits, fit, fresh, clean, owned, pack, read, stand, person, free, slots };
})();
