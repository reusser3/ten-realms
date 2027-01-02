/* Buildings, plants and rooms of the ten realms. The shapes come from tools/studio and are packed in assets/homes by pack_homes.py.
   Everything appears in a light version first. The sharp one is loaded and shown only for what is close, so phones stay fast. */
const Homes = (() => {
  const T = THREE, DIR = 'assets/homes/', files = {}, shapes = {}, BRIGHT = { Glow: 1.5, Lamp: 1.3, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.2, Teal: 1.15, Violet: 1.15 };
  /* What shines at night */
  const SHINE = { Glow: 1, Lamp: 1, Fire: 1, Core: 1, Lava: 1, Bolt: .6, Jelly: .5, Crys: .4 }, MUSH = { Teal: .9, Violet: .9 };
  const night = Look.night; let data = null;
  const mat = Look.mat();
  async function load() { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('homes'); return r.json(); }); }
  /* Files are fetched once. A failed one is tried again a few times. */
  function get(n) { if (files[n]) return files[n]; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return files[n] = go(1); }
  /* The shops are packed smaller: zipped, with differences instead of numbers (squeeze in tools/studio/pack_gameshops.py). This turns one back into an ordinary piece. */
  const wide = {}, unzip = (n, [, v, t]) => wide[n] = wide[n] || get(n).then(async b => {
    const q = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()), out = new ArrayBuffer(t * 6 + v * 10), I = new Uint16Array(out, 0, t * 3), X = new Int16Array(out, t * 6, v * 3), N = new Int8Array(out, t * 6 + v * 6, v * 3), tz = t * 3, vz = t * 6, vw = v * 3, nz = vz + v * 6; let a = 0;
    for (let i = 0; i < t; i++) { a = a + (q[i] | q[tz + i] << 8) & 0xffff; I[i * 3] = a; for (const k of [1, 2]) I[i * 3 + k] = a + (q[t * k + i] | q[tz + t * k + i] << 8); }
    for (let k = 0; k < 3; k++) for (let i = 0, x = 0, m = 0; i < v; i++) { X[i * 3 + k] = x = x + (q[vz + v * k + i] | q[vz + vw + v * k + i] << 8) << 16 >> 16; N[i * 3 + k] = m = m + q[nz + v * k + i] << 24 >> 24; }
    new Uint8Array(out, t * 6 + v * 9).set(q.subarray(nz + v * 3, nz + v * 4)); return out;
  }).catch(e => { delete wide[n]; throw e; });
  function shape(r, b, [at, v, t], slots, colors, size) {
    const o1 = at + t * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, x = new Int16Array(b, o1, v * 3), k = new Uint8Array(b, o3, v), X = new Float32Array(v * 3), C = new Float32Array(v * 3), G = new Uint8Array(v), pal = slots.map(n => { const c = Kit.col(colors[n] || '#888888').multiplyScalar(BRIGHT[n] || 1); return [c.r, c.g, c.b]; }), sh = slots.map(n => 255 * (SHINE[n] || r === 0 && MUSH[n] || 0)), q = 1.6 * size / 32767;
    for (let i = 0; i < v * 3; i++) X[i] = x[i] * q; for (let i = 0; i < v; i++) { C.set(pal[k[i]], i * 3); G[i] = sh[k[i]]; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(X, 3)); g.setAttribute('normal', new T.BufferAttribute(new Int8Array(b, o2, v * 3), 3, true)); g.setAttribute('color', new T.BufferAttribute(C, 3)); g.setAttribute('aG', new T.BufferAttribute(G, 1, true)); g.setIndex(new T.BufferAttribute(new Uint16Array(b, at, t * 3), 1)); g.userData.k = k; return g;
  }
  /* One shape from a file. Shapes are shared and kept. look: what js/island/look.js does with it. A light version is shown at once and gets its shade a moment later */
  const want = (r, file, id, d, slots, colors, size, z, look) => shapes[id] = shapes[id] || (z ? unzip(file, d) : get(file)).then(b => { const g = shape(r, b, d, slots, colors, size); if (!look) return g; const q = Look.dress(g, g.userData.k, slots, look); return look.rich ? q : g; }).catch(e => { delete shapes[id]; throw e; });
  /* What is special about the buildings of a realm: the tiles of the temple are smaller */
  const COATS = { 2: { Roof: { bit: 'tile', d: .062, l: .088, w: .066, lift: .05, rows: 1, min: .60 } } };
  const mesh = g => { const m = new T.Mesh(g, mat); m.castShadow = m.receiveShadow = true; return m; };
  /* A building. near(true) shows the sharp version as soon as it is there. */
  function building(r, t, l, then) {
    const R = data.realms[r], b = R.build[t], d = b.m[l - 1], g = new T.Group(), id = R.key + '-' + t + l; let low = null, hi = null, on = false, dead = false; const show = () => { if (low) low.visible = !(on && hi); if (hi) hi.visible = on; };
    want(r, d.file || R.key + '-s', id + '-s', d.l, d.s, b.colors, b.size * BIG, 0, { unit: BIG, coat: COATS[r] }).then(q => { if (dead) return; g.add(low = mesh(q)); show(); then && then(); }).catch(() => {});
    g.userData = { h: d.h * BIG, near(v) { if (v == on || dead) return; on = v; if (v && !hi) want(r, id, id, d.b, d.s, b.colors, b.size * BIG, d.z, { unit: BIG, rich: 1, coat: COATS[r], tris: t == 'hall' ? 18000 : 9000 }).then(q => { if (dead || hi) return; g.add(hi = mesh(q)); if (d.s.some(n => /^Cloud/.test(n))) hi.add(Mist.make(q, d.s, /^Cloud2?$/, BIG, 1e3)); show(); then && then(); }).catch(() => {}); show(); then && then(); }, free() { dead = true; } }; return g;
  }
  const IN = { Roof: 0, Roof2: 0, Pink: 0, Cactus: 0, Shell: 0, Shell2: 0, Fan: 0, Fan2: 0, Fur: { bit: 'fur', d: .05, l: .10, w: .10, lift: .3 } };
  /* The inside of a building, at full size. Furniture you cannot walk through comes as a small map (free()). */
  function room(r, t, l, then) {
    const R = data.realms[r], q = R.rooms[t], d = q.m[l - 1], g = new T.Group(), id = R.key + '-in-' + t + l, bits = Uint8Array.from(atob(d.g), c => c.charCodeAt(0)), out = {}; let dead = false;
    want(r, id, id, d.b, d.s, q.colors, 2, d.z, { unit: 2, rich: 1, scale: 1.5, coat: IN, most: 320, tris: 7000 }).then(s => { if (dead) return; const m = mesh(s); g.add(m); /* js/island/displays.js takes old furniture out */ out.strip?.(m); then && then(); }).catch(() => {});
    const P = []; for (let i = 0; i < q.o.length; i += 2) P.push([q.o[i] * 2, q.o[i + 1] * 2]); let front = 0; for (const p of P) front = Math.max(front, p[1]);
    const taken = (x, z) => { const i = Math.floor(x * 10 + 32), j = Math.floor(z * 10 + 32); return i < 0 || j < 0 || i > 63 || j > 63 || bits[j * 8 + (i >> 3)] >> (i & 7) & 1; };
    const inside = (x, z) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [a, b] = P[i], [e, f] = P[j]; if (b > z != f > z && x < (e - a) * (z - b) / (f - b) + a) c = !c; } return c; };
    const free = (x, z) => { for (let i = 0; i < 8; i++) { const a = i * .785, u = x + Math.cos(a) * .07, w = z + Math.sin(a) * .07; if (!inside(u, w) || out.taken(u, w)) return false; } return !out.taken(x, z); };
    const two = (a, ...more) => a && [a[0] * 2, a[1] * 2, ...more];
    return Object.assign(out, { g, front, free, taken, inside, yard: t == 'yard', outline: P, gable: q.gable || 0, throne: q.throne && { x: 0, z: q.throne[1] * 2, y: (.036 * l + .14) * 2 }, bed: q.bed && { x: q.bed[0] * 2, z: q.bed[1] * 2, a: q.bed[2] }, closet: q.closet && { x: q.closet[0] * 2, z: q.closet[1] * 2, a: q.closet[2] },
      stands: t == 'market' ? q.stands.map(([x, z]) => [x * 2, .166, z * 2]) : t == 'port' ? [0, 1, 2, 3].map(k => [(k - 1.5) * .84, .41, -.95, 1]) : [], keeper: Shops.has(t), stop() { dead = true; } });
  }
  const TOP = 9, GREEN = {};
  /* Everything that grows on a home island, plus the lamps along its roads. Drawn in groups of the same kind. */
  function flora(l, list) {
    const R = data.realms[l.i], g = new T.Group(), kinds = R.plants.map((p, k) => ({ p, k, at: list.filter(q => q.k == k), low: null, hi: null, top: null })).filter(q => q.at.length), m4 = new T.Matrix4(), e = new T.Euler(), Q = new T.Quaternion(), v = new T.Vector3(), S = new T.Vector3(); let lx = 1e9, lz = 0, how = '';
    const cloud = (geo, n) => { const m = new T.InstancedMesh(geo, mat, n); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.count = 0; g.add(m); return m; };
    const put = (m, i, q) => { const s = q.s * l.S, y = q.sy || 1, w = 1 + (1 - y) * .55; q.in = m; q.at = i; m4.compose(v.set(q.x, q.y, q.z), Q.setFromEuler(e.set(0, q.r, 0)), S.set(s * w, s * y, s * w)); m.setMatrixAt(i, m4); };
    /* presses one plant flat or stretches it: 1 is as it grew */ const bend = (q, y) => { q.sy = y; if (q.in) { put(q.in, q.at, q); q.in.instanceMatrix.needsUpdate = true; } };
    for (const q of kinds) want(l.i, R.key + '-plants-s', R.key + q.p.id + '-s', q.p.l, q.p.s, q.p.colors, q.p.size, 0, { unit: 1 }).then(s => { q.low = cloud(s, q.at.length); lx = 1e9; shade(); }).catch(() => {});
    let asked = false; const sharp = () => { if (asked) return; asked = true; for (const q of kinds) want(l.i, R.key + '-plants', R.key + q.p.id, q.p.b, q.p.s, q.p.colors, q.p.size, 0, { unit: 1 }).then(s => { q.hi = cloud(s, Math.min(28, q.at.length)); lx = 1e9; shade(); const id = R.key + q.p.id + '-r', big = q.p.size > 1.8;
      /* the closest ones get real leaves */ return shapes[id] = shapes[id] || Look.dress(s, s.userData.k, q.p.s, { unit: 1, rich: 1, scale: .95, coat: GREEN, most: big ? 700 : 560, tris: big ? 5200 : 3400 }).catch(e => { delete shapes[id]; throw e; }); }).then(s => { q.top = cloud(s, Math.min(TOP, q.at.length)); lx = 1e9; shade(); }).catch(() => {}); };
    /* mode: 'walk' (sharp ones around x, z), 'sail' (all light) or 'map' (light, and fewer) */
    function update(mode, x, z, again) {
      if (mode == 'walk') sharp(); if (!again && mode == how && (mode != 'walk' || Math.hypot(x - lx, z - lz) < 1.5) && lx < 1e8) return; how = mode; lx = x; lz = z;
      for (const q of kinds) { let a = 0, b = 0, c = 0; const n = mode == 'map' ? Math.ceil(q.at.length * (q.p.size > 1.8 ? 1 : .4)) : q.at.length, far2 = q.p.size > 1.8 ? 13 : 6.5; for (let i = 0; i < n; i++) { const o = q.at[i], d = Math.hypot(o.x - x, o.z - z); if (mode == 'walk' && q.top && c < TOP && d < far2 * .8) put(q.top, c++, o); else if (mode == 'walk' && q.hi && a < 28 && d < far2) put(q.hi, a++, o); else if (q.low) put(q.low, b++, o); } for (const [m, u] of [[q.top, c], [q.hi, a], [q.low, b]]) if (m) { m.count = u; m.visible = u > 0; m.instanceMatrix.needsUpdate = true; } }
    }
    return { g, update, kinds, bend };
  }
  /* A small thing that is the same in every realm */
  const shared = () => data.shared;
  function thing(n) { const g = new T.Group(), q = data.shared[n]; want(-1, q.f || n, n, q.b, q.s, q.colors, q.size).then(s => g.add(mesh(s))).catch(() => {}); return flat(g); }
  /* Where a pet stands in its house, in island units from the middle of the house */
  const petSpot = (r, l) => { const s = data.realms[r].build.pet.spots[l - 1]; return [s[0] * BIG, s[1] * BIG, s[2] * BIG]; };
  return { load, petSpot, shared, thing, night, mat, building, room, flora, plants: r => data.realms[r].plants, name: (r, t) => data.realms[r].build[t].name, has: r => !!data.realms[r] };
})();
