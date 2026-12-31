/* The start page is alive (Ethan's pick "You and your pet"): you stand in front of your Realm House, next to your pet. Somebody who played before sees their own look, house and pet.
   It is drawn with the renderer of the world and copied into the picture of the page. Until it is ready, and on a device that cannot do it, the picture from assets/start stays.
     Front.show(r)       the realm that is chosen now
     Front.frame(dt, t)  for every frame of the start page */
const Front = (() => {
  const T = THREE, K = Kit, S = Math.sin, C = Math.cos, small = matchMedia('(pointer:coarse)').matches, SKYC = [['#8fc6e8', '#e4f2dc'], ['#6fb8ec', '#f4eedc'], ['#93cbe6', '#fbe6d6'], ['#79c4dc', '#e8f4cc'], ['#7cc0ea', '#fbe4b8'], ['#9ab8d8', '#eef4fa'], ['#62bdea', '#eef6e0'], ['#a88f94', '#f0b488'], ['#6cb4f4', '#fdf4f6'], ['#2f93b4', '#a6ecdc']], SEAC = ['#2f8ea0', '#2f8fc4', '#3a96a6', '#239a9c', '#2fa2b4', '#4a7fae', '#1f9ab8', '#5a5a6c', '#e6f0fa', '#2aa0a4'];
  let scene, cam, sun, sky, now = -1, set = null, x2 = null, n = 0, since = 0; const sets = [];
  const H = (x, z) => { const d = Math.hypot(x, z * .92); return .05 * S(x * 1.3 + 1) * C(z * 1.1) + .10 - .62 * K.ease(3.1, 4.7, d) ; };
  function start() {
    scene = new T.Scene(); cam = new T.PerspectiveCamera(30, 1, .1, 60); sun = new T.DirectionalLight(K.col('#ffe6c0'), 3); sun.castShadow = true; sun.shadow.mapSize.set(small ? 1024 : 2048, small ? 1024 : 2048); Object.assign(sun.shadow.camera, { left: -3.4, right: 3.4, top: 3.8, bottom: -3, near: 1, far: 18 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .02; sun.shadow.radius = 3; sun.position.set(-4, 6.5, 5); sky = new T.HemisphereLight(K.col('#c9b8a6'), K.col('#6b4a30'), .9); scene.add(sun, sun.target, sky);
  }
  /* The way to the door, and where nothing grows */
  const way = (x, z) => Math.abs(x - .12 * S(z * 2)) < .40 + .10 * Math.max(0, z) && z > -1.2;
  function ground(r) {
    const L = Realms.LAND[r].map(K.col), N = small ? 44 : 64, P = [], c = [], I = [], q = new T.Color();
    for (let i = 0; i <= N; i++) for (let j = 0; j <= N; j++) { const x = (i / N - .5) * 10, z = (j / N - .5) * 10, d = Math.hypot(x, z * .92), y = H(x, z), v = K.vn(x * 1.7 + 9, z * 1.7), e = K.ease(.50, .32, Math.abs(x - .12 * S(z * 2)) - .10 * Math.max(0, z) + .16 * (K.vn(x * 5, z * 5) - .5)) * K.ease(-1.5, -1.2, z); q.copy(L[0]).lerp(L[1], v).lerp(L[4], e * .9).lerp(L[2], K.ease(3.0, 3.6, d + v * .3)); P.push(x, y, z); c.push(q.r * .8, q.g * .8, q.b * .8); if (i < N && j < N) { const a = i * (N + 1) + j; I.push(a, a + 1, a + N + 1, a + 1, a + N + 2, a + N + 1); } }
    const o = new T.BufferGeometry(); o.setAttribute('position', new T.Float32BufferAttribute(P, 3)); o.setAttribute('color', new T.Float32BufferAttribute(c, 3)); o.setIndex(I); o.computeVertexNormals(); const m = new T.Mesh(o, ground.m = ground.m || K.wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .9 }))); m.receiveShadow = true; return m;
  }
  function grass(r) {
    const q = Look.bit('grass'), k = .13, g = new T.BufferGeometry(), c = [], l = new Float32Array(q.c * 4); for (let i = 0; i < q.c; i++) { const v = .42 + .85 * q.p[i * 3 + 1]; c.push(v, v, v); l[i * 4 + 1] = 8; l[i * 4 + 3] = q.w[i] * 255; }
    g.setAttribute('position', new T.Float32BufferAttribute(Array.from(q.p, (v, i) => v * k * (i % 3 == 1 ? .8 : 1.4)), 3)); g.setAttribute('normal', new T.Float32BufferAttribute(Array.from(q.n, (v, i) => i % 3 == 1 ? 1 : v * .6), 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setAttribute('aG', new T.Float32BufferAttribute(new Float32Array(q.c), 1)); g.setAttribute('aL', new T.BufferAttribute(l, 4)); g.setIndex(Array.from(q.i));
    const N = small ? 1500 : 3200, m = new T.InstancedMesh(g, grass.m = grass.m || Look.mat({ both: 1 }), N), o = new T.Object3D(), [a, b] = Grass.colors(r).map(K.col), w = new T.Color(), rnd = Coat.rng(r + 3); let n = 0;
    for (let i = 0; i < N * 4 && n < N; i++) { const x = (rnd() - .5) * 7.4, z = -2.4 + rnd() * 5.2, f = K.vn(x * 2.2 + r, z * 2.2); if (Math.hypot(x, z * .92) > 3.35 || rnd() > .35 + f || way(x, z)) continue; o.position.set(x, H(x, z) - .005, z); o.rotation.y = rnd() * 6; o.scale.setScalar(.45 + rnd() * .4 + f * .4); o.updateMatrix(); m.setMatrixAt(n, o.matrix); m.setColorAt(n++, w.copy(a).lerp(b, rnd()).multiplyScalar(.62)); }
    m.count = n; m.frustumCulled = false; m.receiveShadow = true; return m;
  }
  /* The flag of the realm on a pole */
  function flag(r, x) {
    const g = new T.Group(), c = K.col(Realms.STYLE[r].wood), cv = document.createElement('canvas'); cv.width = 300; cv.height = 200; Flags.draw(cv.getContext('2d'), r, Flags.PICK[r], 0, 0, 300); const t = new T.CanvasTexture(cv); t.encoding = T.sRGBEncoding; const G = new T.PlaneGeometry(.45, .30, 12, 4).translate(.24, 0, 0), m = new T.Mesh(G, new T.MeshStandardMaterial({ map: t, side: T.DoubleSide, roughness: .8 })), p = new T.Mesh(new T.CylinderGeometry(.018, .026, 1.75, 10), new T.MeshStandardMaterial({ color: c, roughness: .7 })), k = new T.Mesh(new T.SphereGeometry(.042, 14, 10), new T.MeshStandardMaterial({ color: K.col('#e8b440'), roughness: .3 })), z = -.35;
    p.position.y = .87; k.position.y = 1.77; m.position.y = 1.50; for (const o of [m, p, k]) { o.castShadow = o.receiveShadow = true; g.add(o); } g.position.set(x, H(x, z), z); const P = G.attributes.position, X = Array.from({ length: P.count }, (_, i) => P.getX(i));
    return { g, tick(t) { for (let i = 0; i < P.count; i++) P.setZ(i, .055 * S(t * 3.1 - X[i] * 8 + x) * X[i] / .5); P.needsUpdate = true; G.computeVertexNormals(); }, free() { t.dispose(); G.dispose(); } };
  }
  function make(r) {
    const g = new T.Group(), o = players[r], q = { r, g, key: keyOf(r), ticks: [], frees: [], ready: 0 }; const tick = f => q.ticks.push(f);
    g.add(ground(r), grass(r)); const sea = new T.Mesh(new T.CircleGeometry(40, 48).rotateX(-Math.PI / 2), new T.MeshStandardMaterial({ color: K.col(SEAC[r]), roughness: .35 })); sea.position.y = -.22; g.add(sea);
    const lv = Math.max(1, Math.min(3, num(o?.plots?.[0]?.l) || 2)); const h = Homes.building(r, 'hall', lv, () => { q.ready |= 1; q.dirty = 1; }); h.position.set(0, .06, -1.75); g.add(h); q.hall = h; q.frees.push(() => (h.userData.free || (() => Kit.free(h)))());
    /* what grows here: two tall ones beside the house, small ones in front */
    const P = Homes.plants(r), id = Grounds.PLANTS(r).map(a => a.map(n => P.findIndex(p => p.id == n)).filter(k => k >= 0)), list = [], put = (k, x, z, big) => k == null || list.push({ k, x, z, y: H(x, z) - .02, s: big / Math.max(.6, P[k].size || 1), r: x * 3 }); put(id[0][0], -2.15, -1.3, 1.75); put(id[0][1] ?? id[0][0], 2.2, -1.5, 1.75); id[1].slice(0, 4).forEach((k, i) => put(k, [-1.62, 1.66, -1.95, 1.98][i], [.35, .30, -.35, -.30][i], .62));
    const fl = Homes.flora({ i: r, S: 1 }, list); g.add(fl.g); tick(() => fl.update('walk', 0, 0)); for (const x of [-1.40, .93]) { const f = flag(r, x); g.add(f.g); tick(f.tick); q.frees.push(f.free); }
    const look = Folk.pack(Folk.clean(o?.look)), p = Folk.person(r, look, true, () => { q.ready |= 2; }); p.scale.setScalar(1.0); p.position.set(.34, H(.34, 1.45), 1.45); p.rotation.y = -.10; g.add(p); q.frees.push(() => Folk.free(p));
    tick(t => { pose(p, false, t); const u = (t - q.t0) % 8 - 1; Emote.drawOther(p, u > 0 && !calm ? { em: ['cheer', Net.now() - u * 1000] } : null, true); });
    const d = Pet.read(o || {}).pet, own = d?.s === 1; Pet.make(r, own ? Pet.ageOf(d) : 'teen', own ? d.c : 0).then(G => { if (q.dead) return; const b = G.userData.d.size, k = Math.min(1.1, .86 / (b[4] - b[1]), 1.15 / (b[3] - b[0]), 1.5 / (b[5] - b[2])), w = new T.Group(); w.scale.setScalar(k); w.position.set(-.50, H(-.50, 1.15) + (/float|swim/.test(G.userData.gait) ? .06 : 0), 1.15); w.rotation.y = .42; G.userData.m.castShadow = true; w.add(G); g.add(w); tick(t => { G.position.y = Critters.pose(G, G.userData.gait, t, 0); }); q.ready |= 4; }).catch(() => { q.ready |= 4; });
    return q;
  }
  const keyOf = r => { const o = players[r]; return r + JSON.stringify([o?.look, o?.plots?.[0]?.l, o?.pet && [o.pet.s, o.pet.g, o.pet.c]]); };
  function drop(q) { q.dead = true; scene.remove(q.g); for (const f of q.frees) try { f(); } catch (e) {} }
  function show(r) { now = r; }
  function frame(dt, t) {
    const pic = $('spic'), cv = $('slive'); if (now < 0 || !pic.offsetWidth || document.hidden) return; if (!scene) start();
    if (!set || set.r !== now || set.key !== keyOf(now)) { since += dt; if (set && set.r !== now) cv.classList.remove('on'); /* do not make every realm while somebody taps through them */if (set && since < .25) return; since = 0; const old = set; try { set = make(now); } catch (e) { console.warn(e.message); now = -1; return; } set.t0 = t; if (old) drop(old); scene.add(set.g); set.wait = 0; }
    n++; if (!calm && n % 2) return; const q = set; set.hall.userData.near?.(true); if (calm && q.done > 40) return; const tt = calm ? 1.5 : t; for (const f of q.ticks) f(tt); if (!q.on && (q.ready < 7 || q.hall.children.length < 2 && q.wait < 12)) { /* the picture stays until the sharp house is there */ q.wait += dt; return; } if (!q.on) { q.on = 1; q.t0 = t; q.done = 0; } q.done++;
    const w = pic.clientWidth, h = Math.min(pic.clientHeight, innerHeight), pr = R.getPixelRatio(), W = Math.round(w * pr), Hh = Math.round(h * pr); if (cv.width != W || cv.height != Hh) { cv.width = W; cv.height = Hh; x2 = cv.getContext('2d'); }
    const dark = Day.k || 0, asp = w / h, [a, b] = SKYC[q.r]; if (!q.bg) { const c = document.createElement('canvas'); c.width = 4; c.height = 256; const z = c.getContext('2d'), f = z.createLinearGradient(0, 0, 0, 256); f.addColorStop(0, a); f.addColorStop(.62, b); z.fillStyle = f; z.fillRect(0, 0, 4, 256); q.bg = new T.CanvasTexture(c); q.bg.encoding = T.sRGBEncoding; q.frees.push(() => q.bg.dispose()); }
    if (!q.bg2) { const c = document.createElement('canvas'); c.width = 4; c.height = 256; const z = c.getContext('2d'), f = z.createLinearGradient(0, 0, 0, 256); f.addColorStop(0, '#0c1838'); f.addColorStop(.62, '#3a4a7c'); z.fillStyle = f; z.fillRect(0, 0, 4, 256); q.bg2 = new T.CanvasTexture(c); q.bg2.encoding = T.sRGBEncoding; q.frees.push(() => q.bg2.dispose()); } scene.background = dark > .5 ? q.bg2 : q.bg; sun.color.copy(K.col('#ffe6c0')).lerp(K.col('#8fb0ff'), dark); sun.intensity = 2.8 - 1.6 * dark; sky.intensity = .9 - .1 * dark;
    const fit = Math.max(1, .98 / asp), wide = K.ease(1.1, 1.7, asp), D = 6.1 * fit * (1 - .22 * wide), yaw = calm ? 0 : .10 * S(t * .23); cam.fov = 26; cam.aspect = asp; cam.position.set(S(yaw) * D - .05, 1.22 + .10 * (fit - 1), C(yaw) * D + .3); cam.lookAt(-.05, .92 - .18 * wide, -.2); cam.updateProjectionMatrix();
    R.shadowMap.needsUpdate = !small || q.done < 30 || q.done % 6 == 0; R.setViewport(0, 0, w, h); R.setScissor(0, 0, w, h); R.setScissorTest(true); R.render(scene, cam); R.setScissorTest(false); x2.drawImage(R.domElement, 0, R.domElement.height - Hh, W, Hh, 0, 0, W, Hh); R.setViewport(0, 0, innerWidth, innerHeight); if (!q.shown) { q.shown = 1; cv.classList.add('on'); }
  }
  /* The game begins: nothing of this stays */
  function off() { if (set) { drop(set); set = null; } now = -1; }
  return { show, frame, off, get ready() { return !!set?.shown && set.r === now; }, /* the page hides the whole world: no need to draw that */ get covers() { const s = $('start'); return !!set?.shown && s.offsetWidth >= innerWidth && s.offsetHeight >= innerHeight; }, get sharp() { return !!set && set.hall.children.length > 1; } };
})();
