/* Player characters. The shapes come from tools/studio and are packed in assets/beans.
   A look is { sk, hc, h, f, o, c }: skin color, hair color, hair, face, costume, and changed colors for each costume.
   Everyone else gets it as one line of text (`lk`), made by pack() and checked by read(). Nothing from another player is used unchecked. */
const Folk = (() => {
  const T = THREE, SIZE = .6, DIR = 'assets/beans/', hexOk = h => /^[0-9a-f]{6}$/.test(h), idOk = i => /^[a-z]{2,14}$/.test(i), files = {};
  /* Only add hair and faces at the end of these lists, because saves keep the number */
  const HAIR = ['Quiff', 'Short', 'Side sweep', 'Long', 'Ponytail', 'Curly', 'Buns', 'Mohawk', 'Braids', 'Bald'], FACES = ['Smirk', 'Big smile', 'Lashes', 'Freckles', 'Happy', 'Moustache', 'Big beard'];
  const SKINS = ['fbdcc2', 'f0b58c', 'd99a6c', 'a96b42', '7a4a2e', '4f2f1e', 'b9d48a', 'c9b4ea'], HAIRC = ['1f1712', '5a2f1a', '8a5230', 'c8722e', 'e8c56a', 'c9c9cc', 'c8372f', 'd86a9a', '8a5ac0', '3f7ac0', '3f8a4a'], CLOTH = ['f1e2c2', 'ffffff', 'd63a2c', 'e2933a', 'f2c84a', '5f8a45', '2f9c94', '3f6fb0', '6a3fb0', 'd86a9a', '7a5a3a', '2c2a30'];
  const COST = [0, 100, 250, 600, 1500], TIER = ['Starter', 'Common', 'Rare', 'Epic', 'Legendary'];
  const FACE = { Eyes: '17120f', Shine: 'ffffff', Shine2: '8f7a70', Mouth: '7a2f28', Teeth: 'ffffff', Freckles: 'b0704a', Cheeks: 'f0917e' }, BRIGHT = { Glow: 1.5, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.25, Spark: 1.5 };
  /* What moves in a face during an emote: 1 the eyes, 2 the brows, 3 the mouth (js/emotes.js) */
  const FMOVE = { Eyes: 1, Shine: 1, Shine2: 1, Hair: 2, Mouth: 3 };
  let data = null;
  async function load() { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('characters'); return r.json(); }); get('shared-s').catch(() => {}); }
  /* Files are fetched once. A failed one is tried again a few times. */
  function get(n) { const f = files[n]; if (f) return f.p; const o = files[n] = { b: null }; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).then(b => o.b = b).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return o.p = go(1); }
  const fits = r => data.realms[r].fits, fit = (r, id) => fits(r).find(f => f.id === id) || fits(r)[0];
  const fresh = () => ({ sk: SKINS[1], hc: HAIRC[1], h: 0, f: 0, o: 'starter', c: {} }), int = (v, n) => Number.isInteger(v) && v >= 0 && v < n ? v : 0;
  /* Checks a saved look. Older saves had a text here; those start with a new look. */
  function clean(l) { const o = fresh(); if (!l || typeof l != 'object') return o; if (hexOk(l.sk)) o.sk = l.sk; if (hexOk(l.hc)) o.hc = l.hc; o.h = int(l.h, HAIR.length); o.f = int(l.f, FACES.length); if (idOk(l.o)) o.o = l.o; for (const [k, m] of Object.entries(l.c && typeof l.c == 'object' ? l.c : {}).slice(0, 30)) if (idOk(k) && m && typeof m == 'object') { const q = Object.entries(m).filter(([s, h]) => /^\w{2,12}$/.test(s) && hexOk(h)).slice(0, 20); if (q.length) o.c[k] = Object.fromEntries(q); } return o; }
  const owned = a => ['starter', ...new Set((Array.isArray(a) ? a : []).filter(i => typeof i == 'string' && idOk(i) && i != 'starter').slice(0, 40))];
  const pack = l => [l.sk, l.hc, l.h, l.f, l.o, Object.entries(l.c[l.o] || {}).map(q => q.join(':')).join()].join('|');
  const read = s => { const a = typeof s == 'string' && s.length < 700 ? s.split('|') : []; if (a.length != 6) return fresh(); const l = clean({ sk: a[0], hc: a[1], h: +a[2], f: +a[3], o: a[4], c: { [a[4]]: Object.fromEntries(a[5].split(',').map(q => q.split(':'))) } }); if (a[3] == '-1') l.f = -1; return l; };
  const stand = id => [ 'c9a77c', '1f1712', HAIR.indexOf('Bald'), -1, id, ''].join('|');
  /* What a character is made of: [slots, place in the file, points, triangles, file] */
  function parts(r, l, fine) {
    const f = fit(r, l.o), S = data.shared, L = [S.head]; if (l.f >= 0) L.push(S.face[FACES[l.f]]); if (f.hands) L.push(S.hands); if (HAIR[l.h] != 'Bald' && f.hat < 2) L.push((f.hat ? S.under : S.hair)[HAIR[l.h]]);
    const n = data.realms[r].id + '-' + f.id; return [...L.map(d => fine ? [d.s, 0, ...d.b, d.f] : [d.s, ...d.l, 'shared-s']), fine ? [f.s, 0, ...f.b, n] : [f.s, 0, ...f.l, n + '-s']];
  }
  /* One mesh for the whole character, so it is drawn in one go. Arms and legs bend with bones. */
  function shape(r, l, P) {
    const face0 = l.f >= 0 ? data.shared.face[FACES[l.f]].s : 0, f = fit(r, l.o), C = { ...FACE, Skin: l.sk, Hair: l.hc }; for (const k in f.colors) C[k] = f.colors[k].slice(1); Object.assign(C, Object.fromEntries(Object.entries(l.c[f.id] || {}).filter(([k]) => k in f.colors)));
    let n = 0, t = 0; for (const p of P) { n += p[2]; t += p[3]; } const X = new Float32Array(n * 3), M = new Int8Array(n * 3), K = new Float32Array(n * 3), B = new Uint8Array(n * 4), F = new Uint8Array(n), W = new Uint8Array(n * 4), I = new Uint32Array(t * 3); let a = 0, b = 0;
    for (const [slots, at, v, tri, file] of P) {
      const buf = files[file].b, o1 = at + tri * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, ix = new Uint16Array(buf, at, tri * 3), x = new Int16Array(buf, o1, v * 3), s = new Uint8Array(buf, o3, v), w = new Uint8Array(buf, o3 + v, v), bn = new Uint8Array(buf, o3 + v * 2, v), pal = slots.map(k => { const c = Kit.col('#' + (C[k] || '888888')).multiplyScalar(BRIGHT[k] || 1); return [c.r, c.g, c.b]; });
      for (let i = 0; i < v * 3; i++) X[a * 3 + i] = x[i] / 32767 * 1.6; M.set(new Int8Array(buf, o2, v * 3), a * 3); for (let i = 0; i < v; i++) { const q = (a + i) * 4; K.set(pal[s[i]], (a + i) * 3); B[q] = bn[i]; if (slots === face0) F[a + i] = FMOVE[slots[s[i]]] || 0; W[q] = w[i]; W[q + 1] = 255 - w[i]; } for (let i = 0; i < tri * 3; i++) I[b + i] = a + ix[i]; a += v; b += tri * 3;
    }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(X, 3)); g.setAttribute('normal', new T.BufferAttribute(M, 3, true)); g.setAttribute('color', new T.BufferAttribute(K, 3)); g.setAttribute('skinIndex', new T.BufferAttribute(B, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(W, 4, true)); g.setIndex(new T.BufferAttribute(I, 1)); g.userData = { face: F, hands: !!f.hands, skin: C.Skin }; return g;
  }
  /* Makes a character. It appears as soon as its files are there: first the light version, then the sharp one if `fine`. */
  function person(r, key, fine, then) {
    const g = new T.Group(), body = new T.Group(), l = read(key), bone = (x, y) => { const b = new T.Bone(); b.position.set(x, y, 0); return b; }, b = [new T.Bone(), bone(-.19, .465), bone(.19, .465), bone(-.092, .25), bone(.092, .25)]; for (let i = 1; i < 5; i++) b[0].add(b[i]); b[0].updateMatrixWorld(true); const sk = new T.Skeleton(b), mat = new T.MeshStandardMaterial({ vertexColors: true, roughness: .62, skinning: true }), u = g.userData = { A: [b[1], b[2]], L: [b[3], b[4]], mesh: null, dead: false, sk, mat, level: 0 };
    body.add(b[0]); body.scale.setScalar(SIZE); g.add(body);
    const show = lv => { if (u.dead || u.level >= lv) return; u.level = lv; const m = new T.SkinnedMesh(shape(r, l, parts(r, l, lv > 1)), mat); m.castShadow = !!then; m.receiveShadow = true; m.bind(sk, new T.Matrix4()); if (u.mesh) { body.remove(u.mesh); u.mesh.geometry.dispose(); } body.add(u.mesh = m); then && then(); };
    const want = lv => { const N = [...new Set(parts(r, l, lv > 1).map(p => p[4]))]; if (N.every(n => files[n]?.b)) show(lv); else Promise.all(N.map(get)).then(() => show(lv)).catch(() => {}); };
    if (fine) want(2); want(1); return g;
  }
  const free = g => { const u = g.userData; u.dead = true; if (u.em) Emote.drop(u); u.mesh?.geometry.dispose(); u.mat?.dispose(); u.sk?.dispose(); };
  /* Parts of a costume that can change color: [slot, name, original color] */
  const slots = (r, id) => Object.entries(fit(r, id).colors).filter(([k]) => data.parts[k]).map(([k, h]) => [k, data.parts[k], h.slice(1)]);
  return { load, HAIR, FACES, SKINS, HAIRC, CLOTH, COST, TIER, fits, fit, fresh, clean, owned, pack, read, stand, person, free, slots };
})();
