/* Where weapons are bought and used: the racks and the welding in the workshop, and practice in the training yard.
   my.arms: weapons you welded. my.wn and my.wf: the one you use for close up and for far away. Others see `wp` (what you hold) and `wu` (a number that changes with every use). */
const Armory = (() => {
  const T = THREE, K = Kit, PI = Math.PI, V = (x, y, z) => new T.Vector3(x, y, z);
  let far0 = false, look0 = null, usedAt = -9, uses = 0, forge = -9, forged = null, posts = null, aims = [], said = '', busy = 0;

  /* ---------- Things that stand in the rooms ---------- */
  const RACK = { x: 1.62, z: .5, a: 1.2, w: .92 };
  function furnish(q, r, t) {
    q.racks = []; q.yardOf = t == 'yard' ? r : -1; aims = []; posts = null; if (t != 'work' && t != 'yard') return;
    const block = [];
    if (t == 'work') for (const far of [0, 1]) {
      const s = far ? 1 : -1, x = s * RACK.x, z = RACK.z, a = -s * RACK.a, st = Realms.STYLE[r], g = K.make(() => { for (const k of [-1, 1]) { K.box(.07, 1.02, .07, st.wood, k * RACK.w, 0, 0); K.box(.1, .06, .42, st.wood, k * RACK.w, 0, 0); K.ball(.055, st.trim, k * RACK.w, 1.05, 0); } K.box(RACK.w * 2, .07, .05, st.wood, 0, .84, -.03); K.box(RACK.w * 2, .07, .12, st.wood, 0, .1, 0); K.box(RACK.w * 2 - .06, .5, .02, st.wall2, 0, .26, -.05); });
      flat(g); const o = new T.Group(); o.add(g); o.position.set(x, 0, z); o.rotation.y = a; q.g.add(o);
      Arms.list(r).slice(far * 5, far * 5 + 5).forEach((w, i) => { const m = Arms.model(r, w, b => { const W = b.max.x - b.min.x, H = b.max.y - b.min.y, up = W > H * 1.15, k = Math.min(w.size * .6, .82 / Math.max(W, H), .36 / Math.min(W, H)); m.scale.setScalar(k); const c = V((b.min.x + b.max.x) / 2, (b.min.y + b.max.y) / 2, (b.min.z + b.max.z) / 2).multiplyScalar(k); if (up) { m.rotation.z = PI / 2; m.position.set((i - 2) * .365 + c.y, .56 - c.x, .07 - c.z); } else m.position.set((i - 2) * .365 - c.x, .56 - c.y, .07 - c.z); shade(); }); o.add(m); });
      q.racks.push({ x, z, a, far }); block.push((u, w) => { const X = u - x, Z = w - z, c = Math.cos(a), n = Math.sin(a), p = X * c - Z * n, d = X * n + Z * c; return Math.abs(p) < RACK.w + .06 && Math.abs(d) < .2; });
    } else {
      /* Two straw dummies in the ring, and three targets out on the grass for shooting */
      const straw = ['#d9b45a', '#b98d3a'], dummy = K.make(() => { K.cyl(.035, .045, .34, '#7a5230', 0, 0, 0, 8); K.cyl(.17, .14, .4, straw[0], 0, .3, 0, 14); for (const y of [.36, .5, .62]) K.add(new T.TorusGeometry(.165, .018, 6, 18).rotateX(PI / 2), '#8a3a24', 0, y, 0); K.ball(.135, straw[0], 0, .83, 0); K.rod([-.36, .58, 0], [.36, .58, 0], .035, straw[1]); for (const s of [-1, 1]) { K.ball(.06, straw[1], s * .37, .58, 0); K.ball(.022, '#2a1a10', s * .05, .86, .122); } K.cone(.17, .16, '#8a3a24', 0, .92, 0, 12); }), board = K.make(() => { K.cyl(.05, .06, 1.1, '#7a5230', 0, 0, 0, 8); for (const [r1, c, z] of [[.46, '#f4ead2', 0], [.34, '#d8402c', .012], [.22, '#f4ead2', .024], [.1, '#d8402c', .036]]) K.add(new T.CylinderGeometry(r1, r1, .07, 26).rotateX(PI / 2), c, 0, 1.25, z); });
      const add = (src, x, z, y, near, k = 1) => { const g = new T.Group(), m = flat(src.clone()); g.add(m); g.position.set(x, 0, z); g.scale.setScalar(k); q.g.add(g); aims.push({ g, x, z, y: y * k, near, hp: 20, hit: -9, down: 0, x0: x, k }); };
      add(dummy, -.62, -.42, .55, true); add(dummy, .62, -.42, .55, true); add(board, -3.4, -7.4, 1.25, false, 1.5); add(board, 0, -10.5, 1.25, false, 1.7); add(board, 3.8, -8.6, 1.25, false, 1.6);
      for (const d of aims) if (d.near) block.push((u, w) => Math.hypot(u - d.x, w - d.z) < .2);
    }
    const free = q.free, taken = q.taken, shut = (u, w) => block.some(f => f(u, w)); q.taken = (u, w) => shut(u, w) || taken(u, w); q.free = (u, w) => free(u, w) && !shut(u, w) && ![0, 1.57, 3.14, 4.71].some(a => shut(u + Math.cos(a) * .07, w + Math.sin(a) * .07));
  }
  /* Outside on a home island your weapon comes out when a critter is near */
  const outside = () => pos.x < 500 && !aboard && !rest && !Pet.riding && view != 'ride' && (!!Critters.foe || Fights.out), armed = () => inYard() || outside();
  const inYard = () => pos.x > 500 && !!roomNow && roomNow.yardOf >= 0;

  /* ---------- What everyone holds ---------- */
  /* Your own: in the workshop panel the one you look at, in the yard and in a game the one you use */
  function mine() { if (look0) return { r: look0.r, w: look0.w, since: last - usedAt, ready: true }; const G = Games.live(); if (G?.arm) return G.arm(); if (armed() && !rest && !Emote.on && view != 'ride') return { r: me, w: Arms.now(far0), since: last - usedAt, ready: !pos.moving }; return null; }
  let told = null; function tellArm(m) { const id = m && !look0 ? m.w.id : ''; if (id !== told) { told = id; say({ wp: id || null }); } }
  function dressMe(f, t, dt) { const m = mine(); tellArm(m); if (!m) { if (f.userData.rig) Arms.drop(f); return; } const q = Arms.hold(f, m.r, m.w.id, true), u = last - forge; if (!q) return; const hot = !!look0 && u < 3.4; q.gone = !!look0 && u < 1.1; if (hot != !!q.hot) { q.hot = hot; Arms.heatUp(q); } if (hot) Arms.heat.value = Math.max(0, 1 - (u - 1.1) / 2.1); Arms.pose(f, t, dt, m); }
  function dressOther(p, f, t, dt, shown) { if (f.g.userData.em) shown = false; const q = p.presence, id = Arms.id0(q.wp), n = num(q.wu); if (!id || !shown || !Arms.one(q.r, id)) { if (f.g.userData.rig) Arms.drop(f.g); f.wu = n; return; } const w = Arms.one(q.r, id); Arms.hold(f.g, q.r, id, false); if (f.wu !== n) { if (f.wu != null) { f.wt = t; f.wd = false; } f.wu = n; } const D = Games.live()?.arm && w ? Games.live().armTime(w) : Arms.time(w), s = t - (f.wt ?? -9); Arms.pose(f.g, t, dt, { since: s, D, ready: !f.go }); if (w.far && !f.wd && s > D * Arms.when(w) && s < D) { f.wd = true; const a = f.g.rotation.y, k = f.k, v = Arms.muzzle(f.g); if (v) Arms.fly(q.r, w, v, V(v.x + Math.sin(a) * 5 * k, v.y - .1, v.z + Math.cos(a) * 5 * k), .35, k); } }
  const swing = () => { usedAt = last; Sound.weapon(Arms.now(far0)); say({ wu: ++uses % 1000 }); };

  /* ---------- Training yard ---------- */
  function pick(far) { far0 = far; usedAt = -9; const w = Arms.now(far); if (said !== w.id) { said = w.id; } bar(true); acts(); }
  /* Fighting a critter. Close up weapons reach a bit further than they look, so it also works well with thumbs. */
  function fight() {
    if (view != 'play' || last < busy) return; const w = Arms.now(far0), D = Arms.time(w), range = w.far ? (2.6 + .28 * w.stats[2]) * Training.far(w) : .42 + .03 * w.stats[2], t = Fights.aim(w.far ? range + .8 : range + .4), q0 = Critters.aim(w.far ? range + .8 : range + .5), q = t && (!q0 || t.d < q0.d) ? t : q0, c = q?.c; busy = last + D * .86 * (c ? Training.quick(w) : 1); target.on = false; if (q?.f) pos.a = Math.atan2(q.f.x - pos.x, q.f.z - pos.z); if (c) pos.a = Math.atan2(c.x - pos.x, c.z - pos.z); tell(); swing();
    setTimeout(() => { if (pos.x > 500 || aboard || view == 'start') return; const n = w.stats[0]; if (!w.far) { if (q?.f) { if (Math.hypot(q.f.x - pos.x, q.f.z - pos.z) - .16 < range + .1) Fights.hit(q); return; } if (c && Math.hypot(c.x - pos.x, c.z - pos.z) - c.rad < range) { if (c.y > .32) pop(V(c.x, Critters.middle(c).y + .2, c.z), 'Out of reach', ''); else Training.hit(c, n, w, Math.hypot(c.x - pos.x, c.z - pos.z) - c.rad > range * .55); } else Training.miss(); return; }
      const f = figs.me?.g, v = f && Arms.muzzle(f); if (!v) return; const long = q && q.d > range, to = q?.f && !long ? () => Fights.middle(q) : c && !long ? () => Critters.middle(c) : V(pos.x + Math.sin(pos.a) * range, ground(pos.x + Math.sin(pos.a) * range, pos.z + Math.cos(pos.a) * range) + .1, pos.z + Math.cos(pos.a) * range); Arms.fly(me, w, v, to, .16 + .05 * Math.min(range, q ? q.d : 3), CH, () => { if (q?.f && !long) Fights.hit(q); else if (c && !long) Training.hit(c, n, w); else if (long) pop(to.clone(), 'Too far. Get closer', ''); }); }, D * Arms.when(w) * 1000);
  }
  function use() {
    if (outside()) return fight(); if (Training.on) return Training.attack(); if (!inYard() || view != 'play' || last < busy) return; const w = Arms.now(far0), D = Arms.time(w), X = pos.x - roomNow.x, range = w.far ? 5.5 + w.stats[2] : .82 + .045 * w.stats[2]; busy = last + D * .86; if (!(my.met & 8192)) { my.met |= 8192; save(); }
    const c = aims.filter(a => a.down <= 0).map(a => { const d = Math.hypot(a.x - X, a.z - pos.z), off = Math.abs(wrap(Math.atan2(a.x - X, a.z - pos.z) - pos.a)); return { a, d, s: d * (w.far ? .15 : 1) + off * (w.far ? 1.2 : .5) + (w.far && a.near ? .4 : 0) }; }).filter(q => q.d < (w.far ? 99 : range + .55)).sort((p, q) => p.s - q.s)[0], a = c?.a; target.on = false; if (a) pos.a = Math.atan2(a.x - X, a.z - pos.z); tell(); swing();
    const at = D * Arms.when(w), room = roomNow; setTimeout(() => { if (room !== roomNow || view == 'start') return; if (!w.far) { if (a && c.d < range + .2) strike(a, w); return; } const f = figs.me?.g, v = f && Arms.muzzle(f); if (!v) return; const long = c && c.d > range, y = a ? a.y : .5, to = a && !long ? () => V(room.x + a.g.position.x, y, a.z) : V(pos.x + Math.sin(pos.a) * range, a ? .1 : .5, pos.z + Math.cos(pos.a) * range); Arms.fly(me, w, v, to, .16 + .035 * Math.min(range, c ? c.d : 5), 1, () => { if (room !== roomNow) return; if (a && !long) strike(a, w); else if (long) pop(V(to.x, .4, to.z), 'Too far. Get closer', ''); }); }, at * 1000);
  }
  const pops = []; let np = 0; function pop(v, text, cls) { pops.push({ v, text, cls, t: 0, id: 'pop' + np++ }); }
  function strike(a, w) { Daily.did('aims'); const n = w.stats[0]; a.hit = last; a.from = pos.a; a.hp -= n; pop(V(roomNow.x + a.g.position.x, a.y + .42 * a.k, a.z), String(n), 'gold'); if (!w.far) Arms.burst(roomNow.x + a.g.position.x, a.y, a.z + .12, ['#ffe08a', '#e8c86a', '#ffffff'], 9, 1.3, .09); if (a.hp <= 0) { a.hp = 20; a.down = 1.7; } }
  function frame(dt, t) {
    Arms.frame(dt, t); const on = inYard(); if ($('arms').hidden != (!(armed() && view == 'play' && !rest && !far) || Training.on)) bar(); 
    if (on) for (const a of aims) { const u = t - a.hit, k = Math.max(0, 1 - u / .7); a.down = Math.max(0, a.down - dt); const s = a.down > 0 ? Math.min(1, (1.7 - a.down) * 5, a.down * 3.5) : 0, w = calm ? 0 : Math.sin(u * 26) * .28 * k; if (!a.near && !calm) a.g.position.x = a.x = a.x0 + Math.sin(t * .7 + a.x0) * 1.3; a.g.rotation.set((a.down > 0 ? -1.45 * s : 0) + Math.cos(a.from || 0) * w, 0, -Math.sin(a.from || 0) * w); }
    for (let i = pops.length - 1; i >= 0; i--) { const p = pops[i]; p.t += dt; if (p.t > 1) { pops.splice(i, 1); continue; } label(p.id, p.text, p.v.x, p.v.y + p.t * .35, p.v.z, p.cls); }
    if (look0) { const u = t - forge; if (u < 3) { const v = [pos.x + Math.sin(pos.a) * .22, .42, pos.z + Math.cos(pos.a) * .22]; if (u < 1.15 && !calm && Math.floor(u * 7) != Math.floor((u - dt) * 7)) Arms.burst(...v, ['#ffd23a', '#ff8a1f', '#fff4c8'], 14, 2.1, .08); if (u >= 1.1 && u - dt < 1.1) Arms.burst(...v, ['#fff4c8', '#ffb52e'], 26, 2.6, .13); } if (forged && u > 1.15) { usedAt = t; forged = null; } }
  }
  /* The two weapons you train with, above the buttons */
  function bar(again) { const e = $('arms'), on = armed() && view == 'play' && !rest && !far; e.hidden = !on || Training.on; document.body.classList.toggle('yard', on); if (!on) return; if (e.childElementCount && !again) return; e.textContent = ''; for (const far of [false, true]) { const b = el('button'), w = Arms.now(far); b.append(el('small', far ? 'Far away' : 'Close up'), el('span', w.name)); b.setAttribute('aria-pressed', far == far0); b.onclick = () => pick(far); e.append(b); } const c = el('button', 'Change'); c.onclick = choose; e.append(c); if (inYard()) { const t = el('button', 'Train', 'go'); t.onclick = Training.open; e.append(t); } }
  function choose() { panel('Your weapons', p => { for (const far of [0, 1]) { p.append(el('h3', far ? 'Far away' : 'Close up')); for (const w of Arms.list(me).slice(far * 5, far * 5 + 5)) if (Arms.mine(w)) { const on = Arms.now(far) === w; item(p, w.name, 'Power ' + w.stats[0] + ', speed ' + w.stats[1] + ', reach ' + w.stats[2] + '.', on ? 'In use' : 'Use', () => { equip(w); far0 = !!far; bar(true); choose(); }, on, 1); } } p.append(el('p', lvl('work') ? 'Weld more weapons in your workshop.' : 'Build a workshop at home to weld more weapons.')); }); }
  const equip = w => { if (w.far) my.wf = w.id; else my.wn = w.id; save(); };

  /* ---------- Workshop ---------- */
  const near = () => { if (!roomNow?.racks?.length) return null; const X = pos.x - roomNow.x; return roomNow.racks.map(q => ({ q, d: Math.hypot(q.x - X, q.z - pos.z) })).sort((a, b) => a.d - b.d)[0]; };
  const signs = () => { if (roomNow?.racks) for (const q of roomNow.racks) label('rack' + q.far, q.far ? 'Far away' : 'Close up', roomNow.x + q.x, 1.32, q.z, 'gold'); };
  function openShop(i) {
    const r = baseOf(pos.x), L = Arms.list(r), w = L[(i + 10) % 10], own = r === me; i = (i + 10) % 10; if (!look0) { dressBack = [pos.x, pos.z]; jump(roomNow.x, .62); } if (look0?.w !== w) { usedAt = last + .45; forge = -9; } look0 = { r, w }; if (!(my.met & 4096)) { my.met |= 4096; save(); }
    const got = own && Arms.mine(w), use0 = got && Arms.now(w.far) === w, c = Arms.COST[w.tier], n = Arms.need(w), rk = Ranks.forWeapon(w), low = own && !got && my.rk < rk, poor = !got && (low || my.credits < c || n && !can(n)), miss = own && !got ? [...(my.credits < c ? [(c - my.credits).toLocaleString('en-US') + ' credits'] : []), ...n.map((v, j) => v > my.res[j] ? (v - my.res[j]) + ' ' + RES[j].toLowerCase() : '').filter(Boolean)] : [];
    panel('Weapons', p => { item(p, w.name, Arms.TIER[w.tier] + ', ' + (w.far ? 'far away' : 'close up') + '. ' + w.about); p.lastChild.classList.add('wide'); p.append(strengths(w, own && !use0 ? Arms.now(w.far) : null, Arms.STATS));
      if (!own) p.append(el('p', 'Only players of this realm can use it.')); else if (got) item(p, use0 ? 'You use this one' : 'This is yours', 'Try it in your training yard. You also use it at the Arena.', use0 ? 'In use' : 'Use this one', () => { equip(w); openShop(i); }, use0, 1); else item(p, money(c), low ? 'You can weld it from rank ' + rk + '. You are rank ' + my.rk + '.' : 'Plus ' + costTxt(n) + '.' + (miss.length ? ' You still need ' + miss.join(', ') + '.' : ''), 'Weld it', () => weld(w, i), poor, 1); }, [['Previous', () => openShop(i - 1)], ['Next', () => openShop(i + 1)], ['Try it', () => { usedAt = last; }]]); lookOpen = true; pos.a = .3; $('panel').classList.add('ship');
  }
  function weld(w, i) { const c = Arms.COST[w.tier], n = Arms.need(w); if (Arms.mine(w) || my.rk < Ranks.forWeapon(w) || my.credits < c || !can(n)) return; my.credits -= c; pay(n); my.arms.push(w.id); equip(w); forge = last; forged = w; usedAt = -9; openShop(i); const L = look0; setTimeout(() => toast(w.name + ' is yours!'), 1300); }
  const closed = () => { look0 = null; forge = -9; };
  return { swing, furnish, frame, dressMe, dressOther, use, bar, near, signs, openShop, closed, inYard, outside, armed, pop, get far() { return far0; }, pick, get aims() { return aims; } };
})();
