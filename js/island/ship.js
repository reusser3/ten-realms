/* Ships. Five parts from level 1 to 10. Every part changes how the ship looks, and the whole ship grows when the ship level reaches 5 and 10.
   Ship level = the average of the five parts, rounded down. The bow points toward +x. */
const PARTS = [
  { k: 'hull', n: 'Hull', d: 'Toughness' },
  { k: 'sails', n: 'Sails', d: 'Speed' },
  { k: 'cargo', n: 'Cargo', d: 'Carry more' },
  { k: 'guns', n: 'Weapons', d: 'Longer range' },
  { k: 'figure', n: 'Figurehead', d: 'Just for looks' }];
const shipLevel = p => Math.floor(PARTS.reduce((a, q) => a + p[q.k], 0) / PARTS.length);
const shipStage = p => { const l = shipLevel(p); return l >= 10 ? 3 : l >= 5 ? 2 : 1; };
const SHIP_NAMES = ['', 'Little cog', 'Royal caravel', 'Crown galleon'];
/* Castle colors. Other realms can pass their own look here later. */
const CASTLE_LOOK = {
  wood: ['#8a5c36', '#7a4e2c', '#2f4672'], deck: '#b98a55', rail: ['#5d3a20', '#8c6a3a', '#d9a93c'], trim: '#35589c', gold: '#e3b341', mast: '#6b4424',
  sail(x, w, h, stage) {
    for (let i = 0; i < 5; i++) { x.fillStyle = i % 2 ? '#f3ead6' : '#35589c'; x.fillRect(i * w / 5, 0, w / 5 + 1, h); }
    if (stage > 1) { x.strokeStyle = '#e8c14c'; x.lineWidth = stage * 6; x.strokeRect(x.lineWidth / 2, x.lineWidth / 2, w - x.lineWidth, h - x.lineWidth); }
    const s = (k, c) => { x.fillStyle = c; x.beginPath(); x.moveTo(w * (.5 - .16 * k), h * (.52 - .24 * k)); x.lineTo(w * (.5 + .16 * k), h * (.52 - .24 * k)); x.lineTo(w * (.5 + .16 * k), h * .52); x.quadraticCurveTo(w * (.5 + .12 * k), h * (.52 + .17 * k), w * .5, h * (.52 + .25 * k)); x.quadraticCurveTo(w * (.5 - .12 * k), h * (.52 + .17 * k), w * (.5 - .16 * k), h * .52); x.fill(); };
    s(1.15, '#2a457c'); s(1, '#e8c14c'); x.fillStyle = '#b8392e'; x.fillRect(w * .475, h * .32, w * .05, h * .38); x.fillRect(w * .38, h * .44, w * .24, h * .055);
  }
};
function buildShip(p, look = CASTLE_LOOK) {
  const T = THREE, K = Kit, PI = Math.PI, st = shipStage(p), i = st - 1;
  const tier = l => l >= 10 ? 3 : l >= 7 ? 2 : l >= 4 ? 1 : 0; // four materials: wood, iron, silver, gold
  const L = [2.3, 3.0, 3.8][i], W = [.86, 1.04, 1.24][i] * (1 + .008 * p.hull), H = [.34, .44, .56][i] + .006 * p.hull, bow = [.3, .42, .5][i], stern = [.32, .5, .72][i], aft = .42;
  const wd = u => W * Math.pow(Math.sin(PI * Math.min(1, Math.max(0, u * (1 - aft) + aft * .5))) + 1e-4, .6) * (u > .6 ? Math.pow(Math.max(0, 1 - (u - .6) / .4), .55) : 1);
  const sheer = u => H + bow * Math.pow(Math.max(0, u - .5) * 2, 2.4) + stern * Math.pow(Math.max(0, .5 - u) * 2, 2.4);
  const keel = u => -.27 + bow * .9 * Math.pow(Math.max(0, u - .62) / .38, 2.6) + stern * .6 * Math.pow(Math.max(0, .3 - u) / .3, 2.6);
  const skin = (u, a, out = 0) => { const s = sheer(u), k = Math.min(keel(u), s - .03); return [(u - .5) * L, s - (s - k) * Math.pow(Math.max(0, Math.sin(a)), .75), -Math.cos(a) * (Math.max(.02, wd(u)) / 2 + out)]; };
  const flags = [];
  const g = K.make(() => {
    // Hull shell and deck
    { const n = 34, m = 12, v = [], c = [], ix = [], wood = K.col(look.wood[i]), dark = wood.clone().multiplyScalar(.72), q = new T.Color();
      for (let a = 0; a <= n; a++) for (let b = 0; b <= m; b++) { v.push(...skin(a / n, PI * b / m)); const e = Math.min(b, m - b); q.copy((e + (a >> 2)) % 2 ? wood : dark); c.push(q.r, q.g, q.b); }
      for (let a = 0; a < n; a++) for (let b = 0; b < m; b++) { const e = a * (m + 1) + b, f = e + m + 1; ix.push(e, f, e + 1, f, f + 1, e + 1); }
      const s = new T.BufferGeometry(); s.setAttribute('position', new T.Float32BufferAttribute(v, 3)); s.setAttribute('color', new T.Float32BufferAttribute(c, 3)); s.setIndex(ix); s.computeVertexNormals(); K.add(s, '#fff');
      const dv = [], di = []; for (let a = 0; a <= n; a++) { const u = a / n, y = sheer(u) - .13, w = Math.max(.02, wd(u)) * .46; dv.push((u - .5) * L * .99, y, -w, (u - .5) * L * .99, y, w); } for (let a = 0; a < n; a++) di.push(a * 2, a * 2 + 1, a * 2 + 2, a * 2 + 1, a * 2 + 3, a * 2 + 2);
      const d = new T.BufferGeometry(); d.setAttribute('position', new T.Float32BufferAttribute(dv, 3)); d.setIndex(di); d.computeVertexNormals(); K.add(d, look.deck); }
    { const n = 12, v = [], ix = [], c = skin(0, PI / 2); v.push(c[0], sheer(0) - .1, 0); for (let b = 0; b <= n; b++) v.push(...skin(0, PI * b / n)); for (let b = 1; b <= n; b++) ix.push(0, b, b + 1); // back panel
      const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(v, 3)); q.setIndex(ix); q.computeVertexNormals(); K.add(q, look.wood[i]); K.rod(skin(0, 0), skin(0, PI), .035 + .004 * i, look.rail[i]); if (st > 1) K.ball(.09 * st * .7, look.gold, c[0] - .01, sheer(0) - .2, 0, .3, 1, 1); }
    for (const s of [0, PI]) K.tube([...Array(13)].map((_, a) => skin(a / 12, s)), .03 + .004 * i, look.rail[i], 40);
    // Painted stripes along the side: one from hull level 2, two from level 5
    for (const h of p.hull >= 5 ? [.22, .5] : p.hull > 1 ? [.22] : []) for (const s of [h, PI - h]) K.tube([...Array(13)].map((_, a) => skin(a / 12, s, .004)), .02 + .004 * i, st == 3 ? look.gold : look.trim, 40);
    // Hull level: metal bands around the hull, one more each level
    const metal = ['#6f5a45', '#5f666e', '#aab4bd', look.gold][tier(p.hull)];
    for (let a = 1; a < p.hull; a++) { const u = .1 + .74 * a / Math.max(2, p.hull); K.tube([...Array(9)].map((_, b) => skin(u, PI * b / 8, .012)), .018 + .002 * tier(p.hull), metal, 24); }
    if (p.hull >= 7) K.tube([skin(.72, PI / 2, 0), [L * .4, -.05, 0], [L * .56, .02, 0], [L * .64, .04, 0]], .05, metal, 12); // ram
    // Aft castle
    const ax = -L * .36, ay = sheer(.14) - .12, aw = W * .7;
    if (st == 1) K.box(L * .18, .18, aw, look.wood[0], ax, ay - .08);
    else {
      const h = st == 2 ? .3 : .36; K.box(L * .22, h, aw, look.wood[i], ax, ay - .08); K.box(L * .235, .05, aw + .08, look.rail[i], ax, ay - .08 + h);
      for (const s of [-1, 1]) for (let a = 0; a < 2 + (st == 3); a++) K.box(.09, .11, .02, '#ffd873', ax - .16 + a * .16, ay + .03, s * (aw / 2 + .005));
      if (st == 3) { K.box(L * .16, .3, aw * .86, look.wood[2], ax - .08, ay + .33); K.box(L * .175, .05, aw * .94, look.gold, ax - .08, ay + .63); for (const s of [-1, 1]) { K.box(.1, .12, .02, '#ffd873', ax - .08, ay + .42, s * (aw * .43 + .005)); K.cyl(.02, .02, .22, look.gold, ax - .3, ay + .66, s * aw * .36, 6); K.ball(.06, '#ffdf7a', ax - .3, ay + .93, s * aw * .36); } }
      else { K.cyl(.015, .015, .2, look.mast, ax - .24, ay + .24, 0, 6); K.ball(.05, '#ffdf7a', ax - .24, ay + .48); }
    }
    // Sails: size grows every level. Jib at 3, top sails at 6, extra jib and gold tips at 9.
    const k = .74 + .036 * p.sails, masts = [[.05, 1]], cloth = K.wear(new T.MeshStandardMaterial({ map: K.canvas((x, w, h) => look.sail(x, w, h, st)), side: T.DoubleSide, roughness: .75 })), plain = '#efe5cf';
    if (st == 2) masts.splice(0, 1, [.42, .95], [-.38, .82]); if (st == 3) masts.splice(0, 1, [.95, .86], [.1, 1.05], [-.72, .8]);
    for (const [x, m] of masts) {
      const s = k * m * [1, 1.04, 1.1][i], w = 1.2 * s, h = 1.0 * s, y0 = sheer(x / L + .5) + .3, top = p.sails >= 6, mh = h + .42 + (top ? h * .55 : 0) + y0 - .1;
      K.cyl(.03, .048, mh, look.mast, x, .1, 0, 9);
      const sq = (w, h, y) => { const q = new T.PlaneGeometry(w, h, 10, 8), a = q.attributes.position; for (let j = 0; j < a.count; j++) { const u = a.getX(j) / (w / 2), v = a.getY(j) / (h / 2); a.setZ(j, .24 * s * (1 - u * u) * (1 - .5 * v * v)); a.setX(j, a.getX(j) * (1 - .12 * v)); } q.computeVertexNormals(); q.rotateY(PI / 2); K.add(q, cloth, x + .04, y + h / 2, 0); K.rod([x, y + h + .02, -w * .48], [x, y + h + .02, w * .48], .026, look.mast); if (p.sails >= 9) for (const z of [-1, 1]) K.ball(.045, look.gold, x, y + h + .02, z * w * .48); };
      sq(w, h, y0); if (top) sq(w * .68, h * .5, y0 + h + .07);
      if (st == 3 || p.sails >= 8) { K.cyl(.15, .1, .11, look.wood[1], x, y0 + h + .02, 0, 12); }
      flags.push([x, .1 + mh, .3 + .012 * p.sails]);
    }
    const f = masts[0], tri = (a, b, c) => { const q = new T.BufferGeometry(), v = [], ix = [], n = 8, id = (r, s) => r * (n + 1) - r * (r - 1) / 2 + s; for (let r = 0; r <= n; r++) for (let s = 0; s <= n - r; s++) { const u = r / n, w = s / n, t = 1 - u - w; v.push(a[0] * t + b[0] * u + c[0] * w, a[1] * t + b[1] * u + c[1] * w, 2.6 * u * w * t); } for (let r = 0; r < n; r++) for (let s = 0; s < n - r; s++) { ix.push(id(r, s), id(r + 1, s), id(r, s + 1)); if (s < n - r - 1) ix.push(id(r + 1, s), id(r + 1, s + 1), id(r, s + 1)); } q.setAttribute('position', new T.Float32BufferAttribute(v, 3)); q.setIndex(ix); q.computeVertexNormals(); K.add(q, plain); };
    const bx = L * .5, by = sheer(1); if (p.sails >= 3) { K.rod([bx - .15, by - .06, 0], [bx + .5, by + .2, 0], .026, look.mast); tri([bx + .44, by + .18, 0], [f[0] + .28, by + .16, 0], [f[0] + .08, .1 + 1.45 * k * f[1] + by * .5, 0]); } if (p.sails >= 9) tri([bx + .2, by + .14, .06], [f[0] + .5, by + .22, .06], [f[0] + .16, .1 + 1.15 * k * f[1] + by * .5, .06]);
    // Cargo: one more crate, barrel or sack each level, in rows along the deck. Gold chest at 10.
    const kinds = ['crate_A_big', 'barrel', 'sack', 'crate_B_big'], cs = [1, 1.12, 1.25][i], spots = [];
    for (let r = 0; r < 5; r++) for (const z of [-1, 1]) spots.push([(-.13 + r * .115) * L, z * W * .235]); const free = spots.filter(q => masts.every(m => Math.abs(m[0] - q[0]) > .09));
    for (let a = 0; a < p.cargo; a++) { const [x, z] = free[a % free.length], up = a >= free.length ? .2 * cs : 0; if (a == 9) K.group(x, sheer(x / L + .5) - .13 + up, z, {}, () => { K.box(.26, .15, .18, '#8a5a30'); K.box(.27, .05, .19, look.gold, 0, .15); K.box(.05, .1, .2, look.gold, 0, .05); }); else K.put(kinds[(a * 3 + 1) % 4], x, z, { y: sheer(x / L + .5) - .13 + up, s: cs, r: a * .7 }); }
    // Weapons: cannons per side, thicker and brighter with level
    const guns = Math.ceil(p.guns / 2), gc = ['#3a3a40', '#4d5560', '#98a2ab', look.gold][tier(p.guns)], gr = .036 + .0035 * p.guns;
    for (let a = 0; a < guns; a++) { const x = (guns == 1 ? .06 : -.17 + .42 * a / (guns - 1)) * L, u = x / L + .5, z = wd(u) / 2, y = sheer(u) + .015; for (const s of [-1, 1]) { K.add(new T.CylinderGeometry(gr, gr * 1.35, .2 + .012 * p.guns, 12), gc, x, y + gr, s * (z + .02), o => o.rotation.x = s * PI / 2); K.box(gr * 3.2, .06, .13, look.wood[2], x, y - .05, s * (z - .06)); if (p.guns >= 4) K.add(new T.TorusGeometry(gr * 1.1, .013, 6, 14), look.gold, x, y + gr, s * (z + .1)); } }
    // Figurehead: knob, then a horse that turns from wood to iron, silver and gold
    const fc = ['#c99a5e', '#6d757d', '#c3ccd3', look.gold][tier(p.figure)];
    if (p.figure == 1) K.ball(.075, fc, bx + .03, by + .02, 0); else K.group(bx - .04, by - .1, 0, { s: .72 + .06 * p.figure + .12 * i }, () => {
      K.tube([[-.05, -.06, 0], [.1, .06, 0], [.13, .22, 0], [.2, .34, 0]], .07, fc, 16); K.ball(.08, fc, .22, .35, 0, 1.15, .95, .8); K.ball(.055, fc, .33, .29, 0, 1.4, .85, .85); for (const s of [-1, 1]) { K.cone(.024, .09, fc, .17, .4, s * .04, 6); K.ball(.015, '#1b1b20', .26, .38, s * .06); }
      const mane = p.figure >= 4 ? look.trim : '#7a4e2c'; for (let a = 0; a < 5; a++) K.ball(.045, mane, .13 - .03 * a + .02, .4 - .075 * a, 0, .9, 1, .6);
      if (p.figure >= 6) K.tube([[.29, .36, 0], [.31, .29, .055], [.33, .24, 0], [.31, .29, -.055], [.29, .36, 0]], .011, look.gold, 16);
      if (p.figure >= 8) for (const s of [-1, 1]) for (let a = 0; a < 3; a++) K.add(new T.SphereGeometry(.13 - .02 * a, 10, 8), fc, -.06 - a * .07, .12 + a * .06, s * (.1 + a * .035), o => { o.scale.set(1.3, .35, .12); o.rotation.set(0, s * .35, 2.6); });
      if (p.figure == 10) { K.cyl(.06, .05, .045, '#fff1b0', .2, .43, 0, 10); for (let a = 0; a < 5; a++) K.cone(.017, .05, '#fff1b0', .2 + .05 * Math.cos(a * 1.257), .475, .05 * Math.sin(a * 1.257), 6); } });
  });
  // Flags wave on their own
  g.userData.flags = flags.map(([x, y, s]) => { const m = new T.Mesh(new T.PlaneGeometry(s, s * .5, 6, 1).translate(-s / 2, 0, 0), new T.MeshStandardMaterial({ color: K.col(st == 3 ? look.gold : look.trim), side: T.DoubleSide, roughness: .8 })); m.position.set(x, y - s * .25, 0); g.add(m); return m; });
  g.userData.size = { L, W, deck: ay_(), helm: -L * .27 }; function ay_() { return sheer(.23) - .13; }
  return g;
}
