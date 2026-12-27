/* The little round map in the top right corner. North is always up, the same as on the big map, and the arrow is you.
   On foot it shows the island you are on, from the ship it shows the islands around you. Tap it for the big map.
   It lives in the row of buttons at the side, so it goes away with them: in panels, in mini games and while fishing. */
const Minimap = (() => {
  const box = $('mini'), cv = box.querySelector('canvas'), g = cv.getContext('2d'), WILD_C = ['#4f8a45', '#9a9c98', '#e0c05a', '#9ad7ee', '#a88468'], FOOT = 17, SAIL = 74;
  let span = SAIL, size = 0, at = -9; const shapes = new Map();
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
  function draw() {
    const w = cv.clientWidth; if (!w) return; const k = Math.min(2, devicePixelRatio || 1), n = Math.round(w * k); if (n !== size) { size = n; cv.width = cv.height = n; }
    const [x0, z0, a0] = here(), inside = pos.x > 500, near = nearLand(x0, z0).l, big = aboard ? SAIL : near.kind == 'home' ? 21 : FOOT; span += (big - span) * .25; if (Math.abs(big - span) < .1) span = big;
    const R = w / 2, S = R / span, X = x => R + (x - x0) * S, Z = z => R + (z - z0) * S; g.setTransform(k, 0, 0, k, 0, 0); g.clearRect(0, 0, w, w); g.save(); g.beginPath(); g.arc(R, R, R - 1.5, 0, TAU); g.clip(); g.fillStyle = Day.dark ? '#0d3a52' : '#1f87a8'; g.fillRect(0, 0, w, w);
    const dot = (x, z, r, c, edge0 = '#fff') => { g.beginPath(); g.arc(x, z, r, 0, TAU); g.fillStyle = c; g.fill(); if (edge0) { g.lineWidth = 1.5; g.strokeStyle = edge0; g.stroke(); } };
    for (const l of LANDS) {
      if (Math.hypot(l.x - x0, l.z - z0) > span + l.R * 1.4) continue; const s = l.S * S; g.save(); g.translate(X(l.x), Z(l.z)); g.scale(s, s);
      if (l.kind == 'home') { g.fillStyle = '#8a6238'; g.fillRect(DOCK.x - DOCK.w, DOCK.z0 - .8, DOCK.w * 2, DOCK.z1 - DOCK.z0 + .8); }
      g.lineWidth = 3.2 / s; g.strokeStyle = '#7fdcd866'; g.stroke(shape(l)); g.fillStyle = locked(l) ? '#5a6b78' : colorOf(l); g.fill(shape(l));
      if (l.kind == 'home' && !aboard) { g.strokeStyle = '#fff3d0a0'; g.lineWidth = .5; g.lineCap = g.lineJoin = 'round'; for (const r of ROADS) { g.beginPath(); r.forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](a, b)); g.stroke(); } }
      g.restore();
      if (locked(l)) { g.fillStyle = '#c4d2dc'; g.font = '800 13px Nunito,sans-serif'; g.textAlign = 'center'; g.fillText('?', X(l.x), Z(l.z) + 5); continue; }
      if (l.kind == 'home') { const o = l.i === me ? my : players[l.i]; if (!aboard) PLOTS.forEach((p, i) => { const q = o?.plots?.[i], [x, z] = toWorld(l, p.x, p.z), r = i ? 3.6 : 5.4; if (!q && !(l.i === me && plotOpen(my, i))) return; g.fillStyle = q ? '#c8402c' : '#fff8'; g.strokeStyle = '#fff'; g.lineWidth = 1.2; g.beginPath(); g.rect(X(x) - r, Z(z) - r, r * 2, r * 2); g.fill(); if (q) g.stroke(); }); else if (o?.name) dot(X(l.x), Z(l.z), 3, REALMS[l.i].c); }
      else if (l.kind == 'wild' && !aboard) for (const t of tiles) if (t.land == l) dot(X(t.x), Z(t.z), 3, t.rest > Date.now() ? '#0004' : '#2b5a3a', null);
    }
    if (aboard && Math.hypot(x0, z0) < span + WHIRL) { g.strokeStyle = '#bff2f6b0'; g.lineWidth = 1.5; g.setLineDash([5, 4]); g.beginPath(); g.arc(X(0), Z(0), WHIRL * S, 0, TAU); g.stroke(); g.setLineDash([]); }
    /* Something that is too far away sits at the rim, in its direction */
    const rim = (x, z, m) => { const dx = X(x) - R, dz = Z(z) - R, d = Math.hypot(dx, dz), f = d > R - m ? (R - m) / d : 1; return [R + dx * f, R + dz * f, f < 1]; };
    const boatAt = (x, z, a, c, r) => { g.save(); g.translate(x, z); g.rotate(-a); g.beginPath(); g.moveTo(r * 1.5, 0); g.quadraticCurveTo(0, r, -r, r * .7); g.lineTo(-r, -r * .7); g.quadraticCurveTo(0, -r, r * 1.5, 0); g.fillStyle = c; g.fill(); g.lineWidth = 1.5; g.strokeStyle = '#fff'; g.stroke(); g.restore(); };
    if (Foes.beast.live) { const [x, z] = rim(Foes.beast.x, Foes.beast.z, 9); dot(x, z, 6, '#d8202c'); }
    if (!inside && !aboard) { const [x, z, out] = rim(boat.x, boat.z, 9); boatAt(x, z, boat.a, '#8a5a34', out ? 4 : 5.5); }
    if (aboard || near !== homeOf(me)) { const h = homeOf(me), [x, z, out] = rim(h.x, h.z, 10); if (out) { g.fillStyle = REALMS[me].c; g.strokeStyle = '#fff'; g.lineWidth = 1.5; g.lineJoin = 'round'; g.beginPath(); g.moveTo(x, z - 7); g.lineTo(x + 7, z); g.lineTo(x + 4.5, z); g.lineTo(x + 4.5, z + 6); g.lineTo(x - 4.5, z + 6); g.lineTo(x - 4.5, z); g.lineTo(x - 7, z); g.closePath(); g.fill(); g.stroke(); } }
    if (Quest.on && Quest.place) { const [x, z] = rim(...Quest.place, 7), r = 4.5 + Math.sin(last * 4) * (calm ? 0 : 1.2); dot(x, z, r, '#ffd23a', '#7a4a00'); }
    for (const p of others()) { const q = p.presence, on = q.ab === true; let x = num(on ? q.sx : q.x), z = num(on ? q.sz : q.z); if (!on && x > 500) { const r = baseOf(x), t = PLOTS[plotOf(x)]; if (r < 0) continue; [x, z] = toWorld(homeOf(r), t.x, t.z); } [x, z] = rim(x, z, 6); on ? boatAt(x, z, num(q.sa), REALMS[q.r].c, 5) : dot(x, z, 4.5, REALMS[q.r].c); }
    g.save(); g.translate(R, R); if (a0 == null) dot(0, 0, 5, '#ff5a1f'); else { g.rotate(Math.PI - a0); g.beginPath(); g.moveTo(0, -9); g.lineTo(6.5, 7); g.lineTo(0, 3.5); g.lineTo(-6.5, 7); g.closePath(); g.fillStyle = '#ff5a1f'; g.lineJoin = 'round'; g.lineWidth = 2; g.strokeStyle = '#fff'; g.stroke(); g.fill(); } g.restore();
    g.restore(); g.beginPath(); g.arc(R, R, R - 1.5, 0, TAU); g.lineWidth = 3; g.strokeStyle = '#fff3d6'; g.stroke(); g.fillStyle = '#fff3d6'; g.beginPath(); g.arc(R, 8, 7, 0, TAU); g.fill(); g.fillStyle = '#12303b'; g.font = '800 10px Nunito,sans-serif'; g.textAlign = 'center'; g.fillText('N', R, 11.5);
  }
  /* About eight times a second is plenty */
  function frame() { const on = !!my && !far && view == 'play' && !Lift.on && !Games.live(); if (box.classList.contains('off') == on) box.classList.toggle('off', !on); if (!on || last - at < .12 && last >= at) return; at = last; draw(); }
  box.onclick = () => { if (pos.x < 500) $('bmap').click(); };
  /* The goal and the messages start below the chips, however many rows those need */
  if (window.ResizeObserver) new ResizeObserver(() => document.documentElement.style.setProperty('--hh', $('hud').offsetHeight + 'px')).observe($('hud'));
  return { frame, draw };
})();
