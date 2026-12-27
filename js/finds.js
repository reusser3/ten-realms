/* Something to explore for: every island hides one small treasure chest. After you open it, another one waits in a new place a while later.
   Everyone has their own chests, in the same places, so nobody races for them. */
const Finds = (() => {
  const PAY = 5, BACK = 480000, key = l => LK('find-' + l.id), mem = {}; let mesh = null, here = null, at = null, tick = 0;
  const state = l => { if (!mem[l.id]) { let s = null; try { s = JSON.parse(ls.get(key(l)) || 'null'); } catch (e) {} mem[l.id] = { n: num(s?.n) | 0, t: num(s?.t) }; } return mem[l.id]; };
  /* Good hiding places, away from the roads, houses and trees */
  function places(l) {
    if (l.hide) return l.hide; const P = [], r = rng(l.id * 77 + 5), home = l.kind == 'home', S = l.built.length ? l.solid.concat(l.built) : l.solid; for (let k = 0; k < 900 && P.length < 8; k++) { const a = r() * TAU, d = l.R0 * (.35 + .5 * r()), x = Math.cos(a) * d, z = Math.sin(a) * d, h = localHeight(l, x, z); if (h < .42 || home && (roadAt(x, z) < 1.5 || PLOTS.some(p => Math.hypot(p.x - x, p.z - z) < p.r + .8)) || Math.abs(localHeight(l, x + .2, z) - h) + Math.abs(localHeight(l, x, z + .2) - h) > .12) continue; const [X, Z] = toWorld(l, x, z); if (S.some(s => Math.hypot(s[0] - X, s[1] - Z) < s[2] + .35) || P.some(p => Math.hypot(p[0] - X, p[1] - Z) < l.R * .35)) continue; P.push([X, Z]); }
    return l.hide = P;
  }
  function look() {
    here = at = null; if (!my || aboard || pos.x > 500 || far) return; const n = nearLand(pos.x, pos.z), l = n.l; if (l.kind == 'arena' || l.kind == 'trade' || locked(l) || l.kind == 'home' && !guestOK(l.i)) return;
    const s = state(l), P = places(l); if (!P.length || Date.now() < s.t) return; here = l; at = P[s.n % P.length];
  }
  function frame(dt, t) {
    if ((tick -= dt) < 0) { tick = .4; look(); } if (!mesh) { mesh = Homes.thing('chest'); mesh.visible = false; scene.add(mesh); }
    const d = at ? Math.hypot(at[0] - pos.x, at[1] - pos.z) : 99; mesh.visible = d < 16; if (!mesh.visible) return; mesh.position.set(at[0], ground(...at), at[1]); mesh.rotation.y = here.id * 1.3; mesh.scale.setScalar(1 + .04 * Math.sin(t * 3)); if (d < 3.5) label('chest', 'Treasure', at[0], mesh.position.y + .5, at[1], 'gold');
  }
  const near = () => at && Math.hypot(at[0] - pos.x, at[1] - pos.z) < .85;
  function open() { if (!near()) return; const l = here, s = state(l); s.n++; s.t = Date.now() + BACK; ls.set(key(l), JSON.stringify(s)); puff(at[0], at[1], 0xffc83d); at = here = null; Ranks.add('chest', 10); Daily.did('chest'); earn(PAY, 'You found a treasure chest. Another one is hidden here a bit later.'); acts(); }
  return { frame, near, open, places };
})();
