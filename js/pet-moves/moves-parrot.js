/* The giant parrot: walks and stands like the toucan (Rig.bird), with its own attack and tricks */
(() => {
  const { T, S, C, PI, W2, cl, mix, sm, on, step, blink, ball, pool, put, rnd } = Rig.h, { body, head, tail, wings, rest, feet, gait, idle, fly, REST } = Rig.bird, BOOM = .62, HIT = 1.28;
  /* Cannonball: it swells its chest, leans far back, and one huge shot kicks it backwards */
  function cannon(u, t) {
    const K = u.K, w = on(t, .05, .5, .56, .64), k = t > BOOM ? Math.exp(-(t - BOOM) * 4.5) : 0, a = on(t, .55, .66, 1.3, 1.8), sh = .02 * S(t * 60) * w;
    body(u, { y: -.09 * a - .05 * w, z: -.08 * w - .14 * k, px: -.34 * w + .16 * a - .34 * k + sh }); for (const L of u.legs) step(u, L, L.x * .30 * Math.max(a, w), 0, L.s == 'l' ? .12 * Math.max(a, w) : -.12 * Math.max(a, w)); head(u, -.34 * w + .18 * a - .25 * k, -.30 * w + .06 * a - .20 * k, 0, 0, .10 * w + .30 * a + .75 * k); const o = Math.max(a, w); wings(K, mix(REST, .25, o) + .5 * k, mix(.94, .08, o), .25 * k); tail(K, -.25 * o + .35 * k, 0, t); blink(K, .4 * w);
  }
  /* Copycat: it dances along, left and right, and talks with every step */
  function dance(u, t) {
    const K = u.K, k = on(t, .05, .35, 2.6, 2.95), b = t * 2.6, i = Math.floor(b), f = b % 1, sd = i % 2 ? 1 : -1, hop = S(PI * cl(f * 1.6)) * k, side = mix(-sd, sd, sm(f * 2.2)) * k, half = Math.floor(b / 4) % 2;
    body(u, { x: .09 * side, y: .05 * hop - .04 * k, roll: -.16 * side, yaw: .28 * side, px: -.04 * k }); for (const L of u.legs) step(u, L, .06 * side + L.x * .25 * k, (L.s == 'l') == (sd > 0) ? .10 * hop : 0, 0, (L.s == 'l') == (sd > 0) ? .5 * hop : 0); head(u, .10 * S(b * W2) * k, -.10 * k, .45 * side, .55 * side, .5 * Math.max(0, S(b * W2)) * k);
    for (const [n, s] of [['l', 1], ['r', -1]]) { const up = half ? 1 : (s == sd ? 1 : .15), r = mix(REST, mix(-.5, .75, up) + .25 * S(b * W2), k), q = mix(.94, .15, k * up); K['w' + n].rotation.set(0, s * q * .5, s * r); K['w2' + n].rotation.set(0, -s * q * .3, s * .3 * up * S(b * W2 - .7) * k); K['w3' + n].rotation.set(0, s * q * .85, s * .4 * up * S(b * W2 - 1.3) * k); } tail(K, .15 * k, .35 * side, t); blink(K, 0);
  }
  /* Treasure toss: a gold coin, flipped three times, each one higher */
  const TT = [[.45, 1.10, .42], [1.25, 2.0, .62], [2.15, 3.1, .90]];
  function toss(u, t) {
    const K = u.K; let y = 0, up = 0; for (const [a, b] of TT) { const f = on(t, a - .22, a - .05, a - .03, a + .12); up += on(t, a - .02, a + .12, b - .02, b + .12); y += -.12 * f + .06 * on(t, a - .02, a + .05, a + .1, a + .22); } const fin = on(t, 3.12, 3.3, 3.7, 3.98), d = on(t, 3.02, 3.1, 3.14, 3.3);
    body(u, { y: y - .05 * d, px: -.10 * up - .10 * fin }); feet(u, .2 * fin); head(u, -.22 * up - .10 * fin, -.42 * up + .15 * d - .15 * fin, .2 * S(t * 3) * (1 - up) * (1 - fin), 0, .30 * up + .25 * fin); wings(K, mix(REST, .75 + .08 * S(t * 20), fin), mix(.94, .02, fin), .15 * fin); tail(K, -.1 * up, 0, t); blink(K, .6 * fin);
  }
  const disc = new T.CylinderGeometry(1, 1, .22, 24).rotateX(PI / 2), fx = () => pool([[1, ball], [50, ball, 1], [26, ball, 0, .8], [1, disc], [3, Rig.h.ring, 1]]);
  function show(f, G, move, t) {
    const u = G.userData, m = u.mouth, g = u.d.mouth;
    if (move == 'attack') { const q = (t - BOOM) / (HIT - BOOM), z = g[2] + 1.75 * q; if (q > 0 && q < 1) { put(f, 0, 0, mix(g[1], .1, q) + 1.9 * q * (1 - q), z, .125, '#26232c'); for (let i = 0; i < 8; i++) { const r = q - i * .035; if (r > 0) put(f, 1 + i, 0, mix(g[1], .1, r) + 1.9 * r * (1 - r) + .10, g[2] + 1.75 * r, .05 * (1 - i / 8), i % 2 ? '#ffd23a' : '#ff8a1f'); } } if (t > BOOM && t < BOOM + .5) for (let i = 0; i < 12; i++) { const e = (t - BOOM) / .5, a = i * 2.4; put(f, 51 + i, m.x + C(a) * .22 * e, m.y + S(a) * .2 * e + .1 * e, m.z + .15 + .6 * e * rnd(i), .11 * (1 - e) * (.6 + rnd(i)), '#d9d4dc', .8 * (1 - e)); }
      const e = (t - HIT) / .62; if (e > 0 && e < 1) { const Z = g[2] + 1.75, o = 1 - (1 - e) ** 3; for (let i = 0; i < 42; i++) { const a = i * 2.4, r = .55 * o * (.35 + rnd(i)), h = rnd(i + 9); put(f, 1 + i, S(a) * r, .1 + .75 * h * o * (1.2 - .7 * e), Z + C(a) * r, .13 * (1 - e) * (.5 + rnd(i + 3)), ['#fff3a6', '#ffcf2e', '#ff8f1f', '#ee4313'][Math.min(3, Math.floor(e * 4 + rnd(i + 5)))]); } for (let i = 0; i < 14; i++) { const a = i * 2.1; put(f, 63 + i, S(a) * .45 * o, .3 + .7 * e * (.6 + rnd(i)), Z + C(a) * .45 * o, .15 * S(PI * e), '#5b5560', .7 * (1 - e)); } } }
    else if (move == 'trick') { const b = t * 2.6 % 1; if (t > .3 && t < 2.6) for (let i = 0; i < 3; i++) { const e = b - i * .16; if (e > 0 && e < .6) { const o = put(f, 78 + i, m.x + u.aim.x * (.12 + .45 * e), m.y + .05, m.z + u.aim.z * (.12 + .45 * e), .06 + .28 * e, i % 2 ? '#1f63c4' : '#e0402c', .9 * (1 - e / .6)); if (o) o.lookAt(o.position.clone().add(u.aim)); } } }
    else if (move == 'trick2') { let y = .03, spin = 0; for (const [a, b, H] of TT) if (t > a && t < b) { const v = (t - a) / (b - a); y += 4 * H * v * (1 - v); spin = v * 6 * PI; } if (t > .15 && t < 3.6) { const o = put(f, 77, m.x, m.y + y, m.z + .02, .115 * cl((t - .15) * 6) * cl((3.6 - t) * 5), '#ffc52e'); if (o) o.rotation.set(spin, spin * .3, 0); } const e = (t - 3.12) / .7; if (e > 0 && e < 1) for (let i = 0; i < 26; i++) { const a = i * 2.4, r = .75 * (1 - (1 - e) ** 2) * (.4 + rnd(i)); put(f, 1 + i, m.x + S(a) * r, m.y + .1 + r * .6 * rnd(i + 4) - .8 * e * e, m.z + C(a) * r * .6, .035 * (1 - e), i % 3 ? '#ffd23a' : '#fff3b0'); } }
  }
  Rig.kinds.parrot = { fx, show, LONG: { attack: 2.15, trick: 3, trick2: 4 }, pose(u, G, m, t) { m == 'walk' ? gait(u, t, 0) : m == 'run' ? gait(u, t, 1) : m == 'attack' ? cannon(u, t) : m == 'trick' ? dance(u, t) : m == 'trick2' ? toss(u, t) : m == 'fly' ? fly(u, t) : idle(u, t); } };
})();
