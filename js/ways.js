/* The ways to train: ten for every level of the training yard, thirty in all (LIST). They work with every weapon, and what you learn goes to the skill of the weapon you hold.
   Three kinds: a drill with another MODE (js/training.js), the waves and the master trial (also there), and the games in the yard itself, which are here.
   A game in the yard is { start(F), tick(F, dt, t), hit(F, f, full), done(F) }. F holds everything of the game that is on; F.foes are the things you can hit.
   A game ends with end(part), where part says from 0 to 1 how well it went: that gives the stars, the points and the XP.
   Every game is the same for everybody on the same day. Saved as my.tw: the best stars of all thirty, one digit each. */
const Ways = (() => {
  const T = THREE, K = Kit, S = Math.sin, C = Math.cos, PI = Math.PI, V = (x, y, z) => new T.Vector3(x, y, z), cl = (v, a, b) => Math.max(a, Math.min(b, v)), R = 2.55, STRAW = '#d9b45a', PAL = '#4a90d8';
  let F = null, tab = 0; const bar = $('ways'), here = () => pos.x - (roomNow?.x || 0), dist = f => Math.hypot(f.x - here(), f.z - pos.z);

  /* ---------- Pieces of the games ---------- */
  /* A free spot in the yard, at least `gap` away from what is in `far` */
  function spot(far = [], gap = .8, r0 = .5, r1 = R) { let best = null; for (let i = 0; i < 40; i++) { const a = F.rnd() * TAU, r = Math.sqrt(r0 * r0 + F.rnd() * (r1 * r1 - r0 * r0)), x = S(a) * r, z = C(a) * r; if (!roomNow.free(x, z) || !roomNow.inside(x, z)) continue; const d = Math.min(9, ...far.map(o => Math.hypot(o.x - x, o.z - z))); if (d >= gap) return { x, z }; if (!best || d > best.d) best = { x, z, d }; } return best || { x: 0, z: .4 }; }
  function put(o) { flat(o); scene.add(o); F.own.push(o); return o; }
  function foe(o) { const f = { x: 0, z: 0, y: 0, a: 0, hp: 1, up: true, u: 0, hit: -9, sc: 1.35, shape: 'dummy', c: STRAW, i: F.n0 = (F.n0 || 0) + 1, ...o }; f.g = put(Training.model(f.shape, f.c, f.extra)); F.foes.push(f); return f; }
  function out(f, won) { if (f.dead) return; f.dead = true; if (won) Arms.burst(roomNow.x + f.x, f.y + .35 * f.sc, f.z, ['#ffe08a', f.c, '#ffffff'], 16, 1.5, .11); scene.remove(f.g); if (f.k) F.foes = F.foes.filter(q => q !== f); }
  const at = f => V(roomNow.x + f.x, f.y + .62 * f.sc, f.z), say0 = (f, t, c = '') => Armory.pop(at(f), t, c), tell0 = t => { if (F) F.say = t; };
  function ouch(t = 'Ouch!') { if (last - F.hurt < 1.1) return false; F.hurt = last; F.hearts--; Sound.play('hurt', .7); Armory.pop(V(pos.x, .95, pos.z), F.hearts > 0 ? t + ' ' + F.hearts + (F.hearts == 1 ? ' heart left' : ' hearts left') : 'Out of hearts', ''); return true; }
  /* A red circle on the ground: whoever still stands in it when it fills up gets hurt */
  const ringG = new T.RingGeometry(.9, 1, 40).rotateX(-PI / 2), discG = new T.CircleGeometry(1, 40).rotateX(-PI / 2), mat = (c, o) => new T.MeshBasicMaterial({ color: K.col(c), transparent: true, opacity: o, depthWrite: false, side: T.DoubleSide });
  function danger(x, z, r, wait, then) { const g = new T.Group(), a = new T.Mesh(ringG, mat('#ff2a1a', .9)), b = new T.Mesh(discG, mat('#ff2a1a', .35)); g.add(a, b); g.position.set(roomNow.x + x, .03, z); g.scale.setScalar(r); g.renderOrder = 4; scene.add(g); F.own.push(g); F.zones.push({ g, b, x, z, r, t: 0, wait, then }); }
  function zones(dt) { for (const q of [...F.zones]) { q.t += dt; q.b.scale.setScalar(Math.max(.01, Math.min(1, q.t / q.wait))); if (q.t >= q.wait) { F.zones = F.zones.filter(o => o !== q); scene.remove(q.g); Arms.burst(roomNow.x + q.x, .15, q.z, ['#c9a478', '#e8c890', '#ffffff'], 12, 1.6, .14); if (Math.hypot(here() - q.x, pos.z - q.z) < q.r + .05) ouch(); q.then?.(); if (!F) return; } } }
  const walkTo = (f, x, z, v, dt, stop = .05) => { const d = Math.hypot(x - f.x, z - f.z); if (d > stop) { const s = Math.min(d, v * dt); f.x += (x - f.x) / d * s; f.z += (z - f.z) / d * s; f.go = 1; } f.a = Math.atan2(x - f.x, z - f.z) || f.a; return d; };
  /* A ring to run through */
  function hoop(p, c = '#ffd23a') { const g = K.make(() => { K.add(new T.TorusGeometry(.42, .045, 10, 34), [c, 1.4], 0, .5, 0); K.cyl(.05, .07, .1, '#8a5a34', 0, 0, 0, 8); }); g.position.set(roomNow.x + p.x, 0, p.z); return put(g); }
  const orb = (c, i, n, r = 1.35) => { const a = PI + (i - (n - 1) / 2) * TAU / Math.max(n, 5) * .95; let q = { x: S(a) * r, z: .1 + C(a) * r }; if (!roomNow.inside(q.x, q.z)) q = { x: q.x * .8, z: q.z * .8 }; return foe({ ...q, shape: 'pillar', c, sc: 1.05, a: a + PI }); };
  const light = (f, on, c = '#ffe58a') => { if (f.lit === on) return; f.lit = on; if (!f.halo) { f.halo = new T.Mesh(new T.SphereGeometry(.2, 16, 12), mat(c, 0)); f.halo.position.y = .74; f.g.add(f.halo); } f.halo.material.color = K.col(c); f.halo.material.opacity = on ? .95 : 0; };

  /* ---------- The games in the yard ---------- */
  const G = {
    /* Hit straw, not friends */
    friends: { len: 38, hearts: 3, start(F) { F.next = .4; F.goal = 14; }, tick(F, dt) {
      if ((F.next -= dt) <= 0) { F.next = .95 - Math.min(.35, F.t * .01); const p = spot([...F.foes, { x: here(), z: pos.z }], .75), pal = F.rnd() < .34; foe({ ...p, k: 1, pal, c: pal ? PAL : STRAW, y: -1, up: false, life: pal ? 2.4 : 3 }); }
      for (const f of F.foes) { f.y = -.9 * (1 - cl(Math.min(f.u * 5, (f.life - f.u) * 5), 0, 1)); f.up = f.y > -.4; f.a = Math.atan2(here() - f.x, pos.z - f.z); if (f.u > f.life) out(f); }
      tell0('Beaten: ' + F.score + ' of ' + F.goal + '. Blue ones are friends.'); if (F.score >= F.goal) end(1); }, hit(F, f) { if (f.pal) { out(f); return ouch('That was a friend!'); } F.score++; out(f, true); }, part: F => F.score / F.goal },
    /* Straw men walk to the lantern in the middle */
    guard: { hearts: 5, start(F) { F.lamp = put(Training.model('lantern', '#ffb52e')); F.lamp.scale.setScalar(1.5); F.lamp.position.set(roomNow.x, 0, 0); F.left = 16; F.next = .5; }, tick(F, dt) {
      if (F.left && (F.next -= dt) <= 0) { F.next = 2.1 - Math.min(1, F.t * .03); F.left--; const a = F.rnd() * TAU; foe({ x: S(a) * 2.9, z: C(a) * 2.9, k: 1, v: .5 + Math.min(.4, F.t * .01) }); }
      for (const f of F.foes) if (walkTo(f, 0, 0, f.v, dt) < .35) { out(f, true); F.hearts--; Sound.play('hurt', .6); Armory.pop(V(roomNow.x, .9, 0), F.hearts > 0 ? 'The lantern took a hit' : 'The light went out', ''); if (F.hearts <= 0) return; }
      tell0('Keep them away from the lantern. ' + (F.left + F.foes.length) + ' to go.'); if (!F.left && !F.foes.length) end(F.hearts / 5); }, hit(F, f) { F.score++; out(f, true); }, part: F => F.score / 16 * .45 },
    /* Sandbags fall out of the sky */
    dodge: { len: 30, hearts: 3, start(F) { F.next = .8; }, tick(F, dt) { if ((F.next -= dt) <= 0) { F.next = Math.max(.42, 1.15 - F.t * .028); F.n = (F.n || 0) + 1; const p = F.n % 2 ? { x: here(), z: pos.z } : spot([], 0, 0); danger(p.x, p.z, .55 + (F.n % 5 == 0 ? .35 : 0), 1.05 - Math.min(.3, F.t * .01)); } tell0('Step out of every red circle.'); }, part: F => F.over ? .3 + F.hearts / 3 * .7 : F.t / 30 * .5 },
    /* Rings, one after another */
    rings: { start(F) { F.n = 14; F.i = 0; F.par = 0; F.p = { x: here(), z: pos.z }; }, tick(F, dt, t) { ringRun(F, t); }, part: F => F.over ? cl(1.25 - (F.t / F.par - 1) * .55, .35, 1) : F.i / F.n * .3 },
    /* Hit the pillars in the order of their numbers */
    order: { len: 60, hearts: 3, start(F) { F.round = 0; rowUp(F); }, tick(F) { for (const f of F.foes) if (!f.done) label('w' + f.i, String(f.no), roomNow.x + f.x, .98, f.z, 'gold'); tell0('Round ' + F.round + ' of 4. Hit number ' + F.want + '.'); }, hit(F, f) { if (f.done) return; if (f.no != F.want) return ouch('That is ' + f.no + ', not ' + F.want + '.'); f.done = true; f.up = false; f.sink = 1; Sound.play('pick', .7); F.score++; if (++F.want > F.foes.length) { if (F.round > 3) return end(F.hearts > 2 && F.t < 34 ? 1 : F.hearts > 1 ? .8 : .6); rowUp(F); } }, part: F => F.score / 22 * .6 },
    /* One lamp lights up at a time */
    lamps: { start(F) { for (let i = 0; i < 6; i++) orb('#8d97a8', i, 6); F.n = 0; F.next = .8; }, tick(F, dt) {
      if (F.lit) { F.left -= dt; if (F.left <= 0) { light(F.lit, false); F.lit = null; F.next = .35; } } else if ((F.next -= dt) <= 0) { if (F.n >= 16) return end(F.score / 16); const L = F.foes.filter(f => f !== F.was), f = L[F.rnd() * L.length | 0]; F.was = F.lit = f; F.n++; F.left = 1.75 - F.n * .045 + (Armory.far ? .15 : 0); light(f, true); Sound.play('tap', .6); }
      tell0('Hit the lamp that shines. ' + F.score + ' of ' + F.n + '.'); }, hit(F, f) { if (f !== F.lit) return say0(f, 'Not this one'); F.score++; say0(f, 'Got it!', 'gold'); light(f, false); F.lit = null; F.next = .35; }, part: F => F.score / 16 },
    /* One huge straw giant that slams the ground */
    giant: { len: 75, hearts: 4, start(F) { giantUp(F, 24); }, tick(F, dt) { giantDo(F, dt); tell0('Beat the straw giant. Get out of the red circles!'); }, hit(F, f) { giantHit(F, f); if (f.hp <= 0) { out(f, true); end(.45 + F.hearts / 4 * .55); } }, part: F => (1 - F.big.hp / F.big.max) * .4 },
    /* Straw bulls run at you, one after another */
    rush: { hearts: 4, start(F) { F.left = 14; F.next = .8; }, tick(F, dt) { rushers(F, dt, 1); tell0('Strike them as they come, or step aside. ' + (F.left + F.foes.length) + ' to go.'); if (!F.left && !F.foes.length) end(.3 + F.score / 14 * .7); }, hit(F, f) { F.score++; out(f, true); }, part: F => F.score / 14 * .5 },
    /* Their shield always turns to you */
    back: { len: 60, start(F) { F.left = 6; }, tick(F, dt) {
      if (F.foes.length < 2 && F.left) { F.left--; foe({ ...spot([...F.foes, { x: here(), z: pos.z }], 1.1, .1, 1.05), k: 1, extra: 'shield', hp: 2, a: 0 }); }
      for (const f of F.foes) { const w = Math.atan2(here() - f.x, pos.z - f.z); f.a += cl(wrap(w - f.a), -.8 * dt, .8 * dt); } tell0('Run around them and hit them from behind. ' + F.score + ' of 6.'); if (!F.left && !F.foes.length) end(F.t < 32 ? 1 : F.t < 46 ? .8 : .6); },
      hit(F, f) { const w = Math.atan2(here() - f.x, pos.z - f.z); if (f.seen < 1.35) return say0(f, 'Blocked! Get behind it'); if (--f.hp > 0) { f.a = w; return say0(f, 'Once more!', 'gold'); } F.score++; out(f, true); }, part: F => F.score / 6 * .6 },

    /* ---------- Level 3 ---------- */
    /* Waves that never stop */
    endless: { hearts: 3, start(F) { F.wave = 0; F.next = .6; }, tick(F, dt) {
      if (!F.foes.length && (F.next -= dt) <= 0) { F.wave++; F.next = .9; for (let i = 0; i < 2 + F.wave; i++) { const a = i / (2 + F.wave) * TAU + F.rnd(); foe({ x: S(a) * 2.9, z: C(a) * 2.9, k: 1, v: .5 + .07 * F.wave + F.rnd() * .15, wait: i * .35 }); } Armory.pop(V(roomNow.x, 1.2, 0), 'Wave ' + F.wave, 'gold'); }
      attackers(F, dt); tell0('Wave ' + Math.max(1, F.wave) + '. How long can you hold out?'); if (F.wave > 9 && !F.foes.length) end(1); }, hit(F, f) { F.score++; out(f, true); }, part: F => cl((F.wave - 1) / 8, 0, 1) },
    /* Rings, guards and sandbags at the same time */
    course: { hearts: 4, start(F) { F.n = 12; F.i = 0; F.par = 0; F.p = { x: here(), z: pos.z }; F.next = 2; F.guards = true; }, tick(F, dt, t) { if ((F.next -= dt) <= 0) { F.next = 2.1; danger(here(), pos.z, .5, 1); } ringRun(F, t); }, hit(F, f) { F.score++; out(f, true); }, part: F => F.over ? cl(1.2 - (F.t / (F.par + 12) - 1) * .5, .4, 1) * (.7 + F.hearts * .075) : F.i / F.n * .35 },
    /* The giant again, with helpers */
    giants: { len: 100, hearts: 5, start(F) { giantUp(F, 32); F.next = 4; }, tick(F, dt) { giantDo(F, dt, 1.05); if ((F.next -= dt) <= 0) { F.next = 5.5; const a = F.rnd() * TAU; if (F.foes.length < 5) foe({ x: S(a) * 2.8, z: C(a) * 2.8, k: 1, v: .7 }); } attackers(F, dt); tell0('The giant has helpers now!'); }, hit(F, f) { if (f !== F.big) return out(f, true); giantHit(F, f); if (f.hp <= 0) { out(f, true); end(.45 + F.hearts / 5 * .55); } }, part: F => (1 - F.big.hp / F.big.max) * .4 },
    /* A single heart */
    oneheart: { hearts: 1, start(F) { F.left = 18; F.next = .6; }, tick(F, dt) { if (F.left && F.foes.length < 4 && (F.next -= dt) <= 0) { F.next = 1.5; F.left--; const a = F.rnd() * TAU; foe({ x: S(a) * 2.9, z: C(a) * 2.9, k: 1, v: .55 + Math.min(.4, F.t * .015) }); } attackers(F, dt); tell0('One heart, no mistakes. ' + F.score + ' of 18.'); if (!F.left && !F.foes.length) end(1); }, hit(F, f) { F.score++; out(f, true); }, part: F => F.score / 18 * .9 },
    /* Straw close by for one weapon, birds far away for the other */
    swap: { len: 50, start(F) { F.goal = 16; }, tick(F, dt, t) {
      while (F.foes.length < 2 && F.score + F.foes.length < F.goal) { const up = F.flip = !F.flip; if (up) foe({ x: (F.rnd() - .5) * 4.4, z: -4.6 - F.rnd() * 1.6, k: 1, sky: true, shape: 'bird', c: '#5aa9f0', sc: 2.4, y0: 1 + F.rnd() * .5, y: 1 }); else foe({ ...spot([{ x: here(), z: pos.z }], .8, .3, 1.8), k: 1 }); }
      for (const f of F.foes) { f.a = Math.atan2(here() - f.x, pos.z - f.z); if (f.sky) f.y = f.y0 + S(t * 2 + f.i) * .12; } tell0('Straw: your close up weapon. Birds: your far weapon. ' + F.score + ' of ' + F.goal + '.'); if (F.score >= F.goal) end(F.t < 30 ? 1 : F.t < 40 ? .8 : .6); }, hit(F, f) { F.score++; out(f, true); }, part: F => F.score / F.goal * .6 },
    /* Ghosts you only see now and then */
    ghosts: { hearts: 3, start(F) { F.left = 12; F.next = .6; }, tick(F, dt, t) {
      if (F.left && F.foes.length < 3 && (F.next -= dt) <= 0) { F.next = 2; F.left--; const a = F.rnd() * TAU; foe({ x: S(a) * 2.9, z: C(a) * 2.9, k: 1, v: .55, c: '#b9a8f0', shape: 'dummy' }); } attackers(F, dt); for (const f of F.foes) { const on = (f.u + f.i * .37) % 1.7 < .5 || dist(f) < .55; f.g.visible = on; } tell0('They only show themselves for a moment. ' + F.score + ' of 12.'); if (!F.left && !F.foes.length) end(.4 + F.hearts / 3 * .6); }, hit(F, f) { F.score++; out(f, true); }, part: F => F.score / 12 * .6 },
    /* Remember which pillars lit up */
    memory: { hearts: 3, start(F) { ['#e0523c', '#4fd08a', '#4a90d8', '#ffd23a', '#b06ae0'].forEach((c, i) => { const f = orb(c, i, 5); f.lamp = c; f.hue = c; }); F.len0 = 3; learnRow(F, 1); }, tick(F, dt) {
      if (F.show != null) { F.show += dt; const i = Math.floor(F.show / .62), f = F.foes[F.row[i]]; F.foes.forEach(q => light(q, q === f && F.show % .62 < .45, '#fffbe0')); if (F.show >= 0 && i !== F.was && f) { F.was = i; Sound.play('tap', .8); } if (i >= F.row.length) { F.show = null; F.k = 0; F.foes.forEach(q => light(q, false)); } tell0('Watch the pillars…'); } else { for (const f of F.foes) if (f.lit && last - f.hit > .35) light(f, false); tell0('Now hit them in the same order. ' + F.k + ' of ' + F.row.length + '.'); } },
      hit(F, f) { if (F.show != null) return say0(f, 'Watch first'); light(f, true, '#fffbe0'); if (F.foes[F.row[F.k]] !== f) { if (ouch('Wrong one.') && F.hearts > 0) learnRow(F, 0); return; } Sound.play('pick', .7); if (++F.k >= F.row.length) { F.score++; if (F.score >= 5) return end(F.hearts > 2 ? 1 : F.hearts > 1 ? .85 : .7); learnRow(F, 1); } }, part: F => F.score / 5 * .7 },
    /* Somebody who looks just like you */
    shadow: { len: 80, hearts: 4, start(F) { const f = { x: 0, z: -1.6, y: 0, a: 0, hp: 12, max: 12, up: true, u: 0, hit: -9, sc: 1.2, c: '#3a3048', i: 1, st: 'walk', t: 0, k: 1 }; f.g = Folk.person(me, Folk.pack(my.look), true); f.g.traverse(o => { if (o.isMesh) { o.material = new T.MeshLambertMaterial({ color: K.col('#2c2440'), transparent: true, opacity: .88 }); } }); f.g.userData.shade = 1; put(f.g); F.foes.push(F.big = f); }, tick(F, dt, t) {
      const f = F.big, d = dist(f); f.t += dt; if (f.st == 'walk') { const turn = f.i % 2 ? 1 : -1, a = Math.atan2(f.x - here(), f.z - pos.z) + turn * .5, r = 1.15; walkTo(f, here() + S(a) * r, pos.z + C(a) * r, 1.25, dt); f.a = Math.atan2(here() - f.x, pos.z - f.z); if (f.t > 1.3 && d < 1.7) { f.st = 'wind'; f.t = 0; f.tx = here(); f.tz = pos.z; danger(f.tx, f.tz, .5, .72); } } else if (f.st == 'wind') { if (f.t > .72) { f.st = 'open'; f.t = 0; f.x += (f.tx - f.x) * .7; f.z += (f.tz - f.z) * .7; } } else if (f.t > 1.35) { f.st = 'walk'; f.t = 0; f.i++; }
      f.tilt = f.st == 'wind' ? -.3 : f.st == 'open' ? .35 : 0; label('wsh', f.st == 'open' ? 'Now!' : Math.ceil(f.hp) + ' of ' + f.max, roomNow.x + f.x, 1.2, f.z, f.st == 'open' ? 'gold' : 'foe'); tell0('Dodge, then strike while your shadow is off balance.'); }, hit(F, f) { if (f.st != 'open' && f.was != 'open') return say0(f, 'Blocked!'); f.hp -= 1.5; say0(f, 'Hit!', 'gold'); Sound.play('pick', .7); if (f.hp <= 0) { out(f, true); end(.45 + F.hearts / 4 * .55); } }, part: F => (1 - F.big.hp / F.big.max) * .4 }
  };
  /* Parts that several games share */
  function ringRun(F, t) { if (!F.ring) { if (F.i >= F.n) return end(null); const p = spot([F.p], 1.5, .4, 2.35); F.par += Math.hypot(p.x - F.p.x, p.z - F.p.z) / 1.95 + .35; F.ring = { ...p, g: hoop(p) }; F.p = p; if (F.guards && F.i % 2) F.lock = foe({ ...spot([p], .45, .2, 2.2), k: 1, c: '#e0846a', hp: 1 }); } const q = F.ring, shut = F.lock && !F.lock.dead; q.g.rotation.y = t * 1.5; q.g.visible = !shut || t % .6 < .35; label('wring', shut ? 'Beat the guard' : 'Ring ' + (F.i + 1), roomNow.x + q.x, 1.25, q.z, shut ? 'foe' : 'gold'); if (F.lock && !F.lock.dead) F.lock.a = Math.atan2(here() - F.lock.x, pos.z - F.lock.z); if (!shut && Math.hypot(here() - q.x, pos.z - q.z) < .42) { F.i++; scene.remove(q.g); Arms.burst(roomNow.x + q.x, .5, q.z, ['#ffd23a', '#ffffff'], 14, 1.5, .1); Sound.play('pick', .8); F.ring = null; } tell0('Run through the rings. ' + F.i + ' of ' + F.n + '.'); }
  function rowUp(F) { for (const f of F.foes) scene.remove(f.g); F.foes = []; const n = [4, 5, 6, 7][F.round++], L = [...Array(n).keys()].map(i => i + 1); for (let i = n - 1; i > 0; i--) { const j = F.rnd() * (i + 1) | 0; [L[i], L[j]] = [L[j], L[i]]; } L.forEach((no, i) => orb(['#efe6d4', '#e8c9a0'][i % 2], i, n).no = no); F.want = 1; }
  function giantUp(F, hp) { F.big = foe({ x: 0, z: -1.35, sc: 3.3, hp, max: hp, big: true, c: '#c99a4a' }); F.slam = 1.6; }
  function giantDo(F, dt, fast = 1) { const f = F.big; if (f.dead) return; f.a = Math.atan2(here() - f.x, pos.z - f.z); if ((F.slam -= dt * fast) <= 0) { F.m = (F.m || 0) + 1; F.slam = 2.1; f.wind = 1; if (F.m % 3) danger(here(), pos.z, .68, .95); else for (let i = 0; i < 5; i++) { const a = f.a + (i - 2) * .62; danger(f.x + S(a) * 1.25, f.z + C(a) * 1.25, .5, 1.05); } } f.wind = Math.max(0, (f.wind || 0) - dt); f.tilt = -.18 * S(f.wind * PI); label('wbig', Math.max(0, f.hp) + ' of ' + f.max, roomNow.x + f.x, 1.95, f.z, 'foe'); }
  function giantHit(F, f) { f.hp--; Sound.play('pick', .7); say0(f, '−1', 'gold'); }
  /* Straw men that walk up to you and hit when they are close */
  function attackers(F, dt) { for (const f of [...F.foes]) { if (f.big || f.wait && (f.wait -= dt) > 0) continue; f.wait = 0; const d = walkTo(f, here(), pos.z, f.v, dt, .5); f.a = Math.atan2(here() - f.x, pos.z - f.z); if (d < .62) { f.wind = (f.wind || 0) + dt; f.tilt = -.3 * Math.min(1, f.wind / .6); label('wa' + f.i, '!', roomNow.x + f.x, .62 * f.sc + .12, f.z, 'foe'); if (f.wind > .75) { f.wind = -.6; f.tilt = .5; ouch(); if (F.hearts <= 0) return; } } else { f.wind = 0; f.tilt = 0; } } }
  function rushers(F, dt) { if (F.left && (F.next -= dt) <= 0) { F.next = Math.max(1.05, 1.9 - F.t * .03); F.left--; const a = pos.a + (F.rnd() - .5) * 2.6; foe({ x: here() + S(a) * 3, z: pos.z + C(a) * 3, k: 1, shape: 'log', c: '#a8743c', sc: 1.5, st: 'wait' }); }
    for (const f of [...F.foes]) { if (f.st == 'wait') { f.a = Math.atan2(here() - f.x, pos.z - f.z); label('wr' + f.i, '!', roomNow.x + f.x, .8, f.z, 'foe'); if (f.u > .75) { f.st = 'run'; f.lead = 1.1; f.dx = S(f.a); f.dz = C(f.a); f.u = 0; } } else { const v = 3.1; f.x += f.dx * v * dt; f.z += f.dz * v * dt; f.go = 1; if (dist(f) < .3 && !f.bit) { f.bit = 1; ouch(); if (F.hearts <= 0) return; } if (f.u > 2.1) out(f); } } }
  function learnRow(F, more) { if (more) { F.row = Array.from({ length: F.len0++ }, () => F.rnd() * 5 | 0); } F.show = -.9; F.was = -1; F.k = 0; }

  /* ---------- The list: ten for each level of the yard ---------- */
  const LIST = [
    ['drill', '', 'Timing drill', 'Ten marks. Strike when the marker is in the green, best in the gold.'], ['drill', 'speed', 'Faster and faster', 'Every mark comes quicker than the one before.'], ['drill', 'small', 'The shrinking mark', 'The green part gets smaller every time.'], ['drill', 'slide', 'The sliding mark', 'The green part moves while you wait for it.'], ['drill', 'blind', 'With your eyes closed', 'The marker hides just before the end. Feel when to strike.'],
    ['drill', 'friend', 'Friend or straw', 'Leave the blue ones alone. Those are friends.'], ['drill', 'twice', 'Two in one go', 'Two green parts in one swing. Hit both.'], ['drill', 'bounce', 'Back and forth', 'The marker comes back. You choose the moment.'], ['drill', 'gold', 'Only gold counts', 'Six slow marks, but only perfect hits count.'], ['drill', 'beat', 'Copy the beat', 'Listen to a beat and tap it back.'],
    ['waves', '', 'Three waves', ''], ['yard', 'friends', 'Friends in the crowd', 'Straw pops up everywhere, and so do friends. Beat 14 and hurt nobody.'], ['yard', 'guard', 'Guard the lantern', 'Sixteen straw men want to put out the light.'], ['yard', 'dodge', 'Falling sandbags', 'No striking, only good footwork, for 30 seconds.'], ['yard', 'rings', 'Ring run', 'Run through 14 rings as fast as you can.'],
    ['yard', 'order', 'One, two, three', 'Hit the pillars in the order of their numbers.'], ['yard', 'lamps', 'Quick lamps', 'A lamp lights up. Hit it before it goes out.'], ['yard', 'giant', 'The straw giant', 'It is slow, but do not stand where it hits.'], ['yard', 'rush', 'Rolling logs', 'They come at you fast. Strike in time, or step aside.'], ['yard', 'back', 'Behind the shield', 'Their shield turns to you. Be quicker and get behind them.'],
    ['trial', '', 'Master trial', ''], ['yard', 'endless', 'Waves without end', 'Every wave is bigger. Nine are enough for three stars.'], ['yard', 'course', 'The great course', 'Rings, guards and falling sandbags, all at once.'], ['yard', 'giants', 'The giant and its helpers', 'A stronger giant that does not come alone.'], ['yard', 'oneheart', 'One heart', 'Eighteen straw men, and you may not get hit once.'],
    ['yard', 'swap', 'Two weapons', 'Straw close by, birds far away. Change weapons all the time.'], ['yard', 'ghosts', 'Ghosts', 'You only see them for a moment. Remember where they were.'], ['yard', 'memory', 'Remember the lights', 'Watch the pillars light up, then hit them in the same order.'], ['drill', 'mix', 'Everything at once', 'Fifteen marks, and every one is another drill.'], ['yard', 'shadow', 'Fight your shadow', 'It looks like you and it dodges like you. Strike when it is off balance.']
  ];
  const POINTS = [20, 30, 45], XP = [8, 15, 22], starsOf = q => q >= .88 ? 3 : q >= .65 ? 2 : q >= .35 ? 1 : 0, star = i => +(my.tw[i] || 0), tried = () => [...my.tw].filter(c => +c).length;
  const read = o => ({ tw: String(typeof o?.tw == 'string' ? o.tw : '').replace(/[^0-3]/g, '0').slice(0, 30).padEnd(30, '0') });

  /* The card after a round */
  function result(i, part, head) {
    part = cl(part || 0, 0, 1); const lv = i / 10 | 0, s = starsOf(part), was = star(i), k = F0.k; if (s > was) my.tw = my.tw.slice(0, i) + s + my.tw.slice(i + 1); const extra = Math.max(0, s - was) * 5, line = el('p', '', 'stars'); line.append(el('b', '★'.repeat(s)), '★'.repeat(3 - s)); line.setAttribute('aria-label', s + ' of 3 stars');
    Training.reward(k, Math.round(POINTS[lv] * part) + extra, part >= .35 ? XP[lv] : 4, head || (s > 2 ? 'Perfect training!' : s ? 'Well done!' : 'Good try!'), () => go(i), line); if (s) Daily.did('drill'); acts();
  }
  let F0 = { k: 'Q' };
  /* Start number i of the list */
  function go(i) {
    const [kind, id, n] = LIST[i], w = Arms.now(Armory.far), k = Training.kindOf(w); if (Training.busy || !Armory.inYard() || Training.yardLevel() < (i / 10 | 0) + 1) return; F0 = { k, i };
    if (kind == 'waves') { Training.waves({ then: (won, q) => result(i, won ? .55 + q.hearts * .09 : q.beat / 14 * .5, won ? 'You beat all three waves!' : '') }); return; } if (kind == 'trial') { close(); return Training.trial(); }
    if (kind == 'drill') return Training.drill({ mode: id, name: n, then: (hits, perfect, all) => result(i, id == 'gold' ? hits / all : (hits * .72 + perfect * .28 + (hits == all ? .06 * all : 0)) / all, hits + ' of ' + all + ', ' + perfect + ' perfect') });
    if (view == 'panel') close(); Training.put(); Training.posts(false); const g = G[id]; F = { g, no: i, w, kind: k, id, t: -1.1, foes: [], own: [], zones: [], hearts: g.hearts || 9, max: g.hearts || 0, hurt: -9, score: 0, last: -9, say: LIST[i][3], rnd: rng(i * 971 + Math.floor(Net.now() / 864e5) * 13 + 5) }; $('goal').hidden = true; bar.hidden = false; bar.children[0].textContent = n; g.start(F); if (swap()) Armory.bar(true); show(); acts();
  }
  const swap = () => !!F && F.id == 'swap';
  function show() { const h = F.max ? '♥'.repeat(Math.max(0, F.hearts)) : ''; const s = F.say + (h ? ' ' + h : ''); if (bar.children[1].textContent != s) bar.children[1].textContent = s; const b = bar.children[2]; b.hidden = !F.g.len; if (F.g.len) b.firstChild.style.width = 100 * (1 - Math.max(0, F.t) / F.g.len) + '%'; }
  function stop(quiet) { if (!F) return; for (const o of F.own) scene.remove(o); F = null; bar.hidden = true; Training.posts(true); if (!quiet) acts(); Armory.bar(true); }
  /* part: how well it went, or null to let the game itself say so */
  function end(part) { const q = F; if (!q) return; if (part === null || part === undefined) { q.over = true; part = q.g.part(q); } else q.over = true; stop(true); result(q.no, part); }
  function frame(dt, t) {
    if (!F) return; if (!roomNow || pos.x < 500 || !Armory.inYard()) return stop(); if (view != 'play') return; F.t += dt; if (F.t < 0) { show(); draw(dt, t); return; }
    for (const f of F.foes) { f.u += dt; f.go = 0; } F.g.tick(F, dt, t); if (!F) return; zones(dt); if (!F) return; if (F.max && F.hearts <= 0) return fail(); if (F.g.len && F.t >= F.g.len) { F.over = !F.g.hit; return end(F.g.part(F)); } show(); draw(dt, t);
  }
  const fail = () => { const p = F.g.part(F); end(p); };
  /* An arrow at your feet, to what you have to go to when it may be behind you */
  let arrow = null; function point(t) { const q = F.ring && F.lock && !F.lock.dead ? F.lock : F.ring || F.lit, on = !!q && Math.hypot(q.x - here(), q.z - pos.z) > .7; if (!arrow) { const s = new T.Shape(); s.moveTo(0, .3); s.lineTo(.2, 0); s.lineTo(.07, .05); s.lineTo(.07, -.18); s.lineTo(-.07, -.18); s.lineTo(-.07, .05); s.lineTo(-.2, 0); arrow = new T.Mesh(new T.ShapeGeometry(s).rotateX(PI / 2), mat('#ffb000', .95)); arrow.renderOrder = 5; } if (!on) { scene.remove(arrow); return; } if (!F.own.includes(arrow)) F.own.push(arrow); scene.add(arrow); const a = Math.atan2(q.x - here(), q.z - pos.z), r = .55 + (calm ? 0 : .05 * S(t * 6)); arrow.position.set(pos.x + S(a) * r, .05, pos.z + C(a) * r); arrow.rotation.y = a; }
  function draw(dt, t) { point(t); for (const f of F.foes) { const g = f.g, hop0 = f.go && !calm ? Math.abs(S(t * 9 + f.i)) * .06 : 0; if (f.sink) f.y = Math.max(-1.1, f.y - dt * 3); g.position.set(roomNow.x + f.x, f.y + hop0, f.z); g.rotation.set(f.tilt || 0, f.a, f.go ? S(t * 9 + f.i) * .08 : 0, 'YXZ'); g.scale.setScalar(f.sc * (t - f.hit < .15 ? 1.12 : 1)); if (f.st && f.shape == 'log') g.rotation.set(PI / 2 + (f.st == 'run' ? t * 9 : 0), 0, f.a + PI / 2, 'YXZ'), g.position.y = .2; if (g.userData.shade) pose(g, f.go, t); } }
  /* The Strike button */
  function attack() {
    if (!F || view != 'play' || last < (F.busy || 0) || F.t < 0 || !F.g.hit) return; const w = Arms.now(Armory.far), L = Arms.time(w); if (!swap() && Training.kindOf(w) != F.kind) return toast('Finish this with the weapon you began with.'); F.busy = last + L * .86; target.on = false; const X = here(), range = w.far ? 99 : .95 + .05 * w.stats[2];
    const c = F.foes.filter(f => f.up && !f.dead && !f.done && (!f.sky || w.far) && (f.sky || !swap() || !w.far)).map(f => { const d = Math.max(0, dist(f) - (f.big ? .45 : 0)), off = Math.abs(wrap(Math.atan2(f.x - X, f.z - pos.z) - pos.a)); return { f, d, s: d * (w.far ? .3 : 1) + off * (w.far ? .7 : .3) }; }).filter(q => q.d < range + .2 + (q.f.lead || 0)).sort((a, b) => a.s - b.s)[0], f = c?.f; if (f) pos.a = Math.atan2(f.x - X, f.z - pos.z); if (f) f.was = f.st; if (f) f.seen = Math.abs(wrap(Math.atan2(X - f.x, pos.z - f.z) - f.a)); tell(); Armory.swing(); const q0 = F;
    const strike = () => { if (F !== q0 || !f || f.dead) return; f.hit = last; Daily.did('aims'); F.g.hit(F, f); if (F && F.max && F.hearts <= 0) fail(); };
    setTimeout(() => { if (F !== q0 || !roomNow) return; if (!w.far) { if (f && Math.max(0, dist(f) - (f.big ? .45 : 0)) < range + .35) strike(); return; } const v = figs.me && Arms.muzzle(figs.me.g); if (!v) return strike(); const to = f ? V(roomNow.x + f.x, f.y + .35 * f.sc, f.z) : V(pos.x + S(pos.a) * 5, .4, pos.z + C(pos.a) * 5); Arms.fly(me, w, v, to, .2, 1, strike); }, L * Arms.when(w) * 1000);
  }

  /* ---------- Choosing ---------- */
  function open(at0) {
    if (F || Training.Q) return panel('Stop this training?', p => p.append(el('p', 'You keep what you learned before.')), [['Stop', () => { close(); if (F) { stop(); } else Training.end(false); }, 'go']], 'stop');
    const w = Arms.now(Armory.far), k = Training.kindOf(w), y = Training.yardLevel(), s = Training.skill(k), SK = Training.SK; tab = Math.min(2, at0 ?? tab);
    panel('Training: ' + SK[k][0].toLowerCase(), p => {
      Training.meter(p, k); p.append(el('p', Training.gives(k))); chips(p, 'Ways to train', [0, 1, 2].map(i => 'Level ' + (i + 1) + (y > i ? '' : ' (closed)')), i => i == tab, i => { open(i); });
      if (y <= tab) p.append(el('p', 'These ten open with a training yard of level ' + (tab + 1) + '.'));
      for (let i = tab * 10; i < tab * 10 + 10; i++) {
        const [kind, , n, d] = LIST[i], trick = Training.TRICKS[me]; let text = kind == 'waves' ? SK[k][3] : kind == 'trial' ? s[2] ? 'You passed it. ' + trick[0] + ': ' + trick[1] + '.' : 'A drill, three waves and a fast drill. It unlocks ' + trick[0] + ': ' + trick[1] + '.' + (s[0] < 5 ? ' You need level 5 in this skill first.' : '') : i == 0 ? Training.W[w.id].t + '. ' + d : d, ok = y > tab && (kind != 'trial' || s[0] >= 5 || s[2]);
        item(p, n, text, ok ? 'Start' : '', () => go(i), false, 1); tag(p, i, { ok, open: y > tab, trial: kind == 'trial', stars: star(i) }); if (y > tab && kind != 'trial') { const b = el('p', '', 'stars'), q = star(i); b.append(el('b', '★'.repeat(q)), '★'.repeat(3 - q)); b.setAttribute('aria-label', q + ' of 3 stars'); p.lastChild.firstChild.append(b); }
      }
      p.append(el('h3', 'All your skills')); Training.IDS.forEach((q, i) => item(p, SK[q][0], 'Level ' + my.sk[i][0] + (my.sk[i][2] ? ', mastered' : '') + '.')); p.append(el('p', 'You have stars in ' + tried() + ' of 30 ways. Every kind of weapon has its own skill. Tap Change in the yard to train another one. Skills help against critters. At the Arena and against other players everyone is equal.'));
    }, [], ['training', { k, tab, w }]);
  }
  return { read, open, go, frame, attack, stop, end, tried, LIST, G, get on() { return !!F; }, get F() { return F; }, get swap() { return swap(); } };
})();
