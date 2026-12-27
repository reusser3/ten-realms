/* The training yard for the sixty training games: ten for close range and ten for far range at every level of the yard.
   The yard, the player and the weapons are the ones of the game (yard-kit.js, packed by ../pack_shop.py). The games are in yard-close.js and yard-far.js.

   A game is Yard.add(side, level, id, name, what it is, how to play it, { ... }) with
     cam     [from, to, half the width, half the height] that must be in view      ctl   'move' (stick and Strike), 'tap', 'swipe', 'drag', 'sides'
     len     seconds, if there is a clock      hearts   how often you may be hit
     start(F)      tick(F, dt), 60 times a second      part(F) how well it went, 0 to 1. F.end(part) stops early.
   The same rules as in the game: no luck (F.r() gives everybody the same numbers), and nothing here uses the clock of the device. */
const Yard = (() => {
  const { Kit: K, Folk, Homes, Shells } = Shop, { Arms, Train } = YardKit, T = THREE, S = Math.sin, C = Math.cos, PI = Math.PI, TAU = PI * 2, V = (x, y, z) => new T.Vector3(x, y, z), cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), wrap = a => Math.atan2(S(a), C(a)), hyp = Math.hypot;
  const LIST = [], STEP = 1 / 60, SUN = 2.1, SKY = 1.05, HALF = { arrowleft: 'l', a: 'l', arrowright: 'r', d: 'r', arrowup: 'u', w: 'u', arrowdown: 'd', s: 'd' };
  let R, scene, cam, sun, sky, W = 800, H = 450, F = null, G = null, world = null, realm = 2, weapon = [null, null], fig = null, onEnd = null, stopped = true, quiet = false;
  const add = (side, lv, id, n, d, how, g) => LIST.push({ side, lv, id, n, d, how, ...g });

  /* ---------- Input. Games read I. The page fills it from fingers, mouse and keys, the test fills it itself. ---------- */
  const I = {}, keys = {}, clear = () => Object.assign(I, { mx: 0, mz: 0, hit: false, held: false, rel: false, heldT: 0, tap: null, dir: '', swipe: null, drag: null, let: null, nx: 0, ny: 0, on: false, seen: false });
  const once = () => { I.hit = I.rel = false; I.tap = null; I.dir = ''; I.swipe = null; I.let = null; };
  let ptr = null; const at = e => { const b = R.domElement.getBoundingClientRect(); return [(e.clientX - b.left) / b.width * 2 - 1, 1 - (e.clientY - b.top) / b.height * 2]; };
  function listen(c) {
    c.addEventListener('pointerdown', e => { if (!F || e.button) return; e.preventDefault(); try { c.setPointerCapture(e.pointerId); } catch (x) { } const [x, y] = at(e); ptr = { id: e.pointerId, x: e.clientX, y: e.clientY, x0: x, y0: y }; I.nx = x; I.ny = y; I.on = true; if (G.ctl == 'drag' || G.ctl == 'orbit') I.drag = { x0: x, y0: y, x, y }; if (G.ctl == 'sides') { I.dir = x < 0 ? 'l' : 'r'; I.mx = x < 0 ? -1 : 1; } if (G.ctl == 'hold') press(); });
    c.addEventListener('pointermove', e => { if (!F) return; const [x, y] = at(e); I.nx = x; I.ny = y; I.seen = true; if (!ptr || e.pointerId != ptr.id) return; if (I.drag) { I.drag.x = x; I.drag.y = y; } if (G.ctl == 'move') { const dx = e.clientX - ptr.x, dy = e.clientY - ptr.y, d = hyp(dx, dy); if (d > 9) { ptr.stick = true; const k = Math.min(1, d / 44) / d; I.mx = dx * k; I.mz = dy * k; } } });
    const end = e => { if (!ptr || e.pointerId != ptr.id) return; const dx = e.clientX - ptr.x, dy = ptr.y - e.clientY, d = hyp(dx, dy); if (F && e.type == 'pointerup') { if (d > 22) { I.swipe = { a: Math.atan2(dy, dx) }; if (G.ctl == 'swipe') I.dir = Math.abs(dx) > Math.abs(dy) ? dx > 0 ? 'r' : 'l' : dy > 0 ? 'u' : 'd'; } else if (!ptr.stick) { I.tap = [I.nx, I.ny]; if (G.ctl == 'move') I.hit = true; } if (I.drag) I.let = { ...I.drag, x: I.nx, y: I.ny }; } if (G?.ctl == 'hold') release(); ptr = null; I.on = false; I.drag = null; I.mx = I.mz = 0; };
    c.addEventListener('pointerup', end); c.addEventListener('pointercancel', end); c.addEventListener('contextmenu', e => e.preventDefault());
    addEventListener('keydown', e => { if (!F || F.over || !api.live || e.target.closest?.('input,select,textarea')) return; const k = e.key.toLowerCase(), q = HALF[k]; if (q) { e.preventDefault(); if (!e.repeat) I.dir = q; keys[q] = 1; walk(); } else if (k == ' ' || k == 'enter') { if (e.target.closest?.('button') && e.target.dataset.hit === undefined) return; e.preventDefault(); if (!e.repeat) press(); } });
    addEventListener('keyup', e => { const k = e.key.toLowerCase(); if (HALF[k]) { keys[HALF[k]] = 0; if (F) walk(); } else if ((k == ' ' || k == 'enter') && I.held) release(); }); addEventListener('blur', () => { for (const k in keys) keys[k] = 0; if (F) { walk(); I.held = false; } });
  }
  const walk = () => { I.mx = (keys.r || 0) - (keys.l || 0); I.mz = (keys.d || 0) - (keys.u || 0); const d = hyp(I.mx, I.mz); if (d > 1) { I.mx /= d; I.mz /= d; } };
  function press() { if (!F) return; I.hit = true; I.held = true; I.heldT = 0; } function release() { if (I.held) I.rel = true; I.held = false; }

  /* ---------- Things in the yard ---------- */
  const made = {}, mats = {}, ray = new T.Raycaster(), v0 = V(0, 0, 0);
  const lum = (c, o) => new T.MeshBasicMaterial({ color: K.col(c), transparent: o < 1, opacity: o, depthWrite: o >= 1, side: T.DoubleSide });
  function put(g, x, z, o = {}) { const q = { x, z, y: 0, a: 0, s: 1, t: 0, ...o, g }; scene.add(g); F.O.push(q); sync(q); return q; }
  const sync = q => { q.g.position.set(q.x, q.y, q.z); q.g.rotation.set(q.rx || 0, q.a, q.rz || 0, 'YXZ'); const s = q.s * (F && F.t - (q.hit ?? -9) < .14 ? 1.15 : 1); q.g.scale.set(s * (q.sx || 1), s * (q.sy || 1), s * (q.sz || 1)); q.g.visible = !q.hide; };
  /* A target of the game: dummy, log, barrel, disc, lantern, bird... */
  const mk = (shape, c, x, z, o = {}) => put(Train.model(shape, c, o.ex), x, z, shape == 'star' ? { rx: -.75, ...o } : o);
  /* Any other shape, built once from the kit */
  const own = (key, f, x, z, o) => { const g = made[key] = made[key] || K.make(f); return put(g.clone(), x, z, o); };
  const box = (w, h, d, c, x, z, o) => own('b' + [w, h, d, c], () => K.box(w, h, d, c), x, z, o), ball = (r, c, x, z, o) => own('o' + r + c, () => K.ball(r, c), x, z, o), cyl = (r, h, c, x, z, o) => own('c' + [r, h, c], () => K.cyl(r, r, h, c, 0, 0, 0, 26), x, z, o);
  /* A flat round spot on the ground, one unit wide: s is its radius */
  const ringG = new T.RingGeometry(.9, 1, 44).rotateX(-PI / 2), discG = new T.CircleGeometry(1, 44).rotateX(-PI / 2), barG = new T.PlaneGeometry(1, 1).rotateX(-PI / 2), upG = new T.RingGeometry(.86, 1, 44), upD = new T.CircleGeometry(1, 44);
  const spot = (x, z, r, c, o = {}) => { const m = new T.Mesh(o.line ? o.up ? upG : ringG : o.up ? upD : discG, lum(c, o.op ?? .55)); m.renderOrder = 2; return put(m, x, z, { y: .02, s: r, col(k) { m.material.color.copy(K.col(k)); }, fade(k) { m.material.opacity = k; }, ...o }); };
  /* A flat strip from one place to another */
  function strip(x0, z0, x1, z1, w, c, o = {}) { const m = new T.Mesh(barG, lum(c, o.op ?? .7)); m.renderOrder = 3; const q = put(m, 0, 0, { y: .025, ...o }); q.to = (x0, z0, x1, z1, w = q.w) => { q.w = w; q.x = (x0 + x1) / 2; q.z = (z0 + z1) / 2; q.a = Math.atan2(x1 - x0, z1 - z0); q.sx = w; q.sz = Math.max(.001, hyp(x1 - x0, z1 - z0)); }; q.to(x0, z0, x1, z1, w); q.col = k => m.material.color.copy(K.col(k)); return q; }
  /* A row of dots, to show the way of a shot */
  function dots(n, c, r = .035) { const L = Array.from({ length: n }, () => ball(r, [c, 1.3], 0, 0, { hide: true })); return { show(P) { L.forEach((q, i) => { const p = P[i]; q.hide = !p; if (p) { q.x = p[0]; q.y = p[1]; q.z = p[2]; } }); } }; }
  const del = (q, burst) => { if (!q || q.gone) return; q.gone = true; if (burst) { spark(q.x, q.y + .22 * q.s, q.z, burst === true ? '#ffd23a' : burst); snd('hit'); } scene.remove(q.g); F.O.splice(F.O.indexOf(q), 1); };
  const spark = (x, y, z, c = '#ffd23a', n = 14) => { if (!quiet) Arms.burst(x, y, z, [c, '#fff4c8', c], n, 1.6, .11); };
  const pop = (text, x, y, z, k = '') => F.pops.push({ text, x, y, z, k, t: 0 }), tag = (text, x, y, z, k = '') => F.tags.push({ text, x, y, z, k });
  const snd = k => { if (!quiet) api.sound?.(k); };

  /* ---------- You ---------- */
  function swing() { F.sw = F.t; } const facing = (x, z) => P.a = Math.atan2(x - P.x, z - P.z); let P = {};
  /* Walk with the stick, inside a round yard */
  function move(dt, v = 2.1, r = 2.55) { const m = hyp(I.mx, I.mz); P.go = m > .1; if (P.go) { P.x += I.mx * v * dt; P.z += I.mz * v * dt; P.a = Math.atan2(I.mx, I.mz); } const d = hyp(P.x, P.z); if (d > r) { P.x *= r / d; P.z *= r / d; } }
  /* Something flies to a place and arrives after a fixed time */
  function shoot(to, sec, then, o = {}) { const w = weapon[1], g = o.g || (!quiet && w ? Arms.bolt(realm, w, 1) : new T.Group()); swing(); const f = o.from || [P.x + S(P.a) * .3, .55, P.z + C(P.a) * .3]; scene.add(g); F.S.push({ g, f, to, sec, then, t: 0, arc: o.arc ?? .25 }); snd('shot'); }
  const hurt = (m = 'Ouch!') => { if (F.over || F.t - F.hurtT < .5) return false; F.hurtT = F.t; F.hearts--; pop(m, P.x, 1.25, P.z, 'bad'); snd('bad'); if (F.hearts <= 0 && G.hearts) F.end(); return true; };
  const good = (m, x = P.x, y = 1.25, z = P.z) => { pop(m, x, y, z, 'good'); snd('good'); }, bad = (m, x = P.x, y = 1.25, z = P.z) => { pop(m, x, y, z, 'bad'); snd('bad'); };
  /* Where the finger points: on the ground, or on an upright plane at depth z */
  function onGround(n = [I.nx, I.ny], y = 0) { ray.setFromCamera({ x: n[0], y: n[1] }, cam); const { origin: o, direction: d } = ray.ray, k = (y - o.y) / d.y; return k > 0 ? [o.x + d.x * k, o.z + d.z * k] : [o.x + d.x * 40, o.z + d.z * 40]; }
  function onWall(z, n = [I.nx, I.ny]) { ray.setFromCamera({ x: n[0], y: n[1] }, cam); const { origin: o, direction: d } = ray.ray, k = (z - o.z) / d.z; return [o.x + d.x * k, o.y + d.y * k]; }
  const see = (x, y, z) => { v0.set(x, y, z).project(cam); return [v0.x, v0.y, v0.z]; };
  /* The thing you tapped: the nearest one on the screen, within about a thumb */
  function pick(L, n = I.tap, far = 46) { let b = null, m = far; for (const q of L) { if (q.gone || q.hide) continue; const [x, y, z] = see(q.x, q.y + (q.mid ?? .2) * q.s, q.z), [x2, y2] = see(q.x, q.y + (q.mid ?? .2) * q.s + .2 * q.s, q.z); if (z > 1) continue; const d = Math.max(0, hyp((x - n[0]) * W / 2, (y - n[1]) * H / 2) - hyp((x - x2) * W / 2, (y - y2) * H / 2) * .5); if (d < m) { m = d; b = q; } } return b; }

  /* ---------- One game ---------- */
  function rngOf(id) { let h = 7; for (const c of id) h = h * 31 + c.charCodeAt(0) | 0; return Shop.rng(Math.abs(h) % 99991 + 1); }
  function start(g, end) {
    stop(); G = g; clear(); for (const k in keys) keys[k] = 0; P = { x: 0, z: .9, y: 0, a: PI, go: false, lean: 0 }; onEnd = end; stopped = false;
    F = { g, t: 0, n: 0, goal: 0, hearts: g.hearts || 1, max: g.hearts || 0, hurtT: -9, sw: -9, say: g.how, O: [], S: [], pops: [], tags: [], r: rngOf(g.id), P, over: false, end(p) { if (this.over) return; this.over = true; this.result = cl(p ?? g.part(this)); } };
    world && (world.visible = !g.bare); fig && (fig.visible = true); frameCam(); g.start(F); return F;
  }
  function stop() { if (!F) return; for (const q of F.O) scene.remove(q.g); for (const s of F.S) scene.remove(s.g); F = null; G = null; stopped = true; if (scene) { scene.fog = null; sun.intensity = SUN; sky.intensity = SKY; } }
  function step(dt = STEP) {
    if (!F || F.over) return; F.t += dt; F.tags = []; if (I.held) I.heldT += dt; P.go = false; for (const q of F.O) q.t += dt; G.tick(F, dt);
    if (F) for (const s of [...F.S]) { s.t += dt; if (s.t >= s.sec) { F.S.splice(F.S.indexOf(s), 1); scene.remove(s.g); const p = typeof s.to == 'function' ? s.to() : s.to; if (!F.over) s.then && s.then(...p); } }
    for (const p of F.pops) p.t += dt; F.pops = F.pops.filter(p => p.t < 1); if (G.len && F.t >= G.len) F.end(); once();
  }

  /* ---------- Drawing ---------- */
  function frameCam() { const c = (F?.g || {}).cam || [[0, 1.7, 3.4], [0, .5, -1], 2.4, 1.2], a = V(...c[0]), b = V(...c[1]), d = a.distanceTo(b), asp = W / H, h = Math.max(Math.atan(c[3] / d), Math.atan(c[2] * (asp < 1 ? 1.13 : 1) / d / asp)); /* a tall screen: step back a little instead of a very wide lens */ const k = h > .56 ? Math.min(1.9, Math.tan(h) / Math.tan(.56)) : 1; cam.position.copy(b).lerp(a, k); cam.fov = 2 * Math.atan(Math.tan(h) / k) * 180 / PI; cam.aspect = asp; cam.lookAt(b); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); }
  let clock = 0; function draw(dt = STEP) {
    if (!R) return; clock += dt; if (F) { if (G.look) { G.look(F, cam); cam.updateMatrixWorld(); }
      for (const q of F.O) sync(q); for (const s of F.S) { const u = s.t / s.sec, b = typeof s.to == 'function' ? s.to() : s.to, o = s.g.position.clone(); s.g.position.set(s.f[0] + (b[0] - s.f[0]) * u, s.f[1] + (b[1] - s.f[1]) * u + S(u * PI) * s.arc, s.f[2] + (b[2] - s.f[2]) * u); const d = s.g.position.clone().sub(o); if (d.lengthSq() > 1e-6) s.g.quaternion.setFromUnitVectors(V(1, 0, 0), d.normalize()); }
      if (fig) { const w = weapon[+(G.side == 'F')], D = w ? Arms.time(w) : .6, u = fig.userData; fig.visible = !P.hide; fig.position.set(P.x, P.y + (P.go ? Math.abs(S(clock * 11)) * .05 : 0), P.z); fig.rotation.set(P.rx || 0, P.a, P.lean || (P.go ? S(clock * 11) * .07 : 0), 'YXZ'); if (u.A) { u.A[1].rotation.set(P.go ? S(clock * 11) * .6 : 0, 0, 0); u.A[0].rotation.set(0, 0, 0); } if (u.rig) Arms.pose(fig, clock, dt, { since: F.t - F.sw < D ? F.t - F.sw : null, D, ready: true }); } }
    Arms.frame(dt, clock); R.render(scene, cam);
  }
  /* The scene once, and then a realm: its yard, its player and its weapons */
  function open(canvas) {
    R = new T.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: !!api.keep }); R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = .87; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; scene = new T.Scene(); scene.background = K.col('#9fd4ea'); cam = new T.PerspectiveCamera(50, 1, .05, 90); YardKit.use(scene, R);
    sun = new T.DirectionalLight(K.col('#ffe2b8'), SUN); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); Object.assign(sun.shadow.camera, { left: -5, right: 5, top: 6, bottom: -6, near: 1, far: 24 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .03; sun.position.set(-3.6, 8, 5); sky = new T.HemisphereLight(K.col('#dcecf4'), K.col('#7a6a48'), SKY); scene.add(sun, sky); listen(canvas);
  }
  /* The room of the game without the straw men, ropes and targets in its middle, and wider, so that every game has the whole floor */
  const WIDE = 1.62; function clearRoom(g) {
    g.updateMatrixWorld(true); const a = V(0, 0, 0), m = V(0, 0, 0); g.traverse(o => { if (!o.isMesh) return; o.castShadow = false; const q = o.geometry.clone(), p = q.attributes.position, ix = q.index ? q.index.array : Uint32Array.from({ length: p.count }, (_, i) => i), keep = [];
      for (let i = 0; i < ix.length; i += 3) { m.set(0, 0, 0); let top = -9; for (let k = 0; k < 3; k++) { a.fromBufferAttribute(p, ix[i + k]).applyMatrix4(o.matrixWorld); m.add(a); top = Math.max(top, a.y); } m.multiplyScalar(1 / 3); if (top < .045 || hyp(m.x, m.z) > 2.35 || m.y > 2.4) keep.push(ix[i], ix[i + 1], ix[i + 2]); }
      q.setIndex(keep); o.geometry = q; }); g.scale.set(g.scale.x * WIDE, g.scale.y * 1.12, g.scale.z * WIDE);
  }
  const PX = ['#6fae5a', '#c9c08d', '#a9c07a', '#5f9a4a', '#e6cf94', '#8fb56a', '#cdbb7c', '#6a5a5c', '#b8dca0', '#7fc0b0'];
  async function use(r, get) {
    const k = Shop.KEYS[r], st = Shop.store; if (!st.index) { Object.assign(st, await get('data/shop-shared.json')); await Shop.start(); } if (!Arms.ok) { await Arms.load(); Arms.ok = 1; } if (!st['homes/' + k + '-in-yard3']) Object.assign(st, await get(`data/yard-${k}.json`));
    const g = new T.Group(), room = await new Promise(ok => { const q = Homes.room(r, 'yard', 3, () => ok(q)); }); clearRoom(room.g); g.add(room.g); const land = new T.Mesh(new T.CircleGeometry(60, 40).rotateX(-PI / 2), new T.MeshStandardMaterial({ color: K.col(PX[r]), roughness: 1 })); land.position.y = -.09; land.receiveShadow = true; g.add(land);
    const hills = K.make(() => { const q = Shop.rng(r * 31 + 3); for (let i = 0; i < 46; i++) { const a = PI + (q() - .5) * 3.4 - PI / 2, d = 15 + q() * 16, s = .6 + q() * 1.5; K.ball(s, i % 3 ? new T.Color(PX[r]).multiplyScalar(.7 + q() * .25).getStyle() : PX[r], C(a) * d, -.1, S(a) * d, 1.4, .75 + q() * .5, 1.2); } }); g.add(hills);
    const f = Folk.person(r, ['fbdcc2', '5a2f1a', 3, 2, 'starter', ''].join('|'), false, () => {}); f.traverse(o => { o.castShadow = true; }); if (world) { scene.remove(world, fig); Folk.free(fig); } world = g; fig = f; realm = r; scene.add(g, f); weapon = [Arms.list(r)[0], Arms.list(r)[5]]; hold();
  }
  const hold = far => { if (fig) { const w = weapon[+(far ?? G?.side == 'F')]; Arms.hold(fig, realm, w.id, false); } };
  function size(w, h, k = 1) { W = w; H = h; if (R) { R.setPixelRatio(k); R.setSize(w, h, false); frameCam(); } }
  const api = { add, LIST, open, use, start, stop, step, draw, size, hold, press, release, I, clear, see, get F() { return F; }, get P() { return P; }, get list() { return Arms.list(realm); }, set weapon(w) { weapon[+!!w.far] = w; hold(); }, weapons: () => weapon, set quiet(q) { quiet = q; }, sound: null, keep: false, live: true, get G() { return G; }, camera: () => cam, scene: () => scene, dark(k) { sun.intensity = SUN * k; sky.intensity = SKY * k; },
    H: { S, C, PI, TAU, cl, wrap, hyp, I, mk, own, box, ball, cyl, spot, strip, dots, del, spark, pop, tag, snd, swing, facing, move, shoot, hurt, good, bad, onGround, onWall, see, pick, put, K, T, person: (l, o = {}) => { const g = Folk.person(realm, [...(o.who || ['d99a6c', '1f1712', 1, 5]), 'starter', ''].join('|'), false, () => {}), q = put(g, l[0], l[1], o); return q; }, get P() { return P; } } };
  return api;
})();
