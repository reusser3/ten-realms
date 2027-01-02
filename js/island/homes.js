/* Buildings, plants and rooms of the ten realms. The shapes come from tools/studio and are packed in assets/homes by pack_homes.py.
   Everything appears in a light version first. The sharp one is loaded and shown only for what is close, so phones stay fast. */
const Homes = (() => {
  const T = THREE, DIR = 'assets/homes/', files = {}, shapes = {}, BRIGHT = { Glow: 1.5, Lamp: 1.3, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.2, Teal: 1.15, Violet: 1.15 };
  /* What shines at night */
  const SHINE = { Glow: 1, Lamp: 1, Fire: 1, Core: 1, Lava: 1, Bolt: .6, Jelly: .5, Crys: .4 }, MUSH = { Teal: .9, Violet: .9 };
  const night = Look.night; let data = null;
  const mat = Look.mat(), fadeMat = Soft.band(); fadeMat.isBand = true;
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
  /* Something of the start page that is not done when the game begins can wait a little */ const atStart = () => typeof view != 'undefined' && view == 'start', left = (born, n) => born && !atStart() ? n : 0;
  /* A building. near(true) shows the sharp version as soon as it is there. */
  function building(r, t, l, then) {
    const R = data.realms[r], b = R.build[t], d = b.m[l - 1], g = new T.Group(), id = R.key + '-' + t + l; let low = null, hi = null, on = false, dead = false, asked = false, soft = false, swap = null; const born = atStart();
    /* The closest one is made first. On the start page what is shown there goes before the rest of that realm */ const rank = () => typeof pos != 'undefined' && g.parent && g.parent === scene ? view == 'start' ? (r === pick ? 60 : 1e3) + t.length : Math.hypot(g.position.x - pos.x, g.position.z - pos.z) * (on ? .4 : 1) + (on ? 0 : 10) : left(born, 5);
    /* With both there, one fades into the other. Without `soft` (in menus and on the big map) they change at once */
    const show = () => { if (low && hi) { if (!swap) { swap = Soft.pair(low, hi, then); swap(false); } swap(on, !soft); } else { if (low) low.visible = true; if (hi) hi.visible = on; } };
    want(r, d.file || R.key + '-s', id + '-s', d.l, d.s, b.colors, b.size * BIG, 0, { unit: BIG, coat: COATS[r], rank: () => rank() + 12 }).then(q => { if (dead) return; g.add(low = mesh(q)); show(); then && then(); }).catch(() => {});
    const fetch1 = () => { if (asked) return; asked = true; want(r, id, id, d.b, d.s, b.colors, b.size * BIG, d.z, { unit: BIG, rich: 1, coat: COATS[r], tris: t == 'hall' ? 18000 : 9000, rank }).then(q => { if (dead || hi) return; g.add(hi = mesh(q)); if (d.s.some(n => /^Cloud/.test(n))) hi.add(Mist.make(q, d.s, /^Cloud2?$/, BIG, 1e3)); show(); then && then(); }).catch(() => { asked = false; }); };
    /* near(v, how): how is 'soft' for a fade, v is 'soon' when you are on your way: then the sharp one is made ready but not shown */
    g.userData = { h: d.h * BIG, near(v, how) { if (dead) return; if (v) fetch1(); v = v === true; soft = how == 'soft'; if (v == on) return; on = v; show(); if (!soft) then && then(); }, free() { dead = true; swap?.end(); } }; return g;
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
    const born = atStart(), soft = !!l.kind; /* only on the islands themselves: a few plants in a room or a picture need no fade */
    const cloud = (geo, n) => { const own = new T.BufferGeometry(); for (const k in geo.attributes) own.setAttribute(k, geo.attributes[k]); own.setIndex(geo.index); own.boundingSphere = geo.boundingSphere; own.userData = geo.userData; own.setAttribute('aB', new T.InstancedBufferAttribute(new Float32Array(n * 2), 2)); const m = new T.InstancedMesh(own, mat, n); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.count = 0; g.add(m); return m; };
    const put = (m, i, q) => { const s = q.s * l.S, y = q.sy || 1, w = 1 + (1 - y) * .55; m4.compose(v.set(q.x, q.y, q.z), Q.setFromEuler(e.set(0, q.r, 0)), S.set(s * w, s * y, s * w)); m.setMatrixAt(i, m4); };
/* fade: 1 it comes, -1 it goes, 0 it just stands there */ const add = (m, q, fade = 0) => { const i = m.count++; (q.in = q.in || []).push([m, i]); m.geometry.attributes.aB.setXY(i, q.t0 || 0, fade); if (fade) m.userData.fades = true; put(m, i, q); };
    /* presses one plant flat or stretches it: 1 is as it grew */ const bend = (q, y) => { q.sy = y; for (const [m, i] of q.in || []) { put(m, i, q); m.instanceMatrix.needsUpdate = true; } };
    for (const q of kinds) want(l.i, R.key + '-plants-s', R.key + q.p.id + '-s', q.p.l, q.p.s, q.p.colors, q.p.size, 0, { unit: 1 }).then(s => { q.low = cloud(s, q.at.length); lx = 1e9; shade(); }).catch(() => {});
    let asked = false; const sharp = () => { if (asked) return; asked = true; for (const q of kinds) want(l.i, R.key + '-plants', R.key + q.p.id, q.p.b, q.p.s, q.p.colors, q.p.size, 0, { unit: 1 }).then(s => { q.hi = cloud(s, Math.min(40, q.at.length)); lx = 1e9; shade(); const id = R.key + q.p.id + '-r', big = q.p.size > 1.8;
      /* the closest ones get real leaves */ return shapes[id] = shapes[id] || Look.dress(s, s.userData.k, q.p.s, { unit: 1, rich: 1, scale: .95, coat: GREEN, most: big ? 700 : 560, tris: big ? 5200 : 3400, rank: () => !soft ? left(born, 12) : view == 'start' ? l.i === pick ? 58 : 1e3 : Math.max(0, Math.hypot(l.x - pos.x, l.z - pos.z) - l.R) + 6 + Math.min(6, Math.min(...q.at.map(o => Math.hypot(o.x - pos.x, o.z - pos.z)))) }).catch(e => { delete shapes[id]; throw e; }); }).then(s => { q.top = cloud(s, Math.min(TOP * 2, q.at.length)); lx = 1e9; shade(); }).catch(() => {}); };
    /* How far away a plant is still worth drawing: until it is only about four dots high on this screen. Big ones and lamps always */
    const sight = q => q.sight = q.sight || (!soft || q.p.size > 1.8 || q.p.id == 'lamp' ? 1e5 : Math.max(26, ((q.low.geometry.boundingBox || (q.low.geometry.computeBoundingBox(), q.low.geometry.boundingBox)).max.y) * l.S * sights()));
    /* mode: 'walk' (sharp ones around x, z), 'sail' (all light), 'away' (light, without the small ones you cannot see) or 'map' (light, and fewer) */
    let wait = 0; /* until then something fades. After that the version that went away is taken out */
    function update(mode, x, z, again) {
      const moved = Math.hypot(x - lx, z - lz), world = mode == 'walk' || mode == 'away', done = wait && Soft.now > wait;
      if (mode == 'walk') sharp(); if (!again && mode == how && !done && (!world || moved < (mode == 'walk' ? 1.5 : 6)) && lx < 1e8) return;
      /* no fade after a jump to another place, or when the big map closes */ const fades = soft && world && (how == 'walk' || how == 'away') && (moved < 12 || lx > 1e8); how = mode; lx = x; lz = z; wait = 0;
      for (const q of kinds) {
        const L = [null, q.low, q.hi, q.top], n0 = [0, 0, 0, 0], go = []; for (const m of L) if (m) { m.count = 0; m.userData.fades = false; }
        const big = q.p.size > 1.8, n = mode == 'map' ? Math.ceil(q.at.length * (big ? 1 : .4)) : q.at.length, Rh = big ? 13 : 6.5, all = []; for (const o of q.at) o.in = null; for (let i = 0; i < n; i++) all.push([Math.hypot(q.at[i].x - x, q.at[i].z - z), q.at[i], i]); if (mode == 'walk') all.sort((a, b) => a[0] - b[0]);
        for (const [d, o, i] of all) {
          const end = world && q.low ? Math.min(sight(q) * (o.s / (q.p.hi || 1)), /* only some of the small ones are seen from another island */ big || q.p.id == 'lamp' || i < q.at.length * .4 ? 1e5 : Math.max(45, innerHeight * .07)) : 1e5;
          let k = mode == 'walk' && q.top && n0[3] < TOP && d < Rh * .8 ? 3 : mode == 'walk' && q.hi && n0[2] < 28 && d < Rh ? 2 : q.low && d < end ? 1 : 0; n0[k]++;
          if (soft && k !== o.lv) { if (fades && o.lv != null) { o.was = o.lv; o.t0 = Soft.begin(); } else o.was = null; o.lv = k; }
          const on = soft && o.was != null && Soft.now < o.t0 + Soft.LONG, old = on && L[o.was]; if (!on) o.was = null; else wait = Math.max(wait, o.t0 + Soft.LONG);
          if (k) add(L[k], o, on ? 1 : 0); if (old) go.push([old, o]);
        }
        for (const [m, o] of go) if (m.count < m.instanceMatrix.count) add(m, o, -1);
        for (const m of L) if (m) { m.visible = m.count > 0; m.material = m.userData.fades ? fadeMat : mat; m.instanceMatrix.needsUpdate = m.geometry.attributes.aB.needsUpdate = true; }
      }
    }
    return { g, update, kinds, bend, sharp };
  }
  /* A small thing that is the same in every realm */
  const shared = () => data.shared;
  function thing(n) { const g = new T.Group(), q = data.shared[n]; want(-1, q.f || n, n, q.b, q.s, q.colors, q.size).then(s => g.add(mesh(s))).catch(() => {}); return flat(g); }
  /* Where a pet stands in its house, in island units from the middle of the house */
  const petSpot = (r, l) => { const s = data.realms[r].build.pet.spots[l - 1]; return [s[0] * BIG, s[1] * BIG, s[2] * BIG]; };
  return { load, petSpot, shared, thing, night, mat, fadeMat, building, room, flora, plants: r => data.realms[r].plants, name: (r, t) => data.realms[r].build[t].name, has: r => !!data.realms[r] };
})();
