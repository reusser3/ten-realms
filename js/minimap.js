/* The square map in the top right corner, the look "Little houses" that Ethan picked. North is always up, the same as on the big map, and the arrow is you.
   It is a photograph of the real island, taken by the game itself from high up and leaning a bit, so you see the fronts of the houses. A new one is taken
   when something on the island changes. Until it is there, or if a device cannot take it, a drawing stands in, so the map is never empty.
   On foot it shows the island you are on, from the ship it shows the islands around you. Tap it for the big map.
   It lives with the buttons at the side, so it goes away with them: in panels, in mini games and while fishing. */
const Minimap = (() => {
  const T = THREE, box = $('mini'), cv = box.querySelector('canvas'), g = cv.getContext('2d'), WILD_C = ['#4f8a45', '#9a9c98', '#e0c05a', '#9ad7ee', '#a88468'], FOOT = 16, SAIL = 52, SEA_C = '#1d8aa3';
  let span = SAIL, size = 0, at = -9; const shapes = new Map();

  /* ---------- The photographs ---------- */
  /* LEAN is how far the camera leans to the south. The picture is stretched again, so the ground keeps its true size and only what is high moves up: height x UP. */
  const LEAN = .72, UP = Math.tan(LEAN), HALF = { home: 32, wild: 17, arena: 28, trade: 10 }, photos = new Map(), seen = new Map(); let calm1 = null, lastShot = -9, checked = -9, bad = 0;
  /* What an island looks like now, as one line. A new line means a new photograph. */
  function key(l) {
    const count = o => { let n = 0; o?.traverse(q => { if (q.isMesh) n++; }); return n; };
    if (l.kind != 'home') return String(l.own.reduce((n, o) => n + count(o), 0));
    let k = l.flora.kinds.filter(q => q.low).length + (l.board ? 'b' : ''); for (let j = 0; j < PLOTS.length; j++) { const b = built[l.i * 20 + j]; k += '/' + (b?.g ? b.key + (b.g.children.length ? '+' : '') : ''); } return k + '/' + JSON.stringify((l.i === me ? my : players[l.i])?.pl || '');
  }
  /* One picture of island l. It is drawn on the screen of the game just before the real picture, so nobody sees it. */
  function take(l) {
    const c = R.domElement, half = HALF[l.kind], n = Math.min(Math.round(2 * half * (Looks.phone.matches ? 8 : 10)), c.width, c.height), v = half * Math.cos(LEAN), home = l.kind == 'home', was = scene.children.map(o => [o, o.visible]), lit = [], scaled = [];
    if (!calm1) { calm1 = new T.Mesh(new T.PlaneGeometry(2000, 2000).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ color: Kit.col(SEA_C), toneMapped: false, fog: false })); calm1.position.y = .02; calm1.visible = false; scene.add(calm1); was.push([calm1, false]); }
    const ground0 = l.high || l.low, keep = new Set([...l.own, ground0, l.board, sun, sun.target, sky0, calm1, ...(home ? Things.shapesOn(l.i) : [])]), force = new Set([ground0, l.things, l.flora?.g, l.fan, l.water, l.dock, calm1, ...(home ? Things.shapesOn(l.i) : [])]);
    keep.delete(l.storm); if (l.high) keep.delete(l.low); for (const m of mists) keep.delete(m); for (const t of tiles) if (t.land == l) force.add(t.mesh);
    /* the houses are a bit bigger than they are, so you can tell them apart */
    if (home) for (let j = 0; j < PLOTS.length; j++) { const b = built[l.i * 20 + j]?.g; if (b) { keep.add(b); scaled.push([b, b.scale.x]); b.scale.multiplyScalar(j ? 1.5 : 1.15); } }
    for (const [o] of was) { o.visible = keep.has(o) && (o.visible || force.has(o)); if (o.visible) o.traverse(q => { if (q.visible && q.material?.blending === T.AdditiveBlending) { q.visible = false; lit.push(q); } }); }
    if (l.flora) l.flora.update('sail', l.x, l.z);
    const cam1 = new T.OrthographicCamera(-half, half, v, -v, 1, 700), S = sun.shadow.camera, f = scene.fog, w = [f.near, f.far, R.toneMappingExposure, sun.intensity, sun.color.clone(), sky0.intensity, sky0.color.clone(), sky0.groundColor.clone(), Homes.night.value, Kit.night.value];
    cam1.position.set(l.x, 300 * Math.cos(LEAN), l.z + 300 * Math.sin(LEAN)); cam1.up.set(0, 0, -1); cam1.lookAt(l.x, 0, l.z); f.near = 1e4; f.far = 2e4; R.toneMappingExposure = .74;
    /* always by day: at night the map gets darker by itself */
    sun.intensity = DAY.light; sun.color.copy(Kit.col('#ffe2b8')); sky0.intensity = .9; sky0.color.copy(Kit.col('#c4ad98')); sky0.groundColor.copy(Kit.col('#6b4a30')); Homes.night.value = Kit.night.value = 0;
    S.left = S.bottom = -half * 1.15; S.right = S.top = half * 1.15; S.near = 1; S.far = 500; S.updateProjectionMatrix(); sun.shadow.normalBias = .06; sun.position.set(l.x - 90, 190, l.z - 60); sun.target.position.set(l.x, 0, l.z); R.shadowMap.needsUpdate = true;
    const u = n / R.getPixelRatio(), p = photos.get(l) || document.createElement('canvas'); let ok = false;
    try { R.setViewport(0, 0, u, u); R.render(scene, cam1); if (p.width !== n) p.width = p.height = n; const x = p.getContext('2d'); x.drawImage(c, 0, c.height - n, n, n, 0, 0, n, n); /* the corner is water. If it is not, this device did not give us the picture. */ const q = x.getImageData(2, n - 3, 1, 1).data; ok = q[2] > 90 && q[3] > 250; } catch (e) { console.warn('mini map', e); }
    R.setViewport(0, 0, innerWidth, innerHeight); for (const [o, a] of was) o.visible = a; for (const q of lit) q.visible = true; for (const [b, k] of scaled) b.scale.setScalar(k);
    [f.near, f.far, R.toneMappingExposure, sun.intensity] = w; sun.color.copy(w[4]); sky0.intensity = w[5]; sky0.color.copy(w[6]); sky0.groundColor.copy(w[7]); Homes.night.value = w[8]; Kit.night.value = w[9]; shadeAt.n = null; shade(); looked = -9; detail(last);
    if (ok) { photos.set(l, p); bad = 0; at = -9; } else bad++; return ok;
  }
  /* Called at the start of every frame. At most one picture in a second, and only when the island has stood still for a moment. */
  function shoot(t) {
    if (!my || far || mapK > 0 || view != 'play' || Lift.on || Soft.busy || bad > 3 || t - checked < .4 && t >= checked) return; checked = t; if (t - lastShot < 1.1 && t >= lastShot) return;
    const L = aboard ? LANDS.filter(l => Math.abs(l.x - boat.x) < SAIL + HALF[l.kind] && Math.abs(l.z - boat.z) < SAIL + HALF[l.kind]).sort((a, b) => Math.hypot(a.x - boat.x, a.z - boat.z) - Math.hypot(b.x - boat.x, b.z - boat.z)) : [pos.x > 500 ? homeOf(baseOf(pos.x)) : nearLand(pos.x, pos.z).l];
    for (const l of L) { if (locked(l) || !l.own) continue; const k = key(l), q = seen.get(l) || {}; if (q.done === k && photos.has(l)) continue; const calm0 = q.k === k; seen.set(l, { ...q, k }); if (!calm0 || home0(l)) continue; lastShot = t; if (take(l)) seen.set(l, { k, done: k }); return; }
  }
  /* A house that is still popping up */
  const home0 = l => l.kind == 'home' && PLOTS.some((p, j) => { const b = built[l.i * 20 + j]; return b?.g && b.t < 1; });

  /* The shape of an island, in its own small units. Worked out once. */
  function shape(l) {
    let s = shapes.get(l); if (s) return s; s = new Path2D(); const n = 90;
    if (l.kind == 'trade') { s.arc(0, 0, 1.34, 0, TAU); for (let k = 0; k < 5; k++) { const a = TAU / 4 + k * TAU / 5; s.moveTo(0, 0); s.lineTo(Math.cos(a - .08) * 1.7, Math.sin(a - .08) * 1.7); s.lineTo(Math.cos(a + .08) * 1.7, Math.sin(a + .08) * 1.7); s.closePath(); } }
    else { for (let i = 0; i < n; i++) { const a = i / n * TAU - Math.PI, r = edge(l, a); s[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, Math.sin(a) * r); } s.closePath(); }
    shapes.set(l, s); return s;
  }
  const colorOf = l => l.kind == 'home' ? '#' + REALMS[l.i].ground.toString(16).padStart(6, '0') : l.kind == 'wild' ? WILD_C[l.i] : l.kind == 'arena' ? '#ecd9a8' : '#c98a4a';
  /* Where you are on the world map. In a room, that is the building it belongs to. */
  function here() { if (pos.x < 500) return aboard ? [boat.x, boat.z, boat.a + Math.PI / 2] : [pos.x, pos.z, pos.a]; const l = homeOf(baseOf(pos.x)), p = PLOTS[plotOf(pos.x)]; return [...toWorld(l, p.x, p.z), null]; }
  /* ---------- The drawing that stands in for a photograph ---------- */
  const dot = (x, z, r, c, edge0 = '#fff', w = 1.5) => { g.beginPath(); g.arc(x, z, r, 0, TAU); g.fillStyle = c; g.fill(); if (edge0) { g.lineWidth = w; g.strokeStyle = edge0; g.stroke(); } };
  function drawing(l, X, Z, S) {
    const s = l.S * S; g.save(); g.translate(X(l.x), Z(l.z)); g.scale(s, s); g.lineCap = g.lineJoin = 'round';
    if (l.kind == 'home') { g.fillStyle = '#8a6238'; g.fillRect(DOCK.x - DOCK.w, DOCK.z0 - .8, DOCK.w * 2, DOCK.z1 - DOCK.z0 + .8); }
    g.lineWidth = 9 / s; g.strokeStyle = '#7fdcd844'; g.stroke(shape(l)); g.lineWidth = 4 / s; g.strokeStyle = '#ecd9a6'; g.stroke(shape(l)); g.fillStyle = colorOf(l); g.fill(shape(l));
    if (l.kind == 'home') { g.fillStyle = '#0002'; g.beginPath(); g.arc(HILL.x, HILL.z, HILL.r + .5, 0, TAU); g.fill(); g.strokeStyle = '#f3e2b8c0'; g.lineWidth = .8; for (const r of ROADS) { g.beginPath(); r.forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](a, b)); g.stroke(); } g.fillStyle = '#1f4a2a80'; for (const o of l.stand || []) if (o.s > .4) { g.beginPath(); g.arc((o.x - l.x) / l.S, (o.z - l.z) / l.S, .28, 0, TAU); g.fill(); } }
    g.restore();
    if (l.kind == 'home') { const o = l.i === me ? my : players[l.i]; PLOTS.forEach((p, i) => { const q = o?.plots?.[i]; if (!q && !(l.i === me && plotOpen(my, i))) return; const [x, z] = toWorld(l, p.x, p.z), r = Math.max(1.8, p.r * s * .62); g.fillStyle = q ? '#c8402c' : '#fff8'; g.strokeStyle = '#fff'; g.lineWidth = 1.2; g.beginPath(); g.rect(X(x) - r, Z(z) - r, r * 2, r * 2); g.fill(); if (q) g.stroke(); }); }
    else if (l.kind == 'wild') for (const t of tiles) if (t.land == l) dot(X(t.x), Z(t.z), Math.max(1.6, .7 * S), '#2b5a3a', null);
  }

  /* ---------- The map ---------- */
  /* How high the ground is where something stands. High things are higher up in the picture. */
  const lift = (x, z) => { const l = nearLand(x, z); return l.d < 1 ? Math.max(0, groundOn(l.l, x, z)) * UP : 0; };
  const house = (x, y, s, c) => { g.beginPath(); for (const [i, [a, b]] of [[0, -7], [7, 0], [4.6, 0], [4.6, 6], [-4.6, 6], [-4.6, 0], [-7, 0]].entries()) g[i ? 'lineTo' : 'moveTo'](x + a * s, y + b * s); g.closePath(); g.fillStyle = c; g.strokeStyle = '#fff'; g.lineWidth = 1.5; g.lineJoin = 'round'; g.fill(); g.stroke(); };
  const boatAt = (x, y, a, c, r) => { g.save(); g.translate(x, y); g.rotate(-a); g.beginPath(); g.moveTo(r * 1.5, 0); g.quadraticCurveTo(0, r, -r, r * .7); g.lineTo(-r, -r * .7); g.quadraticCurveTo(0, -r, r * 1.5, 0); g.fillStyle = c; g.fill(); g.lineWidth = 1.5; g.strokeStyle = '#fff'; g.stroke(); g.restore(); };
  function draw() {
    const w = cv.clientWidth; if (!w) return; const k = Math.min(2, devicePixelRatio || 1), n = Math.round(w * k); if (n !== size) { size = n; cv.width = cv.height = n; }
    const [x0, z0, a0] = here(), sea = aboard, big = sea ? SAIL : FOOT, still = calm; span += (big - span) * .25; if (Math.abs(big - span) < .1) span = big;
    const H = w / 2, S = H / span, q = w < 140 ? .85 : 1, X = x => H + (x - x0) * S, Z = z => H + (z - z0) * S, P = (x, z, up = lift(x, z)) => [X(x), Z(z - up)];
    g.setTransform(k, 0, 0, k, 0, 0); g.save(); g.beginPath(); g.rect(1, 1, w - 2, w - 2); g.clip(); g.fillStyle = SEA_C; g.fillRect(0, 0, w, w); g.imageSmoothingQuality = 'high';
    if (sea) { /* small waves */ g.lineWidth = 1.2; g.lineCap = 'round'; g.strokeStyle = '#c8f2f266'; const m = 13, i0 = Math.floor((x0 - span) / m), j0 = Math.floor((z0 - span) / m); for (let i = i0; i < i0 + 10; i++) for (let j = j0; j < j0 + 10; j++) { const u = Math.sin(i * 12.9 + j * 78.2) * 43758.5, f = u - Math.floor(u), x = (i + f) * m, z = (j + f * 7 % 1) * m; if (LANDS.some(o => Math.hypot(o.x - x, o.z - z) < o.R + 7)) continue; const a = X(x), b = Z(z) + (still ? 0 : Math.sin(last * .8 + f * 9) * 1.2); g.beginPath(); g.moveTo(a - 6, b); g.quadraticCurveTo(a - 3, b - 3, a, b); g.quadraticCurveTo(a + 3, b - 3, a + 6, b); g.stroke(); } }
    const near = []; for (const l of LANDS) {
      const half = HALF[l.kind]; if (Math.abs(l.x - x0) > span + half || Math.abs(l.z - z0) > span + half) continue; near.push(l);
      if (locked(l)) { const r = l.R * S; for (let i = 0; i < 14; i++) { const a = i * 2.4, d = r * .27 * Math.sqrt(i); dot(X(l.x) + Math.cos(a) * d, Z(l.z) + Math.sin(a) * d, r * .42, ['#4a4560', '#5d5674', '#6d6786'][i % 3], null); } g.fillStyle = '#fff'; g.font = '800 15px Nunito,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('?', X(l.x), Z(l.z)); continue; }
      const p = photos.get(l); if (p) g.drawImage(p, X(l.x - half), Z(l.z - half), 2 * half * S, 2 * half * S); else drawing(l, X, Z, S);
    }
    if (Day.k > .02) { /* darker at night, with light in the houses */
      g.globalAlpha = Math.min(1, Day.k); g.globalCompositeOperation = 'multiply'; g.fillStyle = '#8791dc'; g.fillRect(0, 0, w, w); g.globalCompositeOperation = 'lighter'; const glow = (x, z, r) => { const [a, b] = P(x, z); r *= S; const G = g.createRadialGradient(a, b, 0, a, b, r); G.addColorStop(0, '#ffb84a8c'); G.addColorStop(1, '#ffb84a00'); g.fillStyle = G; g.fillRect(a - r, b - r, 2 * r, 2 * r); };
      for (const l of near) if (l.kind == 'trade') glow(l.x, l.z, 9); else if (l.kind == 'home') { const o = l.i === me ? my : players[l.i]; if (sea) { if (o?.name) glow(l.x, l.z, 9); } else PLOTS.forEach((p, i) => { if (o?.plots?.[i]) glow(...toWorld(l, p.x, p.z + .5), i ? 2.6 : 4); }); } g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
    }
    /* Something that is too far away sits at the edge, in its direction */
    const rim = ([x, y], m = 9) => { const a = Math.max(m, Math.min(w - m, x)), b = Math.max(m, Math.min(w - m, y)); return [a, b, a != x || b != y]; }, on = ([x, y]) => x > -5 && y > -5 && x < w + 5 && y < w + 5;
    if (sea) for (const f of crates) { if (f.back || !on(P(f.x, f.z, 0))) continue; const [x, y] = P(f.x, f.z, 0); g.fillStyle = '#5a3a18'; g.fillRect(x - 2.3, y - 2.3, 4.6, 4.6); g.fillStyle = '#e0a552'; g.fillRect(x - 1.4, y - 1.4, 2.8, 2.8); }
    for (const c of [...(sea ? [] : Critters.list.filter(c => !c.dead && !c.back)), ...Foes.list.filter(f => !f.back)]) { if (!c.g.visible) continue; const p = P(c.x, c.z); if (on(p)) dot(...p, 2.8 * q, '#e5342a', '#fff', 1.2); }
    if (Foes.beast.live) { const [x, y] = rim(P(Foes.beast.x, Foes.beast.z, 0), 14), t = still ? 0 : last * 2; g.lineCap = 'round'; for (const [c, b] of [['#fff', 6], ['#120c18', 3.5]]) { g.strokeStyle = c; g.lineWidth = b; g.beginPath(); for (let i = 0; i <= 12; i++) g[i ? 'lineTo' : 'moveTo'](x - 10 + i * 1.7, y + Math.sin(i * .9 + t) * 3); g.stroke(); } dot(x + 11, y + Math.sin(10.8 + t) * 3, 2.2, '#ff3b2a', null); }
    if (pos.x < 500 && !sea) { const [x, y, out] = rim(P(boat.x, boat.z, 0)); boatAt(x, y, boat.a, REALMS[me].c, (out ? 4.5 : 6.5) * q); }
    { const h = homeOf(me), [x, y, out] = rim(P(h.x, h.z), 10); if (out && (sea || nearLand(x0, z0).l !== h)) house(x, y, q, REALMS[me].c); }
    for (const p of others()) { const o = p.presence, sails = o.ab === true, c = REALMS[o.r].c; let x = num(sails ? o.sx : o.x), z = num(sails ? o.sz : o.z); if (!sails && x > 500) { const r = baseOf(x), t = PLOTS[plotOf(x)]; if (r < 0) continue; [x, z] = toWorld(homeOf(r), t.x, t.z); } const [a, b] = rim(P(x, z)); sails ? boatAt(a, b, num(o.sa), c, 5 * q) : dot(a, b, 4.8 * q, c); }
    if (Quest.on && Quest.place) { /* a ring, so what is inside stays visible */ const [x, y] = rim(P(...Quest.place), 13); dot(x, y, (12 + (still ? 1 : Math.sin(last * 4) + 1) * 1.5) * q, '#ffd23a40', null); for (const [c, b] of [['#5a3600', 5], ['#ffd23a', 2.8]]) { g.beginPath(); g.arc(x, y, 10 * q, 0, TAU); g.lineWidth = b; g.strokeStyle = c; g.stroke(); } }
    const [ax, ay] = P(x0, z0, sea ? 0 : pos.x < 500 ? Math.max(0, hop.y) * UP : undefined); if (a0 == null) dot(ax, ay, 5.5 * q, '#ff5a1f', '#fff', 2); else { g.save(); g.translate(ax, ay); g.rotate(Math.PI - a0); g.scale(q, q); g.beginPath(); g.moveTo(0, -9); g.lineTo(6.6, 7); g.lineTo(0, 3.4); g.lineTo(-6.6, 7); g.closePath(); g.lineJoin = 'round'; g.lineWidth = 3; g.strokeStyle = '#fff'; g.stroke(); g.fillStyle = '#ff5a1f'; g.fill(); g.restore(); }
    g.restore(); g.lineWidth = 3; g.strokeStyle = '#fff3d6'; g.strokeRect(1.5, 1.5, w - 3, w - 3); g.font = '800 12px Nunito,sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 3.6; g.strokeStyle = '#12303bcc'; g.strokeText('N', w - 11, 12); g.fillStyle = '#fff'; g.fillText('N', w - 11, 12);
  }
  /* About eight times a second is plenty */
  function frame() { const on = !!my && !far && view == 'play' && !Lift.on && !Games.live(); if (box.classList.contains('off') == on) box.classList.toggle('off', !on); if (!on || last - at < .12 && last >= at) return; at = last; draw(); }
  box.onclick = () => { if (pos.x < 500) $('bmap').click(); };
  /* The goal and the messages start below the chips, however many rows those need */
  if (window.ResizeObserver) new ResizeObserver(() => document.documentElement.style.setProperty('--hh', $('hud').offsetHeight + 'px')).observe($('hud'));
  return { frame, draw, shoot, /* for testing */ photos };
})();
