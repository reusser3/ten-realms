/* Ships. Every realm has five: a free starter and four to buy at the market. The shapes come from tools/studio and are packed in assets/ships.
   A ship is saved by its id (my.ship). Owned ships are in my.ships, and damage is kept for each ship apart (my.dmg). The bow points toward +x. */
const Ships = (() => {
  const T = THREE, DIR = 'assets/ships/', files = {}, shapes = {}, COST = [0, 300, 800, 2000, 5000], TIER = ['Starter', 'Common', 'Rare', 'Epic', 'Legendary'], STATS = ['Toughness', 'Speed', 'Cargo', 'Weapons'];
  const BRIGHT = { Glow: 1.5, Lava: 1.35, Core: 1.4, Fire: 1.3, Flame: 1.3, Bolt: 1.25 }, idOk = i => typeof i == 'string' && /^[a-z]{2,14}$/.test(i);
  let data = null, mat = null;
  async function load() { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('ships'); return r.json(); }); }
  /* Files are fetched once. A failed one is tried again a few times. */
  function get(n) { if (files[n]) return files[n]; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return files[n] = go(1); }
  const list = r => data.realms[r], one = (r, id) => list(r).find(s => s.id === id) || list(r)[0], tier = (r, id) => Math.max(0, list(r).findIndex(s => s.id === id));
  const clean = id => idOk(id) ? id : 'starter', owned = a => ['starter', ...new Set((Array.isArray(a) ? a : []).filter(i => idOk(i) && i != 'starter').slice(0, 40))];
  const cleanDmg = d => Object.fromEntries(Object.entries(d && typeof d == 'object' ? d : {}).filter(([k, v]) => idOk(k) && num(v) > 0).slice(0, 40).map(([k, v]) => [k, Math.min(8, v)]));
  function shape(s, d, b) {
    const [v, t] = d, o1 = t * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, x = new Int16Array(b, o1, v * 3), k = new Uint8Array(b, o3, v), X = new Float32Array(v * 3), C = new Float32Array(v * 3), pal = s.s.map(n => { const c = Kit.col(s.colors[n] || '#888888').multiplyScalar(BRIGHT[n] || 1); return [c.r, c.g, c.b]; });
    for (let i = 0; i < v * 3; i++) X[i] = x[i] / 32767 * 1.6 * s.size; for (let i = 0; i < v; i++) C.set(pal[k[i]], i * 3);
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(X, 3)); g.setAttribute('normal', new T.BufferAttribute(new Int8Array(b, o2, v * 3), 3, true)); g.setAttribute('color', new T.BufferAttribute(C, 3)); g.setIndex(new T.BufferAttribute(new Uint16Array(b, 0, t * 3), 1)); return g;
  }
  /* Makes a ship. It appears as soon as its file is there: first the light version, then the sharp one if `fine`. Shapes are shared, so nothing has to be thrown away. */
  function make(r, id, fine, then) {
    mat = mat || new T.MeshStandardMaterial({ vertexColors: true, roughness: .62 }); const s = one(r, id), g = new T.Group(), n = data.realms[r].key + '-' + s.id; let level = 0, mesh = null;
    const want = (lv, name, d) => (shapes[name] ? Promise.resolve(shapes[name]) : get(name).then(b => shapes[name] = shapes[name] || shape(s, d, b))).then(q => { if (level >= lv) return; level = lv; if (mesh) g.remove(mesh); mesh = new T.Mesh(q, mat); mesh.castShadow = !!then; mesh.receiveShadow = true; g.add(mesh); then && then(); }).catch(() => {});
    want(1, n + '-s', s.l); if (fine) want(2, n, s.b); const [x0, x1, w, wide, h] = s.box; g.userData.size = { L: x1 - x0, mid: (x0 + x1) / 2, W: w * 2, wide, h, helm: s.helm.slice(0, 3).map(q => q * s.size), crew: s.helm[3] * s.size }; return g;
  }
  return { async load() { await load(); ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'].forEach((k, i) => data.realms[i].key = k); }, COST, TIER, STATS, half: n => { const q = ['', '¼', '½', '¾'][Math.round(n % 1 * 4) % 4]; return (Math.floor(n) || (q ? '' : '0')) + q; }, list, one, tier, clean, owned, cleanDmg, make, size: (r, id) => one(r, id).box, stats: (r, id) => one(r, id).stats };
})();
/* The strengths of the ship you sail now, from 1 to 10 */
const myShip = () => Ships.one(me, my.ship), tough = () => myShip().stats[0], swift = () => myShip().stats[1], roomy = () => myShip().stats[2], guns = () => myShip().stats[3];
/* How many hits a ship can take, how hard it rams (the strongest ship sinks a free one in 4 or 5 rams), and what a repair costs */
const heartsOf = t => 3 + Math.floor(t / 2), ramPower = t => .42 + .033 * t, hurtNow = () => Math.min(heartsOf(tough()), num(my.dmg[my.ship]));
const repairCost = () => { const n = hurtNow(), k = Ships.tier(me, my.ship); return { wood: Math.ceil(n * (1 + k * .5)), money: Math.ceil(n * (2 + 2 * k)) }; };
