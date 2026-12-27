/* Models from tools/studio/pets that are packed by pack_pieces.py: assets/<dir>/index.json and one .bin for each file.
     Pieces.mesh('adventure', 'q_board').then(m => ...)   one still mesh that shines at night where it should. Shapes are shared, so never free them
     Pieces.find('fish', 'koi')                           what is known about a model; Pieces.raw gives the file and that, for Critters.model */
const Pieces = (() => {
  const T = THREE, idx = {}, files = {}, geos = {};
  const load = dir => idx[dir] = idx[dir] || fetch('assets/' + dir + '/index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error(dir); return r.json(); }).then(d => { const by = {}; for (const f of d.files) for (const q of f.list) by[q.id] = { ...q, file: f.id }; return { v: d.v, files: d.files, by }; }).catch(e => { delete idx[dir]; throw e; });
  const bin = (dir, f, v) => files[dir + f] = files[dir + f] || fetch('assets/' + dir + '/' + f + '.bin?v=' + v).then(r => { if (!r.ok) throw Error(f); return r.arrayBuffer(); }).catch(e => { delete files[dir + f]; throw e; });
  const raw = async (dir, id) => { const q = await load(dir), d = q.by[id]; return { b: await bin(dir, d.file, q.v), d }; };
  async function geo(dir, id) {
    if (geos[dir + id]) return geos[dir + id]; const { b, d } = await raw(dir, id), [at, n, t] = d.at, o1 = at + t * 6, o2 = o1 + n * 6, P = new Int16Array(b, o1, n * 3), C = new Uint8Array(b, o2 + n * 3, n), p = new Float32Array(n * 3), c = new Float32Array(n * 3), g = new Float32Array(n), pal = d.pal.map(h => Kit.col(h)), lit = d.slots.map(s => /^(Glow|Lava|Fire|Lamp)/.test(s) ? 1 : 0);
    for (let i = 0; i < n * 3; i++) p[i] = P[i] / 32767 * d.q; for (let i = 0; i < n; i++) { pal[C[i]].toArray(c, i * 3); g[i] = lit[C[i]]; } const G = new T.BufferGeometry(); G.setAttribute('position', new T.BufferAttribute(p, 3)); G.setAttribute('normal', new T.BufferAttribute(new Int8Array(b, o2, n * 3), 3, true)); G.setAttribute('color', new T.BufferAttribute(c, 3)); G.setAttribute('aG', new T.BufferAttribute(g, 1)); G.setIndex(new T.BufferAttribute(new Uint16Array(b, at, t * 3), 1)); return geos[dir + id] = G;
  }
  const mesh = async (dir, id, mat = Homes.mat) => { const m = new T.Mesh(await geo(dir, id), mat); m.castShadow = m.receiveShadow = true; return m; };
  /* A chest with a lid that opens: lid(g, 0 to 1) */
  async function chest(k) { const [b, l] = await Promise.all([mesh('adventure', k + '_b'), mesh('adventure', k + '_l')]), G = new T.Group(), h = new T.Group(); h.position.set(0, .31, -.205); l.position.set(0, -.31, .205); h.add(l); G.add(b, h); G.userData.lid = h; return G; }
  const lid = (g, q) => { q = Math.max(0, Math.min(1, q)); g.userData.lid.rotation.x = -1.9 * (1 - (1 - q) ** 3); };
  return { load, raw, geo, mesh, chest, lid, find: async (dir, id) => (await load(dir)).by[id] };
})();
