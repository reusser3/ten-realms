/* Four griffins and the one in the game now. Rig is in moves.js; Moves, Kit and DATA are the game's own code, taken out by ../../table/make.js */
{
  const T = THREE, S = Math.sin, calm = matchMedia('(prefers-reduced-motion:reduce)').matches, $ = i => document.getElementById(i), sm = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); }, LOOP = ['stand', 'walk', 'run'];
  let R = null; try { R = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.02; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; } catch (e) {}
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(24, 1, .1, 60), sun = new T.DirectionalLight(Kit.col('#fff0d8'), 2.5), hold = new T.Group(), floor = new T.Mesh(new T.CircleGeometry(9, 48), new T.ShadowMaterial({ opacity: .22 }));
  sun.position.set(-2.4, 5, 3.4); sun.castShadow = true; sun.shadow.mapSize.set(1024, 1024); Object.assign(sun.shadow.camera, { left: -2.3, right: 2.3, top: 3.2, bottom: -1.6, near: .5, far: 13 }); sun.shadow.bias = -.0008; sun.shadow.normalBias = .02; floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true;
  /* Small tufts and pebbles that pass by while it walks */
  const N = 46, tufts = new T.InstancedMesh(new T.ConeGeometry(.02, .06, 5).translate(0, .025, 0), new T.MeshStandardMaterial({ color: Kit.col('#8fb4da'), roughness: .8 }), N), M4 = new T.Matrix4(), rnd = i => Math.abs((S(i * 91.7) * 43758.5) % 1); tufts.frustumCulled = false; hold.add(tufts); scene.add(sun, new T.HemisphereLight(Kit.col('#ffffff'), Kit.col('#a99a90'), .85), hold, floor);
  const state = { move: 'stand', base: 'stand', t0: 0 }, views = []; let size = '';
  const LEN = m => Rig.LONG[m];
  function view(id) {
    const box = $(id).querySelector('.v'), cv = document.createElement('canvas'), v = { id, cv, span: box.querySelector('span'), yaw: .75, way: 0, seen: false, zoom: 0, lift: 0 }; let g = null; cv.tabIndex = 0; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', '3D griffin. Drag or use the arrow keys to turn it.'); box.prepend(cv);
    cv.onpointerdown = e => { g = e.clientX; try { cv.setPointerCapture(e.pointerId); } catch (q) {} }; cv.onpointermove = e => { if (g != null) { v.yaw += (e.clientX - g) * .012; g = e.clientX; } }; cv.onpointerup = cv.onpointercancel = () => g = null; cv.onkeydown = e => { const d = { ArrowLeft: -.3, ArrowRight: .3 }[e.key]; if (d) { v.yaw += d; e.preventDefault(); } }; views.push(v); return v;
  }
  /* The griffin of today, with the movements of today */
  function old(v, t) {
    const G = v.G, B = G.userData.K, m = state.move; for (const n in B) B[n].scale.setScalar(1); G.position.set(0, 0, 0); G.rotation.set(0, 0, 0); v.fx1.visible = v.fx2.visible = false; const go = m == 'walk' || m == 'run' ? sm(t / .4) : 0; G.position.y = Moves.pose(G, 'walk', calm && LOOP.includes(m) ? 1 : t, go); v.speed = go * .95;
    if (m == 'attack') { const u = t / 1.7, y = t < 1.0 ? 1 - ((t - .5) / .5) ** 2 : 0; G.position.y += Math.max(0, y) * G.userData.d.size[4] * 1.18; B.head.rotation.x -= .22 * S(Math.min(1, u) * Math.PI); } else if (m == 'trick' && t < 2.6) Moves.trick(G, 'griffin', t / 2.6, v.fx1); else if (m == 'trick2' && t < 4) { v.fx2.visible = true; v.fx2.children.forEach(o => o.visible = false); Moves.trick2(G, 1, t / 4, v.fx2, {}); }
  }
  function draw(v, now, dt) {
    const w = v.cv.clientWidth, h = v.cv.clientHeight; if (!w || !v.G) return; const p = Math.min(2, devicePixelRatio || 1), W = Math.round(w * p), H = Math.round(h * p); if (v.cv.width != W || v.cv.height != H) { v.cv.width = W; v.cv.height = H; } if (size != W + 'x' + H) { size = W + 'x' + H; R.setSize(W, H, false); cam.aspect = W / H; cam.updateProjectionMatrix(); }
    const t = now - state.t0, m = state.move, G = v.G, u = G.userData; if (v.id == 'now') old(v, t); else {
      const K = u.K; if (v.was != m + state.t0) { v.was = m + state.t0; v.snap = Object.keys(K).map(n => [K[n], K[n].quaternion.clone(), K[n].position.clone()]); v.from = now; }
      Rig.pose(G, m, calm && LOOP.includes(m) ? 1 : t); Rig.show(v.fx, G, m, t); v.speed = u.speed; const k = sm((now - v.from) / .28); if (k < 1 && v.snap && !calm) for (const [b, q, s] of v.snap) { b.quaternion.slerp(q, 1 - k); b.position.lerp(s, 1 - k); }
    }
    v.way += (v.speed || 0) * dt * v.k; for (let i = 0; i < N; i++) { const z = 3.4 - ((v.way + rnd(i) * 5.4) % 5.4), x = (rnd(i + 60) - .5) * 5, e = Math.min(1, (2.9 - Math.hypot(x, z * .9 - .2)) * 1.6), near = Math.abs(x) < .3 ? .5 : 1, s = Math.max(0, e) * near * (.7 + rnd(i + 9)); M4.makeScale(s, s, s).setPosition(x, 0, z); tufts.setMatrixAt(i, M4); } tufts.instanceMatrix.needsUpdate = true;
    const air = m == 'attack' || m == 'trick' ? 1 : m == 'trick2' ? .85 : 0; v.zoom += (air - v.zoom) * Math.min(1, dt * 5); v.lift += (Math.max(0, G.position.y) * v.k * (m == 'trick' ? .5 : .82) - v.lift) * Math.min(1, dt * 14);
    for (const q of [...hold.children]) if (q != tufts) hold.remove(q); hold.add(v.g); hold.rotation.y = v.yaw; const D = v.far + 2.1 * v.zoom, L = .62 + .14 * v.zoom + v.lift; cam.position.set(0, L + D * .22, D * .975); cam.lookAt(0, L, 0); R.render(scene, cam); const c = v.cv.getContext('2d'); c.clearRect(0, 0, W, H); c.drawImage(R.domElement, 0, 0);
  }
  const get = f => fetch(f).then(r => { if (!r.ok) throw Error(f); return r; }), FAR = { detail: 3.8, hero: 4.45, magic: 4.25, real: 4.25, now: 3.95 }, KS = { detail: .92, hero: .90, magic: .92, real: .92, now: .92 };
  async function start() {
    if (!R) { document.querySelectorAll('.v span').forEach(s => s.textContent = 'This browser cannot show 3D.'); return; }
    const J = await (await get('griffin.json')).json();
    for (const id of ['detail', 'hero', 'magic', 'real', 'now']) {
      const v = view(id); try {
        v.k = KS[id]; v.far = FAR[id]; v.g = new T.Group(); v.g.scale.setScalar(v.k); if (id == 'now') { const f = DATA.pets.files.find(q => q.id == 'griffin'), d = f.list.find(q => q.id == 'grown'); v.G = Moves.model(await (await get('griffin-now.bin')).arrayBuffer(), { ...d, id: 'now' }); v.G.userData.d = d; v.G.traverse(o => { if (o.isMesh) o.castShadow = true; }); v.fx1 = Moves.sparks('griffin'); v.fx2 = Moves.sparks('griffin', Moves.FX2[1]); v.g.add(v.G, v.fx1, v.fx2); } else { v.G = Rig.load(await (await get('griffin-' + id + '.bin')).arrayBuffer(), J[id]); v.fx = Rig.fx(); v.g.add(v.G, v.fx); } v.span.hidden = true; io.observe(v.cv); v.cv._v = v;
      } catch (e) { v.span.textContent = 'Did not load. Reload the page to try again.'; console.error(e); }
    }
  }
  const io = new IntersectionObserver(L => { for (const e of L) e.target._v.seen = e.isIntersecting; }, { rootMargin: '60px' }), B = [...document.querySelectorAll('#bar button')];
  function play(m, now) { state.move = m; state.t0 = now; if (LOOP.includes(m)) state.base = m; for (const b of B) b.setAttribute('aria-pressed', b.dataset.m == m); }
  for (const b of B) b.onclick = () => play(b.dataset.m, performance.now() / 1000);
  let last = 0; const frame = now => { const dt = Math.min(.1, now - last); last = now; if (LEN(state.move) && now - state.t0 > LEN(state.move) + .15) play(state.base, now); for (const v of views) if (v.seen) draw(v, now, dt); }, loop = ms => { requestAnimationFrame(loop); if (!document.hidden && ms / 1000 - last > .024) frame(ms / 1000); };
  window.__test = { play, frame, views }; start().then(() => window.__ready = true); if (R && !window.__still) requestAnimationFrame(loop);
}
