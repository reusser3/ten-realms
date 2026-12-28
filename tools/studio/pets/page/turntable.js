/* The game's 3D models in the menus. Every element with data-m (the name of a model) gets that model, drawn on one canvas over the menu.
   It swings slowly, and dragging turns it around. A pet (p-pet) lives: it breathes, looks around, walks now and then, eats when data-mood="eat", and hops when you tap it. The shapes are made by ../pack_menu_models.mjs. */
const Turntable = (() => {
  const T = THREE, SETS = {}, made = {}, SET = k => /^[bt]-/.test(k) ? 'land' : 'bag';
  let R = null, scene, cam, mat, hold, slots = [], box = null, W = 1, H = 1, k0 = 1, last = 0, drag = null, realm = 'china'; const calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
  function start() {
    if (R) return true; try { R = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); } catch (e) { return false; }
    R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = .7; R.setScissorTest(true); R.autoClear = false; R.setClearColor(0, 0); R.domElement.className = 'm3cv'; scene = new T.Scene(); cam = new T.PerspectiveCamera(22, 1, .1, 60); hold = new T.Group(); scene.add(hold);
    const c = h => new T.Color(h).convertSRGBToLinear(), su = new T.DirectionalLight(c('#fff0d8'), 3), ri = new T.DirectionalLight(c('#bfe0ff'), 1.4); su.position.set(-2, 4, 4); ri.position.set(3, 2, -2); scene.add(su, ri, new T.HemisphereLight(0xffffff, c('#a08a78'), 1.05));
    mat = new T.MeshStandardMaterial({ vertexColors: true, roughness: .62, side: T.DoubleSide }); mat.onBeforeCompile = s => { s.vertexShader = 'attribute float aG;varying float vG;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vG=aG;'); s.fragmentShader = 'varying float vG;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=vColor*vG*.8;'); }; return true;
  }
  function read(t) {
    const b = Uint8Array.from(atob(t), c => c.charCodeAt(0)).buffer, [v, n] = new Uint32Array(b, 0, 2), [, h] = new Float32Array(b, 8, 2), p = new Uint16Array(b, 16, v * 3), q = new Int8Array(b, 16 + v * 6, v * 2), c = new Uint8Array(b, 16 + v * 8, v * 4), P = new Float32Array(v * 3), N = new Float32Array(v * 3), C = new Float32Array(v * 3), G = new Float32Array(v); let r = 0;
    for (let i = 0; i < v; i++) { P[i * 3] = p[i * 3] / 65535 - .5; P[i * 3 + 1] = p[i * 3 + 1] / 65535; P[i * 3 + 2] = p[i * 3 + 2] / 65535 - .5; r = Math.max(r, Math.hypot(P[i * 3], P[i * 3 + 2])); let x = q[i * 2] / 127, y = q[i * 2 + 1] / 127, z = 1 - Math.abs(x) - Math.abs(y); if (z < 0) [x, y] = [(1 - Math.abs(y)) * (x < 0 ? -1 : 1), (1 - Math.abs(x)) * (y < 0 ? -1 : 1)]; const l = Math.hypot(x, y, z) || 1; N.set([x / l, y / l, z / l], i * 3); for (let j = 0; j < 3; j++) C[i * 3 + j] = (c[i * 4 + j] / 255) ** 2; G[i] = c[i * 4 + 3] / 255; }
    const g = new T.BufferGeometry(); for (const [k, a, s] of [['position', P, 3], ['normal', N, 3], ['color', C, 3], ['aG', G, 1]]) g.setAttribute(k, new T.BufferAttribute(a, s)); g.setIndex(new T.BufferAttribute(new Uint16Array(b, 16 + v * 12, n), 1)); return { o: new T.Mesh(g, mat), h, r };
  }
  const set = s => { const u = realm + '-' + s; return SETS[u] = SETS[u] || fetch(`data/m3-${u}.json`).then(r => { if (!r.ok) throw Error(u); return r.json(); }).catch(e => { delete SETS[u]; throw e; }); };
  /* "you:<look>" is your own character with the look you are choosing, made by the game's own code (shop-kit.js) */
  let kit = null, kitOK = false; const j = u => fetch(u).then(r => { if (!r.ok) throw Error(u); return r.json(); }), people = () => kit = kit || (async () => { const S = Shop.store; if (!S.index) Object.assign(S, await j('data/shop-shared.json')); await Shop.Folk.load(); await Shop.start(); kitOK = true; })().catch(e => { kit = null; throw e; });
  async function you(look) {
    const S = Shop.store; await people(); if (!S[`beans/${realm}-starter-s`]) Object.assign(S, await j(`data/shop-${realm}.json`));
    const g = await new Promise(ok => { const o = Shop.Folk.person(Shop.KEYS.indexOf(realm), look, true, () => ok(o)); setTimeout(() => ok(o), 2500); }), bb = new T.Box3().setFromObject(g), s = bb.getSize(new T.Vector3()), w = new T.Group(), k = 1 / Math.max(s.x, s.y, s.z), m = bb.getCenter(new T.Vector3()); g.scale.multiplyScalar(k); g.position.set(-m.x * k, -bb.min.y * k, -m.z * k); w.add(g); return { o: w, h: s.y * k, r: .5 * Math.hypot(s.x, s.z) * k };
  }
  /* The pet with its bones (pet-kit.js holds the game's own movements) */
  async function pet(c) { const G = PetKit.make((await set('bag'))['p-pet'], c), w = new T.Group(), [x0, y0, z0, x1, y1, z1] = G.userData.d.size, s = 1 / Math.max(x1 - x0, y1 - y0, z1 - z0), t0 = performance.now() / 1000; G.scale.setScalar(s); w.add(G); G.position.set(-(x0 + x1) / 2 * s, -y0 * s, -(z0 + z1) / 2 * s); return { o: w, h: (y1 - y0) * s, r: .5 * Math.hypot(x1 - x0, z1 - z0) * s, hop: -9, live(t, mood) { alive(this, G, s, -y0 * s, t, t - t0, mood); } }; }
  const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  function alive(m, G, s, y0, t, u, mood) {
    const K = G.userData.K, f = u % 9, go = mood ? 0 : ease((f - 2.2) / .6) * (1 - ease((f - 6.4) / .6)), y = PetKit.pose(G, G.userData.gait, t, go), h = G.userData.h; let up = y * s + (/float|swim/.test(G.userData.gait) ? .13 : 0); G.rotation.set(0, 0, 0);
    if (mood == 'eat') { const e = u % 4.2, d = ease(e / .5) * (1 - ease((e - 2.9) / .5)); K.head.rotation.x += d * (.42 + .14 * Math.sin(t * 13)); K.body.rotation.x += d * .1; }
    else if (f > 7.4 && f < 8.8 && K.head) K.head.rotation.y += .5 * Math.sin((f - 7.4) / 1.4 * Math.PI * 2);
    const q = (t - m.hop) / .75; if (q >= 0 && q < 1) { up += Math.sin(q * Math.PI) * h * s * .32; G.rotation.x = -.16 * Math.sin(q * Math.PI * 2); for (const n of ['wl', 'wr']) if (K[n]) K[n].rotation.z += (n == 'wl' ? 1 : -1) * .5 * Math.sin(q * Math.PI * 4); }
    G.position.y = y0 + up;
  }
  function model(k) { const u = realm + k; return made[u] = made[u] || (k.startsWith('you:') ? you(k.slice(4)) : k.startsWith('p-pet') ? pet(+k.split(':')[1] || 0) : set(SET(k)).then(d => { if (!d[k]) throw Error('no model ' + k); return read(d[k]); })).catch(e => { delete made[u]; throw e; }); }
  /* Look for the models of a menu that was just drawn. A model that was already there keeps its angle. */
  function show(el, w, h, scale, r) {
    if (!start()) return; const old = new Map(slots.map(s => [s.k, s])); if (realm != r) old.clear(); realm = r; box = el; W = w; H = h; k0 = scale; el.querySelector('.m3at').replaceWith(Object.assign(R.domElement, {})); size(scale);
    slots = [...el.querySelectorAll('[data-m]')].map((e, i) => { const s = { e, k: e.dataset.m, yaw: +(e.dataset.yaw || 0), i, turn: old.get(e.dataset.m)?.turn || 0, m: null }; model(s.k).then(m => { s.m = m; e.classList.add('ok'); last = 0; }, er => { console.warn(er.message); e.classList.add('no'); }); return s; }); last = 0;
  }
  function size(scale) { k0 = scale; if (R) { R.setPixelRatio(Math.min(2, Math.max(1, scale * (devicePixelRatio || 1)))); R.setSize(W, H, false); last = 0; } }
  function draw(t) {
    if (!R || !box?.isConnected) return; const B = box.getBoundingClientRect(), k = B.width / W; R.setScissor(0, 0, W, H); R.setViewport(0, 0, W, H); R.clear();
    for (const s of slots) {
      if (!s.m || !s.e.isConnected) continue; const b = s.e.getBoundingClientRect(), x = (b.left - B.left) / k, y = (b.top - B.top) / k, w = b.width / k, h = b.height / k; if (w < 4 || h < 4) continue;
      s.m.live?.(calm() ? 1 : t, s.e.dataset.mood); const m = s.m, tilt = +(s.e.dataset.tilt || .22), flat = /^[wxf]-/.test(s.k), a = s.yaw + s.turn + (calm() ? 0 : Math.sin(t * .55 + s.i) * (flat ? .35 : .5)), asp = w / h, ch = Math.cos(tilt), up = m.h * ch + 2 * m.r * Math.sin(tilt) * .72, side = 2 * m.r * (flat ? .98 : .92), need = Math.max(up, side / asp) * 1.06 / (+(s.e.dataset.zoom || 1)), D = need / 2 / Math.tan(11 * Math.PI / 180) + m.r * .5;
      hold.clear(); hold.add(m.o); hold.rotation.y = a; hold.position.y = -m.h / 2; cam.aspect = asp; cam.position.set(0, Math.sin(tilt) * D, ch * D); cam.lookAt(0, 0, 0); cam.updateProjectionMatrix(); const sit = s.e.dataset.sit || (/^[wfx]-/.test(s.k) && !/chest|helmet/.test(s.k) ? '' : 'floor'), dy = (sit ? Math.max(0, (need - up) / need * h * .5 - h * .02) : 0) * (sit == 'top' ? 1 : -1), pad = Math.min(60, h * .1); R.setScissor(x - pad, H - y - h - pad + dy, w + 2 * pad, h + 2 * pad); cam.setViewOffset(w, h, -pad, -pad, w + 2 * pad, h + 2 * pad); R.setViewport(x - pad, H - y - h - pad + dy, w + 2 * pad, h + 2 * pad); R.clearDepth(); R.render(scene, cam); cam.clearViewOffset();
    }
  }
  function frame(t) { if (calm() && last && !drag || t - last < 33) return; last = t || 1; draw(t / 1000); }
  addEventListener('pointerdown', e => { const s = slots.find(s => s.e.contains(e.target)); if (s && !e.target.closest('button')) { drag = { s, x: e.clientX, t: s.turn, far: 0 }; } }); addEventListener('pointermove', e => { if (drag) { drag.far = Math.max(drag.far, Math.abs(e.clientX - drag.x)); drag.s.turn = drag.t + (e.clientX - drag.x) * .012; last = 0; } }); for (const n of ['pointerup', 'pointercancel']) addEventListener(n, () => { if (drag && n == 'pointerup' && drag.far < 6) hop(drag.s); drag = null; });
  function hop(s) { if (s.m?.live && !calm() && performance.now() / 1000 - s.m.hop > .8) s.m.hop = performance.now() / 1000; }
  return { show, size, people, get kit() { return kitOK; }, frame, draw, get ready() { return slots.every(s => s.m || s.e.classList.contains('no')); }, get missing() { return slots.filter(s => s.e.classList.contains('no')).map(s => s.k); } };
})();
