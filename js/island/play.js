/* The test island: walking, sailing, ship parts, crates and target practice. Plays alone and saves on this device. */
(async () => {
  const T = THREE, K = Kit, I = Isle, $ = i => document.getElementById(i), el = (t, x, c) => { const e = document.createElement(t); if (x != null) e.textContent = x; if (c) e.className = c; return e; };
  const KEY = 'tr-island', clamp = (v, a, b) => Math.max(a, Math.min(b, v)), num = (v, d) => typeof v == 'number' && isFinite(v) ? v : d, turn = (a, b, k) => a + Math.atan2(Math.sin(b - a), Math.cos(b - a)) * k;
  // Saved state
  let old = {}; try { old = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) {}
  const parts = {}; for (const p of PARTS) parts[p.k] = clamp(num(old.parts?.[p.k], 1) | 0, 1, 10);
  const HOME = { x: 2.35, z: 6.6, a: -.35 }, me = { x: num(old.x, .5), z: num(old.z, 3.6), a: num(old.a, 0), y: 0, moving: false }, ship = { x: num(old.sx, HOME.x), z: num(old.sz, HOME.z), a: num(old.sa, HOME.a), v: 0 };
  let aboard = !!old.aboard, held = clamp(num(old.held, 0) | 0, 0, 10), brought = num(old.brought, 0) | 0, saved = '';
  function save() { const s = JSON.stringify({ x: +me.x.toFixed(2), z: +me.z.toFixed(2), a: +me.a.toFixed(2), sx: +ship.x.toFixed(2), sz: +ship.z.toFixed(2), sa: +ship.a.toFixed(2), aboard, held, brought, parts }); if (s != saved) try { localStorage.setItem(KEY, saved = s); } catch (e) {} }
  addEventListener('pagehide', save); document.addEventListener('visibilitychange', () => document.hidden && save()); setInterval(save, 2000);
  // Scene
  let R; try { R = new T.WebGLRenderer({ canvas: $('c'), antialias: true, powerPreference: 'high-performance' }); await K.load(); } catch (e) { console.error(e); $('load').lastChild.textContent = 'This device could not start the 3D world. Reload, or try another browser.'; return; }
  let dpr = Math.min(2, devicePixelRatio || 1); R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.02; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; R.shadowMap.autoUpdate = false;
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(32, 1, .5, 220); scene.background = K.col('#2b180d'); scene.fog = new T.Fog(K.col('#2b180d'), 60, 130);
  const sun = new T.DirectionalLight(K.col('#ffe2b8'), 3); sun.position.set(-18, 34, 14); sun.castShadow = true; sun.shadow.mapSize.set(4096, 4096); const sh = sun.shadow.camera; sh.left = sh.bottom = -19; sh.right = sh.top = 19; sh.near = 5; sh.far = 80; sun.shadow.bias = -.0005; sun.shadow.normalBias = .03; sun.shadow.radius = 3; scene.add(sun, new T.HemisphereLight(K.col('#c4ad98'), K.col('#6b4a30'), .9));
  const world = I.build(scene);
  const blobTex = K.canvas((x, w) => { const g = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, '#000a'); g.addColorStop(.6, '#0006'); g.addColorStop(1, '#0000'); x.fillStyle = g; x.fillRect(0, 0, w, w); }, 64, 64);
  const blob = (w, h) => { const m = new T.Mesh(new T.PlaneGeometry(w, h).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ map: blobTex, transparent: true, depthWrite: false })); m.renderOrder = 2; scene.add(m); return m; };
  const hero = Folk.knight(), heroShade = blob(.42, .42), levi = Folk.leviathan(), leviShade = blob(9, 3); scene.add(hero, levi);
  let boat = null, boatShade = null; const SC = .92;
  function refit() { if (boat) { scene.remove(boat, boatShade); K.free(boat); boatShade.geometry.dispose(); boatShade.material.dispose(); } boat = buildShip(parts); boat.scale.setScalar(SC); scene.add(boat); const s = boat.userData.size; boatShade = blob(s.L * SC * 1.35, s.W * SC * 2); hud(); }
  const wake = [...Array(22)].map(() => { const m = new T.Mesh(new T.CircleGeometry(.16, 10).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false })); m.position.y = .03; m.renderOrder = 1; scene.add(m); return { m, t: 9 }; }); let wakeAt = 0, wakeN = 0;
  const ring = new T.Mesh(new T.RingGeometry(.16, .21, 28).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ color: 0xffe08a, transparent: true, opacity: .9, depthTest: false })); ring.renderOrder = 6; scene.add(ring);
  // Things at sea
  const floats = [[-5, 9], [7, 7.5], [-8, 1], [9.5, 1.5], [4, -9], [-6, -9], [-13, -5], [16, -3], [-3, 15], [8, 16]].map(([x, z], i) => { const g = K.make(() => { K.put(['crate_A_big', 'barrel', 'crate_B_big'][i % 3], 0, 0, { s: 1.7, y: -.12 }); }); g.position.set(x, 0, z); scene.add(g); return { g, x, z, back: 0 }; });
  const marks = [[-10, 13.5], [12.5, 2.8], [1, -12], [-15, -9], [18, 3]].map(([x, z]) => { const g = K.make(() => { for (let i = 0; i < 5; i++) K.add(new T.CylinderGeometry(.09, .09, 1, 8), i % 2 ? '#8a5a34' : '#a97444', 0, .02, -.36 + i * .18, o => o.rotation.z = Math.PI / 2); K.put('target', 0, 0, { s: 3, y: .08 }); }); g.position.set(x, 0, z); scene.add(g); return { g, x, z, back: 0 }; });
  const balls = [], splash = []; let hits = 0;
  // Moving
  const target = { on: false, x: 0, z: 0 }, keys = {}, ptr = {}; let zoom = 1, pinch = 0, look = { x: me.x, z: me.z }, dist = 9, panelOpen = false;
  function walk(dt) {
    let dx = (keys.d || keys.arrowright ? 1 : 0) - (keys.a || keys.arrowleft ? 1 : 0), dz = (keys.s || keys.arrowdown ? 1 : 0) - (keys.w || keys.arrowup ? 1 : 0); if (dx || dz) target.on = false; else if (target.on) { dx = target.x - me.x; dz = target.z - me.z; if (Math.hypot(dx, dz) < .06) { target.on = false; dx = dz = 0; } }
    const n = Math.hypot(dx, dz); me.moving = false; if (!n) return; const v = 1.55 * dt, was = [me.x, me.z]; dx *= v / n; dz *= v / n;
    const ok = (x, z) => { const h = I.ground(x, z), rise = h - I.ground(me.x, me.z); return h > .03 && Math.abs(rise) < .02 + 1.45 * Math.hypot(x - me.x, z - me.z); };
    for (const [x, z] of [[me.x + dx, me.z + dz], [me.x + dx, me.z], [me.x, me.z + dz]]) if (ok(x, z)) { let px = x, pz = z; for (let pass = 0; pass < 2; pass++) for (const s of I.solid) { const a = px - s[0], b = pz - s[1], d = Math.hypot(a, b), r = s[2] + .07; if (d < r && d > 0) { px = s[0] + a / d * r; pz = s[1] + b / d * r; } } const deepIn = (x, z) => I.solid.some(s => Math.hypot(s[0] - x, s[1] - z) < s[2]); if (ok(px, pz) && (!deepIn(px, pz) || deepIn(me.x, me.z))) { me.x = px; me.z = pz; break; } }
    const gone = Math.hypot(me.x - was[0], me.z - was[1]); me.moving = gone > v * .2; me.a = turn(me.a, Math.atan2(dx, dz), Math.min(1, dt * 14)); if (!me.moving && target.on && (target.stuck = (target.stuck || 0) + dt) > .5) target.on = false; else if (me.moving) target.stuck = 0;
  }
  const deep = (x, z) => { const s = boat.userData.size, r = s.L * SC * .5, c = Math.cos(ship.a), n = Math.sin(ship.a); for (const k of [-1, 0, 1]) { const px = x + c * r * k, pz = z - n * r * k; if (Math.hypot(px, pz) > I.SEA - .45 || I.height(px, pz) > -.5 || (Math.abs(px - I.DOCK.x) < .75 && pz > 4 && pz < I.DOCK.z1 + .35)) return false; } return true; };
  const speed = () => 2.1 + .32 * parts.sails;
  function sail(dt) {
    let want = null; const kx = (keys.d || keys.arrowright ? 1 : 0) - (keys.a || keys.arrowleft ? 1 : 0), kz = (keys.s || keys.arrowdown ? 1 : 0) - (keys.w || keys.arrowup ? 1 : 0); if (kx || kz) { target.on = false; want = Math.atan2(-kz, kx); } else if (target.on) { const dx = target.x - ship.x, dz = target.z - ship.z; if (Math.hypot(dx, dz) < .7) target.on = false; else want = Math.atan2(-dz, dx); }
    if (want != null) { const off = Math.atan2(Math.sin(want - ship.a), Math.cos(want - ship.a)); ship.turn = clamp(off * 2, -1.5, 1.5); ship.v += (speed() * (Math.abs(off) > 1.6 ? .35 : 1) - ship.v) * Math.min(1, dt * 1.1); } else { ship.v *= Math.exp(-dt * .9); ship.turn = 0; }
    const pa = ship.a; ship.a += (ship.turn || 0) * dt; if (!deep(ship.x, ship.z)) ship.a = pa;
    const nx = ship.x + Math.cos(ship.a) * ship.v * dt, nz = ship.z - Math.sin(ship.a) * ship.v * dt; if (deep(nx, nz)) { ship.x = nx; ship.z = nz; ship.stuck = 0; } else { ship.v *= .8; ship.stuck = (ship.stuck || 0) + dt; // slide along the shore, and back off if wedged
      const n = I.near(ship.x, ship.z), ax = ship.x - n.I.x, az = ship.z - n.I.z, d = Math.hypot(ax, az) || 1, out = Math.hypot(ship.x, ship.z) > I.SEA - 3 ? -1 / Math.hypot(ship.x, ship.z) : 1 / d, bx = out < 0 ? ship.x : ax, bz = out < 0 ? ship.z : az; if (want != null || ship.stuck > .3) { ship.x += bx * out * dt * .9; ship.z += bz * out * dt * .9; } }
    for (const f of floats) if (!f.back && Math.hypot(f.x - ship.x, f.z - ship.z) < .75 + boat.userData.size.L * .3) { if (held < parts.cargo) { held++; f.back = 14; f.g.visible = false; hud(); toast('Picked up a crate. ' + held + ' of ' + parts.cargo + '.'); } else if (!f.told) { f.told = true; setTimeout(() => f.told = false, 6000); toast('Your hold is full. Sail home to unload, or upgrade Cargo.'); } }
  }
  const range = () => 3.2 + .55 * parts.guns, aim = () => marks.filter(m => !m.back).map(m => ({ m, d: Math.hypot(m.x - ship.x, m.z - ship.z) })).sort((a, b) => a.d - b.d)[0];
  let ready = 0; function fire() { const t = aim(); if (!t || t.d > range() || ready > 0) return; ready = 1.1; const n = Math.ceil(parts.guns / 2); for (let i = 0; i < n; i++) { const b = new T.Mesh(new T.SphereGeometry(.06 + .004 * parts.guns, 10, 8), new T.MeshStandardMaterial({ color: 0x222226, roughness: .4 })); scene.add(b); balls.push({ b, t: -i * .09, m: t.m, x: ship.x, z: ship.z, last: i == n - 1, dx: (i - (n - 1) / 2) * .14 }); } }
  function puff(x, z, c, n = 9) { for (let i = 0; i < n; i++) { const m = new T.Mesh(new T.SphereGeometry(.07, 6, 5), new T.MeshBasicMaterial({ color: c, transparent: true })); m.position.set(x, .1, z); scene.add(m); splash.push({ m, t: 0, vx: Math.cos(i * 2.4) * (.5 + i * .1), vz: Math.sin(i * 2.4) * (.5 + i * .1), vy: 2 + (i % 3) * .5 }); } }
  // Buttons
  let tt; const toast = m => { const t = $('toast'); t.textContent = m; t.hidden = false; clearTimeout(tt); tt = setTimeout(() => t.hidden = true, 3400); };
  function hud() { $('cargo').textContent = ''; $('cargo').append(el('b', 'Crates'), held + ' of ' + parts.cargo); $('level').textContent = ''; $('level').append(el('b', SHIP_NAMES[shipStage(parts)]), 'level ' + shipLevel(parts)); }
  let a1 = null, a2 = null; $('act1').onclick = () => a1 && a1(); $('act2').onclick = () => a2 && a2();
  const landing = () => { const n = I.near(ship.x, ship.z); if (n.d > 3.4) return null; if (!n.I.k && Math.hypot(ship.x - I.DOCK.x, ship.z - 6.2) < 3.6) return { x: I.DOCK.x, z: 6.3, I: n.I, dock: true }; const a = Math.atan2(ship.z - n.I.z, ship.x - n.I.x); for (let r = n.I.R * 1.3; r > .5; r -= .05) { const x = n.I.x + Math.cos(a) * r, z = n.I.z + Math.sin(a) * r; if (I.ground(x, z) > .1 && I.solid.every(s => Math.hypot(s[0] - x, s[1] - z) > s[2] + .1)) return Math.hypot(x - ship.x, z - ship.z) < 2.6 + boat.userData.size.L * .3 ? { x, z, I: n.I } : null; } return null; };
  function acts() {
    let h = '', t1 = '', t2 = ''; a1 = a2 = null;
    if (aboard) { const l = landing(), t = aim(); if (l && ship.v < 2.4) { t1 = 'Go ashore'; a1 = () => ashore(l); h = l.I.n; } else if (t && t.d < range()) { t1 = ready > 0 ? 'Loading…' : 'Fire!'; a1 = fire; h = 'Target in range'; } else h = 'Tap or hold the sea to sail'; if (l && t && t.d < range()) { t2 = 'Fire!'; a2 = fire; } }
    else { const d = Math.hypot(me.x - ship.x, me.z - ship.z); if (d < 2.7 + boat.userData.size.L * .3) { t1 = 'Board your ship'; a1 = board; } else { const n = I.near(me.x, me.z); h = n.I.k ? n.I.n + '. Your ship is waiting at the shore.' : me.z > 3 ? 'Your ship is by the dock' : 'Tap or hold the ground to walk'; } }
    if ($('hint').textContent != h) $('hint').textContent = h; $('hint').hidden = !h; if ($('act1').textContent != t1) $('act1').textContent = t1; $('act1').hidden = !t1; $('act2').textContent = t2; $('act2').hidden = !t2;
  }
  function board() { aboard = true; target.on = false; ship.v = 0; save(); acts(); }
  function ashore(l) { aboard = false; target.on = false; ship.v = 0; me.x = l.x; me.z = l.z; me.a = Math.atan2(l.I.x - l.x, l.I.z - l.z); if (!l.I.k && held) { brought += held; toast('You brought home ' + held + (held == 1 ? ' crate.' : ' crates.') + ' Total: ' + brought + '.'); held = 0; hud(); } save(); acts(); }
  function panel(title, fill, cls) { const p = $('panel'), y = p.scrollTop, same = panelOpen === title; p.textContent = ''; p.className = 'sheet ' + (cls || ''); p.append(el('h2', title)); fill(p); const f = el('div', null, 'foot'), x = el('button', 'Close'); x.onclick = close; f.append(x); p.append(f); p.hidden = false; panelOpen = title; $('acts').hidden = $('side').hidden = true; target.on = false; p.scrollTop = same ? y : 0; }
  function close() { $('panel').hidden = true; panelOpen = false; $('acts').hidden = $('side').hidden = false; }
  function shipPanel() {
    panel('Ship parts', p => {
      p.append(el('p', SHIP_NAMES[shipStage(parts)] + ', level ' + shipLevel(parts) + '. Upgrades are free on this test island.'));
      const q = el('div', null, 'quick'); for (const [t, l] of [['All level 1', 1], ['All level 5', 5], ['All level 10', 10]]) { const b = el('button', t); b.onclick = () => { for (const x of PARTS) parts[x.k] = l; held = Math.min(held, l); refit(); save(); shipPanel(); }; q.append(b); } p.append(q);
      for (const x of PARTS) { const i = el('div', null, 'item'), l = el('div'), two = el('div', null, 'two'), bar = el('div', null, 'bar'); for (let j = 1; j <= 10; j++) bar.append(el('i', null, j <= parts[x.k] ? 'on' : '')); l.append(el('div', x.n + ' ' + parts[x.k]), el('p', x.d), bar); for (const [t, d, n] of [['−', -1, 'Lower '], ['+', 1, 'Upgrade ']]) { const b = el('button', t, d > 0 ? 'go' : ''); b.setAttribute('aria-label', n + x.n); b.disabled = d > 0 ? parts[x.k] >= 10 : parts[x.k] <= 1; b.onclick = () => { const s = shipStage(parts); parts[x.k] += d; held = Math.min(held, parts.cargo); refit(); save(); shipPanel(); if (shipStage(parts) > s) toast('Your ship is now a ' + SHIP_NAMES[shipStage(parts)] + '!'); }; two.append(b); } i.append(l, two); p.append(i); }
    }, 'ship');
  }
  $('bship').onclick = () => panelOpen == 'Ship parts' ? close() : shipPanel();
  $('bhelp').onclick = () => panelOpen == 'How to play' ? close() : panel('How to play', p => { const o = el('ol'); for (const t of ['Tap or hold the ground to walk. Pinch to zoom. On a computer, W A S D and scrolling work too.', 'Walk down to the dock and board your ship. Tap or hold the sea to sail.', 'Sail over floating crates to pick them up, then bring them home.', 'Get close to a target raft and press Fire.', 'Sail up to any island and go ashore.', 'Open Ship parts to try every upgrade. Your spot and ship are saved on this device.']) o.append(el('li', t)); p.append(o, el('p', 'This island is a test of the new look. The Leviathan only swims by for now.')); });
  // Touch, mouse, keys
  const cast = new T.Raycaster(), flat = new T.Plane(new T.Vector3(0, 1, 0), 0), hit = new T.Vector3();
  function point(e) { cast.setFromCamera({ x: e.clientX / innerWidth * 2 - 1, y: 1 - e.clientY / innerHeight * 2 }, cam); flat.constant = aboard ? 0 : -me.y; if (cast.ray.intersectPlane(flat, hit)) { target.on = true; target.x = hit.x; target.z = hit.z; target.stuck = 0; } }
  const c = $('c'); c.addEventListener('pointerdown', e => { if (panelOpen) return close(); ptr[e.pointerId] = e; try { c.setPointerCapture(e.pointerId); } catch (x) {} if (Object.keys(ptr).length == 1) point(e); else target.on = false; });
  c.addEventListener('pointermove', e => { if (!ptr[e.pointerId]) return; ptr[e.pointerId] = e; const p = Object.values(ptr); if (p.length == 2) { const d = Math.hypot(p[0].clientX - p[1].clientX, p[0].clientY - p[1].clientY); if (pinch) zoom = clamp(zoom * pinch / d, .55, 2.4); pinch = d; } else if (p.length == 1) point(e); });
  for (const n of ['pointerup', 'pointercancel']) c.addEventListener(n, e => { delete ptr[e.pointerId]; pinch = 0; }); c.addEventListener('wheel', e => { zoom = clamp(zoom * (1 + e.deltaY * .001), .55, 2.4); }, { passive: true });
  addEventListener('keydown', e => { keys[e.key.toLowerCase()] = 1; if ((e.key == ' ' || e.key == 'Enter') && e.target.tagName != 'BUTTON' && a1 && !panelOpen) a1(); }); addEventListener('keyup', e => { delete keys[e.key.toLowerCase()]; }); addEventListener('blur', () => { for (const k in keys) delete keys[k]; });
  const size = () => { R.setPixelRatio(dpr); R.setSize(innerWidth, innerHeight, false); cam.aspect = innerWidth / innerHeight; cam.updateProjectionMatrix(); }; addEventListener('resize', size); size();
  // Name tags
  const tags = {}, tag = (id, text, x, y, z, cls) => { const t = tags[id] || (tags[id] = $('labels').appendChild(el('div', text, cls))); hit.set(x, y, z).project(cam); const on = hit.z < 1 && Math.abs(hit.x) < 1.1 && Math.abs(hit.y) < 1.1; t.hidden = !on; if (on) t.style.transform = `translate(${((hit.x + 1) / 2 * innerWidth).toFixed(1)}px,${((1 - hit.y) / 2 * innerHeight).toFixed(1)}px) translate(-50%,-100%)`; };
  // Every frame
  let last = 0, sum = 0, count = 0, checks = 0, tick = 0; const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  function draw(ms) {
    const t = ms / 1000, dt = Math.min(.05, Math.max(0, t - last)), real = t - last; last = t; K.time.value = calm ? 0 : t; tick++;
    if (!panelOpen) aboard ? sail(dt) : walk(dt); else { me.moving = false; ship.v *= .95; } ready -= dt;
    // Player piece
    const s = boat.userData.size, bob = calm ? 0 : Math.sin(t * 1.5) * .025, tilt = calm ? 0 : Math.sin(t * 1.1) * .025; boat.position.set(ship.x, .1 + bob, ship.z); boat.rotation.set(tilt - (aboard ? (ship.turn || 0) * .06 * Math.min(1, ship.v) : 0), ship.a, tilt * .6, 'YXZ'); boatShade.position.set(ship.x + .2, .02, ship.z - .15); boatShade.rotation.y = ship.a;
    if (aboard) { hit.set(s.helm, s.deck + .02, 0); boat.updateMatrixWorld(); boat.localToWorld(hit); hero.position.copy(hit); hero.rotation.set(0, ship.a + Math.PI / 2, 0); me.x = ship.x; me.z = ship.z; me.y = hit.y; } else { const y = I.ground(me.x, me.z); me.y += (y - me.y) * Math.min(1, dt * 16); hero.position.set(me.x, me.y, me.z); hero.rotation.set(0, me.a, 0); }
    heroShade.visible = !aboard; heroShade.position.set(me.x + .03, me.y + .015, me.z - .02); const w = me.moving ? Math.sin(t * 13) * .75 : 0; hero.userData.L[0].rotation.x = w; hero.userData.L[1].rotation.x = -w; hero.userData.A[0].rotation.x = -w * .7; hero.userData.A[1].rotation.x = w * .7; if (me.moving) hero.position.y += Math.abs(Math.sin(t * 13)) * .025;
    boat.userData.flags.forEach((f, i) => { const p = f.geometry.attributes.position; for (let j = 0; j < p.count; j++) p.setZ(j, Math.sin(t * 6 + p.getX(j) * 14 + i) * .035 * Math.min(1, -p.getX(j) * 5)); p.needsUpdate = true; });
    if (!calm) world.fan.rotation.z = t * .8;
    // Wake
    if (aboard && ship.v > .5 && t > wakeAt) { wakeAt = t + .12; const q = wake[wakeN++ % wake.length], d = s.L * SC * .42; q.t = 0; q.m.position.x = ship.x - Math.cos(ship.a) * d; q.m.position.z = ship.z + Math.sin(ship.a) * d; } for (const q of wake) { q.t += dt; q.m.scale.setScalar(1 + q.t * 1.6); q.m.material.opacity = Math.max(0, .32 - q.t * .15); q.m.visible = q.t < 2.2; }
    // Crates, targets, cannon balls
    floats.forEach((f, i) => { if (f.back) { f.back -= dt; if (f.back <= 0) { f.back = 0; f.g.visible = true; } } f.g.position.y = Math.sin(t * 1.6 + i) * .04; f.g.rotation.set(Math.sin(t + i) * .12, i, Math.cos(t * .9 + i) * .1); });
    marks.forEach((m, i) => { if (m.back) { m.back -= dt; if (m.back <= 0) m.back = 0; } m.g.position.y = m.back ? Math.max(-2, (m.back - 9) * 1.6) : Math.sin(t * 1.3 + i) * .04; m.g.rotation.y = Math.atan2(ship.x - m.x, ship.z - m.z); });
    for (let i = balls.length - 1; i >= 0; i--) { const q = balls[i]; q.t += dt * 1.5; const u = Math.max(0, q.t); q.b.visible = q.t > 0; q.b.position.set(q.x + (q.m.x + q.dx - q.x) * u, .4 + Math.sin(u * Math.PI) * 1.3, q.z + (q.m.z - q.z) * u); if (q.t >= 1) { scene.remove(q.b); q.b.geometry.dispose(); q.b.material.dispose(); balls.splice(i, 1); puff(q.m.x + q.dx, q.m.z, q.last ? 0xffc83d : 0xeafcff); if (q.last && !q.m.back) { q.m.back = 9; toast('Direct hit! ' + ++hits + ' so far.'); } } }
    for (let i = splash.length - 1; i >= 0; i--) { const q = splash[i]; q.t += dt; q.m.position.x += q.vx * dt; q.m.position.z += q.vz * dt; q.m.position.y += (q.vy - q.t * 6) * dt; q.m.material.opacity = 1 - q.t / .9; if (q.t > .9) { scene.remove(q.m); q.m.geometry.dispose(); q.m.material.dispose(); splash.splice(i, 1); } }
    // The Leviathan circles the edge
    { const a0 = calm ? 2.2 : t * .045 + 2.2, r = 21.5; levi.userData.parts.forEach((p, i) => { const a = a0 - [0, .13, .235, .31][i]; p.position.set(Math.cos(a) * r, (i ? Math.sin(t * 1.4 - i * .9) * .14 - .05 : Math.sin(t * .9) * .12 - .15), Math.sin(a) * r); p.rotation.y = -a - Math.PI / 2; }); const a = a0 - .15; leviShade.position.set(Math.cos(a) * r, .025, Math.sin(a) * r); leviShade.rotation.y = -a - Math.PI / 2; }
    ring.visible = target.on && !panelOpen; ring.position.set(target.x, (aboard ? 0 : Math.max(.02, I.ground(target.x, target.z))) + .04, target.z); ring.scale.setScalar((aboard ? 2.2 : .8) * (1 + .1 * Math.sin(t * 6)));
    // Camera: close on foot, further back at sea, and showing the ship while you upgrade it
    const yard = panelOpen == 'Ship parts', tall = Math.max(1, Math.min(1.7, .82 / cam.aspect)), fx = yard ? ship.x : me.x, fz = yard ? ship.z : me.z, want = yard ? 4.4 + s.L * 2.1 : (aboard ? 13 + s.L * 1.2 : 8.4) * zoom, k = Math.min(1, dt * 5); look.x += (fx - look.x) * k; look.z += (fz - look.z) * k; dist += (want * tall - dist) * k;
    const up = yard ? .5 : .66, y0 = yard ? .55 - dist * .15 : aboard ? .3 : me.y + .2; cam.position.set(look.x + dist * .16, y0 + dist * up, look.z + dist * .78); cam.lookAt(look.x, y0, look.z);
    if (tick % 6 == 0 && !panelOpen) acts(); cam.updateMatrixWorld(); tag('me', 'You', hero.position.x, hero.position.y + .72, hero.position.z, 'me'); if (yard) tags.me.hidden = true; if (!aboard) { tag('sh', 'Your ship', ship.x, 2.1, ship.z); if (Math.hypot(me.x - ship.x, me.z - ship.z) < 2.2 || yard) tags.sh.hidden = true; } else if (tags.sh) tags.sh.hidden = true; for (const l of I.LANDS) { tag('l' + l.k, l.n, l.x, l.k ? 2.6 : 5.2, l.z); if (!aboard) tags['l' + l.k].hidden = true; }
    R.render(scene, cam);
    // Keep it smooth: lower the sharpness if this device is struggling
    if (real < .5) { sum += real; count++; } if (sum > 1.5) { const f = count / sum; $('fps').textContent = Math.round(f) + ' fps'; if (++checks > 1 && f < 40 && dpr > 1) { dpr = Math.max(1, dpr - .25); size(); checks = 0; } sum = count = 0; }
    window.isle = { run: (n, d = .033) => { while (n--) { aboard ? sail(d) : walk(d); ready -= d; } acts(); }, me, ship, parts, target, acts: () => [$('act1').textContent, $('hint').textContent], calls: R.info.render.calls, tris: R.info.render.triangles, aboard, held, dpr };
  }
  // A saved spot can end up inside something after the island changes
  if (!aboard && (I.ground(me.x, me.z) < .03 || I.solid.some(s => Math.hypot(s[0] - me.x, s[1] - me.z) < s[2] - .05))) { me.x = .5; me.z = 3.6; } me.y = I.ground(me.x, me.z); refit(); if (!deep(ship.x, ship.z)) Object.assign(ship, HOME); look.x = me.x; look.z = me.z;
  R.shadowMap.needsUpdate = true; const hide = [boat, hero, levi, ...floats.map(f => f.g), ...marks.map(m => m.g)]; hide.forEach(o => o.visible = false); R.render(scene, cam); hide.forEach(o => o.visible = true);
  requestAnimationFrame(function loop(ms) { requestAnimationFrame(loop); draw(ms); }); $('load').style.opacity = 0; setTimeout(() => $('load').remove(), 600); if (old.parts) toast('Welcome back. You are right where you left off.');
})();
