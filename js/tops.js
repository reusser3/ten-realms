/* What you can stand on. Furniture, mushrooms, rocks and other small things have a top, measured from their own shape.
   You get onto one by jumping. Feet.y is how high your feet are above the world's zero. */
const Tops = (() => {
  /* The highest surface in every small square, seen from above. Anything between `cap` and `roof` is too high to stand on, and closes the square. */
  function measure(geo, size, cap, roof) {
    const P = geo.attributes.position.array, I = geo.index.array; let R0 = 0; for (let i = 0; i < P.length; i += 3) if (P[i + 1] < roof) R0 = Math.max(R0, Math.abs(P[i]), Math.abs(P[i + 2]));
    const c = size || Math.max(.02, R0 / 14), n = Math.ceil(R0 / c) + 1, w = n * 2, H = new Float32Array(w * w), shut = new Uint8Array(w * w), at = v => Math.floor(v / c) + n, put = (i, j, y) => { if (i < 0 || j < 0 || i >= w || j >= w || y >= roof) return; const k = j * w + i; if (y > cap) shut[k] = 1; else if (y > H[k]) H[k] = y; };
    for (let t = 0; t < I.length; t += 3) {
      const a = I[t] * 3, b = I[t + 1] * 3, d = I[t + 2] * 3, ax = P[a], ay = P[a + 1], az = P[a + 2], bx = P[b], by = P[b + 1], bz = P[b + 2], dx = P[d], dy = P[d + 1], dz = P[d + 2], D = (bz - dz) * (ax - dx) + (dx - bx) * (az - dz);
      put(at(ax), at(az), ay); if (Math.abs(D) < 1e-9) continue;
      for (let j = at(Math.min(az, bz, dz)); j <= at(Math.max(az, bz, dz)); j++) for (let i = at(Math.min(ax, bx, dx)); i <= at(Math.max(ax, bx, dx)); i++) { const x = (i - n + .5) * c, z = (j - n + .5) * c, u = ((bz - dz) * (x - dx) + (dx - bx) * (z - dz)) / D, v = ((dz - az) * (x - dx) + (ax - dx) * (z - dz)) / D; if (u >= 0 && v >= 0 && u + v <= 1) put(i, j, u * ay + v * by + (1 - u - v) * dy); }
    }
    return { get(x, z) { const i = at(x), j = at(z); if (i < 0 || j < 0 || i >= w || j >= w) return 0; const k = j * w + i; return shut[k] ? 9 : H[k]; } };
  }
  /* Inside a room */
  function room(q, x, z) { if (!q.tops) { const g = q.g.children.find(m => m.isMesh && m !== q.shell)?.geometry; if (!g) return q.taken(x, z) ? 9 : 0; q.tops = measure(g, .1, 1.2, 1.8); } let h = q.tops.get(x, z); if (q.taken(x, z) && h < .08) for (const [a, b] of [[.1, 0], [-.1, 0], [0, .1], [0, -.1]]) h = Math.max(h, q.taken(x + a, z + b) ? q.tops.get(x + a, z + b) : 0); return h < .08 ? q.taken(x, z) ? 9 : 0 : h; }
  /* May you be here with your feet at this height? */
  function fits(q, x, z, y) { for (let i = 0; i < 9; i++) { const a = i * .785, r = i < 8 ? .07 : 0, u = x + Math.cos(a) * r, w = z + Math.sin(a) * r; if (!q.inside(u, w) || q.taken(u, w) && room(q, u, w) > y + .06) return false; } return true; }
  /* On an island: the top of one plant or rock at a spot, as a world height. 0 when there is nothing. */
  const kinds = {};
  /* A building, for who comes from above. Its shape is measured when it is there */
  const shapeOn = (l, o) => { const id = l.i + '/' + o.key; if (!kinds[id]) { const g = built[l.i * 20 + o.plot]?.g?.children.find(m => m.isMesh)?.geometry; if (!g) return null; kinds[id] = measure(g, .13, 99, 999); } return kinds[id]; };
  function roof(l, o, x, z) { const q = shapeOn(l, o), h = q ? q.get((x - o.x) / l.S, (z - o.z) / l.S) : 0; return h ? o.y + h * l.S : 0; }
  /* The highest spot of a building where there is room for both feet */
  function peak(l, o) { const q = shapeOn(l, o); if (!q) return null; if (!q.peak) { let b = [0, 0, 0]; /* rather flat first, so not on top of a pole */ for (const bump of [.12, .3, 9]) { if (b[0]) break; for (let x = -1.6; x <= 1.6; x += .1) for (let z = -1.6; z <= 1.6; z += .1) { const c = q.get(x, z), h = Math.min(c, q.get(x + .13, z), q.get(x - .13, z), q.get(x, z + .13), q.get(x, z - .13)); if (h > .4 && c - h < bump && c > b[0]) b = [c, x, z]; } } q.peak = b; } const [h, x, z] = q.peak; return [o.x + x * l.S, o.y + h * l.S, o.z + z * l.S]; }
  function plant(l, o, x, z) { if (o.top) return o.top(x, z); if (o.key) return roof(l, o, x, z); if (o.dome) { const d = Math.hypot(x - o.x, z - o.z) / o.dome; return d < 1 ? o.y + o.dome * (.3 + .72 * Math.sqrt(1 - d * d)) : 0; } const id = l.i + '-' + o.k; if (!kinds[id]) { const g = l.flora?.kinds.find(q => q.k == o.k)?.low?.geometry; if (!g) return 0; kinds[id] = measure(g, 0, 9, 99); } const s = o.s * l.S, u = (x - o.x) / s, w = (z - o.z) / s, c = Math.cos(o.r), n = Math.sin(o.r), h = kinds[id].get(u * c - w * n, u * n + w * c); return h ? o.y + h * s : 0; }
  let near = [], nl = null, nb = null, nx = 1e9, nz = 0; function around(l, x, z) { if (l != nl || l.built !== nb || Math.hypot(x - nx, z - nz) > .8) { nl = l; nb = l.built; nx = x; nz = z; near = (l.stand || []).filter(o => Math.hypot(o.x - x, o.z - z) < 3.2); for (const s of l.built) if (s[4] && Math.hypot(s[0] - x, s[1] - z) < 4) near.push(s[4]); } return near; }
  /* The height you would stand on here, for feet that come from height y. Things higher than that are not under you. */
  function under(x, z, y, tol = .06) { if (x > 500) { if (!roomNow) return 0; const h = room(roomNow, x - roomNow.x, z); return h <= y + tol ? h : 0; } let g = ground(x, z); const l = nearLand(x, z).l; for (const o of around(l, x, z)) { const h = plant(l, o, x, z); if (h > g && h <= y + tol) g = h; } return g; }
  /* Does something at about your own height stand in the way while you are up on something? */
  function wall(x, z, y, tol) { const l = nearLand(x, z).l; return around(l, x, z).some(o => { const h = plant(l, o, x, z); return h > y + tol && h < y + .45; }); }
  /* Is this trunk or rock below your feet, so that you can go over it? */
  const over = (l, s, x, z, y) => { const o = s[4]; if (!o || y < o.y + .1) return false; const h = plant(l, o, x, z); return h <= y + .1; };
  return { fits, under, wall, over, plant, peak };
})();
