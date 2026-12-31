/* The heroic pets, each next to the one in the game now. Add a new one to LIST and its moves-<name>.js to index.html.
   far: how far the camera is, look: how high it aims, ahead: how much room the attack needs in front, side: how wide a trick goes */
/* The page of the first pets with better movements (../original/index.html) sets FIRST and uses this file too */
const FIRST = !!window.FIRST, LIST = [
  { id: 'dragon', r: 2, n: 'River dragon', realm: 'Chinese temple', c: '#8a231c', l: '#f8dcd2', far: 5.2, look: .86, ahead: .95, zoom: { attack: 1.5, trick: 2.1, trick2: 1.3 }, t: ['Dragon fire', 'Dragon dance', 'Pearl juggle'],
    say: 'Longer and stronger, with overlapping scales, a flame mane down its whole back, three-point antlers, fangs and whiskers that drift.' },
  { id: 'toucan', r: 3, n: 'Giant toucan', realm: 'Jungle', c: '#235c2c', l: '#dcefcf', far: 4.35, look: .82, ahead: .75, zoom: { attack: 1.7, trick: 2.1, trick2: .9 }, t: ['Fruit cannon', 'Fruit toss', 'Beak drum'],
    say: 'Tall and broad, with a saw-edged rainbow beak, a wild crest, big talons and wings that hang like a cloak until it opens them.' },
  { id: 'griffin', r: 1, n: 'Griffin', realm: 'Greek and Roman', c: '#1c4b84', l: '#d6e6f7', far: 4.95, look: .74, ahead: 0, zoom: { attack: 2.1, trick: 2.1, trick2: 1.5 }, t: ['Sky dive', 'Loop the loop', 'Royal bow'],
    say: 'The heroic griffin you picked, as a reference for the others.' }];
if (FIRST) { const N = { dragon: [4.3, .62, .75, 'Its legs have knees and really step, its body bends in waves from head to tail, and it runs, looks around, stretches and blinks. It was made without a mouth that opens, so the fire comes from its nose.'], toucan: [3.95, .60, .6, 'It walks with bending legs and a steady head, hangs its wings down, flaps when it runs, and looks around, cleans its feathers and blinks. Its beak is one piece, so it cannot open.'], griffin: [4.75, .72, 0, 'Its legs have knees and really step, it gallops, dives with folded wings and bows on one knee. Standing, it looks around, cleans a wing, stretches, shakes and blinks.'] }; for (const q of LIST) [q.far, q.look, q.ahead, q.say] = N[q.id]; }
{
  const T = THREE, S = Math.sin, C = Math.cos, calm = matchMedia('(prefers-reduced-motion:reduce)').matches, sm = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); }, LOOP = ['stand', 'walk', 'run'], el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
  let R = null; try { R = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.02; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; } catch (e) {}
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(24, 1, .1, 60), sun = new T.DirectionalLight(Kit.col('#fff0d8'), 2.5), hold = new T.Group(), floor = new T.Mesh(new T.CircleGeometry(10, 48), new T.ShadowMaterial({ opacity: .22 }));
  sun.position.set(-2.4, 5, 3.4); sun.castShadow = true; sun.shadow.mapSize.set(1536, 1536); Object.assign(sun.shadow.camera, { left: -2.9, right: 2.9, top: 3.4, bottom: -2.4, near: .5, far: 14 }); sun.shadow.bias = -.0008; sun.shadow.normalBias = .02; floor.rotation.x = -Math.PI / 2; floor.receiveShadow = true;
  /* Small tufts that pass by while it walks */
  const N = 46, tm = new T.MeshStandardMaterial({ roughness: .8 }), tufts = new T.InstancedMesh(new T.ConeGeometry(.02, .06, 5).translate(0, .025, 0), tm, N), M4 = new T.Matrix4(), rnd = i => Math.abs((S(i * 91.7) * 43758.5) % 1); tufts.frustumCulled = false; hold.add(tufts); scene.add(sun, new T.HemisphereLight(Kit.col('#ffffff'), Kit.col('#a99a90'), .85), hold, floor);
  const views = []; let size = '';
  function view(box, q, old, label) {
    const cv = el('canvas'), v = { q, old, cv, span: el('span', '', 'Loading…'), yaw: .8, way: 0, seen: false, zoom: 0, lift: 0, ahead: 0 }; let g = null; cv.tabIndex = 0; cv.setAttribute('role', 'img'); cv.setAttribute('aria-label', label + '. Drag or use the arrow keys to turn it.'); box.append(cv, v.span);
    cv.onpointerdown = e => { g = e.clientX; try { cv.setPointerCapture(e.pointerId); } catch (_) {} }; cv.onpointermove = e => { if (g != null) { v.yaw += (e.clientX - g) * .012; g = e.clientX; } }; cv.onpointerup = cv.onpointercancel = () => g = null; cv.onkeydown = e => { const d = { ArrowLeft: -.3, ArrowRight: .3 }[e.key]; if (d) { v.yaw += d; e.preventDefault(); } }; cv._v = v; views.push(v); io.observe(cv); return v;
  }
  /* Today's pet with today's movements */
  function today(v, t) {
    const q = v.q, G = v.G, B = G.userData.K, m = q.move; for (const n in B) { B[n].scale.setScalar(1); B[n].rotation.set(0, 0, 0); } G.position.set(0, 0, 0); G.rotation.set(0, 0, 0); v.f1.visible = v.f2.visible = false; const go = m == 'walk' || m == 'run' ? sm(t / .4) : 0; G.position.y = Moves.pose(G, v.gait, calm && LOOP.includes(m) ? 1 : t, go); v.speed = go * .95;
    if (m == 'attack') { if (q.id == 'griffin' && t < 1) G.position.y += Math.max(0, 1 - ((t - .5) / .5) ** 2) * G.userData.d.size[4] * 1.18; B.head.rotation.x -= .22 * S(Math.min(1, t / 1.7) * Math.PI); }
    else if (m == 'trick') { const L = DATA.long[q.id] || 2.6; if (t < L) { v.f1.visible = true; v.f1.children.forEach(o => o.visible = false); Moves.trick(G, q.id, t / L, v.f1); } } else if (m == 'trick2' && t < 4) { v.f2.visible = true; v.f2.children.forEach(o => o.visible = false); Moves.trick2(G, q.r, t / 4, v.f2, {}); }
  }
  function draw(v, now, dt) {
    const w = v.cv.clientWidth, h = v.cv.clientHeight; if (!w || !v.G) return; const p = Math.min(2, devicePixelRatio || 1), W = Math.round(w * p), H = Math.round(h * p); if (v.cv.width != W || v.cv.height != H) { v.cv.width = W; v.cv.height = H; } if (size != W + 'x' + H) { size = W + 'x' + H; R.setSize(W, H, false); cam.aspect = W / H; cam.updateProjectionMatrix(); }
    const q = v.q, t = now - q.t0, m = q.move, G = v.G, u = G.userData; if (v.old) today(v, t); else {
      const K = u.K; if (v.was != m + q.t0) { v.was = m + q.t0; v.snap = Object.keys(K).map(n => [K[n], K[n].quaternion.clone(), K[n].position.clone()]); v.from = now; }
      u.speed = 0; Rig.pose(G, m, calm && LOOP.includes(m) ? 1 : t); Rig.show(v.fx, G, m, t); v.speed = u.speed; const k = sm((now - v.from) / .28); if (k < 1 && !calm) for (const [b, a, s] of v.snap) { b.quaternion.slerp(a, 1 - k); b.position.lerp(s, 1 - k); }
    }
    v.way += (v.speed || 0) * dt; tm.color.copy(q.tuft); for (let i = 0; i < N; i++) { const z = 3.6 - ((v.way + rnd(i) * 5.8) % 5.8), x = (rnd(i + 60) - .5) * 5.4, e = Math.min(1, (3.1 - Math.hypot(x, z * .9 - .2)) * 1.6), s = Math.max(0, e) * (Math.abs(x) < .3 ? .5 : 1) * (.7 + rnd(i + 9)); M4.makeScale(s, s, s).setPosition(x, 0, z); tufts.setMatrixAt(i, M4); } tufts.instanceMatrix.needsUpdate = true;
    const ease = (a, b, s) => a + (b - a) * Math.min(1, dt * s); v.zoom = ease(v.zoom, q.zoom[m] || 0, 5); v.ahead = ease(v.ahead, m == 'attack' && !v.old ? q.ahead : 0, 5); const fly = q.id == 'griffin' ? m == 'trick' ? .5 : .82 : .45; v.lift = ease(v.lift, Math.max(0, G.position.y) * fly, 14);
    for (const o of [...hold.children]) if (o != tufts) hold.remove(o); hold.add(v.g); hold.rotation.y = v.yaw; hold.position.set(-S(v.yaw) * v.ahead, 0, -C(v.yaw) * v.ahead); const D = (q.far + v.zoom) * Math.max(1, 1.18 / (W / H)), L = q.look + .08 * v.zoom + v.lift; cam.position.set(0, L + D * .2, D * .98); cam.lookAt(0, L, 0); R.render(scene, cam); const c = v.cv.getContext('2d'); c.clearRect(0, 0, W, H); c.drawImage(R.domElement, 0, 0);
  }
  const get = f => fetch(f).then(r => { if (!r.ok) throw Error(f); return r; }), io = new IntersectionObserver(L => { for (const e of L) e.target._v.seen = e.isIntersecting; }, { rootMargin: '60px' });
  function play(q, m, now) { q.move = m; q.t0 = now; if (LOOP.includes(m)) q.base = m; for (const b of q.B) b.setAttribute('aria-pressed', b.dataset.m == m); }
  for (const [i, q] of LIST.entries()) {
    const s = el('section'), d = el('div'), hd = el('header'), ti = el('div'); s.id = q.id; s.style.setProperty('--c', q.c); s.style.setProperty('--l', q.l); ti.append(el('h2', '', q.n), el('p', '', q.realm)); hd.append(ti); if (!i) hd.append(el('h1', '', FIRST ? 'Original pets, better movement' : 'Heroic pets of the ten realms')); const bar = el('div', 'bar'); q.tuft = Kit.col(q.l).multiplyScalar(.55); q.move = q.base = 'stand'; q.t0 = 0;
    q.B = [['stand', 'Stand'], ['walk', 'Walk'], ['run', 'Run'], ['attack', q.t[0], 'Attack'], ['trick', q.t[1], 'Trick 1'], ['trick2', q.t[2], 'Trick 2']].map(([m, n, k]) => { const b = el('button', '', n); if (k) b.append(el('small', '', k)); b.dataset.m = m; b.setAttribute('aria-pressed', m == 'stand'); b.onclick = () => play(q, m, performance.now() / 1000); bar.append(b); return b; });
    const two = el('div', 'two'), a = el('figure'), b = el('figure', 'old'), va = el('div', 'v'), vb = el('div', 'v'); a.append(va, el('figcaption', '', FIRST ? 'Fixed' : 'New')); b.append(vb, el('figcaption', '', 'In the game now' + (q.id == 'griffin' ? '' : ' (without the ' + (q.id == 'dragon' ? 'flames' : 'fruits') + ' of its attack)'))); two.append(a, b); d.append(hd, el('p', 'say', q.say), bar, two); s.append(d); document.getElementById('all').append(s); q.box = [va, vb];
  }
  async function start() {
    if (!R) { for (const q of LIST) for (const b of q.box) b.append(el('span', '', 'This browser cannot show 3D.')); return; }
    const J = FIRST ? {} : get('pets.json').then(r => r.json());
    for (const q of LIST) { const v = view(q.box[0], q, false, (FIRST ? 'Fixed ' : 'New ') + q.n), o = view(q.box[1], q, true, q.n + ' in the game now'); try {
      const [a, b, j] = await Promise.all([FIRST ? null : get(q.id + '.bin').then(r => r.arrayBuffer()), get(q.id + '-now.bin').then(r => r.arrayBuffer()), J]); v.g = new T.Group(); v.G = FIRST ? refit(b, DATA.pets.files.find(e => e.id == q.id).list.find(e => e.id == 'grown'), q.id) : Rig.load(a, j[q.id]); v.fx = Rig.fx(v.G.userData.d); v.g.add(v.G, v.fx); v.span.hidden = true;
      const f = DATA.pets.files.find(e => e.id == q.id), d = f.list.find(e => e.id == 'grown'); o.g = new T.Group(); o.G = Moves.model(b, { ...d, id: q.id }); o.G.userData.d = d; o.gait = f.gait; o.G.traverse(e => { if (e.isMesh) e.castShadow = true; }); o.f1 = Moves.sparks(q.id); o.f2 = Moves.sparks(q.id, Moves.FX2[q.r]); o.g.add(o.G, o.f1, o.f2); o.span.hidden = true;
    } catch (e) { for (const x of [v, o]) if (!x.G) x.span.textContent = 'Did not load. Reload the page to try again.'; console.error(e); } }
  }
  let last = 0; const frame = now => { const dt = Math.min(.1, now - last); last = now; for (const q of LIST) { const v = views.find(v => v.q == q && !v.old), L = v?.G && !LOOP.includes(q.move) && Rig.long(v.G.userData.d, q.move); if (L && now - q.t0 > L + .15) play(q, q.base, now); } for (const v of views) if (v.seen) draw(v, now, dt); }, loop = ms => { requestAnimationFrame(loop); if (!document.hidden && ms / 1000 - last > .024) frame(ms / 1000); };
  window.__test = { play, frame, views }; start().then(() => window.__ready = true); if (R && !window.__still) requestAnimationFrame(loop);
}
