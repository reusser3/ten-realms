/* The heroic pets, each next to the first design. They are in the game (assets/pets/heroic). Add a new one to LIST and its moves-<name>.js to index.html.
   far: how far the camera is, look: how high it aims, ahead: how much room the attack needs in front, side: how wide a trick goes */
/* The page of the first pets with better movements (../original/index.html) sets FIRST and uses this file too */
const FIRST = !!window.FIRST, LIST = [
  { id: 'snail', r: 0, n: 'Giant snail', realm: 'Mushroom forest', c: '#5a3188', l: '#e6d8f6', far: 5.1, look: .76, ahead: 0, zoom: { attack: .9, trick: .3, trick2: 2.2 }, t: ['Slime pool', 'Shell spin', 'Bubble trail'],
    say: 'A knight with a castle on its back: a real spiral shell with light in its groove and golden-tipped thorns, mushrooms on top, plates of armor down its neck and tail, and a visor over each eye.' },
  { id: 'griffin', r: 1, n: 'Griffin', realm: 'Greek and Roman', c: '#1c4b84', l: '#d6e6f7', far: 4.95, look: .74, ahead: 0, zoom: { attack: 2.1, trick: 2.1, trick2: 1.5 }, t: ['Sky dive', 'Loop the loop', 'Royal bow'],
    say: 'The one you picked first: a deep chest, huge wings, swept horns, thorns on its front legs and a fierce brow.' },
  { id: 'dragon', r: 2, n: 'River dragon', realm: 'Chinese temple', c: '#8a231c', l: '#f8dcd2', far: 5.2, look: .86, ahead: .95, zoom: { attack: 1.5, trick: 2.1, trick2: 1.3 }, t: ['Dragon fire', 'Dragon dance', 'Pearl juggle'],
    say: 'Longer and stronger, with overlapping scales, a flame mane down its whole back, three-point antlers, fangs and whiskers that drift.' },
  { id: 'toucan', r: 3, n: 'Giant toucan', realm: 'Jungle', c: '#235c2c', l: '#dcefcf', far: 4.35, look: .82, ahead: .75, zoom: { attack: 1.7, trick: 2.1, trick2: .9 }, t: ['Fruit cannon', 'Fruit toss', 'Beak drum'],
    say: 'Tall and broad, with a saw-edged rainbow beak, a wild crest, big talons and wings that hang like a cloak until it opens them.' },
  { id: 'scorpion', r: 4, n: 'Armored scorpion', realm: 'Desert', c: '#8a4f14', l: '#fbe6bd', far: 6.1, look: 1.0, ahead: .2, zoom: { attack: .3, trick: 1.1, trick2: .6 }, t: ['Venom sting', 'Sand dive', 'Claw clap'],
    say: 'Overlapping blue plates with golden rims, big toothed claws that open and close, and a tall armored tail with glowing venom.' },
  { id: 'mammoth', r: 5, n: 'Woolly mammoth', realm: 'Viking', c: '#3d566c', l: '#dfe9f1', far: 6.4, look: .96, ahead: .3, zoom: { attack: 1.0, trick: .5, trick2: .4 }, t: ['Ice stomp', 'Snow blast', 'Trunk lift'],
    say: 'A mountain of long wool with braids in golden rings, giant tusks in iron and gold bands, a forged plate with an ice gem on its brow and a red saddle cloth. In Trunk lift, the blue figure stands for the player.' },
  { id: 'parrot', r: 6, n: 'Giant parrot', realm: 'Pirate cove', c: '#6a2f3c', l: '#f3dcd6', far: 4.7, look: .86, ahead: .75, zoom: { attack: 1.9, trick: 1.7, trick2: 1.7 }, t: ['Cannonball', 'Copycat', 'Treasure toss'],
    say: 'A battle macaw with a tall golden crest, a hooked beak that opens, wings in red, gold and blue, a very long tail and gold rings on its legs.' },
  { id: 'rhino', r: 7, n: 'Ember rhino', realm: 'Volcano forge', c: '#3b3038', l: '#f2d6c6', far: 5.2, look: .82, ahead: 0, zoom: { attack: .6, trick: 1.1, trick2: 1.0 }, t: ['Fire charge', 'Fire stomp', 'Smoke rings'],
    say: 'Armor of steel plates with rivets, and under it a body of lava that glows through every gap, with flames along its back and two molten horns.' },
  { id: 'manta', r: 8, n: 'Wind manta', realm: 'Sky islands', c: '#1f6ca8', l: '#dcefff', far: 6.0, look: .92, ahead: .75, zoom: { attack: .9, trick: 1.0, trick2: 1.9 }, t: ['Chain lightning', 'Barrel roll', 'Cloud writing'],
    say: 'It carries a storm: wide swept wings with wind swirls and glowing lightning, feathers of cloud along the back edge, and a tail with a bolt.' },
  { id: 'seahorse', r: 9, n: 'Giant seahorse', realm: 'Undersea', c: '#0c6a6c', l: '#d3f1ec', far: 6.4, look: 1.24, ahead: .8, zoom: { attack: 1.0, trick: 1.0, trick2: 1.4 }, t: ['Bubble trap', 'Bubble show', 'Tail twirl'],
    say: 'A knight in armor: rings of plates with golden thorns, a crown of coral, big fins like wings, and a glowing pearl on its chest.' }].filter(q => !window.FIRST || ['dragon', 'toucan', 'griffin'].includes(q.id));
if (FIRST) { const N = { dragon: [4.3, .62, .75, 'Its legs have knees and really step, its body bends in waves from head to tail, and it runs, looks around, stretches and blinks. It was made without a mouth that opens, so the fire comes from its nose.'], toucan: [3.95, .60, .6, 'It walks with bending legs and a steady head, hangs its wings down, flaps when it runs, and looks around, cleans its feathers and blinks. Its beak is one piece, so it cannot open.'], griffin: [4.75, .72, 0, 'Its legs have knees and really step, it gallops, dives with folded wings and bows on one knee. Standing, it looks around, cleans a wing, stretches, shakes and blinks.'] }; for (const q of LIST) [q.far, q.look, q.ahead, q.say] = N[q.id]; }
{
  const T = THREE, S = Math.sin, C = Math.cos, calm = matchMedia('(prefers-reduced-motion:reduce)').matches, sm = u => { u = Math.max(0, Math.min(1, u)); return u * u * (3 - 2 * u); }, LOOP = ['stand', 'walk', 'run'], el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x) e.textContent = x; return e; };
  let R = null; try { R = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.02; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; /* nothing shows under the ground */ R.clippingPlanes = [new T.Plane(new T.Vector3(0, 1, 0), .03)]; } catch (e) {}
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
      const K = u.K; if (v.was != m + q.t0) { const fresh = v.was === ''; v.was = m + q.t0; v.snap = fresh ? [] : Object.keys(K).map(n => [K[n], K[n].quaternion.clone(), K[n].position.clone()]); v.from = now; }
      u.speed = 0; Rig.pose(G, m, calm && LOOP.includes(m) ? 1 : t); Rig.show(v.fx, G, m, t); v.speed = u.speed; const k = sm((now - v.from) / .28); if (k < 1 && !calm) for (const [b, a, s] of v.snap) { b.quaternion.slerp(a, 1 - k); b.position.lerp(s, 1 - k); }
    }
    v.way += (v.speed || 0) * dt; tm.color.copy(q.tuft); for (let i = 0; i < N; i++) { const z = 3.6 - ((v.way + rnd(i) * 5.8) % 5.8), x = (rnd(i + 60) - .5) * 5.4, e = Math.min(1, (3.1 - Math.hypot(x, z * .9 - .2)) * 1.6), s = Math.max(0, e) * (Math.abs(x) < .3 ? .5 : 1) * (.7 + rnd(i + 9)); M4.makeScale(s, s, s).setPosition(x, 0, z); tufts.setMatrixAt(i, M4); } tufts.instanceMatrix.needsUpdate = true;
    const ease = (a, b, s) => a + (b - a) * Math.min(1, dt * s); v.zoom = ease(v.zoom, q.zoom[m] || 0, 5); v.ahead = ease(v.ahead, m == 'attack' && !v.old ? q.ahead : 0, 5); const fly = q.id == 'griffin' ? m == 'trick' ? .5 : .82 : .45; v.lift = ease(v.lift, Math.max(0, G.position.y) * fly, 14);
    for (const o of [...hold.children]) if (o != tufts) hold.remove(o); hold.add(v.g); hold.rotation.y = v.yaw; hold.position.set(-S(v.yaw) * v.ahead, 0, -C(v.yaw) * v.ahead); const D = (q.far + v.zoom * (v.old ? .5 : 1)) * (v.old ? .86 : 1) * Math.max(1, 1.18 / (W / H)), L = q.look + .08 * v.zoom + v.lift; cam.position.set(0, L + D * .2, D * .98); cam.lookAt(0, L, 0); R.render(scene, cam); const c = v.cv.getContext('2d'); c.clearRect(0, 0, W, H); c.drawImage(R.domElement, 0, 0);
  }
  const get = f => fetch(f).then(r => { if (!r.ok) throw Error(f); return r; }), io = new IntersectionObserver(L => { for (const e of L) e.target._v.seen = e.isIntersecting; }, { rootMargin: '60px' });
  function play(q, m, now) { q.move = m; q.t0 = now; if (LOOP.includes(m)) q.base = m; for (const b of q.B) b.setAttribute('aria-pressed', b.dataset.m == m); }
  for (const [i, q] of LIST.entries()) {
    const s = el('section'), d = el('div'), hd = el('header'), ti = el('div'); s.id = q.id; s.style.setProperty('--c', q.c); s.style.setProperty('--l', q.l); ti.append(el('h2', '', q.n), el('p', '', q.realm)); hd.append(ti); if (!FIRST) { const g = el('div', 'ages'); g.setAttribute('role', 'group'); g.setAttribute('aria-label', 'Age'); q.A = [['baby', 'Baby'], ['teen', 'Teen'], ['grown', 'Grown']].map(([a, n]) => { const b = el('button', '', n); b.dataset.a = a; b.setAttribute('aria-pressed', a == 'grown'); b.onclick = () => grow(q, a); g.append(b); return b; }); hd.append(g); }  const bar = el('div', 'bar'); q.tuft = Kit.col(q.l).multiplyScalar(.55); q.move = q.base = 'stand'; q.t0 = 0;
    q.B = [['stand', 'Stand'], ['walk', 'Walk'], ['run', 'Run'], ['attack', q.t[0], 'Attack'], ['trick', q.t[1], 'Trick 1'], ['trick2', q.t[2], 'Trick 2']].map(([m, n, k]) => { const b = el('button', '', n); if (k) b.append(el('small', '', k)); b.dataset.m = m; b.setAttribute('aria-pressed', m == 'stand'); b.onclick = () => play(q, m, performance.now() / 1000); bar.append(b); return b; });
    const two = el('div', 'two'), a = el('figure'), b = el('figure', 'old'), va = el('div', 'v'), vb = el('div', 'v'); a.append(va, el('figcaption', '', FIRST ? 'Fixed' : 'New')); b.append(vb, el('figcaption', '', (FIRST ? 'Before' : 'The first design') + (q.id == 'griffin' ? '' : ' (its attack without effects)'))); two.append(a, b); d.append(hd, el('p', 'say', q.say), bar, two); s.append(d); document.getElementById('all').append(s); q.box = [va, vb];
  }
  const J = FIRST ? {} : get('pets.json').then(r => r.json());
  async function load(q) {
    if (q.loading) return; q.loading = true; const [v, o] = q.V; for (const x of q.V) x.span.textContent = 'Loading…';
    try {
      const [a, b, j] = await Promise.all([FIRST ? null : get(q.id + '.bin').then(r => r.arrayBuffer()), get(q.id + '-now.bin').then(r => r.arrayBuffer()), J]); v.g = new T.Group(); v.G = FIRST ? refit(b, DATA.pets.files.find(e => e.id == q.id).list.find(e => e.id == 'grown'), q.id) : Rig.load(a, j[q.id]); v.fx = Rig.fx(v.G.userData.d); v.g.add(v.G, v.fx); v.span.hidden = true;
      const f = DATA.pets.files.find(e => e.id == q.id), d = f.list.find(e => e.id == 'grown'); o.g = new T.Group(); o.G = Moves.model(b, { ...d, id: q.id }); o.G.userData.d = d; o.gait = f.gait; o.G.traverse(e => { if (e.isMesh) e.castShadow = true; }); o.f1 = Moves.sparks(q.id); o.f2 = Moves.sparks(q.id, Moves.FX2[q.r]); if (q.r == 7) for (const e of o.f2.children.slice(0, 3)) e.geometry = Moves.ring; o.g.add(o.G, o.f1, o.f2); o.span.hidden = true;
    } catch (e) { q.loading = false; for (const x of q.V) if (!x.G) x.span.textContent = 'Did not load. Scroll away and back to try again.'; console.error(e); }
  }
  /* Another age of the new one */
  async function grow(q, a) {
    const v = q.V?.[0]; if (!v?.G || q.age == a) return; const ask = q.ask = a; for (const b of q.A) b.setAttribute('aria-pressed', b.dataset.a == a);
    try { const n = a == 'grown' ? q.id : q.id + '-' + a, j = await J, G = Rig.load(await get(n + '.bin').then(r => r.arrayBuffer()), j[n]); if (q.ask != ask) return; v.g.remove(v.G); v.G.userData.m.geometry.dispose(); v.G = G; v.g.add(G); v.was = ''; q.age = a; } catch (e) { console.error(e); for (const b of q.A) b.setAttribute('aria-pressed', b.dataset.a == (q.age || 'grown')); }
  }
  const soon = new IntersectionObserver(L => { for (const e of L) if (e.isIntersecting) load(LIST.find(q => q.id == e.target.id)); }, { rootMargin: '500px' });
  if (!R) for (const q of LIST) for (const b of q.box) b.append(el('span', '', 'This browser cannot show 3D.')); else for (const q of LIST) { q.V = [view(q.box[0], q, false, (FIRST ? 'Fixed ' : 'New ') + q.n), view(q.box[1], q, true, q.n + (FIRST ? ' before' : ', the first design'))]; soon.observe(document.getElementById(q.id)); }
  let last = 0; const frame = now => { const dt = Math.min(.1, now - last); last = now; for (const q of LIST) { const v = views.find(v => v.q == q && !v.old), L = v?.G && !LOOP.includes(q.move) && Rig.long(v.G.userData.d, q.move); if (L && now - q.t0 > L + .15) play(q, q.base, now); } for (const v of views) if (v.seen) draw(v, now, dt); }, loop = ms => { requestAnimationFrame(loop); if (!document.hidden && ms / 1000 - last > .024) frame(ms / 1000); };
  window.__test = { grow, play, frame, views, load }; if (R && !window.__still) requestAnimationFrame(loop);
}
