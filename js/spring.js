/* A fun way to move on a home island, and something shiny to reach with it. First realm: the Mushroom forest, with springy mushrooms. Ethan tries this one before the other nine get their own.
   Springy mushrooms: walk or jump onto one and it throws you up. Every bounce in a row goes higher (UP), until you touch the ground. So you reach the big caps and the roofs, and can stand on them (js/tops.js).
   Golden mushrooms lie on the five tallest caps and on the roofs of the Realm House and the buildings on plots 1 and 2. Everybody finds their own, each one once a day, also as a visitor.
     my.up   [day, then for every realm the ones you took, as bits]
   Places follow from the map alone, so they are the same for everybody. Others see the jump through `e` (js/player.js), and the mushroom move through `sb`: [which one, how many bounces]. */
const Spring = (() => {
  const T = THREE, S = Math.sin, C = Math.cos, HAS = [0], UP = [1.9, 3.3, 5.1, 7.4], R = .62, TOP = .5, PAY = 3, ROOFS = [0, 1, 2], NOROOF = ['yard', 'mon'];
  const has = l => l?.kind == 'home' && HAS.includes(l.i), springs = {}, seenSb = {}; const shine = []; let count = 0, mine = 0, near0 = [], tick = 0;

  /* ---------- Shapes ---------- */
  const cap = d => d < R ? TOP - .2 * (d / R) ** 2 : 0;
  function shapes() {
    const c = Kit.make(() => {
      const P = [[0, TOP]]; for (let i = 1; i <= 9; i++) { const d = R * i / 9; P.push([d, cap(d * .999)]); } P.push([R * 1.04, .27], [R * .99, .235], [R * .7, .25], [.16, .27]);
      Kit.lathe(P.reverse(), '#ffb81f', 0, 0, 0, 40); Kit.add(new T.TorusGeometry(R * 1.045, .024, 8, 40), ['#6af0d0', 1.25], 0, .27, 0, o => { o.rotation.x = Math.PI / 2; });
      for (const [a, d, r] of [[0, 0, .15], [.3, .36, .085], [1.5, .39, .1], [2.6, .35, .075], [3.7, .38, .1], [4.9, .36, .085], [5.7, .47, .05], [2.0, .5, .045], [3.1, .49, .05], [.9, .5, .05]]) Kit.ball(r, '#fff3df', C(a) * d, cap(d) - .012, S(a) * d, 1, .2, 1);
      for (let i = 0; i < 20; i++) { const a = i / 20 * TAU; Kit.rod([C(a) * .15, .262, S(a) * .15], [C(a) * R * .93, .242, S(a) * R * .93], .008, '#e6cfae'); }
    }), s = Kit.make(() => { /* the stem is a pile of soft rings, like a spring */ for (let i = 0; i < 4; i++) Kit.add(new T.TorusGeometry(.13 - i * .006, .042, 10, 24), i % 2 ? '#f0e2c6' : '#ffdf9a', 0, .03 + i * .068, 0, o => { o.rotation.x = Math.PI / 2; }); Kit.cyl(.12, .14, .27, '#f0e2c6', 0, 0, 0, 18); for (const a of [.5, 2.5, 4.4]) Kit.ball(.05, '#6fae4a', C(a) * .2, .01, S(a) * .2, 1, .5, 1); });
    return { c, s };
  }
  const gold = () => { const g = new T.Group(), m = Kit.make(() => { Kit.lathe([[.03, .1], [.1, .095], [.125, .11], [.115, .16], [.07, .21], [0, .228]], ['#ffc21f', 1.25], 0, 0, 0, 20); Kit.cyl(.03, .042, .11, ['#ffe9a8', 1.1], 0, 0, 0, 12); for (const [a, d] of [[.4, .07], [2.4, .075], [4.5, .07]]) Kit.ball(.021, ['#fff8dc', 1.2], C(a) * d, .2 - .25 * d, S(a) * d, 1, .5, 1); }); g.add(flat(m));
    const h = new T.Sprite(new T.SpriteMaterial({ map: Kit.canvas((x, w) => { const q = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); q.addColorStop(0, '#fff3b0cc'); q.addColorStop(.3, '#ffd85a66'); q.addColorStop(1, '#ffb52e00'); x.fillStyle = q; x.fillRect(0, 0, w, w); }, 64, 64), transparent: true, depthWrite: false, blending: T.AdditiveBlending })); h.scale.setScalar(.85); h.position.y = .12; g.add(h); return g; };

  /* ---------- Places ---------- */
  /* What can be climbed: the five tallest plants (size 2), and the roofs */
  const trees = l => l.stand.filter(o => !o.top && Homes.plants(l.i)[o.k].size > 1.8);
  function build() {
    let kit = null; for (const l of LANDS) {
      if (!has(l)) continue; kit = kit || shapes(); const L = springs[l.i] = [], big = trees(l), goals = [...big.map(o => [o.x, o.z, 1.7]), ...ROOFS.map(i => [...toWorld(l, PLOTS[i].x, PLOTS[i].z), i ? 1.25 : 2.65])];
      const open = (x, z) => { const u = (x - l.x) / l.S, v = (z - l.z) / l.S, h = localHeight(l, u, v), r = R / l.S; return h > .42 && [0, 1, 2, 3, 4, 5, 6, 7].every(k => Math.abs(localHeight(l, u + C(k * .785) * r, v + S(k * .785) * r) - h) < .09) && roadAt(u, v) > .28 + r && PLOTS.every((p, i) => Math.hypot(p.x - u, p.z - v) > (i ? p.r + r + .08 : p.r + r)) && l.solid.every(s => Math.hypot(s[0] - x, s[1] - z) > s[2] + R + .12) && L.every(b => Math.hypot(b.x - x, b.z - z) > 2.2); };
      for (const [gx, gz, gr] of goals) { let done = false; for (let d = gr + R + .15; d < gr + 2.6 && !done; d += .15) for (let k = 0; k < 24 && !done; k++) { /* first on the side of the middle of the island */ const a = Math.atan2(l.z - gz, l.x - gx) + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * TAU / 24, x = gx + C(a) * d, z = gz + S(a) * d; if (!open(x, z)) continue; done = true;
        const y = landHeight(l, x, z) - .01, b = { l, x, z, y, n: L.length, t: 9, amp: 0, top: (X, Z) => { const e = cap(Math.hypot(X - x, Z - z)); return e ? y + e : 0; } }, g = new T.Group(); b.c = kit.c.clone(); b.s = kit.s.clone(); g.add(b.c, b.s); g.position.set(x, y, z); g.rotation.y = k; scene.add(g); b.g = g; l.own.push(g); L.push(b); l.stand.push(b);
        /* the last one says that you can walk into it, see walk() */ l.solid.push([x, z, R * .9, 1, b, 1]); } }
    }
    shade();
  }
  const on = (x, z, r = R * .97) => { if (x > 500) return null; const l = nearLand(x, z).l; return has(l) && springs[l.i]?.find(b => Math.hypot(b.x - x, b.z - z) < r) || null; };

  /* ---------- Bouncing ---------- */
  /* Called by air() with your feet at height y. Gives true when it threw you up */
  function step(y, falling) {
    if (Pet.kicks || rest || view != 'play') return false; const b = on(pos.x, pos.z, falling ? R : R * .97); if (!b || y > b.y + TOP + .12) return false; if (falling && count > 11) return false; /* nobody bounces forever: after a dozen you stand on it, until you jump */
    if (!falling) count = 0; const k = Math.min(count++, UP.length - 1); hop.on = hop.sky = true; hop.up = false; hop.from = hop.y = b.top(pos.x, pos.z) || b.y + TOP; hop.v = Math.sqrt(2 * FALL * UP[k]); target.on = false;
    push(b, k); say({ sb: [b.n, mine = mine % 1000 + 1] }); Sound.play('poof', .55, .95 + .14 * k); tell(); return true;
  }
  const push = (b, k) => { b.t = 0; b.amp = .5 + .16 * k; Arms.burst(b.x, b.y + TOP, b.z, ['#ffe08a', '#6af0d0', '#fff3df'], 8 + k * 5, 1 + .25 * k, .06); };
  const landed = () => { count = 0; };

  /* ---------- Golden mushrooms ---------- */
  const read = o => { const u = o?.up; return { up: [num(u?.[0]), ...REALMS.map((_, i) => num(u?.[i + 1]) & 255)] }; };
  const taken = (l, n) => my.up[0] === Daily.today() && !!(my.up[l.i + 1] >> n & 1);
  /* Where they lie now: [which one, x, y, z]. A roof counts once its building stands there */
  function places(l) {
    const out = trees(l).map((o, i) => { const h = Tops.plant(l, o, o.x, o.z); return h ? [i, o.x, h, o.z] : null; }), n = out.length;
    for (const i of ROOFS) { const s = l.built.find(s => s[4]?.plot === i), p = s && Tops.peak(l, s[4]); if (p) out.push([n + i, ...p]); } return out.filter(Boolean);
  }
  function take(l, n, all) {
    if (my.up[0] !== Daily.today()) my.up = [Daily.today(), ...REALMS.map(() => 0)]; my.up[l.i + 1] |= 1 << n; const left = all.filter(q => !taken(l, q[0])).length;
    Ranks.add('high', 5); earn(PAY, left ? left + ' golden mushroom' + (left == 1 ? '' : 's') + ' left.' : 'You found every golden mushroom!¦New ones grow tomorrow.');
  }
  function frame(dt, t) {
    if (!my) return; const here = !aboard && !far && pos.x < 500 ? nearLand(pos.x, pos.z).l : null, l = has(here) ? here : null;
    for (const i in springs) for (const b of springs[i]) { const d = Math.hypot(b.x - pos.x, b.z - pos.z); b.g.visible = d < 60 || far; b.t += dt; const q = b.t < 1.1 ? b.amp * Math.exp(-b.t * 4.2) * C(b.t * 19) : calm || d > 14 ? 0 : .025 * S(t * 2.2 + b.n); b.c.scale.set(1 + q * .28, 1 - q * .55, 1 + q * .28); b.s.scale.set(1 + q * .3, 1 - q * .7, 1 + q * .3); b.c.position.y = -.16 * q; }
    for (const p of others()) { const s = p.presence.sb, a = p.presence, was = seenSb[p.peer]; if (!Array.isArray(s) || was === s[1]) continue; seenSb[p.peer] = s[1]; const n = nearLand(num(a.x), num(a.z)).l, b = was != null && has(n) && springs[n.i]?.[s[0]]; if (b) push(b, 1); }
    if ((tick -= dt) < 0) { tick = .5; near0 = l && (l.i === me || guestOK(l.i)) ? places(l) : []; }
    near0.forEach(([n, x, y, z], i) => { const g = shine[i] = shine[i] || scene.add(gold()) && scene.children[scene.children.length - 1], ok = l && !taken(l, n); g.visible = !!ok; if (!ok) return; g.position.set(x, y + .1 + (calm ? 0 : .04 * S(t * 2 + i)), z); g.rotation.y = calm ? 0 : t * 1.4 + i; if (view == 'play' && Math.hypot(x - pos.x, z - pos.z) < .55 && Math.abs(y - hop.y) < .6) { take(l, n, near0); g.visible = false; Arms.burst(x, y + .2, z, ['#ffd23a', '#ffffff'], 22, 1.5, .08); } });
    for (let i = near0.length; i < shine.length; i++) shine[i].visible = false;
  }
  /* The spring closest to you, for the guide light, and whether one is near, for the ? */
  const closest = () => { const l = nearLand(pos.x, pos.z).l, L = has(l) && springs[l.i] || []; return L.reduce((a, b) => !a || Math.hypot(b.x - pos.x, b.z - pos.z) < Math.hypot(a.x - pos.x, a.z - pos.z) ? b : a, null); };
  const tip = () => { const b = aboard || far || pos.x > 500 ? null : closest(); return b && Math.hypot(b.x - pos.x, b.z - pos.z) < 7 ? ['Springy mushrooms', 'Walk onto a yellow one. Land on it again and you go higher, up to four times. Golden mushrooms lie on the biggest caps and on roofs, new ones every day.'] : null; };
  return { build, frame, step, landed, on, read, closest, tip, places, springs, has: r => HAS.includes(r), taken };
})();
