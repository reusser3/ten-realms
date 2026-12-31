/* Your pet: one wild animal for every realm, from the egg to riding. Decided by Ethan (tools/studio/pets/README.md); the models are packed in assets/pets by pack_pieces.py pets.
     Egg      lies on your island after 3 buildings. Look after it on 3 different game days (one hour each, Day.number) and it hatches
     Baby     wild at first, and can be ridden right away (Ethan, Dec 30 2026). Two steps make it tame, as fast as you like, no waiting for another day:
              1. Hold on: it runs where it wants and kicks. Lean against the kicks to stay on. Every second on its back gives trust, and it listens better and better
              2. The ring course: ride through the rings on your island before the time is up. It ends with a swim. Then you give it a name
     Tame     it grows up in 15 hours of play and can be ridden at every age, also over the sea to other islands. It has a special attack (js/petpower.js). A hungry pet is a bit slower, and never runs away
   Skipping days never costs anything. Saved as my.pet: { s: 0 egg, 1 wild, 2 tame. n: how many days are done for the egg; for a wild one 0 while it still kicks, 1 when it is ready for the rings. w: trust, 0 to 100. d: the (game) day of the last care for the egg. g: seconds it has been growing. h: seconds until it is hungry.
   f: 1 if the last meal was its favorite food. c: color. k: name. t: how often the trick was practiced }.
   Pet house (Ethan, Dec 26 2026): plot 12, next to the Realm House, three levels. The egg moves in as soon as it stands, and is only looked after there. Level 2 has a bowl for three days of food, also while its player is away.
   Level 3: a present every day (one special good) and a second trick. In my.pet: b: until when the bowl is full. p: the day of the last present. u: how often the second trick was practiced.
   A pet stays at its own place on the island. Where it walks follows from the shared clock, so everybody sees it at the same spot. Others get `rd` (you ride it), `pt` (when it did its trick) and `pp` ([realm, when] you petted a pet). */
const Pet = (() => {
  const T = THREE, S = Math.sin, C = Math.cos, PI = Math.PI, DAY = 864e5, cl = (v, a, b) => Math.max(a, Math.min(b, v)), dist = (a, b, c, d) => Math.hypot(a - c, b - d);
  const PS = .34, DAYS = 3, TEEN = 5 * 3600, GROWN = 15 * 3600, MEAL = 5400, NEAR = 1.15, LEARN = 3, SPEED = { baby: 3.4, teen: 4.6, grown: 5.8 }, LONG = { toucan: 3, mammoth: 3.2, seahorse: 3.4, parrot: 3, scorpion: 3, dragon: 3.2 };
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
  const TRICK2 = ['Bubble trail', 'Royal bow', 'Pearl juggle', 'Beak drum', 'Claw clap', 'Trunk lift', 'Treasure toss', 'Smoke rings', 'Cloud writing', 'Tail twirl'];
  /* Favorite foods that grow on the island: id -> [name, realm] */
  const WILDF = { rmush: ['Rain-soaked mushrooms', 0], jfruit: ['Jungle fruit', 3], wberry: ['Winter berries', 5], coco: ['Coconuts', 6], fpep: ['Fire peppers', 7] }, foodName = id => WILDF[id]?.[0], heals = id => WILDF[id] ? 1 : 0;
  const isFav = (r, id) => { const f = K[r][7]; return f == 'fish' ? !!Fishing.all[id] : f === id || Fishing.all[id]?.name === f; };
  const named = t => String(t ?? '').replace(/\s+/g, ' ').trim().slice(0, 12);
  function read(o) { const q = o?.pet; if (!q || typeof q != 'object') return { pet: null }; /* z: a full grown pet from the time of testing. Every pet starts as a wild baby, so it becomes one again */ const i = (v, a, b) => cl(num(v) | 0, a, b); if (q.z) return read({ pet: { s: 1, h: MEAL, c: q.c, k: q.k, b: q.b } }); return { pet: { s: i(q.s, 0, 2), n: i(q.n, 0, q.s === 1 ? 1 : 3), w: i(q.w, 0, 100), d: num(q.d) | 0, g: i(q.g, 0, GROWN), h: i(q.h, 0, MEAL), f: q.f ? 1 : 0, c: i(q.c, 0, 4), k: named(typeof q.k == 'string' ? q.k : ''), t: i(q.t, 0, LEARN), u: i(q.u, 0, LEARN), p: num(q.p) | 0, b: cl(num(q.b), 0, Net.now() + 3.1 * DAY) } }; }
  const lvOf = r => { const b = (r === me ? my : players[r])?.plots?.[PET]; return b?.t == 'pet' ? cl(num(b.l, 1) | 0, 1, 3) : 0; };
  const who = r => read(r === me ? my : players[r]).pet, age = q => q.s < 1 ? 'egg' : q.g < TEEN ? 'baby' : q.g < GROWN ? 'teen' : 'grown', AGE = { baby: 'Baby', teen: 'Teen', grown: 'Full grown' };
  const enough = () => Object.keys(my.plots).length >= 3, waits = () => !!my && !my.pet && enough(), fresh = () => my.pet && !my.pet.s && my.pet.d < Day.number(), call = q => q.k || 'The ' + K[me][1], hungry = q => q.s > 1 && q.h <= 0;

  /* ---------- Off the island (Ethan, Dec 28 2026): a pet swims anywhere, except to the Arena, into a storm or onto an island where nobody let you in ---------- */
  let camp = null; /* where it waits for you when you got off somewhere else. Others get `pw` */
  const sizeOf = (r, q) => data?.files.find(f => f.id == K[r][0])?.list.find(d => d.id == age(q)), sink = r => { const q = who(r), d = q?.s && sizeOf(r, q); return d ? K[r][0] == 'manta' ? 0 : .4 * d.seat[0] * PS : 0; };
  /* How high the feet of the pet are: on the ground, or partly under water */
  const floor = (x, z, r = me) => { const h = ground(x, z); return h > .03 ? h : Math.max(h, -sink(r)); };
  const wetAt = (x, z) => x < 500 && ground(x, z) <= .03;
  function roam(x, z) { const d = Math.hypot(x, z); if (d > SEA - 2 || d < WHIRL + 2) return false; if (buck) return nearLand(x, z).l === homeOf(me) && (my.pet.n ? nearLand(x, z).d < 5 : !wetAt(x, z)); if (wetAt(x, z)) return true; const l = nearLand(x, z).l; return !locked(l) && (l.kind != 'home' || guestOK(l.i)); }
  /* Coming ashore by yourself counts like landing with a ship */
  let shore = null; function lands() { const l = nearLand(pos.x, pos.z).l; if (!riding || pos.x > 500) return; if (wetAt(pos.x, pos.z)) { if (shore !== 0) { shore = 0; if (!hop.on) splash(); } return; } if (shore === 0) { if (l.kind == 'home' && l.i === me) unload(); Ranks.landed(l); Daily.landed(l); save(); } shore = l; }
  const splash = (x = pos.x, z = pos.z) => { Arms.burst(x, .08, z, ['#ffffff', '#bfeaf5', '#7fd0e8'], 22, 1.7, .11); Sound.play('cast', .6); };
  /* The way up from the water where the shore is steep: a big leap */
  function leapUp(dx, dz) { const n = Math.hypot(dx, dz) || 1; for (const d of [.25, .5, .8]) { const x = pos.x + dx / n * d, z = pos.z + dz / n * d, h = ground(x, z); if (h > hop.y + .08 && roam(x, z)) { hop.on = true; hop.up = false; hop.from = hop.y; hop.v = Math.sqrt(2 * FALL * (h - hop.y + .45)); say({ j: ++jumps % 1000 }); splash(); return; } } }
  /* What the buttons say while you swim */
  function seaActs() {
    const n = nearLand(pos.x, pos.z), l = n.l, o = l.i; if (Math.hypot(pos.x, pos.z) < WHIRL + 7) return { h: 'The whirlpool is too strong for swimming. Take your ship to the Arena.' }; if (n.d > 6) return { h: '' };
    if (locked(l)) return { h: 'A storm surrounds ' + wildName(l) + '. You cannot land there yet.' }; if (l.kind != 'home' || guestOK(o)) return { h: l.kind == 'home' && o === me ? '' : landName(l) };
    if (!Visit.online(o)) return { h: nameOf(o) + ' is not playing now, so nobody can let you in.' }; return Visit.waiting(o) ? { h: 'Waiting for ' + nameOf(o) + ' to answer' } : { h: nameOf(o) + "'s island. Ask before you land.", t: 'Ask to land', a: () => Visit.ask(o) };
  }
  const setCamp = v => { camp = v; say({ pw: v ? [+v.x.toFixed(2), +v.z.toFixed(2), +v.a.toFixed(2)] : null }); };
  /* On another island: climb on again, or call it when your ship is not there */
  function away() {
    if (!my?.pet || my.pet.s < 2 || riding || aboard || rest || pos.x > 500) return null; const l = nearLand(pos.x, pos.z).l; if (l.kind == 'arena' || l.kind == 'home' && l.i === me) return null;
    if (camp && cur?.r === me && dist(cur.x, cur.z, pos.x, pos.z) < 1.7) return { t: 'Ride ' + my.pet.k, a: mount }; return camp && dist(camp.x, camp.z, pos.x, pos.z) < 9 || boatNear() ? null : { t: 'Call ' + my.pet.k, a: whistle };
  }
  function whistle() { let b = [pos.x, pos.z]; for (let i = 0; i < 12; i++) { const x = pos.x + S(i * .52) * .8, z = pos.z + C(i * .52) * .8; if (canStand(x, z)) { b = [x, z]; break; } } clear(); making = ''; setCamp({ x: b[0], z: b[1], a: Math.atan2(pos.x - b[0], pos.z - b[1]) }); Sound.play('happy'); toast(call(my.pet) + ' heard you and swam over.'); acts(); }

  /* For the Reset panel of the owner: the egg hatches at once. It is a wild baby, like every pet that hatches */
  function hatchNow() { if (!my || my.pet?.s) return; my.pet = read({ pet: { s: 1, h: MEAL, c: my.pet?.c } }).pet; clear(); making = ''; save(); toast('Your ' + K[me][1] + ' has hatched!¦It is a wild baby. Walk up to it and ride it.'); acts(); }

  /* ---------- Models ---------- */
  let data = null, loading = null; const files = {};
  const load = () => loading = loading || fetch('assets/pets/index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw 0; return r.json(); }).then(d => data = d).catch(() => { loading = null; });
  const get = id => files[id] = files[id] || fetch('assets/pets/' + id + '.bin?v=' + data.v).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).catch(e => { delete files[id]; throw e; });
  const tint = (r, c) => c ? data.colors[K[r][0]]?.[c - 1]?.[1] || {} : {};
  async function make(r, a, c) { await load(); const f = data.files.find(f => f.id == K[r][0]), b = await get(f.id), d = f.list.find(q => q.id == a), t = a == 'egg' && !c ? {} : tint(r, c), G = Critters.model(b, { ...d, id: 'pet-' + f.id + a + c, pal: d.pal.map((h, i) => t[d.slots[i]] || h) }); G.userData.d = d; G.userData.gait = f.gait; return G; }

  /* The grown pet of a realm as one still shape in gold, or only its head (js/island/ship.js) */
  const golds = {}, golden = (r, head) => golds[r + '' + !!head] = golds[r + '' + !!head] || make(r, 'grown', 0).then(G => {
    const g = Look.gold(G.userData.m.geometry), d = G.userData.d; g.deleteAttribute('skinIndex'); const W = g.attributes.skinWeight, B = G.userData.m.geometry.attributes.skinIndex; g.deleteAttribute('skinWeight');
    if (head) { const is = d.bones.map(([n]) => n == 'head'); d.bones.forEach(([, par], i) => { if (par > 0 && is[par]) is[i] = true; }); const on = i => is[W.array[i * 4] >= 128 ? B.getX(i) : B.getY(i)], I = g.index.array, K = []; for (let i = 0; i < I.length; i += 3) if (on(I[i]) && on(I[i + 1]) && on(I[i + 2])) K.push(I[i], I[i + 1], I[i + 2]); /* only the points that are used */ const P = [], N = [], C = [], L = [], J = [], at = new Map(); for (const i of K) { if (!at.has(i)) { at.set(i, at.size); for (const [q, o] of [[P, g.attributes.position], [N, g.attributes.normal], [C, g.attributes.color]]) q.push(o.array[i * 3], o.array[i * 3 + 1], o.array[i * 3 + 2]); L.push(3, 32, 0, 0); } J.push(at.get(i)); } g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.BufferAttribute(new Int8Array(N), 3, true)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.setAttribute('aL', new T.BufferAttribute(new Uint8Array(L), 4)); g.setIndex(J); }
    { const N = g.attributes.normal.array; g.setAttribute('normal', new T.BufferAttribute(Float32Array.from(N, v => v / 127), 3)); } g.computeBoundingBox(); g.userData = { box: g.boundingBox }; return g;
  }).catch(e => { delete golds[r + '' + !!head]; throw e; });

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
  /* Once there is a pet house: its place inside, the door, and where the pet walks to in front of it */
  function den(l) {
    const v = lvOf(l.i); if (!v) return null; if (l.den?.v === v) return l.den; const p = PLOTS[PET], s = Homes.petSpot(l.i, v), dz = p.z + 1.02, ok = (x, z) => { const [X, Z] = toWorld(l, x, z); return flatAt(l, x, z) && roadAt(x, z) > .3 && PLOTS.every((q, i) => i == PET ? dist(q.x, q.z, x, z) > 1 : dist(q.x, q.z, x, z) > q.r + .5) && l.solid.every(q => dist(q[0], q[1], X, Z) > q[2] + .15); };
    const W = []; for (const d of [1.7, 1.25, .8]) for (let a = -1.5; a <= 1.5 && W.length < 6; a += .5) { const x = p.x + S(a) * d, z = dz + C(a) * d * .9; if (ok(x, z) && line(l, p.x, dz, x, z) && W.every(w => dist(w[0], w[1], x, z) > .5)) W.push([x, z]); }
    return l.den = { v, home: toWorld(l, p.x + s[0], p.z + s[2]), up: s[1] * l.S, door: toWorld(l, p.x, dz), walk: W.map(w => toWorld(l, ...w)), food: spots(l).food };
  }
  const place = l => den(l) || spots(l), indoors = () => { const d = cur && den(homeOf(cur.r)); return !!d && dist(cur.x, cur.z, ...d.home) < .6; }, reach = () => indoors() ? 1.95 : NEAR;
  /* Where a pet is now: it goes to a place, comes back, and rests in between */
  function stroll(l, k) {
    const P = place(l), t = Net.now() / 1000 + l.id * 3, L = P.door ? 16 : 12, n = Math.floor(t / L), u = t % L, w = P.walk.length ? P.walk[(Math.floor(n / 2) * 7 + l.id) % P.walk.length] : P.door || P.home, way = P.door ? [P.home, P.door, w] : [P.home, w]; if (!(n % 2)) way.reverse();
    let d = u * k * (P.door ? 1.25 : 1); for (let i = 1; i < way.length; i++) { const [a, b] = [way[i - 1], way[i]], m = dist(...a, ...b); if (d < m) return [a[0] + (b[0] - a[0]) * d / m, a[1] + (b[1] - a[1]) * d / m]; d -= m; } return way[way.length - 1];
  }

  /* ---------- Movements ---------- */
  const ball = new T.SphereGeometry(1, 10, 7), ring = new T.TorusGeometry(1, .17, 8, 26), FX = { dragon: ['#ffd23a', '#ff7a3a'], toucan: ['#e8483a', '#e8483a'], scorpion: ['#efcb84', '#c98f4e'], mammoth: ['#ffffff', '#dcecfa'], rhino: ['#ff6a1f', '#ffd23a'], seahorse: ['#d8f8ff', '#ffffff'], snail: ['#8fbf63', '#c58be0'] };
  function sparks(id, cs = FX[id] || []) { const g = new T.Group(), m = cs.map(c => new T.MeshStandardMaterial({ color: Kit.col(c), roughness: .5, emissive: Kit.col(c), emissiveIntensity: .35, transparent: id == 'seahorse' || cs === FX2[0], opacity: id == 'seahorse' || cs === FX2[0] ? .6 : 1 })); if (m.length) for (let i = 0; i < 26; i++) { const o = new T.Mesh(ball, m[i % 2]); o.visible = false; g.add(o); } return g; }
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

  /* The second tricks, for a house of level 3. at() is where the player stands, for the two that lift or hold on */
  const FX2 = [['#dff6ff', '#ffffff'], ['#ffd23a', '#fff3b0'], ['#fdf6ff', '#8fe0ff'], ['#c9a46a', '#8a6a42'], ['#efcb84', '#c98f4e'], ['#ffffff', '#ffd23a'], ['#ffd23a', '#f2b830'], ['#8d8790', '#5a5560'], ['#ffffff', '#eef6ff'], ['#d8f8ff', '#ffffff']];
  function trick2(G, r, u, F, near) {
    const B = G.userData.K, h = G.userData.d.size[4], L = G.userData.d.size[5], P = F.children, e = S(PI * u), q = Math.min(1, Math.min(u, 1 - u) * 5), put = (i, x, y, z, k) => { P[i].visible = k > .002; P[i].position.set(x, y, z); P[i].scale.setScalar(Math.max(k, .001)); }, rnd = i => (S(i * 91.7) * 43758.5) % 1, beat = (n, w = .5) => { const v = (u * n) % 1; return v < w ? S(v / w * PI) : 0; };
    if (r == 0) { const c = h * .8, a = TAU * ease(u); G.position.set(c * (C(a) - 1), 0, c * S(a)); G.rotation.y = -a; P.forEach((m, i) => { const b = i / 26 * .88, k = u - b, w = TAU * ease(b); if (k > 0) put(i, c * (C(w) - 1) + rnd(i) * h * .12, h * (.12 + k * 1.1 + .05 * S(i + u * 12)), c * S(w), h * (.045 + .03 * Math.abs(rnd(i + 5))) * Math.min(1, k * 9) * Math.min(1, (1 - u) * 7)); }); }
    else if (r == 1) { B.body.rotation.x += .42 * q; B.head.rotation.set(.45 * q, 0, 0); for (const [n, s] of [['l', 1], ['r', -1]]) { B['f' + n].rotation.x = -.95 * q; B['w' + n].rotation.set(0, -s * .2 * q, s * (.62 + .1 * S(u * 9)) * q); B['w2' + n].rotation.set(0, 0, s * .25 * q); } P.forEach((m, i) => { const k = (u * 1.4 + i / 26) % 1, a = i * 2.4; put(i, S(a) * h * (.5 + .5 * Math.abs(rnd(i))), h * (1.25 - k * 1.1), C(a) * h * .5, h * .022 * q * (1 - k)); }); }
    else if (r == 2) { const n = 5, v = (u * n) % 1, x = h * .16 * S(Math.floor(u * n) * 2.1), H = B.head.position; B.head.rotation.set(-.55 * q - .25 * (v < .15 || v > .88 ? 1 : 0) * q, 0, .25 * S(u * n * PI) * q); G.position.y = h * .05 * (v < .2 ? S(v / .2 * PI) : 0); put(0, x * S(v * PI), h * (.98 + 2.4 * v * (1 - v)), L * .82, h * .085 * q); for (let i = 1; i < 14; i++) { const a = i / 13 * TAU + u * 8; put(i, x * S(v * PI) + S(a) * h * .16, h * (.98 + 2.4 * v * (1 - v)) + C(a) * h * .16, L * .82, h * .014 * q); } }
    else if (r == 3) { const k = beat(9, .6); B.body.rotation.x += .5 * q; B.head.rotation.set((.35 + .55 * k) * q, 0, 0); for (const [n, s] of [['l', 1], ['r', -1]]) B['w' + n].rotation.z = s * .5 * k * q; const v = (u * 9) % 1; P.forEach((m, i) => { const a = i * 2.4; put(i, S(a) * h * (.08 + .4 * v), h * .4 * v * (1 - v), L * .95 + C(a) * h * (.08 + .3 * v), h * .024 * (1 - v) * q); }); }
    else if (r == 4) { const k = beat(8, .55), st = Math.floor(u * 4), f = ease(Math.min(1, (u * 4 % 1) * 2.2)); G.rotation.y = TAU / 4 * (st + f) * (u < 1 ? 1 : 0); G.position.y = h * .06 * k; for (const [n, s] of [['l', 1], ['r', -1]]) B['f' + n].rotation.set(-.35 * q, s * (.55 - 1.15 * k) * -q, 0); const v = (u * 8) % 1; P.forEach((m, i) => { const a = i * 2.4; put(i, S(a) * h * .3 * v, h * (.42 + .12 * C(a * 3) * v), L * .9 + C(a) * h * .2 * v, h * .02 * (1 - v) * q); }); }
    else if (r == 5) { const k = ease(cl(Math.min(u, 1 - u) * 4, 0, 1)); B.head.rotation.set(-.42 * k, .22 * S(u * 9) * k, 0); if (B.s1) B.s1.rotation.set(-1.15 * k, 0, 0); if (near) { near.k = k; near.y = h * (.95 + .06 * S(u * 16)) * k; near.z = L + h * .16; near.x = -.22 * S(u * 9) * h * k; } P.forEach((m, i) => { const v = (u * 2 + i / 26) % 1, a = i * 2.4; put(i, S(a) * h * .55, h * (.9 + v * .9), L + C(a) * h * .5, h * .022 * k * (1 - v)); }); }
    else if (r == 6) { const n = 3, v = (u * n) % 1, c = v < .16 || v > .9; B.head.rotation.set((c ? .2 : -.5) * q, 0, 0); put(0, 0, h * (.86 + 4 * v * (1 - v) * .85), L * .92, h * .075 * q); P[0].scale.z *= .25 + .75 * Math.abs(C(u * 60)); P[0].scale.x *= .35 + .65 * Math.abs(S(u * 60)); if (v < .3) for (let i = 1; i < 14; i++) { const a = i * 2.4; put(i, S(a) * h * .5 * v, h * (.9 + C(a) * .5 * v), L * .92, h * .018 * (1 - v / .3) * q); } }
    else if (r == 7) { B.head.rotation.x = -.38 * q; for (let j = 0; j < 3; j++) { const k = cl((u - .06 - j * .12) / .62, 0, 1), o = k > 0 && k < 1 ? Math.min(1, k * 8, (1 - k) * 4) : 0; put(j, 0, h * (.95 + .6 * k), L * (1 + .55 * k), h * (.10 + .5 * k) * o); P[j].rotation.x = -.25; } }
    else if (r == 8) { const g = v => { const a = v * TAU, k = h * .062; return [16 * S(a) ** 3 * k, h * 1.9 + (13 * C(a) - 5 * C(2 * a) - 2 * C(3 * a) - C(4 * a)) * k]; }, v = cl((u - .08) / .66, 0, 1), k = u < .08 ? u / .08 : u > .8 ? 1 - ease((u - .8) / .2) : 1, [x, y] = g(v); G.position.set(x * k, (y - h * .7) * k, 0); G.rotation.set(-.5 * k * (u < .8 ? 1 : 0), 0, -.3 * S(v * TAU) * k); P.forEach((m, i) => { const w = i / 26, [a, b] = g(w); put(i, a, b, -h * .1, v >= w && u > .08 ? h * .085 * Math.min(1, (v - w) * 12 + .2) * Math.min(1, (1 - u) * 6) : 0); }); }
    else { const k = ease(cl(Math.min(u, 1 - u) * 5, 0, 1)); if (near) { near.k = k; near.hang = true; } G.rotation.y = TAU * 4 * ease(cl((u - .15) / .7, 0, 1)); G.rotation.z = .22 * S(u * 14) * k; for (const n of ['s1', 's2']) if (B[n]) B[n].rotation.set(.5 * k, 0, 0); P.forEach((m, i) => { const v = (u * 2.4 + i / 26) % 1, a = i * 2.4 + u * 14; put(i, S(a) * h * .4, h * (.1 + v), C(a) * h * .4, h * .026 * k * (1 - v)); }); }
  }
  /* What stands at the pet house: the present of today */
  let gift = null;
  const gifted = () => my?.pet?.s == 2 && lvOf(me) > 2 && my.pet.p !== Daily.today();

  /* ---------- The pet of the island you are on ---------- */
  let cur = null, making = '', riding = false, taps = 0, tick = 0, seat = 0, grewAt = 0, fetch0 = null, toy = null, bushes = [], echo = null; const seen = {};
  function clear() { if (!cur) return; free(cur); cur = null; }
  function free(c) { scene.remove(c.O); c.G.userData.m.material.dispose(); c.G.userData.m.skeleton?.dispose(); for (const f of [c.F, c.F2]) f.children.slice(0, 2).forEach(o => o.material.dispose()); bin(c.sh); }
  function want(r, q) { const a = q ? age(q) : 'egg', key = r + a + (q ? q.c : 0); if (cur?.key === key || making === key) return; making = key; const from = cur?.r === r ? [cur.x, cur.z, cur.a] : r === me && camp ? [camp.x, camp.z, camp.a] : null; make(r, a, q && a != 'egg' ? q.c : 0).then(G => { if (making !== key) return G.userData.m.material.dispose(); making = ''; clear(); cur = body(G, r, a, key, from); }).catch(() => { making = ''; }); }
  function body(G, r, a, key, from) { const O = new T.Group(), F = sparks(K[r][0]), F2 = sparks('', FX2[r]), d = G.userData.d.size, w = (d[3] - d[0]) * PS, n = (d[5] - d[2]) * PS, p = from || [...place(homeOf(r)).home, .1]; if (r == 7) for (const m of F2.children.slice(0, 3)) m.geometry = ring; O.add(G, F, F2); O.scale.setScalar(PS); scene.add(O); flat(O); return { r, key, a: p[2], x: p[0], z: p[1], age: a, O, G, F, F2, tw: 1, sh: blob(Math.min(w, n * .9) * 1.15, n * 1.05), go: 0, wob: 0, tr: null, big: (d[5] - d[2]) * PS / 2 }; }
  /* Pets of others that are not on the island you look at: with their rider at sea or somewhere else, or waiting there. And the pet that lives here while your own is with you */
  const extra = {}, busy = {};
  function company(dt, t, homeR) {
    const need = {}; if (pos.x < 500 && !far) { for (const p of others()) { const q = p.presence, r = q.r; if (r === cur?.r || need[r]) continue; const f = figs[p.peer], w = Array.isArray(q.pw) ? { x: num(q.pw[0]), z: num(q.pw[1]), a: num(q.pw[2]) } : null; if (q.rd === 1 && q.ab !== true && num(q.x) < 500 && f && dist(f.x, f.z, pos.x, pos.z) < 60) need[r] = { p, f }; else if (w && dist(w.x, w.z, pos.x, pos.z) < 60) need[r] = { p, w }; } if (homeR >= 0 && homeR !== cur?.r && !need[homeR] && !others().some(p => p.presence.r === homeR && (p.presence.rd === 1 || p.presence.pw))) need[homeR] = {}; }
    for (const r in extra) if (!need[r]) { free(extra[r]); delete extra[r]; }
    for (const i in need) { const r = +i, q = who(r), n = need[i]; if (!q?.s) continue; const key = r + age(q) + q.c, e = extra[r]; if (e?.key !== key && busy[r] !== key) { busy[r] = key; make(r, age(q), q.c).then(G => { delete busy[r]; if (extra[r]) free(extra[r]); extra[r] = body(G, r, age(q), key, null); }).catch(() => { delete busy[r]; }); } if (!e) continue; const c = e, x0 = c.x, z0 = c.z; if (n.f) { c.x = n.f.g.position.x; c.z = n.f.g.position.z; c.a = n.f.g.rotation.y; } else if (n.w) Object.assign(c, n.w); else { const to = stroll(homeOf(r), .34), d = dist(c.x, c.z, ...to); if (d > .02) { c.a = turnTo(c.a, Math.atan2(to[0] - c.x, to[1] - c.z), Math.min(1, dt * 8)); const m = d > 3 ? d : Math.min(d, .34 * dt); c.x += (to[0] - c.x) / d * m; c.z += (to[1] - c.z) / d * m; } } const mv = n.f ? !!n.f.go : dist(c.x, c.z, x0, z0) > dt * .06; c.go += ((mv ? 1 : 0) - c.go) * Math.min(1, dt * 8); draw(c, dt, t, !!n.f, n.f, false); if (n.p) Power.see(n.p.peer, n.p.presence, c); }
  }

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
  const top = () => new T.Vector3(cur.x, ground(cur.x, cur.z) + (cur.up || 0) + cur.G.userData.d.size[4] * PS + .12, cur.z), burst = (c, n = 14, v = .8) => { const p = top(); Arms.burst(p.x, p.y - .1, p.z, c, n, v, .09); }, love = () => { burst(['#ff6a8a', '#ffb0c4'], 12, .7); cur.wob = last; };
  function find() { my.pet = read({ pet: { s: 0 } }).pet; save(); /* shows the building spot of the pet house */ refreshBase(me); Sound.play('happy'); panel('You found an egg!', p => { p.append(el('p', 'Something wild is growing in there. Look after the egg on three different days in the game, and it will hatch. A new day starts every hour, after the night. It needs a safe place first: a pet house. You can build it right here, or at the door of your ' + Realms.HALL[me] + '.')); p.append(el('p', 'If you skip a day it only takes a little longer. Nothing can go wrong.')); }, homeless() ? [['Build a pet house', housePanel, 'go']] : [], ['plain', 'p-egg']); acts(); }
  function care() {
    if (!cur || !fresh() || last - cur.wob < .7) return; const q = my.pet, k = K[me]; cur.wob = last; taps++; burst(k[4], 18, .7); if (me == 3 || me == 6) Sound.speak(me == 3 ? 'la la la la' : 'hello little one'); else Sound.play(me == 7 ? 'magic' : 'pick', .8); if (me == 1) cur.a += TAU / 3; if (taps < 3) return acts();
    taps = 0; done(); if (q.n >= DAYS) { cur.hatch = last; toast('The egg is moving…'); } else toast(k[3] + ' ' + (DAYS - q.n) + ' more day' + (DAYS - q.n == 1 ? '' : 's') + ' to go¦It needs you again in the morning, after the next night.'); acts();
  }
  function done() { my.pet.n++; my.pet.d = Day.number(); save(); Ranks.add('pet', 10); Daily.did('pet'); }
  function hatch() { const q = my.pet; Object.assign(q, { s: 1, n: 0, w: 0, d: 0, g: 0 }); save(); burst(['#ffffff', '#ffe08a', ...K[me][4]], 34, 1.5); Sound.play('hatch'); toast('A baby ' + K[me][1] + '!¦You can ride it right away, but it is still wild. Hold on tight!'); acts(); }
  const bowl = q => Math.max(0, q.b - Net.now()), days = ms => { const h = Math.round(ms / 36e5); return h < 48 ? h + ' hour' + (h == 1 ? '' : 's') : Math.round(h / 24) + ' days'; };
  function feed() {
    const q = my.pet, big = q.s > 1 && lvOf(me) > 1, L = Food.have().sort((a, b) => isFav(me, b) - isFav(me, a)), full = big ? bowl(q) > 2 * DAY + 6e4 : q.s > 1 && q.h > MEAL / 2;
    panel(big ? 'The food bowl' : 'Feed ' + (q.k || 'the ' + K[me][1]), p => {
      p.append(el('p', big ? (bowl(q) > 0 ? 'There is food for ' + days(bowl(q)) + '. ' : 'The bowl is empty. ') + (full ? 'It is full.' : 'Every piece lasts a day, even when you do not play. Three fit in.') : full ? call(q) + ' is not hungry yet.' : 'Its favorite food is ' + K[me][6] + '. That makes it grow faster.'));
      for (const id of L) item(p, Food.nameIt(id) + (my.food[id] > 1 ? ' × ' + my.food[id] : ''), isFav(me, id) ? 'Its favorite!' : 'It eats this too', big ? 'Put in' : 'Give', () => {
        if (!(my.food[id] > 0) || !cur) return; if (--my.food[id] < 1) delete my.food[id]; q.h = MEAL; q.f = isFav(me, id) ? 1 : 0; if (big) q.b = Math.min(Net.now() + 3 * DAY, Math.max(q.b, Net.now()) + DAY); save(); Daily.did('pet'); Sound.play('eat'); love(); if (big && bowl(q) <= 2 * DAY + 6e4) return feed(); close();
        toast(big ? 'The bowl is full¦' + call(q) + ' has food for three days.' : q.f ? call(q) + ' loves it!¦It grows faster until the next meal.' : call(q) + ' is happy.');
      }, full, 1), tag(p, id);
      if (!L.length) p.append(el('p', 'You have no food. Catch a fish at your dock, or beat a critter.'));
    }, [], ['feed', big && bowl(q)]);
  }
  /* Playing: you throw a ball and it brings it back */
  function throwBall() { if (fetch0 || !cur) return; const W = place(homeOf(me)), i = fetch0n++, P = W.walk.length ? W.walk[i * 2 % W.walk.length] : W.door || W.home; if (!toy) { toy = new T.Mesh(new T.SphereGeometry(.045, 14, 10), new T.MeshStandardMaterial({ color: Kit.col('#e8483a'), roughness: .5 })); scene.add(toy); } toy.visible = true; fetch0 = { st: 'fly', t: 0, x0: pos.x, z0: pos.z, x: P[0], z: P[1] }; Sound.play('cast', .7); acts(); }
  let fetch0n = 0;
  function play(dt) {
    const f = fetch0; if (!f) return null; if (!cur || cur.r !== me || view == 'ride' || aboard || pos.x > 500) { fetch0 = null; if (toy) toy.visible = false; return null; } f.t += dt; let to = null;
    if (f.st == 'fly') { const u = Math.min(1, f.t / .8); toy.position.set(f.x0 + (f.x - f.x0) * u, ground(f.x0 + (f.x - f.x0) * u, f.z0 + (f.z - f.z0) * u) + .05 + .3 * (1 - u) + .8 * S(PI * u), f.z0 + (f.z - f.z0) * u); if (u >= 1) f.st = 'run'; to = f.t > .3 ? [f.x, f.z] : null; }
    else if (f.st == 'run') { to = [f.x, f.z]; if (dist(cur.x, cur.z, f.x, f.z) < .22 || f.t > 7) f.st = 'back'; }
    else { to = [pos.x, pos.z]; toy.position.set(cur.x + S(cur.a) * (cur.big + .03), ground(cur.x, cur.z) + cur.G.userData.d.size[4] * PS * .6, cur.z + C(cur.a) * (cur.big + .03)); if (dist(cur.x, cur.z, pos.x, pos.z) < .62 + cur.big * .5 || f.t > 15) { toy.visible = false; fetch0 = null; love(); Sound.play('happy', .8); Daily.did('pet'); acts(); } }
    return to;
  }
  function name(first) {
    const q = my.pet; if (first) { burst(['#ffd23a', '#ff6a8a', '#ffffff'], 30, 1.4); Sound.play('level'); }
    panel(first ? 'It trusts you!' : 'A new name', p => { p.append(el('p', first ? 'The ' + K[me][1] + ' is your friend now. You can ride it, on your island and over the sea. What is its name?' : 'What should it be called?')); const i = el('input'); i.id = 'petname'; i.maxLength = 12; i.value = q.k; i.placeholder = 'Name of your pet'; i.setAttribute('aria-label', 'Name of your pet'); i.autocomplete = 'off'; p.append(i); }, [['Save', () => { q.k = named($('petname').value) || q.k || K[me][1][0].toUpperCase() + K[me][1].slice(1); save(); close(); if (first) toast(q.k + ' is tame!¦You can ride it whenever you like.'); }, 'go']], 'petname'); $('panel').querySelector('.foot').lastChild.remove();
  }
  function stroke(r) { if (!cur || cur.r !== r || last - cur.wob < .8) return; love(); Sound.play('happy', .7); say({ pp: [r, Net.now()] }); if (r === me) { Daily.did('pet'); close(); } }
  function show() { if (my.pet.t < LEARN || riding || !cur || cur.tr) return; const n = Net.now(); cur.tr = last; cur.tw = 1; Sound.play('magic', .6); say({ pt: n, pw: 1 }); if (!$('panel').hidden) close(); }
  /* Tricks need room, so the pet hops out of its house first */
  function comeOut() { if (!indoors()) return; const P = place(homeOf(me)), w = P.walk.filter(w => dist(...w, pos.x, pos.z) > .85).sort((a, b) => dist(...a, pos.x, pos.z) - dist(...b, pos.x, pos.z))[0] || P.door; [cur.x, cur.z] = w; cur.a = Math.atan2(pos.x - w[0], pos.z - w[1]); burst(['#ffffff', '#ffe08a'], 10, .6); }
  function show2() { if (my.pet.u < LEARN || lvOf(me) < 3 || riding || !cur || cur.tr) return; close(); comeOut(); cur.tr = last; cur.tw = 2; Sound.play('magic', .6); say({ pt: Net.now(), pw: 2 }); }

  /* ---------- Practicing the trick: tap when the light is in the green part ---------- */
  let G1 = null; const box = $('ptrain');
  function train(two) { if (!cur || riding) return; close(); two = two === 2; comeOut(); view = 'pet'; target.on = false; for (const e of ['side', 'acts', 'goal', 'brun', 'bjump', 'beat']) $(e).hidden = true; box.hidden = false; G1 = { i: 0, hit: 0, t: 0, at: 0, stop: 0, two }; beat(); pos.a = Math.atan2(cur.x - pos.x, cur.z - pos.z); }
  const zone0 = i => (G1?.two ? [.35, .74, .22, .6, .45] : [.5, .28, .7, .38, .6])[i % 5], wide = .2, nameNow = () => G1?.two ? TRICK2[me] : K[me][5];
  function beat() { $('ptext').textContent = nameNow() + ' ' + (G1.i + 1) + ' of 5'; const z = $('pzone').style; z.left = (zone0(G1.i) - wide / 2) * 100 + '%'; z.width = wide * 100 + '%'; }
  function now() { if (!G1 || G1.stop > 0 || G1.i >= 5) return; const ok = Math.abs(G1.at - zone0(G1.i)) < wide / 2 + .015; if (ok) { G1.hit++; cur.hopT = last; burst(['#ffd23a', '#ffffff'], 8, .6); Sound.play('xp', .8); } else Sound.play('poof', .5); $('pzone').className = ok ? 'in' : 'no'; G1.stop = .6; G1.i++; }
  function trainTick(dt) { if (!G1 || Help.on) return; if (!cur) return stopTrain(); if (G1.stop > 0) { if ((G1.stop -= dt) <= 0) { $('pzone').className = ''; if (G1.i >= 5) return score(); beat(); } return; } G1.t += dt * ((G1.two ? .8 : .62) + .09 * G1.i); const u = G1.t % 2; G1.at = u < 1 ? u : 2 - u; $('pdot').style.left = G1.at * 100 + '%'; }
  function score() {
    const q = my.pet, ok = G1.hit >= 4, two = G1.two, f = two ? 'u' : 't', nm = nameNow().toLowerCase(); stopTrain(); if (!ok) return toast('So close! ' + call(q) + ' needs 4 good ones out of 5'); q[f] = Math.min(LEARN, q[f] + 1); save(); Daily.did('pet'); Ranks.add('pet', 10); cur.tr = last; cur.tw = two ? 2 : 1; say({ pt: Net.now(), pw: cur.tw });
    const n = LEARN - q[f]; Sound.play(n ? 'happy' : 'level'); toast(n ? 'Well done! ' + n + ' more time' + (n == 1 ? '' : 's') + ' and ' + call(q) + ' knows it by heart.' : call(q) + ' knows the ' + nm + ' now! Show it to everyone.');
  }
  function stopTrain() { if (!G1) return; G1 = null; box.hidden = true; view = 'play'; $('side').hidden = $('acts').hidden = false; acts(); }
  $('pnow').addEventListener('pointerdown', e => { e.preventDefault(); now(); }); $('pstop').onclick = stopTrain; Help.set('pet', () => ({ t: nameNow(), k: [thumbs ? ['Now!', 'Tap when the light is in the green part'] : ['Space', 'Press when the light is in the green part']], p: [call(my.pet) + ' needs 4 good ones out of 5.'] })); addEventListener('keydown', e => { if (view == 'pet' && !e.repeat && [' ', 'e', 'Enter'].includes(e.key)) { e.preventDefault(); now(); } });

  /* ---------- Its panel ---------- */
  const hm = s => { const m = Math.max(1, Math.round(s / 60)); return m <= 90 ? m + ' minutes' : Math.round(m / 60) + ' hours'; };
  const dot = (r, c) => { const f = data?.files.find(f => f.id == K[r][0])?.list.find(q => q.id == 'grown'), t = tint(r, c), g = s => t[s] || f?.pal[f.slots.indexOf(s)], M = K[r][0] == 'snail' ? ['Shell', 'Shell2'] : ['Main', { griffin: 'Feather', dragon: 'Mane', toucan: 'Wing', scorpion: 'Plate', mammoth: 'Fur', parrot: 'Gold', rhino: 'Lava', manta: 'Swirl', seahorse: 'Fin' }[K[r][0]]]; const a = g(M[0]) || '#888', b = g(M[1]) || a; return `linear-gradient(135deg,${a} 50%,${b} 50%)`; };
  function open0() {
    const q = my.pet; if (!q || q.s < 2) return; if (!data) load().then(() => { if (data && Menus.on == 'pet') open0(); }); const by = !!cur && cur.r === me && pos.x < 500 && !aboard && dist(cur.x, cur.z, pos.x, pos.z) < 2.4, two = lvOf(me) > 2, a = age(q), left = q.g < TEEN ? TEEN - q.g : GROWN - q.g;
    panel('Your pet', p => {
      if (lvOf(me)) item(p, Homes.name(me, 'pet') + ', level ' + lvOf(me), does(lvOf(me)), 'House', housePanel); else item(p, 'It has no house yet', 'Build one next to your ' + Realms.HALL[me] + '.'); tag(p, 'house'); item(p, q.k || 'Your ' + K[me][1], AGE[a] + (a == 'grown' ? '.' : '. ' + (a == 'baby' ? 'A teen' : 'Full grown') + ' after about ' + hm(left / (q.f && q.h > 0 ? 1.5 : 1)) + ' of play.'), 'Rename', () => name()); tag(p, 'name'); item(p, hungry(q) ? 'Hungry' : 'Not hungry', bowl(q) > 0 && lvOf(me) > 1 ? 'There is food in its bowl for ' + days(bowl(q)) + '.' : hungry(q) ? 'It is a bit slower until it eats. Its favorite food is ' + K[me][6] + '.' : 'It gets hungry in ' + hm(q.h) + ' of play.' + (q.f && a != 'grown' ? ' It grows faster now.' : ''), by ? lvOf(me) > 1 ? 'Food bowl' : 'Feed' : '', feed, lvOf(me) < 2 && q.h > MEAL / 2, 1); tag(p, 'eat');
      if (by) { item(p, 'Trick: ' + K[me][5], a == 'baby' ? 'It can learn this when it is a teen.' : q.t < LEARN ? 'Practice it together. ' + q.t + ' of ' + LEARN + ' done.' : me == 6 ? 'It knows this trick. It also repeats what you say close to it.' : 'It knows this trick.', a == 'baby' ? '' : q.t < LEARN ? 'Practice' : 'Do it', q.t < LEARN ? () => train() : show, false, 1); if (two && a != 'baby') item(p, 'Second trick: ' + TRICK2[me], q.t < LEARN ? 'It has to know its first trick first.' : q.u < LEARN ? 'Practice it together. ' + q.u + ' of ' + LEARN + ' done.' : 'It knows this trick too.', q.t < LEARN ? '' : q.u < LEARN ? 'Practice' : 'Do it', q.u < LEARN ? () => train(2) : show2, false, 1); item(p, 'Throw a ball', 'It brings the ball back.', 'Play', () => { close(); throwBall(); }); item(p, 'Pet it', 'Just because.', 'Pet', () => stroke(me)); }
      const row = el('div', '', 'pick'), L = el('div', '', 'opts'); row.append(el('h3', 'Color'), L); for (let c = 0; c < 5; c++) { const b = el('button', '', 'sw'), n = c ? data?.colors[K[me][0]][c - 1][0] : 'First color'; b.style.background = data ? dot(me, c) : '#888'; b.setAttribute('aria-label', n); b.setAttribute('aria-pressed', q.c == c); b.onclick = () => { q.c = c; save(); open0(); }; L.append(b); } p.append(row); if (!by) p.append(el('p', 'It lives on your island. Walk up to it to feed it, play with it or ride it.'));
    }, [], ['pet', { by, bowl: lvOf(me) > 1 ? bowl(q) : 0, MEAL, TEEN, GROWN }]);
  }

  /* ---------- Its house ---------- */
  const DOES = ['Your pet sleeps here.', 'Has a bowl that holds food for three days, even when you do not play.', 'Your pet brings you a present every day (# +1), and can learn a second trick.'], does = l => DOES[l - 1].replace('#', RES[2]);
  const buy = l => { const c = BUILD.pet.c[l - 1]; if (!can(c)) return; pay(c); my.plots[PET] = { t: 'pet', l }; Ranks.built(); save(); refreshBase(me); if (cur?.r === me) { [cur.x, cur.z] = place(homeOf(me)).home; cur.a = 0; } close(); if (l == 1) toast(my.pet.s ? 'A home for ' + (my.pet.k || 'your ' + K[me][1]) + '!' : 'Your egg is safe¦Look after it in its new house.'); };
  function housePanel() {
    const l = lvOf(me), top = my.plots[0]?.l || 0, nm = Homes.name(me, 'pet'), q = my.pet; if (!q) return; if (!l) return panel('Build', p => { const c = BUILD.pet.c[0]; item(p, nm, 'A house for your ' + (q.s ? K[me][1] : 'egg') + '. Costs ' + costTxt(c) + '.', 'Build', () => buy(1), !can(c), 1); tag(p, 'pet'); if (!can(c)) p.append(el('p', 'You need ' + c.map((n, i) => n > my.res[i] ? (n - my.res[i]) + ' more ' + RES[i].toLowerCase() : '').filter(Boolean).join(', ') + '.' + (c[2] > my.res[2] ? ' Critters on your island give ' + RES[2].toLowerCase() + '.' : ''))); if (my.plots[0]) item(p, Realms.HALL[me], 'Level ' + top + '.', top < 3 ? 'Upgrade' : 'Details', () => plotPanel(0), false, 1), tag(p, 'hall'); }, [], ['build', PET]);
    panel(nm + ', level ' + l, p => {
      p.append(el('p', DOES.slice(0, l).map((_, i) => does(i + 1)).join(' '))); if (l > 1 && q.s == 2) item(p, 'Food bowl', bowl(q) > 0 ? 'Food for ' + days(bowl(q)) + '.' : 'Empty.', 'Fill', feed, false, 1), tag(p, 'bowl'); if (l > 2 && q.s == 2) item(p, 'Present of today', gifted() ? 'It is waiting for you: ' + RES[2] + ' +1.' : 'You took it. The next one comes tomorrow.', gifted() ? 'Take it' : '', unwrap), tag(p, 'present'); if (q.s == 2) item(p, q.k, 'Feed it, play with it, practice tricks and change its color.', 'Look', open0), tag(p, 'pet');
      if (l < 3) { const c = BUILD.pet.c[l]; if (l >= top) item(p, 'Level ' + (l + 1), does(l + 1) + ' Upgrade your ' + Realms.HALL[me] + ' to level ' + (l + 1) + ' first.'); else item(p, 'Upgrade to level ' + (l + 1), does(l + 1) + ' Costs ' + costTxt(c) + '.', 'Upgrade', () => buy(l + 1), !can(c), 1); tag(p, 'up'); }
    }, [], ['pethouse', q.s == 2 && l > 1 ? bowl(q) : 0]);
  }
  function unwrap() { if (!gifted()) return; const q = my.pet; q.p = Daily.today(); my.res[2]++; save(); if (!$('panel').hidden) close(); Sound.play('chest'); if (cur?.r === me) love(); toast(call(q) + ' brought you a present: ' + RES[2] + ' +1¦The next one comes tomorrow.'); acts(); }
  /* There is an egg or a pet, but no house for it yet */
  const homeless = () => !!my?.pet && !lvOf(me);
  /* The buttons next to the pet house */
  function house(r) {
    const l = lvOf(r), q = who(r), b = buttons(r); if (r !== me) return l ? b || { h: Homes.name(r, 'pet') + ' of ' + nameOf(r) } : null; if (!q) return null; if (!l) return b?.t && q.s ? { ...b, t2: 'Build a pet house', a2: housePanel } : { h: 'A good place for a pet house', t: 'Build a pet house', a: housePanel };
    if (gifted()) return { h: call(q) + ' has a present for you', t: 'Take the present', a: unwrap, t2: 'Pet house', a2: housePanel }; if (riding) return buck ? null : { t: 'Pet house', a: housePanel }; const nm = Homes.name(me, 'pet') + ', level ' + l; return b?.t ? { ...b, h: b.h || nm, t2: q.s == 1 ? 'Pet house' : b.t2 || 'Pet house', a2: q.s == 1 ? housePanel : b.a2 || housePanel } : { h: b?.h || nm, t: 'Pet house', a: housePanel };
  }

  /* ---------- Riding ---------- */
  function mount() { if (riding || !cur || cur.r !== me || !my.pet.s || cur.age == 'egg' || aboard || rest || pos.x > 500 || fetch0 || last - threw < 1) return; riding = true; buck = my.pet.s < 2 ? { t: 0, a: pos.a, n: 0, next: 1, dir: 0, bal: 0, stuck: 0 } : null; if (indoors()) [cur.x, cur.z] = den(homeOf(me)).door; if (camp) setCamp(null); pos.x = cur.x; pos.z = cur.z; hop.y = ground(pos.x, pos.z); shore = nearLand(pos.x, pos.z).l; pos.a = cur.a; if (buck) buck.a = cur.a; target.on = false; if (Emote.on) Emote.stop(); say({ rd: 1 }); Sound.play('happy', .7); if (buck) { if (!rides && !my.pet.n) toast(call(my.pet) + ' is wild!¦' + (thumbs ? 'Slide your left thumb' : 'Use A and D') + ' to lean against its kicks and stay on.'); } else if (!(my.met & 536870912)) { my.met |= 536870912; save(); toast('Off you go!¦Ride into the water and ' + call(my.pet) + ' swims, also to other islands. Its special attack is ' + Power.NAME[me] + '.'); } acts(); }
  function off() { if (!riding) return; riding = false; endRings(); buck = null; shore = null; say({ rd: null }); if (pos.x < 500 && !aboard && cur) { const l = nearLand(pos.x, pos.z).l; if (!wetAt(pos.x, pos.z) && !(l.kind == 'home' && l.i === me)) setCamp({ x: pos.x, z: pos.z, a: pos.a }); cur.back = last; settleDown(); acts(); } }
  const speed = () => SPEED[cur?.age] * (hungry(my.pet) ? .75 : 1) || 1;
  /* Step 1, a wild pet: it goes its own way and leans only a little to where you steer. Its kicks push you to one side, and you lean to the other. The kicks come in the same order for everybody, so there is no luck in it.
     Every second gives a point of trust. It stays on its own island and out of the water. After CALM seconds it is tired and lets you down */
  const CALM = 20, KICKS = [1, 1, -1, 1, -1, -1, 1, -1, 1, 1, -1, -1], hud = $('ptame'); let buck = null, course = null, rides = 0, threw = -9, fling = null;
  const lean = () => cl((keys.d || keys.arrowright ? 1 : 0) - (keys.a || keys.arrowleft ? 1 : 0) + stick.x, -1, 1);
  function will(dx, dz, push, dt) {
    const b = buck, q = my.pet; if (q.n) { /* step 2: it listens, only a bit slow and dreamy */ if (push > .08) b.a = turnTo(b.a, Math.atan2(dx, dz), Math.min(1, dt * 4.5)) + S(b.t * 2.1) * .5 * dt; return [S(b.a) * push, C(b.a) * push, push]; }
    if (push > .08) b.a = turnTo(b.a, Math.atan2(dx, dz), Math.min(1, dt * (.5 + 1.5 * q.w / 100))); return [S(b.a), C(b.a), 1];
  }
  const show0 = (txt, at, zone) => { if (hud.hidden) hud.hidden = false; const p = hud.firstChild; if (p.textContent !== txt) p.textContent = txt; const [z, d] = hud.lastChild.children; z.style.width = zone * 100 + '%'; z.style.left = at == null ? 0 : (1 - zone) * 50 + '%'; d.hidden = at == null; if (at != null) d.style.left = 50 + at * 50 + '%'; };
  function wildTick(dt) {
    if (fling) { fling.t += dt; const x = pos.x + fling.x * dt * 2.6, z = pos.z + fling.z * dt * 2.6; if (canStand(x, z)) { pos.x = x; pos.z = z; } if (fling.t > .45 || !hop.on || aboard || riding) fling = null; }
    if (!buck || view != 'play') { if (!hud.hidden) hud.hidden = true; return; } const b = buck, q = my.pet; b.t += dt; if (q.n) return course ? courseTick(dt) : void (hud.hidden = true);
    const hard = Math.min(1, b.t / CALM); b.a += (S(b.t * 2.3 + rides * 1.7) * 2.4 + S(b.t * .9 + rides) * 1.1) * (1 - .6 * q.w / 100) * dt; b.stuck = pos.moving ? 0 : b.stuck + dt; if (b.stuck > .12) b.a += dt * 7;
    if (b.t > b.next) { b.n++; b.dir = KICKS[(b.n + rides * 5) % KICKS.length]; b.next = b.t + 1.35 - .45 * hard; if (!hop.on) { hop.on = true; hop.from = hop.y; hop.v = leap(pos.x, true) * (.42 + .2 * hard); say({ j: ++jumps % 1000 }); puff0(); } }
    b.bal += (b.dir * (.55 + .6 * hard) * (1 - .3 * q.w / 100) + lean() * 1.45 + b.bal * .35) * dt; show0(b.t < 1 ? 'Hold on!' : 'Trust ' + Math.min(100, Math.floor(q.w + b.t)) + ' ' + (b.dir > 0 ? '◀' : b.dir < 0 ? '▶' : ''), cl(b.bal, -1, 1), .7);
    const full = q.w + b.t >= 100; if (full || b.t >= CALM) return landed(full ? 2 : 1); if (Math.abs(b.bal) >= 1) landed(0);
  }
  /* The end of a ride: 0 thrown off, 1 it is tired, 2 it trusts you */
  function landed(how) {
    const q = my.pet, w = Math.min(100, q.w + Math.floor(buck.t)), won = w - q.w; q.w = w; if (how == 2) { q.w = 100; q.n = 1; } if (won > 4) Daily.did('pet'); if (!how) return throwOff(won); off(); rides++; threw = last; save(); love(); Sound.play(how == 2 ? 'level' : 'happy');
    if (how == 2) Ranks.add('pet', 10); toast(how == 2 ? 'The ' + K[me][1] + ' trusts you now!¦It has stopped kicking. One more thing: ride the ring course with it.' : 'You stayed on until it was tired! Trust: ' + w + ' of 100.'); acts();
  }

  /* Step 2, the ring course: rings on the own island, the last but one in the water, and the last one where the pet lives. The same rings every time */
  let rings0 = null; const RT = new T.TorusGeometry(.52, .05, 10, 36), ringMat = [['#ffd23a', 1.6, 1], ['#cfeaf2', .5, .4]].map(([c, e, o]) => new T.MeshStandardMaterial({ color: Kit.col(c), emissive: Kit.col(c), emissiveIntensity: e * .5, transparent: o < 1, opacity: o }));
  function ringSpots() {
    const l = homeOf(me), P = place(l), start = P.door || P.home, r = rng(l.id * 131 + 9), A = [], out = []; for (let k = 0; k < 1500 && A.length < 90; k++) { const a = r() * TAU, d = l.R0 * (.2 + .65 * Math.sqrt(r())), x = C(a) * d, z = S(a) * d; if (!open(l, x, z, .35)) continue; const w = toWorld(l, x, z); if (Paths.reach(l, w[0], w[1], ...start)) A.push(w); }
    let at = start; while (out.length < 6) { let best = null, bs = 1e9; for (const w of A) { const d = dist(...w, ...at), m = Math.min(9, ...out.map(o => dist(...o, ...w)), dist(...w, ...start)); if (m < 2.6) continue; const s = Math.abs(d - 5); if (s < bs) { bs = s; best = w; } } if (!best) break; out.push(best); at = best; }
    let wet = null, wd = 1e9; for (let a = 0; a < TAU; a += TAU / 48) for (let d = 1; d < 14; d += .4) { const x = at[0] + S(a) * d, z = at[1] + C(a) * d; if (l.solid.some(s => dist(s[0], s[1], x, z) < s[2] + .3)) break; if (wetAt(x, z)) { if (d < wd && dist(x, z, boat.x, boat.z) > 4) { wd = d; wet = [x + S(a) * 1.3, z + C(a) * 1.3]; } break; } } if (wet && wetAt(...wet)) out.push(wet); out.push(start); return out;
  }
  function startRings() { if (course || riding) return; mount(); if (!riding) return; const S0 = ringSpots(); let way = 0, at = [cur.x, cur.z]; const L = S0.map(([x, z], i) => { const m = new T.Mesh(RT, ringMat[1]); way += dist(x, z, ...at); m.position.set(x, Math.max(0, ground(x, z)) + .5, z); m.rotation.y = Math.atan2(x - at[0], z - at[1]); at = [x, z]; m.visible = false; scene.add(m); return { x, z, m }; }); course = { L, i: 0, t: 0, of: Math.round(12 + way / 3.1 * 1.7) }; toast('Go!¦Ride through the rings before the time is up. The bright one is next.'); }
  function endRings() { if (!course) return; for (const q of course.L) scene.remove(q.m); course = null; hud.hidden = true; }
  function courseTick(dt) {
    const c = course, q = c.L[c.i]; c.t += dt; c.L.forEach((o, i) => { o.m.visible = i >= c.i && i < c.i + 3; o.m.material = ringMat[i == c.i ? 0 : 1]; o.m.scale.setScalar(i == c.i ? 1 + .06 * S(last * 6) : .8); }); const left = Math.max(0, c.of - c.t), turn = Math.atan2(q.x - pos.x, q.z - pos.z) - eye.yaw - PI, i8 = ((Math.round(-turn / (PI / 4)) % 8) + 8) % 8;
    show0('Ring ' + (c.i + 1) + ' of ' + c.L.length + ' ' + '↑↗→↘↓↙←↖'[i8] + ' ' + Math.ceil(left) + ' s', null, left / c.of);
    if (dist(q.x, q.z, pos.x, pos.z) < .75) { Sound.play('xp'); Arms.burst(q.x, q.m.position.y, q.z, ['#ffd23a', '#ffffff'], 18, 1.2, .09); q.m.visible = false; if (++c.i >= c.L.length) return tame(); return; }
    if (left <= 0) { const n = c.i, all = c.L.length; endRings(); Sound.play('poof'); toast('Time is up after ' + n + ' of ' + all + ' rings¦Get off and start again, you know the way now.'); }
  }
  function tame() { const q = my.pet; endRings(); off(); Object.assign(q, { s: 2, n: 0, w: 0, h: MEAL }); save(); Ranks.add('pet', 10); Daily.did('pet'); love(); name(true); acts(); }
  const puff0 = () => Arms.burst(cur.x, ground(cur.x, cur.z) + .05, cur.z, ['#e8dcc0', '#cbb994'], 8, .9, .08);
  function throwOff(won) {
    const a = pos.a, s1 = Math.sign(buck.bal) || 1, side = [-PI / 2 * s1, -PI * .75 * s1, PI, PI / 2 * s1, 0].map(d => [S(a + d), C(a + d)]).find(d => canStand(pos.x + d[0] * .8, pos.z + d[1] * .8)) || [0, 0]; off(); rides++; threw = last; pos.moving = false; fling = { t: 0, x: side[0], z: side[1] }; hop.on = true; hop.up = false; hop.from = hop.y; hop.v = leap(pos.x, false) * 1.1; say({ j: ++jumps % 1000 });
    save(); puff0(); Sound.play('poof', .9); toast('Thrown off! ' + (won ? 'Trust +' + won + ', now ' + my.pet.w + ' of 100.' : '') + '¦Lean to the other side when it kicks. Climb back on to try again.'); acts();
  }

  /* The buttons when you stand close to a pet, for the player of that realm and for visitors */
  function buttons(r) {
    if (aboard || pos.x > 500 || !cur || cur.r !== r) return null; const D = dist(cur.x, cur.z, pos.x, pos.z), q = who(r); if (r !== me) return q && q.s > 1 && D < reach() ? { h: 'The pet of ' + nameOf(r), t: 'Pet ' + (q.k || 'the ' + K[r][1]), a: () => stroke(r) } : null; if (riding) return null;
    if (!q) return waits() && D < NEAR ? { h: 'Something lies in the grass here', t: 'Take a closer look', a: find } : null; if (D > reach()) return null;
    if (!q.s && !lvOf(me)) return { h: '¦Your egg needs a safe place. The house stands next to your ' + Realms.HALL[me] + '.', t: 'Build a pet house', a: housePanel }; if (cur.hatch) return { h: 'Something is happening!' }; if (!q.s && !fresh()) return { h: 'The egg is fine for today¦Come back in the morning, after the next night.' }; if (!q.s) return { h: 'Day ' + (q.n + 1) + ' of ' + DAYS + ', ' + taps + ' of 3 done', t: K[me][2], a: care };
    if (q.s == 1) return q.n ? { h: 'It trusts you. Show it the rings to make it tame', t: 'Start the rings', a: startRings, t2: 'Ride it', a2: mount } : { h: 'It is wild. Trust: ' + q.w + ' of 100', t: 'Ride it', a: mount }; return fetch0 ? { h: 'Wait for the ball' } : { h: hungry(q) ? call(q) + ' is hungry' : '', t: 'Ride ' + q.k, a: mount, t2: 'Look after it', a2: open0 };
  }

  /* ---------- Every frame ---------- */
  function frame(dt, t) {
    if (!my || view == 'start') return; if (box.hidden === false && !G1) box.hidden = true; const q = my.pet;
    if (q?.s && !document.hidden) { const a = age(q); q.h = lvOf(me) > 1 && bowl(q) > 0 ? MEAL : Math.max(0, q.h - dt * (q.s > 1)); if (q.g < GROWN) q.g = Math.min(GROWN, q.g + dt * (q.f && q.h > 0 ? 1.5 : 1)); if (age(q) != a) { save(); Sound.play('level'); toast(call(q) + (q.g < GROWN ? ' is a teen now!¦It is faster, and it can learn a trick.' : ' is full grown!')); if (cur?.r === me) burst(['#ffd23a', '#ffffff'], 26, 1.3); } if (t - grewAt > 60) { grewAt = t; save(); } }
    if (riding && (aboard || pos.x > 500 || Lift.on || rest)) off(); if (camp && (aboard || pos.x < 500 && dist(camp.x, camp.z, pos.x, pos.z) > 45)) setCamp(null); lands();
    const n = pos.x < 500 && (!far || riding) && !Lift.on ? nearLand(pos.x, pos.z) : null, homeR = n?.l.kind == 'home' && n.d < (aboard ? 4 : 12) ? n.l.i : -1, r = n && (riding || camp) ? me : homeR; company(dt, t, homeR); if (homeR < 0 && bushes.length) { bushes.forEach(b => scene.remove(b.g)); bushes = []; bushes.r = -1; } if (r < 0) { if (cur) clear(); seat = 0; making = ''; return; }
    if (homeR >= 0 && bushes.r !== homeR) { grow(homeR); bushes.r = homeR; } const own = r === me, L0 = homeOf(r); for (const b of bushes) b.g.visible = ripe(b); const p0 = who(r); if (!p0 && !(own && waits())) { clear(); making = ''; return; } want(r, p0); if (!cur || cur.r !== r) return;
    const c = cur, D = dist(c.x, c.z, pos.x, pos.z), pr = own ? null : others().find(o => o.presence.r === r), prs = pr?.presence, up = own ? riding : prs?.rd === 1 && prs.ab !== true && num(prs.x) < 500, rider = own ? figs.me : figs[pr?.peer]; let to = null, v = .34, x0 = c.x, z0 = c.z;
    if (own) wildTick(dt); if (!cur) return; const f = own ? play(dt) : null; trainTick(dt);
    const dn = den(L0), into = dn && dist(c.x, c.z, ...dn.home) < .9 && c.z < dn.door[1] - .2; if (!own || !gifted()) { if (gift) { scene.remove(gift); gift = null; } } else if (dn) { if (!gift) { const id = 'good-' + ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'][me], i = Homes.shared()[id], m = Homes.thing(id); m.position.set(-i.o[0], -i.o[1], -i.o[2]); gift = new T.Group(); gift.add(m); gift.scale.setScalar(.24 / i.w); scene.add(gift); } const gx = dn.door[0] + .5, gz = dn.door[1] - .05; gift.position.set(gx, ground(gx, gz) + .1 + .03 * S(t * 2), gz); gift.rotation.y = t * .8; }
    if (c.age == 'egg') { [c.x, c.z] = dn ? dn.home : spots(L0).home; c.a = dn ? 0 : c.a; }
    else if (up && rider) { c.x = rider.g.position.x; c.z = rider.g.position.z; c.a = own ? pos.a : rider.g.rotation.y; }
    else if (own && camp) { if (D < 3) c.a = turnTo(c.a, Math.atan2(pos.x - c.x, pos.z - c.z), Math.min(1, dt * 4)); }
    else if (!own && Array.isArray(prs?.pw)) { c.x = num(prs.pw[0]); c.z = num(prs.pw[1]); c.a = num(prs.pw[2]); }
    else { if (f) { to = f; v = 1.7; } else if (c.tr || view == 'pet' || D < reach() && !aboard && Math.abs(hop.y - ground(pos.x, pos.z)) < 1) { if (!c.tr) c.a = turnTo(c.a, Math.atan2(pos.x - c.x, pos.z - c.z), Math.min(1, dt * 4)); } else { to = stroll(L0, v); if (dist(c.x, c.z, ...to) > .5) v = 1; } if (to && into && dist(...to, ...dn.home) > .9) to = dn.door;
      if (to) { const d = dist(c.x, c.z, ...to); if (d > .02) { const m = Math.min(d, v * dt); c.x += (to[0] - c.x) / d * m; c.z += (to[1] - c.z) / d * m; c.a = turnTo(c.a, Math.atan2(to[0] - x0, to[1] - z0), Math.min(1, dt * 8)); } } }
    const mv = up ? own ? pos.moving : !!rider?.go : dist(c.x, c.z, x0, z0) > dt * .06; c.go += ((mv ? 1 : 0) - c.go) * Math.min(1, dt * 8); draw(c, dt, t, up, rider, own); if (pr) Power.see(pr.peer, prs, c);
    if (up && c.go > .5 && wetAt(c.x, c.z) && (c.drip = (c.drip || 0) - dt) < 0) { c.drip = .09; Arms.burst(c.x - S(c.a) * c.big, .04, c.z - C(c.a) * c.big, ['#ffffff', '#cdeef6'], 3, .8, .09); }
    if (own && c.hatch && t - c.hatch > 2) { c.hatch = 0; hatch(); } if (!own) { const k = num(prs?.pt), o = seen['t' + r]; if (o != null && k && k !== o && Math.abs(Net.now() - k) < 4000) { c.tr = t; c.tw = prs.pw === 2 ? 2 : 1; } seen['t' + r] = k; } for (const o of others()) { const a = o.presence.pp; if (!Array.isArray(a)) continue; const k = 'p' + o.peer, was = seen[k]; seen[k] = num(a[1]); if (was === num(a[1]) || a[0] !== r || Math.abs(Net.now() - num(a[1])) > 4000) continue; love(); if (own) toast(nameOf(o.presence.r) + ' is petting ' + call(my.pet) + '.'); }
    if (view != 'play' && view != 'pet') return; const y = ground(c.x, c.z) + (c.up || 0) + c.G.userData.d.size[4] * PS + .1; if (!up && D < 6 && !far) { const txt = !p0 ? 'What is this?' : !p0.s ? 'Egg' : p0.k || K[r][1][0].toUpperCase() + K[r][1].slice(1); label('pet', txt + (own && p0 && hungry(p0) ? ' (hungry)' : ''), c.x, y, c.z, 'gold'); }
    if (echo && t > echo.t) { if (t < echo.t + 4) label('petsay', echo.m, c.x, y + .12, c.z, 'say'); else echo = null; } const b = own && bush(); if (b) label('petfood', WILDF[b.id][0], b.x, ground(b.x, b.z) + .4, b.z, '');
  }
  const w0 = new T.Vector3(), near = {};
  function draw(c, dt, t, up, rider, own) {
    const { O, G } = c, u = G.userData, B = u.K, id = K[c.r][0], dn = den(homeOf(c.r)), gd = floor(c.x, c.z, c.r), g = gd + (c.up = up || !dn ? 0 : dn.up * (1 - ease(cl((dist(c.x, c.z, ...dn.home) - .1) / .8, 0, 1)))); let y = up && own ? hop.y : up && rider ? rider.g.position.y : g; G.position.set(0, 0, 0); G.rotation.set(0, 0, 0); if (B.head) B.head.scale.setScalar(1); c.F.children.forEach(m => m.visible = false); c.F2.children.forEach(m => m.visible = false); near.k = 0; near.hang = false; const wob = t - c.wob < .7 ? S((t - c.wob) / .7 * PI) : 0;
    if (c.age == 'egg') { const k = (t % 3.2) / 1.3, q = k < 1 ? S(k * PI) * S(k * TAU * 3) : 0, h = c.hatch ? S(t * 38) * Math.min(1, (t - c.hatch) / 1.5) : 0; B.body.rotation.set(.05 * q + .1 * h, 0, .06 * q + .2 * h + .22 * wob * S(t * 16)); }
    else { G.position.y = Critters.pose(G, u.gait, t + c.r, c.go) + (B.wl && up && hop.on ? .02 : 0); if (u.gait == 'swim' || u.gait == 'float') for (const [n, s] of [['bl', 1], ['br', -1]]) if (B[n]) B[n].rotation.z = s * .22 * S(t * 2.4 * (1 + c.go) + 1); if (wob) { G.rotation.z = .1 * wob * S(t * 14); if (B.head) B.head.rotation.z = .25 * wob * S(t * 9); } if (c.hopT && t - c.hopT < .4) G.position.y += .22 * S((t - c.hopT) / .4 * PI); if (c.tr) { const k = (t - c.tr) / (c.tw == 2 ? 4 : LONG[id] || 2.6); if (k >= 1 || up) c.tr = null; else if (c.tw == 2) trick2(G, c.r, k, c.F2, near); else trick(G, id, k, c.F); } }
    /* A wild pet kicks while somebody sits on it */ if (up && c.age != 'egg' && who(c.r)?.s == 1 && !who(c.r).n) { G.rotation.x += .3 * S(t * 9.5); G.rotation.z += .13 * S(t * 6.1); if (B.head) B.head.rotation.x += .3 * S(t * 9.5 + 1); }
    Power.pose(c, B); O.position.set(c.x, y, c.z); O.rotation.y = c.a; c.sh.position.set(c.x, (up && own && hop.on ? g : y) + .013, c.z); c.sh.rotation.y = c.a; c.sh.visible = G.position.y > -.3 * u.d.size[4] && !wetAt(c.x, c.z);
    /* Two of the second tricks need the player: the mammoth lifts them up, the seahorse hangs from their arm */
    if (near.k > 0 && rider && !up) { const p = rider.g.position; if (near.hang) { const a = rider.g.rotation.y, x = p.x + C(a) * .17, z = p.z - S(a) * .17; O.position.x += (x - O.position.x) * near.k; O.position.z += (z - O.position.z) * near.k; O.position.y += (p.y + .02 - O.position.y) * near.k; rider.g.userData.A[0].rotation.set(0, 0, 1.35 * near.k); rider.rode = near.k > .05; } else { const x = c.x + (S(c.a) * near.z + C(c.a) * near.x) * PS, z = c.z + (C(c.a) * near.z - S(c.a) * near.x) * PS, k = near.k; p.x += (x - p.x) * k; p.z += (z - p.z) * k; p.y += near.y * PS; for (const [i, s] of [[0, 1], [1, -1]]) rider.g.userData.A[i].rotation.set(0, 0, s * 2.2 * k); rider.rode = k > .05; } if (rider.rode) return; }
    if (!up || !rider) { if (own) seat += (0 - seat) * Math.min(1, dt * 10); if (rider?.rode) { rider.rode = false; const L = rider.g.userData.L, A = rider.g.userData.A; for (const q of [...L, ...A]) q.rotation.z = 0; } return; }
    /* The rider sits on the back and moves with it */
    O.updateMatrixWorld(true); const at = u.d.bones.find(q => q[0] == 'body'); w0.set(-at[2], u.d.seat[0] - at[3], u.d.seat[1] - at[4]); B.body.localToWorld(w0); w0.y /= scene.scale.y; const down = .215 * .6 * CH, U = rider.g.userData; rider.g.position.set(w0.x, w0.y - down, w0.z); rider.rode = true; if (own) seat += (w0.y - y - seat) * Math.min(1, dt * 10); U.L[0].rotation.x = U.L[1].rotation.x = -.95; U.L[0].rotation.z = -.72; U.L[1].rotation.z = .72; U.A[0].rotation.x = U.A[1].rotation.x = -.85; if (rider.s) rider.s.visible = false; const lb = labels[own ? 'me' : Object.keys(figs).find(k => figs[k] === rider)]; if (lb && !own) lb.y += w0.y - y;
  }
  /* The parrot repeats what is said close to it, once it knows its trick */
  function hears(t) { const q = cur && who(cur.r); if (!q || K[cur.r][0] != 'parrot' || q.t < LEARN || dist(cur.x, cur.z, pos.x, pos.z) > 6) return; echo = { t: last + 2.2, m: t }; cur.tr = null; setTimeout(() => { if (echo && cur) { cur.tr = last; Sound.speak(t + '!', .8); } }, 2200); }
  /* Something for the guide to say when it needs you, only while you are at home */
  function goal() { if (course && riding) return ['Ride through the ring', [course.L[course.i].x, course.L[course.i].z]]; if (!my || aboard || pos.x > 500 || riding || nearLand(pos.x, pos.z).l !== homeOf(me)) return null; const P = place(homeOf(me)).home; if (waits()) return ['Look near your dock¦Something lies in the grass there.', P]; const q = my.pet; if (q?.s == 1 && cur && !cur.hatch) return [q.n ? 'Start the ring course¦It trusts you. The course makes your ' + K[me][1] + ' tame.' : 'Ride your wild ' + K[me][1] + '¦Lean against its kicks to stay on.', [cur.x, cur.z]]; if (!q || !fresh() || cur?.hatch || !q.s && !lvOf(me)) return null; return ['Look after your egg¦It needs you today.', P]; }
  return { golden, get wild() { return !!buck; }, get kicks() { return !!buck && !my.pet.n; }, will, floor, roam, leapUp, splash, seaActs, away, hatchNow, DRIFT: 1.35, get wet() { return riding && wetAt(pos.x, pos.z); }, get camp() { return camp; }, extra, read, frame, buttons, house, housePanel, homeless, place, den, show2, TRICK2, bush, pickFood, open: open0, mount, off, speed, hears, goal, waits, heals, foodName, spots, K, get riding() { return riding; }, get lift() { return riding ? seat : 0; }, get glides() { return riding && ['griffin', 'toucan', 'parrot', 'manta'].includes(K[me][0]) && cur?.age != 'baby' && !Power.dive; }, get cur() { return cur; }, get course() { return course; }, get G1() { return G1; }, get data() { return data; }, now, make, trick, sparks, hungry, ageOf: age, plant };
})();
