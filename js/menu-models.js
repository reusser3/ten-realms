/* The 3D models in the menus (js/menus.js). Every element with data-m, the name of a model, gets that model, drawn on one canvas over the menu. It swings slowly, and dragging turns it around.
   An <img data-p> gets a small still picture of the same model, made once. All shapes are the ones of the game itself. Names, with @r behind them for another realm than your own:
     b-yard-2 a building and its level   mon the monument   c-<costume> your character in it   you:<look> a character   f-<id> a critter or fish   w-<id> a weapon   s-<id> a ship
     t-p12 a plant, t-bench a piece of furniture   m-<game> the henchman of a mini game   x-bread, x-rod1 and the like small things made here   p-pet:<color> your pet, p-egg its egg
     e-shoulders an extra, on its own   g-h-<look> and g-f-<look> the head and the face of a character, for small pictures
     h-w-<id>, h-f-<id>, h-x-<thing>, h-you:<look>   your hero shows it (Ethan's pick): on a round stone they swing the weapon, lift the food or fish over their head, or cheer in new clothes
   A pet lives: it breathes, looks around, walks now and then, eats when data-mood="eat", and hops when you tap it. A henchman moves too. */
const MenuModels = (() => {
  const T = THREE, K = Kit, N = 144, FLAT = /^[wxf]-/, made = new Map(), shots = {}, loadShot = {}, queue = [];
  let extraMat = null, R = null, scene, cam, hold, slots = [], box = null, W = 1, H = 1, last = 0, drag = null;
  const now = () => performance.now() / 1000, wait = ms => new Promise(ok => setTimeout(ok, ms));
  /* The canvas is only made when the first menu opens */
  function start() {
    if (R) return true; try { R = new T.WebGLRenderer({ antialias: true, alpha: true }); } catch (e) { return false; }
    R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = .7; R.setScissorTest(true); R.autoClear = false; R.setClearColor(0, 0); R.domElement.className = 'm3cv'; scene = new T.Scene(); cam = new T.PerspectiveCamera(22, 1, .1, 60); hold = new T.Group(); scene.add(hold);
    const su = new T.DirectionalLight(K.col('#fff0d8'), 3), ri = new T.DirectionalLight(K.col('#bfe0ff'), 1.4); su.position.set(-2, 4, 4); ri.position.set(3, 2, -2); scene.add(su, ri, new T.HemisphereLight(0xffffff, K.col('#a08a78'), 1.05)); return true;
  }

  /* ---------- How big a model is ---------- */
  function bounds(g) {
    g.updateMatrixWorld(true); const v = new T.Vector3(), a = [1e9, 1e9, 1e9, -1e9, -1e9, -1e9]; g.traverse(m => {
      if (!m.isMesh || m.isInstancedMesh || !m.geometry.attributes.position) return; for (let q = m; q; q = q.parent) if (!q.visible) return; if (m.isSkinnedMesh) m.skeleton.update(); const p = m.geometry.attributes.position, w = m.geometry.attributes.skinWeight, st = Math.max(1, p.count / 1500 | 0);
      for (let i = 0; i < p.count; i += st) { v.fromBufferAttribute(p, i); if (m.isSkinnedMesh) { m.boneTransform(i, v); const n = w.getX(i) + w.getY(i) + w.getZ(i) + w.getW(i); if (n > 1.5) v.divideScalar(n); } v.applyMatrix4(m.matrixWorld); a[0] = Math.min(a[0], v.x); a[1] = Math.min(a[1], v.y); a[2] = Math.min(a[2], v.z); a[3] = Math.max(a[3], v.x); a[4] = Math.max(a[4], v.y); a[5] = Math.max(a[5], v.z); }
    }); return a;
  }
  /* Puts a model on the floor in the middle, one unit big */
  function fit(g, a = bounds(g)) { if (!(a[3] > a[0])) throw Error('empty model'); const k = 1 / Math.max(a[3] - a[0], a[4] - a[1], a[5] - a[2]), o = new T.Group(); o.scale.setScalar(k); o.position.set(-(a[0] + a[3]) / 2 * k, -a[1] * k, -(a[2] + a[5]) / 2 * k); o.add(g); const w = new T.Group(); w.add(o); return { o: w, k, h: (a[4] - a[1]) * k, r: .5 * Math.hypot(a[3] - a[0], a[5] - a[2]) * k }; }

  /* ---------- Making them ---------- */
  /* Many things of the game appear first in a light and then in a sharp version. The sharp one is waited for a moment. */
  const SLOW = 20000, sharp = f => new Promise((ok, no) => { let n = 0, late = false, g = null; const go = () => { if (n++ >= 1 || late) ok(g); }; g = f(go); setTimeout(() => { late = true; if (n) ok(g); }, 1800); setTimeout(() => no(Error('slow')), SLOW); });
  const SMALL = {
    bread: () => { K.ball(.5, '#d9953f', 0, .3, 0, 1.35, .72, .85); K.ball(.5, '#c67f2f', 0, .22, 0, 1.4, .5, .9); for (const x of [-.34, 0, .34]) K.add(new T.SphereGeometry(.2, 14, 10), '#f6d9a0', x, .6 - Math.abs(x) * .16, .12, o => { o.scale.set(.32, .3, 1.1); o.rotation.set(.35, .5, 0); }); },
    rolls: () => { for (const [x, z] of [[-.36, 0], [.36, 0], [0, .42]]) { K.ball(.36, '#d9953f', x, .2, z, 1, .62, 1); K.add(new T.TorusGeometry(.17, .05, 8, 22), '#fff0c8', x, .4, z, o => o.rotation.x = Math.PI / 2); K.ball(.06, '#fff0c8', x, .43, z); } },
    cake: () => { K.cyl(.62, .62, .36, '#e0a24a', 0, 0, 0, 32); K.cyl(.64, .64, .1, '#ffcf5a', 0, .34, 0, 32); for (let i = 0; i < 7; i++) K.ball(.11, '#ffcf5a', Math.cos(i * .9) * .6, .32 - (i % 3) * .05, Math.sin(i * .9) * .6, 1, 1.5, 1); for (let i = 0; i < 5; i++) K.ball(.08, '#d8322c', Math.cos(i * 1.257) * .32, .5, Math.sin(i * 1.257) * .32); },
    wheat: () => { for (let i = 0; i < 9; i++) { const a = i * .7, r = .13 + (i % 3) * .05, x = Math.cos(a) * r, z = Math.sin(a) * r; K.rod([x * .4, 0, z * .4], [x * 2.1, .95, z * 2.1], .018, '#d8a93c'); for (let j = 0; j < 4; j++) K.ball(.055, '#f2c84a', x * (2.1 + j * .16), .95 + j * .085, z * (2.1 + j * .16), .8, 1.3, .8); } K.cyl(.13, .13, .1, '#b5512c', 0, .36, 0, 16); },
    rod0: () => rod(0), rod1: () => rod(1), rod2: () => rod(2),
    mask: () => { for (const x of [-.3, .3]) { K.add(new T.TorusGeometry(.27, .07, 10, 28), '#22333c', x, .4, 0); K.add(new T.CircleGeometry(.26, 28), '#7fdcf0', x, .4, 0); } K.ball(.12, '#22333c', 0, .36, .02); K.rod([.62, .3, -.05], [.72, 1.1, -.05], .06, '#f0a020'); },
    helmet: () => { K.ball(.55, '#d9983a', 0, .6, 0); K.cyl(.5, .62, .2, '#b87424', 0, 0, 0, 28); K.add(new T.TorusGeometry(.27, .06, 10, 28), '#8a5518', 0, .62, .5); K.add(new T.CircleGeometry(.26, 28), '#8fe3f4', 0, .62, .52); for (const x of [-1, 1]) K.ball(.17, '#8fe3f4', x * .5, .66, .1); K.cyl(.1, .1, .12, '#8a5518', 0, 1.1, 0, 14); }
  };
  function rod(i) { const c = ['#a8794a', '#3f8fb8', '#d9a52a'][i]; K.rod([-.8, -.8, 0], [-.35, -.35, 0], .07, '#4a2d18'); K.rod([-.35, -.35, 0], [.8, .8, 0], .035, c); K.cyl(.14, .14, .12, i > 1 ? '#ffd970' : '#c8d4e0', -.3, -.52, .06, 18); K.rod([.8, .8, 0], [.84, -.2, 0], .008, '#ffffff'); K.ball(.09, '#e23a2c', .84, -.24, 0); K.ball(.07, '#ffffff', .84, -.16, 0); }
  async function make(key) {
    const [name, at] = key.split('@'), r = at == null ? me : +at, z = name.slice(0, name.search(/[-:]|$/)), id = name.slice(z.length + 1);
    if (z == 'b') { const [t, l] = id.split('-'); return fit(await new Promise((ok, no) => { const g = Homes.building(r, t, +l, () => ok(g)); setTimeout(() => no(Error('slow')), SLOW); }).then(async g => { g.userData.near(true); for (let i = 0; i < 25 && g.children.length < 2; i++) await wait(80); return g; })); }
    if (z == 'mon') { const g = await new Promise((ok, no) => { const o = Monument.make(r, () => setTimeout(() => ok(o), 600)); setTimeout(() => no(Error('slow')), SLOW); }); g.traverse(o => { if (o.isMesh && o.material.isMeshBasicMaterial) o.visible = false; }); return fit(g); }
    if (z == 'you' || z == 'c') { const l = Folk.clean(my.look), look = z == 'you' ? id : Folk.pack({ ...l, o: id }); return fit(await sharp(go => Folk.person(r, look, true, go))); }
    if (z == 'h') return hero(r, id);
    if (z == 'g') { const p = await new Promise((ok, no) => { const g = Folk.person(r, id.slice(2), false, () => setTimeout(() => ok(g))); setTimeout(() => no(Error('slow')), SLOW); }); return fit(p, id[0] == 'h' ? [-.19, .27, -.19, .19, .65, .19] : [-.125, .26, -.125, .125, .51, .125]); }
    if (z == 'e') { const o = new T.Group(); for (const e of Finery.wear(id, r, true)) { const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(e.X, 3)); g.setAttribute('normal', new T.BufferAttribute(e.M, 3, true)); g.setAttribute('color', new T.BufferAttribute(e.C, 3)); g.setAttribute('aK', new T.BufferAttribute(e.K, 1)); g.setIndex(new T.BufferAttribute(e.I, 1)); o.add(new T.Mesh(g, extraMat = extraMat || Coat.skin(new T.MeshStandardMaterial({ vertexColors: true, roughness: .66, side: T.DoubleSide })))); if (id == 'shoulders' || id == 'wrists') break; } return fit(o); }
    if (z == 'f') { const c = Critters.all[id]; if (c) return fit(await Critters.modelOf(id)); const g = await Pieces.mesh('fish', id.replace('rare-', '')); if (id.startsWith('rare-')) { g.material = g.material.clone(); g.material.color.set('#ffb52e'); g.material.roughness = .3; } return fit(g); }
    if (z == 'w') { const o = new T.Group(); o.add(await new Promise((ok, no) => { const g = Arms.model(r, Arms.one(r, id), () => setTimeout(() => ok(g))); setTimeout(() => no(Error('slow')), SLOW); })); o.rotation.z = -.75; const g = new T.Group(); g.add(o); return fit(g); }
    if (z == 's') return fit(await sharp(go => Ships.make(r, id, true, go)));
    if (z == 't') return fit(Things.isPlant(id) ? Seeds.make(Things.plant(id), 2, true).group : K.make(() => Things.LIST[id].f(K, Realms.STYLE[r])));
    if (z == 'm') { const v = typeof Versus == 'undefined' ? null : Versus.games.find(g => 'v' + g.id == id), foe = v ? v.id : id == 'puffbell' || id == 'snapbud' || id == 'tunneler' ? id : ''; if (!foe) throw Error('no henchman ' + id); await Henchmen.load(v ? v.realm : 'mushroom', foe); const h = Henchmen.make(foe); h.tick(.4); let t0 = 0; return Object.assign(fit(h.g), { live(t) { h.tick(Math.min(.1, Math.max(0, t - t0))); t0 = t; } }); }
    if (z == 'p') { const q = my.pet, egg = id == 'egg' || !q?.s, a = egg ? 'egg' : Pet.ageOf(q), G = await Pet.make(r, a, egg ? 0 : +(id.split(':')[1] || 0)), t0 = now(), M = fit(G); M.hop = -9; if (!egg) M.live = (t, mood) => alive(M, G, t, t - t0, mood); else M.live = t => { G.rotation.z = Math.sin(t * 1.4) > .8 ? Math.sin(t * 22) * .05 : 0; }; return M; }
    if (name == 'x-chest') return fit(await Pieces.chest('c2')); if (z == 'x' && SMALL[id]) return fit(K.make(SMALL[id])); if (z == 'x' && Pet.foodName(id)) return fit(Pet.plant(id)); throw Error('no model ' + key);
  }
  /* The hero on a round stone with a golden rim. The stone and the size are the same for everything they show, so nothing jumps when you look at the next thing */
  let stone = null; const base = () => { const A = (g, y, c, k) => Look.piece(g.translate(0, y, 0), c, k); if (!stone) { const m = Look.mat(), q = Look.join([A(new T.CylinderGeometry(.300, .325, .06, 48), -.035, '#b7ad9d', 2), A(new T.CylinderGeometry(.275, .290, .025, 48), -.004, '#d8cfbf', 2), A(new T.TorusGeometry(.299, .012, 10, 56).rotateX(Math.PI / 2), -.006, '#eab540', 3), A(new T.TorusGeometry(.327, .010, 8, 56).rotateX(Math.PI / 2), -.062, '#c98f2a', 3)]); stone = [q, m]; } const o = new T.Mesh(...stone); o.position.y = -.009; return o; };
  async function hero(r, what) {
    const z = what.slice(0, what.search(/[-:]/)), id = what.slice(z.length + 1), look = z == 'you' ? id : Folk.pack(Folk.clean((r === me ? my : players[r])?.look)), p = await sharp(go => Folk.person(r, look, true, go)), G = new T.Group(); G.add(p, base()); const M = fit(G, /^x-rod/.test(what) ? [-.40, -.07, -.40, .40, .98, .40] : [-.33, -.07, -.33, .33, z == 'you' ? .76 : z == 'w' ? .80 : .92, .33]), w = z == 'w' ? Arms.one(r, id) : null; let t1 = 0, top = null; M.t0 = 0; M.free = () => Folk.free(p);
    if (z == 'w') { if (!w) throw Error('no weapon ' + id); Arms.hold(p, r, id, true); for (let i = 0; i < 40 && !p.userData.rig?.main; i++) await wait(80); }
    else if (z != 'you') { const m = await make(z + '-' + id + '@' + r), rod = /^rod/.test(id), g = top = new T.Group(); g.add(m.o); const s = z == 'x' ? .36 : .42; g.scale.setScalar(s); g.userData.fish = z == 'f' && !Critters.all[id]; if (rod) { /* in the right hand, pointing up and away */ g.scale.setScalar(1.15); m.o.position.set(.36, -.14, 0); g.position.set(-.166, -.209, .041); g.quaternion.setFromEuler(new T.Euler(1.15, 0, 0)).multiply(new T.Quaternion().setFromEuler(new T.Euler(0, Math.PI + .6, 0))); p.userData.A[0].add(g); return M.live = t => { if (!M.t0) M.t0 = t; const c = (t - M.t0) % 4.2, f = calm || c < .8 || c > 1.7 ? 0 : Math.sin((c - .8) / .9 * Math.PI * 2) * .5; pose(p, false, t, 0); p.userData.A[0].rotation.set(-1.15 - f, 0, 0); }, M; } if (g.userData.fish) g.rotation.y = 1.2; G.add(g); }
    M.live = (t, mood) => {
      if (!M.t0) M.t0 = t; const u = t - M.t0, dt = Math.min(.1, Math.max(0, t - t1)); t1 = t; const A = p.userData.A; pose(p, false, t, 0);
      if (w) { const D = Arms.time(w), c = u % 3.4 - .7; Arms.pose(p, t, calm ? 1 : dt, { since: !calm && c >= 0 && c < D ? c : null, D, ready: true }); }
      else if (z == 'you') { const c = u % 9 - .3; Emote.drawOther(p, !calm && mood != 'sad' && u < 9 && c > 0 && c < 2 ? { em: ['cheer', Net.now() - c * 1000] } : null, true); }
      else { const c = u % 3.6, j = c < .7 ? Math.sin(c / .7 * Math.PI) : 0, k = K.ease(0, .35, u); A[0].rotation.set(-2.85 * k, 0, .30 * k); A[1].rotation.set(-2.85 * k, 0, -.30 * k); p.position.y = j * .07; top.position.set(0, .60 + j * .11 - (1 - k) * .1, .02); top.rotation.z = Math.sin(t * 1.6) * .05; }
    }; return M;
  }
  /* What was made is kept for a while. Characters are made again and again while somebody tries hair and colors, so those are thrown away. */
  function model(k) {
    let p = made.get(k); if (p) { made.delete(k); made.set(k, p); return p; } p = make(k).catch(e => { made.delete(k); throw e; }); made.set(k, p);
    if (made.size > 48) for (const [o, q] of made) { if (made.size <= 40) break; if (slots.some(s => s.k == o)) continue; made.delete(o); if (o[0] == 'h') q.then(m => m.free()).catch(() => {}); else if (/^(you|c|g)[:-]/.test(o)) q.then(m => Folk.free(m.o.children[0].children[0])).catch(() => {}); } return p;
  }

  /* ---------- A pet that is looked at ---------- */
  const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  function alive(M, G, t, u, mood) {
    const B = G.userData.K, f = u % 9, go = mood ? 0 : ease((f - 2.2) / .6) * (1 - ease((f - 6.4) / .6)), h = G.userData.h; let y = Critters.pose(G, G.userData.gait, t, go) + (/float|swim/.test(G.userData.gait) ? .13 / M.k : 0); G.rotation.set(0, 0, 0);
    if (mood == 'eat') { const e = u % 4.2, d = ease(e / .5) * (1 - ease((e - 2.9) / .5)); if (B.head) B.head.rotation.x += d * (.42 + .14 * Math.sin(t * 13)); if (B.body) B.body.rotation.x += d * .1; }
    else if (f > 7.4 && f < 8.8 && B.head) B.head.rotation.y += .5 * Math.sin((f - 7.4) / 1.4 * Math.PI * 2);
    const q = (t - M.hop) / .75; if (q >= 0 && q < 1) { y += Math.sin(q * Math.PI) * h * .32; G.rotation.x = -.16 * Math.sin(q * Math.PI * 2); for (const n of ['wl', 'wr']) if (B[n]) B[n].rotation.z += (n == 'wl' ? 1 : -1) * .5 * Math.sin(q * Math.PI * 4); }
    G.position.y = y;
  }

  /* ---------- Small still pictures ---------- */
  const TILT = k => /^b-|^t-/.test(k) ? [.45, .4] : /^mon/.test(k) ? [.3, .22] : /^f-/.test(k) ? Critters.all[k.slice(2)] ? [.6, .22] : [Math.PI / 2 - .35, .22] : /^w-/.test(k) ? [.35, .15] : /^s-/.test(k) ? [.35, .25] : /^x-(rod|mask)/.test(k) ? [.1, .05] : /^x-/.test(k) ? [.4, .45] : /^g-h/.test(k) ? [.45, .1] : /^g-f/.test(k) ? [.22, .04] : [.2, .12];
  function take(k, M) {
    const [yaw, tilt] = TILT(k), px = Math.min(N * 2, R.domElement.width, R.domElement.height), ch = Math.cos(tilt), need = Math.max(M.h * ch + 2 * M.r * Math.sin(tilt) * .72, 2 * M.r * .96) * 1.04, D = need / 2 / Math.tan(11 * Math.PI / 180) + M.r * .5; M.live?.(1, ''); fill(M.o); hold.rotation.y = yaw; hold.position.y = -M.h / 2; cam.aspect = 1; cam.position.set(0, Math.sin(tilt) * D, ch * D); cam.lookAt(0, 0, 0); cam.updateProjectionMatrix();
    const e = R.getPixelRatio(), full = R.domElement; R.setScissor(0, 0, full.width / e, full.height / e); R.clear(); R.setViewport(0, 0, px / e, px / e); R.render(scene, cam); const c = document.createElement('canvas'); c.width = c.height = N; const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(full, 0, full.height - px, px, px, 0, 0, N, N); shots[k] = c.toDataURL('image/webp', .86); last = 0;
  }
  function fill(o) { while (hold.children.length) hold.remove(hold.children[0]); hold.add(o); }
  function pictures(el) { for (const i of el.querySelectorAll('img[data-p]')) { const k = i.dataset.p; if (i.dataset.done == k) continue; const u = shots[k]; if (u) { i.src = u; i.dataset.done = k; i.style.visibility = ''; continue; } i.style.visibility = 'hidden'; if (loadShot[k]) continue; loadShot[k] = true; model(k).then(m => queue.push([k, m]), e => { console.warn(e.message); setTimeout(() => { delete loadShot[k]; }, 4000); }); } }

  /* ---------- Drawing ---------- */
  /* Look for the models of a menu that was just drawn. A model that was already there keeps its angle. */
  function show(el, w, h, scale) {
    if (!start()) return; const old = new Map(slots.map(s => [s.k, s])), same = new Map(slots.map(s => [s.e, s])); box = el; if (R.domElement.parentNode !== el) el.insertBefore(R.domElement, el.querySelector('.ui')); const pr = Math.min(2, Math.max(1, scale * (devicePixelRatio || 1))); if (W != w || H != h || R.getPixelRatio() != pr) { W = w; H = h; R.setPixelRatio(pr); R.setSize(W, H, false); }
    slots = [...el.querySelectorAll('[data-m]')].map((e, i) => { const q = same.get(e), k = e.dataset.m; if (q && q.k == k) return q; const s = { e, k, i, turn: old.get(k)?.turn || q?.turn || 0, m: q?.m || null }; /* on a slow connection it keeps trying while the menu is open */ const get = () => model(k).then(m => { if (s.k != k) return; s.m = m; if (m.t0) m.t0 = 0; last = 0; }, x => { s.m = null; last = 0; console.warn(x.message); if (!/^no /.test(x.message)) setTimeout(() => slots.includes(s) && get(), 1500); }); get(); return s; }); pictures(el); last = 0;
  }
  function draw(t) {
    const B = box.getBoundingClientRect(), k = B.width / W; R.setScissor(0, 0, W, H); R.setViewport(0, 0, W, H); R.clear();
    for (const s of slots) {
      s.e.classList.toggle('wait', !s.m); if (!s.m || !s.e.isConnected) continue; const b = s.e.getBoundingClientRect(), x = (b.left - B.left) / k, y = (b.top - B.top) / k, w = b.width / k, h = b.height / k, D0 = s.e.dataset; if (w < 4 || h < 4) continue;
      s.m.live?.(calm ? 1 : t, D0.mood); const m = s.m, tilt = +(D0.tilt || .22), flat0 = FLAT.test(s.k), a = +(D0.yaw || 0) + s.turn + (calm ? 0 : Math.sin(t * .55 + s.i) * (flat0 ? .35 : .5)), asp = w / h, ch = Math.cos(tilt), up = m.h * ch + 2 * m.r * Math.sin(tilt) * .72, side = 2 * m.r * (flat0 ? .98 : .92), need = Math.max(up, side / asp) * 1.06 / (+(D0.zoom || 1)), D = need / 2 / Math.tan(11 * Math.PI / 180) + m.r * .5;
      fill(m.o); hold.rotation.y = a; hold.position.y = -m.h / 2; cam.aspect = asp; cam.position.set(0, Math.sin(tilt) * D, ch * D); cam.lookAt(0, 0, 0); cam.updateProjectionMatrix(); const sit = D0.sit || (flat0 && !/chest|helmet/.test(s.k) ? '' : 'floor'), dy = (sit ? Math.max(0, (need - up) / need * h * .5 - h * .02) : 0) * (sit == 'top' ? 1 : -1), pad = Math.min(60, h * .1);
      R.setScissor(x - pad, H - y - h - pad + dy, w + 2 * pad, h + 2 * pad); cam.setViewOffset(w, h, -pad, -pad, w + 2 * pad, h + 2 * pad); R.setViewport(x - pad, H - y - h - pad + dy, w + 2 * pad, h + 2 * pad); R.clearDepth(); R.render(scene, cam); cam.clearViewOffset();
    }
  }
  /* Called for every frame while a menu is open. With reduced motion it only draws when something changed. */
  function frame(ms) { if (!R || !box?.isConnected) return; if (queue.length) { const [k, m] = queue.shift(); try { take(k, m); } catch (e) { console.warn(k, e.message); } pictures(box); } if (calm && last && !drag || ms - last < 30) return; last = ms || 1; draw(ms / 1000); }
  function off() { slots = []; box = null; drag = null; queue.length = 0; for (const k in loadShot) if (!shots[k]) delete loadShot[k]; }
  addEventListener('pointerdown', e => { const s = slots.find(s => s.e.contains(e.target)); if (s && !e.target.closest('button')) drag = { s, x: e.clientX, t: s.turn, far: 0 }; }); addEventListener('pointermove', e => { if (!drag) return; drag.far = Math.max(drag.far, Math.abs(e.clientX - drag.x)); drag.s.turn = drag.t + (e.clientX - drag.x) * .012; last = 0; });
  for (const n of ['pointerup', 'pointercancel']) addEventListener(n, () => { const m = drag?.s.m; if (n == 'pointerup' && m?.hop != null && drag.far < 6 && !calm && now() - m.hop > .8) m.hop = now(); drag = null; });
  return { show, frame, off, get ready() { return slots.every(s => s.m) && !queue.length; }, get missing() { return slots.filter(s => !s.m).map(s => s.k); } };
})();
