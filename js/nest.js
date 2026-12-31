/* Your pet is home: in every Realm House stand a bed of straw for the pet, a bowl and a golden statue of the animal of the realm. Ethan approved it on 2026-12-31 (rooms C, tools/studio/version2 on the branch version-2-ideas).
   The pet lies there when its player has one that has hatched, in its own age and colors. This is only for show: the real pet still waits where it waits.
     Nest.furnish(q, r)  puts them into a room, where nothing else stands
     Nest.frame(t)       the pet breathes and looks around */
const Nest = (() => {
  const T = THREE, S = Math.sin, C = Math.cos, PI = Math.PI, P = (g, c, k) => Look.piece(g, c, k), at = (g, x, y, z, rx = 0, ry = 0, rz = 0) => g.applyMatrix4(new T.Matrix4().compose(new T.Vector3(x, y, z), new T.Quaternion().setFromEuler(new T.Euler(rx, ry, rz)), new T.Vector3(1, 1, 1)));
  const shapes = {}, mat = Look.mat(), BEDS = [.60, .52, .44, .37], STAND = .34; let pet = null;
  const mesh = (g, x, z) => { const m = new T.Mesh(g, mat); m.castShadow = m.receiveShadow = true; m.position.set(x, 0, z); return m; };
  function bed(r, R) {
    if (shapes['bed' + r + R]) return shapes['bed' + r + R]; const c = Finery.SET[r], rnd = Coat.rng(5), L = [at(P(new T.CylinderGeometry(R * .92, R, .05, 30), c.cloth, 4), 0, .03, 0), at(P(new T.TorusGeometry(R * .94, .075, 8, 32).rotateX(PI / 2), '#c99a4a', 1), 0, .07, 0)];
    for (let i = 0; i < 80; i++) { const a = rnd() * 6.28, d = R * (.90 + .12 * rnd()); L.push(at(P(new T.CylinderGeometry(.008, .008, .24, 3), i % 3 ? '#e0b85a' : '#c08f3a', 1), S(a) * d, .10 + .06 * rnd(), C(a) * d, PI / 2 + (rnd() - .5) * .5, a + PI / 2 + (rnd() - .5), 0)); } return shapes['bed' + r + R] = Look.join(L);
  }
  function bowl(r) { if (shapes['bowl' + r]) return shapes['bowl' + r]; const c = Finery.SET[r]; return shapes['bowl' + r] = Look.join([at(P(new T.CylinderGeometry(.14, .10, .09, 18), c.plate, 3), 0, .05, 0), at(P(new T.TorusGeometry(.14, .017, 7, 22).rotateX(PI / 2), c.rim, 3), 0, .095, 0), ...[0, 1, 2, 3, 4].map(i => at(P(new T.SphereGeometry(.045, 9, 7), ['#ff5a4a', '#ffb02e', '#8fd05a'][i % 3], 6), S(i * 2.4) * .062, .115 + (i == 4 ? .04 : 0), C(i * 2.4) * .062))]); }
  function statue(r) { return shapes['gold' + r] = shapes['gold' + r] || Pet.golden(r, false).then(g0 => { const g = g0.clone(), b = g0.userData.box, h = .80, k = Math.min(h / (b.max.y - b.min.y), h * 1.15 / (b.max.z - b.min.z), h * 1.05 / (b.max.x - b.min.x)); g.applyMatrix4(new T.Matrix4().makeScale(k, k, k)); g.translate(0, .20 - b.min.y * k, 0); return Look.join([g, at(P(new T.CylinderGeometry(.31, .35, .12, 24), '#a9a49c', 2), 0, .06, 0), at(P(new T.CylinderGeometry(.27, .30, .08, 24), '#c9c2b6', 2), 0, .16, 0), at(P(new T.TorusGeometry(.305, .014, 6, 30).rotateX(PI / 2), Finery.SET[r].rim, 3), 0, .125, 0)]); }).catch(e => { delete shapes['gold' + r]; throw e; }); }
  /* The best open place for something as wide as `w`: near (x, z), out of the way to the throne and the door */
  function spot(q, w, x, z, more) {
    let best = null; const keep = [q.throne, q.bed, q.closet, q.fishwall].filter(Boolean); for (let u = -3; u <= 3; u += .12) for (let v = -3; v <= q.front - .5; v += .12) {
      if (Math.abs(u) - w < .32 || Math.hypot(u, v - q.front) < w + .95 || keep.some(o => Math.hypot(o.x - u, o.z - v) < w + .42) || more.some(o => Math.hypot(o[0] - u, o[1] - v) < w + o[2] + .3)) continue; const s = Math.hypot(u - x, v - z); if (best && s >= best[2]) continue;
      let ok = !q.taken(u, v) && q.inside(u, v); for (let i = 0; ok && i < 24; i++) { const a = i * PI / 8, m = i < 16 ? w + .05 : w * .55; if (!q.inside(u + C(a) * m, v + S(a) * m) || q.taken(u + C(a) * m, v + S(a) * m)) ok = false; } if (ok) best = [u, v, s]; }
    return best;
  }
  function furnish(q, r) {
    pet = null; const wide = Math.max(...q.outline.map(p => p[0])), put = [], at0 = [-wide * .52, q.front * .16]; let b = null, R = 0; for (const n of BEDS) if (!b && (b = spot(q, n + .05, ...at0, put))) R = n; if (b) { put.push([b[0], b[1], R + .02]); q.g.add(mesh(bed(r, R), b[0], b[1])); }
    const s = spot(q, STAND, wide * .52, q.front * .12, put); if (s) { put.push([s[0], s[1], STAND - .02]); statue(r).then(g => { const m = mesh(g, s[0], s[1]); m.rotation.y = Math.atan2(-s[0], q.front * .6 - s[1]); q.g.add(m); shade(); }).catch(() => {}); }
    if (b) { const w = spot(q, .14, b[0] * .6, b[1] + R + .15, put); if (w && w[2] < 1.4) { put.push([w[0], w[1], .13]); q.g.add(mesh(bowl(r), w[0], w[1])); } }
    const d = Pet.read(r === me ? my : players[r]).pet; if (b && d?.s) { const age = Pet.ageOf(d); Pet.make(r, age, d.c).then(G => { const o = new T.Group(), h = G.userData.d.size, k = Math.min(1, R * 1.9 / Math.max(h[3] - h[0], h[5] - h[2])) * 1; o.scale.setScalar(k); o.position.set(b[0], .06, b[1]); o.rotation.y = Math.atan2(-b[0], q.front - b[1]); G.userData.m.castShadow = true; o.add(G); q.g.add(o); pet = { G, o, q, r }; shade(); }).catch(() => {}); }
    /* nobody walks through them */ const t0 = q.taken, f0 = q.free, b0 = q.bare, hit = (x, z) => put.some(p => Math.hypot(p[0] - x, p[1] - z) < p[2]); q.taken = (x, z) => t0(x, z) || hit(x, z); if (b0) q.bare = (x, z) => b0(x, z) || hit(x, z); q.free = (x, z) => f0(x, z) && !hit(x, z) && ![0, 1.57, 3.14, 4.71].some(a => hit(x + C(a) * .07, z + S(a) * .07)); q.nest = b && { x: b[0], z: b[1] };
  }
  function frame(t) { if (!pet || pet.q !== roomNow) return; const { G, o, r } = pet; o.visible = !(r === me && Pet.riding); if (o.visible) G.position.y = Critters.pose(G, G.userData.gait, t, 0) + (/float|swim/.test(G.userData.gait) ? .12 : 0); }
  return { furnish, frame };
})();
