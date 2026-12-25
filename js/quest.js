/* Learning by playing: one goal at a time, with a guide light that shows the way. my.q is the current step.
   Each step has a text, a place to go (or null) and a test for when it is done. After the last step it suggests the next thing to work on. */
const Quest = (() => {
  const touch = matchMedia('(pointer:coarse)').matches, plot = i => { const l = homeOf(me); return toWorld(l, PLOTS[i].x, PLOTS[i].z + PLOTS[i].r * .6); }, dock = () => { const l = homeOf(me); return toWorld(l, DOCK.x, 6.2); }, wild = i => { const l = LANDS.find(l => l.kind == 'wild' && l.i == i); return l; };
  /* On the way to a place over the sea. On foot, first back to the ship. */
  const viaShip = p => aboard ? p : on() == homeOf(me) ? dock() : on() == arena ? [0, 7.6] : [boat.x, boat.z];
  const hall = () => Realms.HALL[me], on = () => pos.x > 500 ? null : nearLand(pos.x, pos.z).l, have = i => my.res[i] + my.hold[i], tree = i => { const l = wild(i), t = tiles.filter(t => t.land == l && t.rest < Date.now()).sort((a, b) => Math.hypot(a.x - pos.x, a.z - pos.z) - Math.hypot(b.x - pos.x, b.z - pos.z))[0]; return on() == l && !aboard && t ? [t.x, t.z] : viaShip(berth(l)); };
  const homeward = () => viaShip(berth(homeOf(me))), seen = { walk: 0, look: 0 };
  /* Where to get what is still missing for a price */
  const missing = c => c.findIndex((n, i) => have(i) < n), fetch0 = (c, what) => { const i = missing(c); if (i < 0) return my.res.every((n, j) => n >= (c[j] || 0)) ? null : ['Sail home to unload.', homeward()]; if (i > 4) return ['Beat the Leviathan\'s henchmen for ' + c[i] + ' scales, for ' + what + '.', null]; if (my.credits < cost()) return ['You need credits to gather. Play at the Arena, or fish crates out of the sea.', arenaGo()]; if (held() >= hold()) return ['Your hold is full. Sail home to unload.', homeward()]; if (locked(wild(i))) return ['Build more at home to clear the storm over ' + WILD[i] + '.', null]; return ['Gather ' + RES[i].toLowerCase() + ' at ' + WILD[i] + ' for ' + what + '. You have ' + have(i) + ' of ' + c[i] + '.', tree(i)]; };
  const free = () => [4, 3, 2, 5, 1, 6, 7].find(j => plotOpen(my, j) && !my.plots[j]), shop = () => +Object.keys(my.plots).find(j => my.plots[j].t == 'market') || 0;
  const arenaGo = () => on() == arena && !aboard ? [0, 1.6] : viaShip(berth(arena));
  const S = [
    { t: () => touch ? 'Slide your left thumb on the screen to walk.' : 'Walk with W A S D or the arrow keys.', at: () => null, ok: () => seen.walk > 1.6 },
    { t: () => touch ? 'Slide your right thumb to look around.' : 'Drag with the mouse to look around.', at: () => null, ok: () => seen.look > 160 },
    { t: () => 'Follow the light down to your ship.', at: dock, ok: () => aboard },
    { t: () => aboard ? 'Sail to Timber island. ' + (touch ? 'Tap the water or use your left thumb.' : 'Click the water or use the keys.') : 'Get back on your ship and sail to Timber island.', at: () => viaShip(berth(wild(0))), ok: () => !aboard && on() == wild(0) || have(0) > 0 },
    { t: () => 'Walk up to the trees and gather timber. You have ' + have(0) + ' of 6.', at: () => tree(0), ok: () => have(0) >= 6 },
    { t: () => aboard ? 'Sail home. Your timber is unloaded at your dock.' : 'Go back to your ship and take the timber home.', at: homeward, ok: () => my.res[0] >= 6 },
    { t: () => 'Follow the light up the hill and build your ' + hall().toLowerCase() + '.', at: () => on() == homeOf(me) && !aboard ? plot(0) : homeward(), ok: () => !!my.plots[0] },
    { t: () => 'It is yours. Go inside and look around.', at: () => plot(0), ok: () => pos.x > 500 },
    { t: () => pos.x > 500 ? 'Nice place. Go outside when you are ready.' : 'See the beam of light over the sea? That is the Arena. Sail there.', at: () => pos.x > 500 ? null : arenaGo(), ok: () => !aboard && on() == arena },
    { t: () => 'Walk to the golden stage and win some credits.', at: arenaGo, ok: () => my.games > 0 },
    { t: () => { const f = fetch0(BUILD.work.c[0], 'a workshop'); return f ? f[0] : 'New building spots opened at home. Build a workshop.'; }, at: () => { const f = fetch0(BUILD.work.c[0], ''); return f ? f[1] : on() == homeOf(me) && !aboard ? plot(4) : homeward(); }, ok: () => levels(my) > 1 },
    { t: () => { const f = fetch0([2, 1], 'your ship'); return f ? f[0] : 'Your ship can grow too. Open Ship parts and upgrade the cargo hold.'; }, at: () => { const f = fetch0([2, 1], ''); return f ? f[1] : null; }, ok: () => PARTS.some(p => my.ship[p.k] > 1) },
    { t: () => pos.x > 500 && plotOf(pos.x) == 0 ? 'Walk to the closet in the corner and open it.' : 'Your ' + hall().toLowerCase() + ' has a closet for your costumes. Go in and take a look.', at: () => pos.x > 500 ? null : on() == homeOf(me) && !aboard ? plot(0) : homeward(), ok: () => !!(my.met & 16) },
    { t: () => { const f = fetch0(BUILD.market.c[0], 'a market'); return f ? f[0] : free() ? 'Build a market at home. It sells new costumes.' : 'Upgrade your ' + hall().toLowerCase() + ' to open a spot for a market.'; }, at: () => { const f = fetch0(BUILD.market.c[0], ''); return f ? f[1] : on() == homeOf(me) && !aboard ? plot(free() || 0) : homeward(); }, ok: () => lvl('market') > 0 },
    { t: () => { const i = shop(); return pos.x > 500 && plotOf(pos.x) == i ? 'Walk up to a costume to see it and its price.' : 'Go into your market and look at the costumes.'; }, at: () => pos.x > 500 ? null : on() == homeOf(me) && !aboard ? plot(shop()) : homeward(), ok: () => !!(my.met & 32) }];
  /* After the lessons: always one clear thing to work toward */
  function next() { const h = my.plots[0]?.l || 0, n = levels(my), shut = clouded.filter(locked).sort((a, b) => a.need - b.need)[0]; if (!h) return [S[6].t(), S[6].at()]; if (h < 3 && (h == 1 ? n >= 3 : n >= 6)) { const c = BUILD.hall.c[h], f = fetch0(c, hall() + ' level ' + (h + 1)); return f || ['Upgrade your ' + hall().toLowerCase() + ' to level ' + (h + 1) + '.', on() == homeOf(me) && !aboard ? plot(0) : homeward()]; } if (shut) return ['Build ' + (shut.need - n) + ' more level' + (shut.need - n == 1 ? '' : 's') + ' at home to clear the storm over ' + (shut.need > 8 ? 'the far ' : '') + WILD[shut.i] + '.', null]; return ['Your realm is thriving. Win at the Arena and hunt the Leviathan\'s henchmen.', null]; }
  let wisp, glow, beamQ, where = null, lx = null, lz = null, shown = '';
  function build() {
    const add = (g, code, c) => { const m = new T.Mesh(g, Kit.wear(new T.MeshBasicMaterial({ color: Kit.col(c), transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.AdditiveBlending, fog: false }), code)); m.renderOrder = 7; m.visible = false; scene.add(m); return m; };
    beamQ = add(new T.CylinderGeometry(1, 1, 1, 24, 1, true), 'diffuseColor.a*=.75*pow(1.-clamp(vL.y+.5,0.,1.),1.6);', '#fff0a0'); wisp = new T.Mesh(new T.SphereGeometry(.05, 14, 10), new T.MeshBasicMaterial({ color: 0xfff6c8 })); wisp.visible = false; scene.add(wisp);
    glow = new T.Sprite(new T.SpriteMaterial({ map: Kit.canvas((x, w) => { const g = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); g.addColorStop(0, '#fff3b0'); g.addColorStop(.25, '#ffd85a99'); g.addColorStop(1, '#ffb52e00'); x.fillStyle = g; x.fillRect(0, 0, w, w); }, 64, 64), transparent: true, depthWrite: false, blending: T.AdditiveBlending })); glow.scale.setScalar(.5); wisp.add(glow);
  }
  function frame(dt, t) {
    if (!wisp) build(); if (!my || view == 'start') { $('goal').hidden = true; return; }
    if (lx != null && !aboard && Math.hypot(pos.x - lx, pos.z - lz) < 1) seen.walk += Math.hypot(pos.x - lx, pos.z - lz); lx = pos.x; lz = pos.z;
    if ((Math.floor(t * 6) != Math.floor((t - dt) * 6) || !shown)) { let moved0 = false; while (my.q < S.length && S[my.q].ok()) { my.q++; moved0 = true; } if (moved0) { save(); $('goal').classList.remove('new'); void $('goal').offsetWidth; $('goal').classList.add('new'); hud(); }
      const s = my.q < S.length ? [S[my.q].t(), S[my.q].at()] : next(); where = s[1]; const g = $('goal'); if (g.textContent != s[0]) g.textContent = s[0]; shown = s[0]; g.hidden = view != 'play' || far; reveal(); }
    const v = !!where && view == 'play' && pos.x < 500; wisp.visible = v && !far; beamQ.visible = v; if (!v) return; const [x, z] = where, way = !aboard && Paths.next(pos.x, pos.z, x, z, 7), dx = (way ? way[0] : x) - pos.x, dz = (way ? way[1] : z) - pos.z, d = Math.hypot(dx, dz) || 1, sea = aboard, r = Math.min(d, sea ? 5 : .62), y = (sea ? 1.7 : ground(pos.x, pos.z) + .36) + Math.sin(t * 3) * (sea ? .15 : .03), k = Math.min(1, dt * 4), W = wisp.position, X = pos.x + dx / d * r, Z = pos.z + dz / d * r; if (Math.hypot(W.x - X, W.z - Z) > 12) W.set(X, y, Z); W.x += (X - W.x) * k; W.z += (Z - W.z) * k; W.y += (y - W.y) * k; wisp.scale.setScalar(sea ? 3.2 : .42);
    const w = far ? 2.2 : sea ? 1.1 : .1, h = far ? 40 : sea ? 26 : 2.6, gy = height(x, z) > 0 ? ground(x, z) : 0; beamQ.scale.set(w, h, w); beamQ.position.set(x, gy + h / 2, z); beamQ.material.opacity = (sea ? 1 : .45) * Math.min(1, Math.hypot(x - pos.x, z - pos.z) / (sea ? 9 : 1.6));
  }
  /* Buttons appear when you first need them */
  function reveal() { $('bmap').classList.toggle('off', my.q < 3); $('bfam').classList.toggle('off', my.q < 9); $('bship').classList.toggle('off', my.q < 11); }
  return { frame, did(k, n) { if (k == 'look') seen.look += n; }, get steps() { return S.length; }, get place() { return where; } };
})();
