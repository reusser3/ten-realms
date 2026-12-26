/* What closes a room: full walls behind the sculpted ones, a ceiling with beams, and a door in front. Training yards are outdoors, so they get grass, plants and the sky instead.
   Walls are only painted on the inside. When a camera stands outside (trying on a costume), you look right through them. */
const Shells = (() => {
  const K = Kit, T = THREE, PI = Math.PI, made = {}; let inner = null;
  const mix = (a, b, k) => '#' + new T.Color(a).lerp(new T.Color(b), k).getHexString();
  /* A strip of wall between two lines of points, seen from the inside */
  function strip(A, B, c) { const v = [], ix = []; for (let i = 0; i < A.length; i++) v.push(...A[i], ...B[i]); for (let i = 0; i + 1 < A.length; i++) { const a = i * 2; ix.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); return K.add(g, c); }
  function build(r, q) {
    const s = Realms.STYLE[r], n = q.outline.length, H = 2.75, W = Math.max(...q.outline.map(p => p[0])), G = q.gable ? q.gable * 1.7 : 0, top = x => H + (G ? G * Math.max(0, 1 - Math.abs(x) / (W + .15)) : 0), apex = H + (G || 1);
    /* The outline a little farther out, closed, and turned so that the inside is in front */
    let P = q.outline.map((p, i) => { const a = q.outline[(i + n - 1) % n], b = q.outline[(i + 1) % n], u = b[0] - a[0], w = b[1] - a[1], d = Math.hypot(u, w) || 1; let nx = w / d, nz = -u / d; if (nx * p[0] + nz * p[1] < 0) { nx = -nx; nz = -nz; } return [p[0] + nx * .17, p[1] + nz * .17]; });
    let area = 0; P.forEach((p, i) => { const b = P[(i + 1) % n]; area += p[0] * b[1] - b[0] * p[1]; }); if (area < 0) P.reverse(); P = [...P, P[0]]; const len = [0]; for (let i = 1; i < P.length; i++) len.push(len[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
    const L = len[n], at = d => { d = (d % L + L) % L; let i = 1; while (len[i] < d) i++; const k = (d - len[i - 1]) / (len[i] - len[i - 1] || 1), a = P[i - 1], b = P[i]; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, Math.atan2(-(b[1] - a[1]), b[0] - a[0])]; };
    /* the middle of the front, where the door is */
    let mid = 0, best = 1e9; for (let d = 0; d < L; d += .02) { const [x, z] = at(d), e = Math.abs(x) + (z < 0 ? 9 : 0); if (e < best) { best = e; mid = d; } }
    const low = mix(s.wall2, s.wood, .35), wall = mix(s.wall, s.wall2, .3), roof = mix(s.roof, s.wall, .35), y = (h, o = 0) => P.map(p => [p[0] * (1 - o), typeof h == 'function' ? h(p[0]) : h, p[1] * (1 - o)]);
    const skin = K.make(() => { strip(y(-.1), y(.62), low); strip(y(.62), y(x => top(x)), wall); strip(y(.6, .012), y(.7, .012), s.trim); strip(y(x => top(x) - .2, .012), y(x => top(x), .012), s.wood);
      const v = [0, apex, 0], ix = []; for (const p of P) v.push(p[0], top(p[0]), p[1]); for (let i = 1; i < P.length; i++) ix.push(0, i, i + 1); const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); const f = g.toNonIndexed(); f.computeVertexNormals(); K.add(f, roof); });
    const m = Math.round(L / 1.25), wood = K.make(() => { for (let i = 0; i < m; i++) { const [x, z, a] = at(mid + (i + .5) * L / m), h = top(x); K.group(x, 0, z, { r: a }, () => K.box(.13, h, .12, s.wood)); K.rod([x * .985, h - .06, z * .985], [0, apex - .06, 0], .045, s.wood); }
      K.ball(.13, s.trim, 0, apex - .1, 0); K.cyl(.012, .012, apex - 2.35, s.trim, 0, 2.3, 0, 6); K.add(new T.TorusGeometry(.5, .025, 6, 28), s.trim, 0, 2.3, 0, o => o.rotation.x = PI / 2); for (let i = 0; i < 6; i++) { const a = i * PI / 3, x = Math.cos(a) * .5, z = Math.sin(a) * .5; K.rod([x, 2.3, z], [0, 2.62, 0], .008, s.trim); K.cyl(.035, .025, .06, s.trim, x, 2.3, z, 8); K.ball(.055, ['#ffcf6a', 1.7], x, 2.41, z, 1, 1.25, 1); }
      const [dx, dz, da] = at(mid); K.group(dx, 0, dz, { r: da }, () => { K.box(1.02, 1.62, .1, s.wood, 0, 0, .05); K.cyl(.51, .51, .1, s.wood, 0, 1.57, .05, 24).rotation.x = PI / 2; K.box(.84, 1.58, .06, mix(s.wood, '#c98a4a', .45), 0, 0, .1); K.cyl(.42, .42, .06, mix(s.wood, '#c98a4a', .45), 0, 1.55, .1, 24).rotation.x = PI / 2; for (const h of [.35, 1.2]) K.box(.84, .07, .03, s.trim, 0, h, .14); K.ball(.045, s.trim, .3, .8, .16); K.box(1.0, .03, .5, s.cloth[0], 0, .01, .42); });
      for (const d of [-1.5, 1.5]) { const [x, z, a] = at(mid + d); K.group(x, 0, z, { r: a }, () => { K.box(.6, .84, .06, s.wood, 0, 1.0, .02); K.box(.48, .72, .04, ['#cfe6f0', 1.12], 0, 1.06, .05); K.box(.48, .04, .03, s.wood, 0, 1.4, .08); K.box(.04, .72, .03, s.wood, 0, 1.06, .08); }); } });
    inner = inner || K.wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .75 })); skin.children.forEach(o => { o.material = inner; }); /* a doorstep, so there is always floor in the picture */const step = K.make(() => K.add(new T.CircleGeometry(9, 40).rotateX(-PI / 2), mix(s.floor, '#000000', .25), 0, -.17, 0)); const g = new T.Group(); for (const o of [skin, wood, step]) { flat(o); g.add(o); } g.userData.wood = wood; return g;
  }
  /* Around a training yard: grass, the plants of the realm, and the sea far away */
  function outside(r) {
    const g = new T.Group(), c = Realms.LAND[r], disc = K.make(() => { K.add(new T.CircleGeometry(34, 60).rotateX(-PI / 2), c[0], 0, -.09, 0); K.add(new T.RingGeometry(34, 38, 60).rotateX(-PI / 2), c[2], 0, -.1, 0); K.add(new T.RingGeometry(38, 900, 60).rotateX(-PI / 2), '#0b5f7a', 0, -.12, 0); }), q = rng(r * 31 + 3), list = [], P = Homes.plants(r).map((p, k) => [p, k]).filter(([p]) => p.id != 'lamp'); flat(disc); g.add(disc);
    for (let i = 0; i < 90; i++) { const a = q() * TAU, d = 4.6 + 27 * Math.sqrt(q()), [p, k] = P[Math.floor(q() * P.length)], big = p.size > 1.8; if (big && d < 14) continue; list.push({ k, x: Math.cos(a) * d, y: -.09, z: Math.sin(a) * d, s: (big ? 2.6 : 2.1) * (.8 + q() * .5), r: q() * TAU }); }
    const f = Homes.flora({ i: r, S: 1 }, list); g.add(f.g); f.update('sail', 0, 0); g.userData.flora = f; return g;
  }
  return { get(r, t, q) { const k = r + t; return made[k] = made[k] || (t == 'yard' ? outside(r) : build(r, q)); } };
})();
