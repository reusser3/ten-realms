/* Your pet: one wild animal for every realm, from the egg to riding. Decided by Ethan (tools/studio/pets/README.md); the models are packed in assets/pets by pack_pieces.py pets.
     Egg      lies on your island after 3 buildings. Look after it on 3 different days and it hatches
     Baby     wild at first. Three things on three different days: feed it, get close without scaring it, play with it. Then you give it a name
     Tame     it grows up in 15 hours of play and can be ridden at every age, but only at home. A hungry pet is a bit slower, and never runs away
   Skipping days never costs anything. Saved as my.pet: { s: 0 egg, 1 wild, 2 tame. n: how many days are done in this part. d: the day of the last one. g: seconds it has been growing. h: seconds until it is hungry.
   f: 1 if the last meal was its favorite food. c: color. k: name. t: how often the trick was practiced }.
   A pet stays at its own place on the island. Where it walks follows from the shared clock, so everybody sees it at the same spot. Others get `rd` (you ride it), `pt` (when it did its trick) and `pp` ([realm, when] you petted a pet). */
const Pet = (() => {
  const T = THREE, S = Math.sin, C = Math.cos, PI = Math.PI, cl = (v, a, b) => Math.max(a, Math.min(b, v)), dist = (a, b, c, d) => Math.hypot(a - c, b - d);
  const PS = .34, DAYS = 3, TEEN = 5 * 3600, GROWN = 15 * 3600, MEAL = 5400, NEAR = 1.15, LEARN = 3, SPEED = { baby: 1.7, teen: 2.2, grown: 2.8 }, LONG = { toucan: 3, mammoth: 3.2, seahorse: 3.4, parrot: 3, scorpion: 3, dragon: 3.2 };
  /* For each realm: [animal, what to call it, button to care for the egg, what it does, colors of the sparks, trick, favorite food, id of that food] */
  const K = [
    ['snail', 'snail', 'Water it', 'The egg likes to stay damp, like a plant.', ['#7fd0ff', '#c8ecff'], 'Shell spin', 'rain-soaked mushrooms', 'rmush'],
    ['griffin', 'griffin', 'Turn it to the sun', 'The sun has to warm every side.', ['#ffd23a', '#fff3b0'], 'Loop the loop', 'any fresh fish', 'fish'],
    ['dragon', 'dragon', 'Dip it in water', 'A river egg must never dry out.', ['#7fd0ff', '#ffffff'], 'Dragon dance', 'golden carp', 'Golden carp'],
    ['toucan', 'toucan', 'Sing to it', 'Listen: it taps back!', ['#ffc83d', '#4fd0b0'], 'Fruit toss', 'jungle fruit', 'jfruit'],
    ['scorpion', 'scorpion', 'Cover it with sand', 'Warm sand keeps it cozy at night.', ['#efcb84', '#c98f4e'], 'Sand dive', 'crunchy beetles', 'beetle'],
    ['mammoth', 'mammoth', 'Wrap it in fur', 'It must not freeze.', ['#ffffff', '#c47a4a'], 'Snow blast', 'winter berries', 'wberry'],
    ['parrot', 'parrot', 'Talk to it', 'It likes your voice, and rocks like a ship.', ['#ffc83d', '#e8483a'], 'Copycat', 'coconuts', 'coco'],
    ['rhino', 'rhino', 'Keep it hot', 'Glowing coals from the forge do the trick.', ['#ff6a1f', '#ffd23a'], 'Fire stomp', 'fire peppers', 'fpep'],
    ['manta', 'manta', 'Hold on to it', 'The wind must not blow it away.', ['#ffffff', '#dcecfa'], 'Barrel roll', 'sky moths', 'moth'],
    ['seahorse', 'seahorse', 'Brush off the sand', 'Now it can breathe again.', ['#d8f8ff', '#efcb84'], 'Bubble show', 'sea shrimp', 'Sea shrimp']];
  /* Favorite foods that grow on the island: id -> [name, realm] */
  const WILDF = { rmush: ['Rain-soaked mushrooms', 0], jfruit: ['Jungle fruit', 3], wberry: ['Winter berries', 5], coco: ['Coconuts', 6], fpep: ['Fire peppers', 7] }, foodName = id => WILDF[id]?.[0], heals = id => WILDF[id] ? 1 : 0;
  const isFav = (r, id) => { const f = K[r][7]; return f == 'fish' ? !!Fishing.all[id] : f === id || Fishing.all[id]?.name === f; };
  const named = t => String(t ?? '').replace(/\s+/g, ' ').trim().slice(0, 12);
  function read(o) { const q = o?.pet; if (!q || typeof q != 'object') return { pet: null }; const i = (v, a, b) => cl(num(v) | 0, a, b); return { pet: { s: i(q.s, 0, 2), n: i(q.n, 0, 3), d: num(q.d) | 0, g: i(q.g, 0, GROWN), h: i(q.h, 0, MEAL), f: q.f ? 1 : 0, c: i(q.c, 0, 4), k: named(typeof q.k == 'string' ? q.k : ''), t: i(q.t, 0, LEARN) } }; }
  const who = r => read(r === me ? my : players[r]).pet, age = q => q.s < 1 ? 'egg' : q.g < TEEN ? 'baby' : q.g < GROWN ? 'teen' : 'grown', AGE = { baby: 'Baby', teen: 'Teen', grown: 'Full grown' };
  const enough = () => Object.keys(my.plots).length >= 3, waits = () => !!my && !my.pet && enough(), fresh = () => my.pet && my.pet.s < 2 && my.pet.d !== Daily.today(), call = q => q.k || 'The ' + K[me][1], hungry = q => q.s > 1 && q.h <= 0;

  /* ---------- Models ---------- */
  let data = null, loading = null; const files = {};
  const load = () => loading = loading || fetch('assets/pets/index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw 0; return r.json(); }).then(d => data = d).catch(() => { loading = null; });
  const get = id => files[id] = files[id] || fetch('assets/pets/' + id + '.bin?v=' + data.v).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).catch(e => { delete files[id]; throw e; });
  const tint = (r, c) => c ? data.colors[K[r][0]]?.[c - 1]?.[1] || {} : {};
  async function make(r, a, c) { await load(); const f = data.files.find(f => f.id == K[r][0]), b = await get(f.id), d = f.list.find(q => q.id == a), t = a == 'egg' && !c ? {} : tint(r, c), G = Critters.model(b, { ...d, id: 'pet-' + f.id + a + c, pal: d.pal.map((h, i) => t[d.slots[i]] || h) }); G.userData.d = d; G.userData.gait = f.gait; return G; }

  /* ---------- Places ---------- */
  const flatAt = (l, x, z) => { const h = localHeight(l, x, z); return h > .42 && Math.abs(localHeight(l, x + .3, z) - h) + Math.abs(localHeight(l, x, z + .3) - h) < .12; };
  const open = (l, x, z, pad) => { const [X, Z] = toWorld(l, x, z); return flatAt(l, x, z) && roadAt(x, z) > .75 && PLOTS.every(p => dist(p.x, p.z, x, z) > p.r + .7) && dist(x, z, ...Daily.SPOT) > 1.1 && l.solid.every(s => dist(s[0], s[1], X, Z) > s[2] + pad); };
  const line = (l, a, b, c, d) => { const n = Math.ceil(dist(a, b, c, d) / .15); for (let i = 1; i <= n; i++) { const [X, Z] = toWorld(l, a + (c - a) * i / n, b + (d - b) * i / n); if (localHeight(l, a + (c - a) * i / n, b + (d - b) * i / n) < .3 || l.solid.some(s => dist(s[0], s[1], X, Z) < s[2] + .16)) return false; } return true; };
  /* Where the egg lies and the pet lives, some places around it to walk to, and where its food grows */
  function spots(l) {
    if (l.pets) return l.pets; let best = null, bs = 1e9; for (const pad of [.75, .5, .3]) { for (let x = -7; x <= 7; x += .35) for (let z = -1; z <= 11.4; z += .35) if (open(l, x, z, pad)) { const s = dist(x, z, 1.8, 9.6) + (roadAt(x, z) > 2.4 ? 2 : 0); if (s < bs) { let k = 0; for (let a = 0; a < TAU; a += TAU / 12) if (open(l, x + S(a) * 1.1, z + C(a) * 1.1, .15)) k++; if (k > 3) { bs = s; best = [x, z]; } } } if (best) break; } best = best || [2.4, 10];
    const W = []; for (const d of [1.5, 1.1, .7]) for (let a = .3; a < TAU && W.length < 6; a += TAU / 9) { const x = best[0] + S(a) * d, z = best[1] + C(a) * d; if (open(l, x, z, .15) && line(l, ...best, x, z) && W.every(w => dist(w[0], w[1], x, z) > .55)) W.push([x, z]); }
    const F = [], r = rng(l.id * 77 + 5); for (let k = 0; k < 900 && F.length < 3; k++) { const a = r() * TAU, d = l.R0 * (.25 + .55 * r()), x = C(a) * d, z = S(a) * d; if (!open(l, x, z, .25) || dist(x, z, ...best) < 2.5 || F.some(f => dist(f[0], f[1], x, z) < 4)) continue; const [X, Z] = toWorld(l, x, z), [dx, dz] = toWorld(l, .3, 5.2); if (Paths.reach(l, X, Z, dx, dz)) F.push([x, z]); }
    const w = p => toWorld(l, ...p); return l.pets = { home: w(best), walk: W.map(w), food: F.map(w) };
  }
  /* Where a pet is now: it goes to a place, comes back, and rests in between */
  function stroll(l, k) { const P = spots(l), t = Net.now() / 1000 + l.id * 3, L = 12, n = Math.floor(t / L), u = t % L, out = n % 2, w = P.walk.length ? P.walk[(Math.floor(n / 2) * 7 + l.id) % P.walk.length] : P.home, [a, b] = out ? [P.home, w] : [w, P.home], q = Math.min(1, u * k / Math.max(.01, dist(a[0], a[1], b[0], b[1]))); return [a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q]; }

  /* ---------- Movements ---------- */
  const ball = new T.SphereGeometry(1, 10, 7), FX = { dragon: ['#ffd23a', '#ff7a3a'], toucan: ['#e8483a', '#e8483a'], scorpion: ['#efcb84', '#c98f4e'], mammoth: ['#ffffff', '#dcecfa'], rhino: ['#ff6a1f', '#ffd23a'], seahorse: ['#d8f8ff', '#ffffff'], snail: ['#8fbf63', '#c58be0'] };
  function sparks(id) { const g = new T.Group(), m = (FX[id] || []).map(c => new T.MeshStandardMaterial({ color: Kit.col(c), roughness: .5, emissive: Kit.col(c), emissiveIntensity: .35, transparent: id == 'seahorse', opacity: id == 'seahorse' ? .6 : 1 })); if (m.length) for (let i = 0; i < 26; i++) { const o = new T.Mesh(ball, m[i % 2]); o.visible = false; g.add(o); } return g; }
  const ease = u => u * u * (3 - 2 * u);
  /* The tricks, as Ethan saw them on the ideas page. u goes from 0 to 1 */
  function trick(G, id, u, F) {
    const B = G.userData.K, h = G.userData.d.size[4], L = G.userData.d.size[5], e = S(PI * u), P = F.children, put = (i, x, y, z, r) => { P[i].visible = r > .002; P[i].position.set(x, y, z); P[i].scale.setScalar(Math.max(r, .001)); }, rnd = i => (S(i * 91.7) * 43758.5) % 1;
    if (id == 'snail') { const q = Math.min(1, Math.min(u, 1 - u) * 6); G.rotation.y = TAU * 5 * ease(u); B.head.scale.setScalar(1 - .82 * q); P.forEach((m, i) => { const a = i * 2.4 + u * 9, k = (u * 3 + i / 26) % 1; put(i, S(a) * h * (.7 + k * .7), h * .12 + k * h * .25, C(a) * h * (.7 + k * .7), h * .035 * (1 - k) * q); }); }
    else if (id == 'griffin') { const a = TAU * ease(u), r = h * .75; G.position.set(0, r * (1 - C(a)), r * S(a)); G.rotation.x = -a; }
    else if (id == 'dragon') { G.position.y = h * .55 * e; G.rotation.y = TAU * ease(u); for (let i = 1; i < 5; i++) if (B['s' + i]) B['s' + i].rotation.set(.35 * e * S(u * 22 - i), .42 * e * S(u * 22 - i * 1.1), 0); P.forEach((m, i) => { const a = i / 26 * TAU * 2 + u * 10; put(i, S(a) * h * .95, h * (.2 + i / 26 * 1.5), C(a) * h * .95, h * .028 * e); }); }
    else if (id == 'toucan') { const v = (u * 2) % 1; B.head.rotation.x = -.55 * e; put(0, 0, h * .95 + 4 * v * (1 - v) * h * .75, h * .42, h * .075); }
    else if (id == 'scorpion') { const d = u < .3 ? ease(u / .3) : u < .62 ? 1 : u < .8 ? 1 - ease((u - .62) / .18) * 1.35 : -.35 * (1 - ease((u - .8) / .2)); G.position.y = -d * h * 1.08; G.rotation.y = TAU * ease(cl((u - .3) / .32, 0, 1)); const k = u < .34 ? u / .34 : u > .6 && u < .9 ? (u - .6) / .3 : -1; if (k >= 0) P.forEach((m, i) => { const a = i * 2.4, q = .35 + Math.abs(rnd(i)) * .5; put(i, S(a) * h * (.35 + q * k), Math.max(0, h * (1.9 * k - 2.1 * k * k) * (.4 + q * .7)), C(a) * h * (.35 + q * k), h * .04 * (1 - k * .6)); }); }
    else if (id == 'mammoth') { const q = Math.min(1, Math.min(u, 1 - u) * 5); B.head.rotation.set(-.38 * q, .2 * S(u * 14) * q, 0); if (B.s1) B.s1.rotation.set(-1.1 * q, 0, 0); P.forEach((m, i) => { const k = (u * 2.6 + i / 26) % 1; put(i, (rnd(i) * .55 * k + .12 * S(u * 14)) * h, h * (.78 + k - 1.35 * k * k), L * .85 + h * .75 * k, h * .035 * q * (1.1 - k * .5)); }); }
    else if (id == 'parrot') { B.head.rotation.set(-.12 * e, .5 * S(u * 13) * e, .35 * S(u * 26) * e); G.position.y = h * .07 * Math.abs(S(u * 26)) * e; }
    else if (id == 'rhino') { const a = u < .45 ? ease(u / .45) : Math.max(0, 1 - (u - .45) / .08); G.rotation.x = -.55 * a; G.position.y = .28 * h * a; if (u > .52) { const k = (u - .52) / .48; P.forEach((m, i) => { const q = i / 26 * TAU; put(i, S(q) * h * (.4 + 1.1 * k), h * .07 + h * .22 * S(k * PI) * (.6 + .4 * Math.abs(rnd(i))), C(q) * h * (.4 + 1.1 * k), h * .15 * (1 - k)); }); } }
    else if (id == 'manta') { G.rotation.z = TAU * 2 * ease(u); G.position.y = h * .7 * e; }
    else if (id == 'seahorse') { G.rotation.y = .7 * S(u * 9) * e; G.position.y += h * .06 * S(u * 25) * e; P.forEach((m, i) => { const k = u * 2.1 - i / 26, q = k > 0 && k < 1 && u < .98; put(i, (rnd(i) * .45 * k + .05 * S(k * 14 + i)) * h, h * (.8 + .75 * k), h * (.24 + .35 * k), q ? h * (.022 + .05 * k) * (.6 + Math.abs(rnd(i))) * (k > .9 ? (1 - k) * 10 : 1) : 0); }); }
  }

  /* ---------- The pet of the island you are on ---------- */
  let cur = null, making = '', riding = false, taps = 0, tick = 0, seat = 0, grewAt = 0, shy = null, fetch0 = null, toy = null, bushes = [], echo = null; const seen = {};
  function clear() { if (!cur) return; scene.remove(cur.O); cur.G.userData.m.material.dispose(); cur.F.children.slice(0, 2).forEach(o => o.material.dispose()); bin(cur.sh); cur = null; }
  function want(r, q) { const a = q ? age(q) : 'egg', key = r + a + (q ? q.c : 0); if (cur?.key === key || making === key) return; making = key; const from = cur?.r === r ? [cur.x, cur.z, cur.a] : null; make(r, a, q && a != 'egg' ? q.c : 0).then(G => { if (making !== key) return G.userData.m.material.dispose(); making = ''; clear(); const O = new T.Group(), F = sparks(K[r][0]), d = G.userData.d.size, w = (d[3] - d[0]) * PS, n = (d[5] - d[2]) * PS, p = from || [...spots(homeOf(r)).home, .4]; O.add(G, F); O.scale.setScalar(PS); scene.add(O); flat(O); cur = { r, key, a: p[2], x: p[0], z: p[1], age: a, O, G, F, sh: blob(Math.min(w, n * .9) * 1.15, n * 1.05), go: 0, wob: 0, tr: null, big: (d[5] - d[2]) * PS / 2 }; }).catch(() => { making = ''; }); }
  /* The little meal places on the island */
  const eaten = (() => { try { return JSON.parse(ls.get('ten-petfood')) || {}; } catch (e) { return {}; } })();
  function plant(id) {
    return Kit.make(() => { const k = Kit, leaf = (x, z, h, c, r) => k.add(new T.ConeGeometry(.045, h, 6), c, x, h / 2, z, o => { o.rotation.set(r * z * 6, 0, -r * x * 6); });
      if (id == 'rmush') for (const [x, z, s] of [[0, 0, 1], [.12, .05, .7], [-.1, .07, .8], [.02, -.11, .6]]) { k.cyl(.022 * s, .03 * s, .12 * s, '#f0e2c8', x, 0, z, 9); k.ball(.07 * s, '#4f9ad0', x, .13 * s, z, 1, .62, 1); k.ball(.014, '#dff4ff', x + .03 * s, .165 * s, z + .03 * s); }
      else if (id == 'coco') { for (const [x, z] of [[0, 0], [.13, .03], [.05, .13]]) { k.ball(.068, '#6b4426', x, .06, z); k.ball(.012, '#2f1c10', x + .015, .095, z + .058); k.ball(.012, '#2f1c10', x - .015, .095, z + .058); } k.ball(.062, '#8a5a34', .06, .155, .05); }
      else { const c = { jfruit: ['#3f8f3a', '#ff8a2a'], wberry: ['#3d6a4c', '#d8283c'], fpep: ['#4a7a34', '#ff3a1a'] }[id]; for (let i = 0; i < 9; i++) { const a = i * 2.4, r = .035 * Math.sqrt(i); leaf(S(a) * r, C(a) * r, .2 - .01 * i, c[0], 1.5); } for (let i = 0; i < 7; i++) { const a = i * 2.1, r = .075 + .02 * (i % 2), y = .07 + .02 * i; id == 'fpep' ? k.add(new T.ConeGeometry(.018, .075, 7), [c[1], 1.15], S(a) * r, y, C(a) * r, o => o.rotation.x = PI) : k.ball(id == 'jfruit' ? .034 : .02, c[1], S(a) * r, y, C(a) * r); } } });
  }
  function grow(r) { for (const b of bushes) scene.remove(b.g); bushes = []; const id = K[r][7]; if (!WILDF[id]) return; const l = homeOf(r), g = plant(id); spots(l).food.forEach(([x, z], i) => { const o = i ? g.clone() : g; o.position.set(x, landHeight(l, x, z) - .01, z); o.scale.setScalar(1.15); scene.add(o); bushes.push({ g: o, x, z, id, key: r + '-' + i }); }); shade(); }
  const ripe = b => !(eaten[b.key] > Date.now()), bush = () => my?.pet?.s && !aboard && pos.x < 500 ? bushes.find(b => b.key[0] == me && ripe(b) && dist(b.x, b.z, pos.x, pos.z) < .75) : null;
  function pickFood() { const b = bush(); if (!b) return; eaten[b.key] = Date.now() + 6e5; for (const k in eaten) if (!(eaten[k] > Date.now())) delete eaten[k]; ls.set('ten-petfood', JSON.stringify(eaten)); Food.get(b.id, 2); my.met |= 16384; save(); Armory.pop(new T.Vector3(b.x, ground(b.x, b.z) + .4, b.z), '+2 ' + WILDF[b.id][0].toLowerCase(), 'gold'); acts(); }

  /* ---------- What you do with it ---------- */
  const top = () => new T.Vector3(cur.x, ground(cur.x, cur.z) + cur.G.userData.d.size[4] * PS + .12, cur.z), burst = (c, n = 14, v = .8) => { const p = top(); Arms.burst(p.x, p.y - .1, p.z, c, n, v, .09); }, love = () => { burst(['#ff6a8a', '#ffb0c4'], 12, .7); cur.wob = last; };
  function find() { my.pet = read({ pet: { s: 0 } }).pet; save(); Sound.play('happy'); panel('You found an egg!', p => { p.append(el('p', 'Something wild is growing in there. Look after the egg on three different days, and it will hatch.')); p.append(el('p', 'If you skip a day it only takes a little longer. Nothing can go wrong.')); }); acts(); }
  function care() {
    if (!cur || !fresh() || last - cur.wob < .7) return; const q = my.pet, k = K[me]; cur.wob = last; taps++; burst(k[4], 18, .7); if (me == 3 || me == 6) Sound.speak(me == 3 ? 'la la la la' : 'hello little one'); else Sound.play(me == 7 ? 'magic' : 'pick', .8); if (me == 1) cur.a += TAU / 3; if (taps < 3) return acts();
    taps = 0; done(); if (q.n >= DAYS) { cur.hatch = last; toast('The egg is moving…'); } else toast(k[3] + ' ' + (DAYS - q.n) + ' more day' + (DAYS - q.n == 1 ? '' : 's') + ' to go. See you tomorrow!'); acts();
  }
  function done() { my.pet.n++; my.pet.d = Daily.today(); save(); Ranks.add('pet', 10); Daily.did('pet'); }
  function hatch() { const q = my.pet; Object.assign(q, { s: 1, n: 0, d: 0, g: 0 }); save(); burst(['#ffffff', '#ffe08a', ...K[me][4]], 34, 1.5); Sound.play('hatch'); toast('A baby ' + K[me][1] + '! It does not trust you yet. Try to feed it something.'); acts(); }
  function feed() {
    const q = my.pet, L = Food.have().sort((a, b) => isFav(me, b) - isFav(me, a)), full = q.s > 1 && q.h > MEAL / 2;
    panel('Feed ' + (q.k || 'the ' + K[me][1]), p => { p.append(el('p', full ? call(q) + ' is not hungry yet.' : 'Its favorite food is ' + K[me][6] + '. That makes it grow faster.')); for (const id of L) item(p, Food.nameIt(id) + (my.food[id] > 1 ? ' × ' + my.food[id] : ''), isFav(me, id) ? 'Its favorite!' : 'It eats this too', 'Give', () => { if (!(my.food[id] > 0) || !cur) return; if (--my.food[id] < 1) delete my.food[id]; q.h = MEAL; q.f = isFav(me, id) ? 1 : 0; if (q.s == 1) done(); else { save(); Daily.did('pet'); } close(); Sound.play('eat'); love(); toast(q.s == 1 ? 'It liked that! Come back tomorrow, and try to get close to it.' : q.f ? call(q) + ' loves it! It grows faster until the next meal.' : call(q) + ' is happy.'); }, full, 1); if (!L.length) p.append(el('p', 'You have no food. Catch a fish at your dock, or beat a critter.')); });
  }
  /* Getting close without scaring it: walk while it eats, stand still when it looks up */
  function sneak(dt) {
    const q = my.pet; if (!(q?.s == 1 && q.n == 1 && fresh()) || view != 'play' || aboard || cur?.r !== me || !cur) { shy = null; return; } const D = dist(cur.x, cur.z, pos.x, pos.z); if (!shy) { if (D > 3.4) return; shy = { t: 0, i: 0, look: false, wait: 0, at: null }; if (D < 1.6) flee(true); return; }
    if (D > 5) { shy = null; return; } shy.wait = Math.max(0, shy.wait - dt); shy.t += dt; const L = shy.look ? 1.5 : [2.1, 1.5, 2.4, 1.8][shy.i % 4]; if (shy.t > L) { shy.t = 0; shy.look = !shy.look; if (!shy.look) shy.i++; }
    if (shy.wait) return; if (D < 3 && pos.moving && (runs() || shy.look && shy.t > .4)) return flee(); if (D < .62) { shy = null; done(); love(); Sound.play('happy'); toast('It lets you touch it! Come back tomorrow to play with it.'); }
  }
  function flee(quiet) { const W = [...spots(homeOf(me)).walk, spots(homeOf(me)).home].sort((a, b) => dist(b[0], b[1], pos.x, pos.z) - dist(a[0], a[1], pos.x, pos.z)); shy.at = W[0]; shy.wait = 2.2; shy.look = false; shy.t = 0; if (!quiet) { Sound.play('poof', .8); toast('You scared it! Walk while it eats. Stand still when it looks up. Never run.'); } }
  /* Playing: you throw a ball and it brings it back */
  function throwBall() { if (fetch0 || !cur) return; const W = spots(homeOf(me)), i = fetch0n++, P = W.walk.length ? W.walk[i * 2 % W.walk.length] : W.home; if (!toy) { toy = new T.Mesh(new T.SphereGeometry(.045, 14, 10), new T.MeshStandardMaterial({ color: Kit.col('#e8483a'), roughness: .5 })); scene.add(toy); } toy.visible = true; fetch0 = { st: 'fly', t: 0, x0: pos.x, z0: pos.z, x: P[0], z: P[1] }; Sound.play('cast', .7); acts(); }
  let fetch0n = 0, got = 0;
  function play(dt) {
    const f = fetch0; if (!f) return null; if (!cur || cur.r !== me || view == 'ride' || aboard || pos.x > 500) { fetch0 = null; if (toy) toy.visible = false; return null; } f.t += dt; let to = null;
    if (f.st == 'fly') { const u = Math.min(1, f.t / .8); toy.position.set(f.x0 + (f.x - f.x0) * u, ground(f.x0 + (f.x - f.x0) * u, f.z0 + (f.z - f.z0) * u) + .05 + .3 * (1 - u) + .8 * S(PI * u), f.z0 + (f.z - f.z0) * u); if (u >= 1) f.st = 'run'; to = f.t > .3 ? [f.x, f.z] : null; }
    else if (f.st == 'run') { to = [f.x, f.z]; if (dist(cur.x, cur.z, f.x, f.z) < .22 || f.t > 7) f.st = 'back'; }
    else { to = [pos.x, pos.z]; toy.position.set(cur.x + S(cur.a) * (cur.big + .03), ground(cur.x, cur.z) + cur.G.userData.d.size[4] * PS * .6, cur.z + C(cur.a) * (cur.big + .03)); if (dist(cur.x, cur.z, pos.x, pos.z) < .62 + cur.big * .5 || f.t > 15) { toy.visible = false; fetch0 = null; love(); Sound.play('happy', .8); got++; const q = my.pet; if (q.s == 1 && got >= 3) { got = 0; q.s = 2; q.h = MEAL; done(); q.n = 0; save(); name(true); } else { if (q.s == 1) toast('Good! ' + (3 - got) + ' more.'); else Daily.did('pet'); acts(); } } }
    return to;
  }
  function name(first) {
    const q = my.pet; if (first) { burst(['#ffd23a', '#ff6a8a', '#ffffff'], 30, 1.4); Sound.play('level'); }
    panel(first ? 'It trusts you!' : 'A new name', p => { p.append(el('p', first ? 'The ' + K[me][1] + ' is your friend now. You can ride it on your island. What is its name?' : 'What should it be called?')); const i = el('input'); i.id = 'petname'; i.maxLength = 12; i.value = q.k; i.placeholder = 'Name of your pet'; i.setAttribute('aria-label', 'Name of your pet'); i.autocomplete = 'off'; p.append(i); }, [['Save', () => { q.k = named($('petname').value) || q.k || K[me][1][0].toUpperCase() + K[me][1].slice(1); save(); close(); if (first) toast('Tap Ride to climb on ' + q.k + '.'); }, 'go']]); $('panel').querySelector('.foot').lastChild.remove();
  }
  function stroke(r) { if (!cur || cur.r !== r || last - cur.wob < .8) return; love(); Sound.play('happy', .7); say({ pp: [r, Net.now()] }); if (r === me) { Daily.did('pet'); close(); } }
  function show() { if (my.pet.t < LEARN || riding || !cur || cur.tr) return; const n = Net.now(); cur.tr = last; Sound.play('magic', .6); say({ pt: n }); if (!$('panel').hidden) close(); }

  /* ---------- Practicing the trick: tap when the light is in the green part ---------- */
  let G1 = null; const box = $('ptrain');
  function train() { if (!cur || riding) return; close(); view = 'pet'; target.on = false; for (const e of ['side', 'acts', 'goal', 'brun', 'bjump', 'beat']) $(e).hidden = true; box.hidden = false; G1 = { i: 0, hit: 0, t: 0, at: 0, stop: 0 }; beat(); pos.a = Math.atan2(cur.x - pos.x, cur.z - pos.z); }
  const zone0 = i => [.5, .28, .7, .38, .6][i % 5], wide = .2;
  function beat() { $('ptext').textContent = K[me][5] + ': tap Now when the light is in the green part. ' + (G1.i + 1) + ' of 5, ' + G1.hit + ' good.'; const z = $('pzone').style; z.left = (zone0(G1.i) - wide / 2) * 100 + '%'; z.width = wide * 100 + '%'; }
  function now() { if (!G1 || G1.stop > 0 || G1.i >= 5) return; const ok = Math.abs(G1.at - zone0(G1.i)) < wide / 2 + .015; if (ok) { G1.hit++; cur.hopT = last; burst(['#ffd23a', '#ffffff'], 8, .6); Sound.play('xp', .8); } else Sound.play('poof', .5); $('pzone').className = ok ? 'in' : 'no'; G1.stop = .6; G1.i++; }
  function trainTick(dt) { if (!G1) return; if (!cur) return stopTrain(); if (G1.stop > 0) { if ((G1.stop -= dt) <= 0) { $('pzone').className = ''; if (G1.i >= 5) return score(); beat(); } return; } G1.t += dt * (.62 + .09 * G1.i); const u = G1.t % 2; G1.at = u < 1 ? u : 2 - u; $('pdot').style.left = G1.at * 100 + '%'; }
  function score() { const q = my.pet, ok = G1.hit >= 4; stopTrain(); if (!ok) return toast('So close! ' + call(q) + ' needs 4 good ones out of 5. Try again!'); q.t = Math.min(LEARN, q.t + 1); save(); Daily.did('pet'); Ranks.add('pet', 10); cur.tr = last; say({ pt: Net.now() }); Sound.play(q.t >= LEARN ? 'level' : 'happy'); toast(q.t >= LEARN ? call(q) + ' knows the ' + K[me][5].toLowerCase() + ' now! Show it to everyone.' : 'Well done! ' + (LEARN - q.t) + ' more time' + (LEARN - q.t == 1 ? '' : 's') + ' and ' + call(q) + ' knows it by heart.'); }
  function stopTrain() { if (!G1) return; G1 = null; box.hidden = true; view = 'play'; $('side').hidden = $('acts').hidden = false; acts(); }
  $('pnow').addEventListener('pointerdown', e => { e.preventDefault(); now(); }); $('pstop').onclick = stopTrain; addEventListener('keydown', e => { if (view == 'pet' && !e.repeat && [' ', 'e', 'Enter'].includes(e.key)) { e.preventDefault(); now(); } });

  /* ---------- Its panel ---------- */
  const hm = s => { const m = Math.max(1, Math.round(s / 60)); return m <= 90 ? m + ' minutes' : Math.round(m / 60) + ' hours'; };
  const dot = (r, c) => { const f = data?.files.find(f => f.id == K[r][0])?.list.find(q => q.id == 'grown'), t = tint(r, c), g = s => t[s] || f?.pal[f.slots.indexOf(s)], M = K[r][0] == 'snail' ? ['Shell', 'Shell2'] : ['Main', { griffin: 'Feather', dragon: 'Mane', toucan: 'Wing', scorpion: 'Plate', mammoth: 'Fur', parrot: 'Gold', rhino: 'Lava', manta: 'Swirl', seahorse: 'Fin' }[K[r][0]]]; const a = g(M[0]) || '#888', b = g(M[1]) || a; return `linear-gradient(135deg,${a} 50%,${b} 50%)`; };
  function open0() {
    const q = my.pet; if (!q || q.s < 2) return; const by = !!cur && cur.r === me && pos.x < 500 && !aboard && dist(cur.x, cur.z, pos.x, pos.z) < 2.2, a = age(q), left = q.g < TEEN ? TEEN - q.g : GROWN - q.g;
    panel('Your pet', p => {
      item(p, q.k || 'Your ' + K[me][1], AGE[a] + (a == 'grown' ? '.' : '. ' + (a == 'baby' ? 'A teen' : 'Full grown') + ' after about ' + hm(left / (q.f && q.h > 0 ? 1.5 : 1)) + ' of play.'), 'Rename', () => name()); item(p, hungry(q) ? 'Hungry' : 'Not hungry', hungry(q) ? 'It is a bit slower until it eats. Its favorite food is ' + K[me][6] + '.' : 'It gets hungry in ' + hm(q.h) + ' of play.' + (q.f && a != 'grown' ? ' It grows faster now.' : ''), by ? 'Feed' : '', feed, q.h > MEAL / 2, 1);
      if (by) { item(p, 'Trick: ' + K[me][5], a == 'baby' ? 'It can learn this when it is a teen.' : q.t < LEARN ? 'Practice it together. ' + q.t + ' of ' + LEARN + ' done.' : me == 6 ? 'It knows this trick. It also repeats what you say close to it.' : 'It knows this trick.', a == 'baby' ? '' : q.t < LEARN ? 'Practice' : 'Do it', q.t < LEARN ? train : show, false, 1); item(p, 'Throw a ball', 'It brings the ball back.', 'Play', () => { close(); throwBall(); }); item(p, 'Pet it', 'Just because.', 'Pet', () => stroke(me)); }
      const row = el('div', '', 'pick'), L = el('div', '', 'opts'); row.append(el('h3', 'Color'), L); for (let c = 0; c < 5; c++) { const b = el('button', '', 'sw'), n = c ? data?.colors[K[me][0]][c - 1][0] : 'First color'; b.style.background = data ? dot(me, c) : '#888'; b.setAttribute('aria-label', n); b.setAttribute('aria-pressed', q.c == c); b.onclick = () => { q.c = c; save(); open0(); }; L.append(b); } p.append(row); if (!by) p.append(el('p', 'It lives on your island. Walk up to it to feed it, play with it or ride it.'));
    });
  }

  /* ---------- Riding ---------- */
  function mount() { if (riding || !cur || cur.r !== me || my.pet.s < 2 || aboard || pos.x > 500 || fetch0) return; riding = true; pos.x = cur.x; pos.z = cur.z; hop.y = ground(pos.x, pos.z); pos.a = cur.a; target.on = false; if (Emote.on) Emote.stop(); say({ rd: 1 }); Sound.play('happy', .7); if (!(my.met & 134217728)) { my.met |= 134217728; save(); toast('Off you go! ' + call(my.pet) + ' is faster than you are on foot.'); } acts(); }
  function off() { if (!riding) return; riding = false; say({ rd: null }); if (pos.x < 500 && !aboard && cur) { cur.back = last; settleDown(); acts(); } }
  const speed = () => SPEED[cur?.age] * (hungry(my.pet) ? .75 : 1) || 1;

  /* The buttons when you stand close to a pet, for the player of that realm and for visitors */
  function buttons(r) {
    if (aboard || pos.x > 500 || !cur || cur.r !== r) return null; const D = dist(cur.x, cur.z, pos.x, pos.z), q = who(r); if (r !== me) return q && q.s > 1 && D < NEAR ? { h: 'The pet of ' + nameOf(r), t: 'Pet ' + (q.k || 'the ' + K[r][1]), a: () => stroke(r) } : null; if (riding) return null;
    if (!q) return waits() && D < NEAR ? { h: 'Something lies in the grass here', t: 'Take a closer look', a: find } : null; if (D > (q.s == 1 && q.n == 1 && fresh() ? 3 : NEAR)) return null;
    if (cur.hatch) return { h: 'Something is happening!' }; if (q.s < 2 && !fresh()) return { h: q.s ? 'The ' + K[me][1] + ' needs some rest. Come back tomorrow.' : 'The egg is fine for today. Come back tomorrow.' }; if (!q.s) return { h: 'Day ' + (q.n + 1) + ' of ' + DAYS + ', ' + taps + ' of 3 done', t: K[me][2], a: care };
    if (q.s == 1) return q.n == 0 ? { h: 'It looks hungry, and a bit scared', t: 'Feed it', a: feed } : q.n == 1 ? { h: shy?.look ? 'It is looking! Stand still' : 'It is eating. Walk slowly' } : fetch0 ? { h: 'Wait for the ball' } : { h: 'It wants to play', t: 'Throw the ball', a: throwBall }; return fetch0 ? { h: 'Wait for the ball' } : { h: hungry(q) ? call(q) + ' is hungry' : '', t: 'Ride ' + q.k, a: mount, t2: 'Look after it', a2: open0 };
  }

  /* ---------- Every frame ---------- */
  function frame(dt, t) {
    if (!my || view == 'start') return; if (box.hidden === false && !G1) box.hidden = true; const q = my.pet;
    if (q?.s && !document.hidden) { const a = age(q); q.h = Math.max(0, q.h - dt * (q.s > 1)); if (q.g < GROWN) q.g = Math.min(GROWN, q.g + dt * (q.f && q.h > 0 ? 1.5 : 1)); if (age(q) != a) { save(); Sound.play('level'); toast(call(q) + (q.g < GROWN ? ' is a teen now! It is faster, and it can learn a trick.' : ' is full grown!')); if (cur?.r === me) burst(['#ffd23a', '#ffffff'], 26, 1.3); } if (t - grewAt > 60) { grewAt = t; save(); } }
    const n = pos.x < 500 && !far && !Lift.on ? nearLand(pos.x, pos.z) : null, r = n?.l.kind == 'home' && n.d < (aboard ? 4 : 12) ? n.l.i : -1; if (r < 0) { if (riding) off(); if (cur) clear(); if (bushes.length) { bushes.forEach(b => scene.remove(b.g)); bushes = []; bushes.r = -1; } seat = 0; making = ''; return; }
    if (bushes.r !== r) { grow(r); bushes.r = r; } const own = r === me; for (const b of bushes) b.g.visible = ripe(b); const p0 = who(r); if (!p0 && !(own && waits())) { clear(); making = ''; return; } want(r, p0); if (!cur || cur.r !== r) return;
    if (riding && (!own || aboard || r !== me || rest)) off(); const c = cur, D = dist(c.x, c.z, pos.x, pos.z), pr = own ? null : others().find(o => o.presence.r === r), prs = pr?.presence, up = own ? riding : prs?.rd === 1 && prs.ab !== true && num(prs.x) < 500, rider = own ? figs.me : figs[pr?.peer]; let to = null, v = .34, x0 = c.x, z0 = c.z;
    sneak(dt); const f = own ? play(dt) : null; trainTick(dt);
    if (c.age == 'egg') { [c.x, c.z] = spots(n.l).home; }
    else if (up && rider) { c.x = rider.g.position.x; c.z = rider.g.position.z; c.a = own ? pos.a : rider.g.rotation.y; }
    else { if (f) { to = f; v = 1.7; } else if (shy) { to = shy.at; v = 1.6; } else if (c.tr || view == 'pet' || D < NEAR && !aboard && Math.abs(hop.y - ground(pos.x, pos.z)) < 1) { if (!c.tr) c.a = turnTo(c.a, Math.atan2(pos.x - c.x, pos.z - c.z), Math.min(1, dt * 4)); } else { to = stroll(n.l, v); if (dist(c.x, c.z, ...to) > .5) v = 1; }
      if (to) { const d = dist(c.x, c.z, ...to); if (d > .02) { const m = Math.min(d, v * dt); c.x += (to[0] - c.x) / d * m; c.z += (to[1] - c.z) / d * m; c.a = turnTo(c.a, Math.atan2(to[0] - x0, to[1] - z0), Math.min(1, dt * 8)); } } }
    const mv = up ? own ? pos.moving : !!rider?.go : dist(c.x, c.z, x0, z0) > dt * .06; c.go += ((mv ? 1 : 0) - c.go) * Math.min(1, dt * 8); draw(c, dt, t, up, rider, own);
    if (own && c.hatch && t - c.hatch > 2) { c.hatch = 0; hatch(); } if (!own) { const k = num(prs?.pt), o = seen['t' + r]; if (o != null && k && k !== o && Math.abs(Net.now() - k) < 4000) c.tr = t; seen['t' + r] = k; } for (const o of others()) { const a = o.presence.pp; if (!Array.isArray(a)) continue; const k = 'p' + o.peer, was = seen[k]; seen[k] = num(a[1]); if (was === num(a[1]) || a[0] !== r || Math.abs(Net.now() - num(a[1])) > 4000) continue; love(); if (own) toast(nameOf(o.presence.r) + ' is petting ' + call(my.pet) + '.'); }
    if (view != 'play' && view != 'pet') return; const y = ground(c.x, c.z) + c.G.userData.d.size[4] * PS + .1; if (!up && D < 6 && !far) { const txt = !p0 ? 'What is this?' : !p0.s ? 'Egg' : shy ? shy.look ? 'Looking!' : 'Eating' : p0.k || K[r][1][0].toUpperCase() + K[r][1].slice(1); label('pet', txt + (own && p0 && hungry(p0) ? ' (hungry)' : ''), c.x, y, c.z, shy?.look ? 'foe' : 'gold'); }
    if (echo && t > echo.t) { if (t < echo.t + 4) label('petsay', echo.m, c.x, y + .12, c.z, 'say'); else echo = null; } const b = own && bush(); if (b) label('petfood', WILDF[b.id][0], b.x, ground(b.x, b.z) + .4, b.z, '');
  }
  const w0 = new T.Vector3();
  function draw(c, dt, t, up, rider, own) {
    const { O, G } = c, u = G.userData, B = u.K, id = K[c.r][0], g = ground(c.x, c.z); let y = up && own ? hop.y : up && rider ? rider.g.position.y : g; G.position.set(0, 0, 0); G.rotation.set(0, 0, 0); if (B.head) B.head.scale.setScalar(1); c.F.children.forEach(m => m.visible = false); const wob = t - c.wob < .7 ? S((t - c.wob) / .7 * PI) : 0;
    if (c.age == 'egg') { const k = (t % 3.2) / 1.3, q = k < 1 ? S(k * PI) * S(k * TAU * 3) : 0, h = c.hatch ? S(t * 38) * Math.min(1, (t - c.hatch) / 1.5) : 0; B.body.rotation.set(.05 * q + .1 * h, 0, .06 * q + .2 * h + .22 * wob * S(t * 16)); }
    else { G.position.y = Critters.pose(G, u.gait, t + c.r, c.go) + (B.wl && up && hop.on ? .02 : 0); if (u.gait == 'swim' || u.gait == 'float') for (const [n, s] of [['bl', 1], ['br', -1]]) if (B[n]) B[n].rotation.z = s * .22 * S(t * 2.4 * (1 + c.go) + 1); if (shy && own) B.head.rotation.x += shy.look ? -.25 : .5 + .12 * S(t * 9); if (wob) { G.rotation.z = .1 * wob * S(t * 14); if (B.head) B.head.rotation.z = .25 * wob * S(t * 9); } if (c.hopT && t - c.hopT < .4) G.position.y += .22 * S((t - c.hopT) / .4 * PI); if (c.tr) { const k = (t - c.tr) / (LONG[id] || 2.6); if (k >= 1 || up) c.tr = null; else { trick(G, id, k, c.F); c.lift = G.position.y; } } }
    O.position.set(c.x, y, c.z); O.rotation.y = c.a; c.sh.position.set(c.x, (up && own && hop.on ? g : y) + .013, c.z); c.sh.rotation.y = c.a; c.sh.visible = G.position.y > -.3 * u.d.size[4];
    if (!up || !rider) { if (own) seat += (0 - seat) * Math.min(1, dt * 10); if (rider?.rode) { rider.rode = false; const L = rider.g.userData.L, A = rider.g.userData.A; for (const q of [...L, ...A]) q.rotation.z = 0; } return; }
    /* The rider sits on the back and moves with it */
    O.updateMatrixWorld(true); const at = u.d.bones.find(q => q[0] == 'body'); w0.set(-at[2], u.d.seat[0] - at[3], u.d.seat[1] - at[4]); B.body.localToWorld(w0); w0.y /= scene.scale.y; const down = .215 * .6 * CH, U = rider.g.userData; rider.g.position.set(w0.x, w0.y - down, w0.z); rider.rode = true; if (own) seat += (w0.y - y - seat) * Math.min(1, dt * 10); U.L[0].rotation.x = U.L[1].rotation.x = -.95; U.L[0].rotation.z = -.72; U.L[1].rotation.z = .72; U.A[0].rotation.x = U.A[1].rotation.x = -.85; if (rider.s) rider.s.visible = false; const lb = labels[own ? 'me' : Object.keys(figs).find(k => figs[k] === rider)]; if (lb && !own) lb.y += w0.y - y;
  }
  /* The parrot repeats what is said close to it, once it knows its trick */
  function hears(t) { const q = cur && who(cur.r); if (!q || K[cur.r][0] != 'parrot' || q.t < LEARN || dist(cur.x, cur.z, pos.x, pos.z) > 6) return; echo = { t: last + 2.2, m: t }; cur.tr = null; setTimeout(() => { if (echo && cur) { cur.tr = last; Sound.speak(t + '!', .8); } }, 2200); }
  /* Something for the guide to say when it needs you, only while you are at home */
  function goal() { if (aboard || pos.x > 500 || riding || nearLand(pos.x, pos.z).l !== homeOf(me)) return null; const P = spots(homeOf(me)).home; if (waits()) return ['Something lies in the grass near your dock. Go and look.', P]; const q = my.pet; if (!q || !fresh() || cur?.hatch) return null; return [!q.s ? 'Your egg needs you today. Look after it.' : q.n == 0 ? 'The baby ' + K[me][1] + ' is hungry. Bring it some food.' : q.n == 1 ? 'Try to get close to the ' + K[me][1] + '. Walk while it eats, stand still when it looks up.' : 'The ' + K[me][1] + ' wants to play. Throw the ball for it.', q.s && cur ? [cur.x, cur.z] : P]; }
  return { read, frame, buttons, bush, pickFood, open: open0, mount, off, speed, hears, goal, waits, heals, foodName, spots, K, get riding() { return riding; }, get lift() { return riding ? seat : 0; }, get glides() { return riding && ['griffin', 'toucan', 'parrot', 'manta'].includes(K[me][0]) && cur?.age != 'baby'; }, get cur() { return cur; }, get shy() { return shy; }, get G1() { return G1; }, get data() { return data; }, now, make, trick, sparks, hungry };
})();
