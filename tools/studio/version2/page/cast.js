/* The people of version 2. how: 0 as they are now, 1 the look Ethan chose on 2026-12-31: detailed hair and the original clothes, without cloaks or extras.
   o.extras: pieces to buy (Extras.LIST) that they wear. o.hair: another hair style */
const Cast = (() => {
  const { T, V, col } = Hero, S = Math.sin, C = Math.cos, PI = Math.PI, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
  const COAT = { Hair: { bit: 'fur', d: .024, l: .070, w: .060, lift: .16 }, Leaves: { bit: 'leaf', d: .030, l: .062, w: .080, lift: .30 }, Moss: { bit: 'leaf', d: .03, l: .06, w: .07, lift: .3 } }, FUR = { bit: 'fur', d: .022, l: .046, w: .055, lift: .42 }, FURRY = /^(Wool|Fur2?|Fleece|Mane|Beard|Pelt)$/, FEATHER = /^(Feather\d?|Plume\d?|Wing\d?)$/;
  /* The moving part of each pet, for the beast ships */
  const back = r => [[/^shell$/, 'shell', .52, [0, .22, -.16], 0], [/^w/, 'wl', .62, [0, .50, -.17], -.25], [/^(s\d|tip)$/, 's1', .52, [0, .28, -.18], 0], [/^w/, 'wl', .58, [0, .50, -.16], -.25], [/^s\d/, 's1', .50, [0, .30, -.18], 0], null, [/^w/, 'wl', .58, [0, .50, -.16], -.25], null, [/^w/, 'wl', .50, [0, .52, -.16], 1.15], [/^(f|d)/, 'fl', .80, [0, .48, -.12], 0]][r];
  async function person(r, how = 0, fit = 'starter', weapon = 0, o = {}) {
    const g = new T.Group(), L = Folk.LOOKS[r], look = o.hair == null ? L : [o.hair, L[1], L[2], L[3]]; let G;
    if (!how) G = await Folk.person(r, fit, 0, { look });
    else { const coat = { ...COAT }, src = await Folk.parts(r, fit, look); for (const s of src.slots) { if (FURRY.test(s)) coat[s] = FUR; if (FEATHER.test(s)) coat[s] = { bit: 'round', d: .03, l: .07, w: .08, lift: .14 }; } G = await Folk.person(r, fit, 1, { look, list: Folk.KNEES, rig: Folk.knees, coat, most: 700 }); g.userData.hat = src.hat; }
    g.add(G); const u = G.userData, put = (b, m, x, y, z) => { const q = u.R[b]; m.position.set(x - q[0], y - q[1], z - q[2]); u.K[b].add(m); return m; };
    if (how) for (const id of o.extras || []) Extras.wear(id, r, put, src0(g));
    if (weapon != null) { const W = await arm(r, weapon, how); put(how ? 'ar2' : 'ar', W, .345, .275, .03); W.rotation.set(.95, 0, -.62); g.userData.weapon = W; }
    Object.assign(g.userData, { K: u.K, R: u.R, how, r, base: Object.fromEntries(Object.entries(u.K).map(([n, b]) => [n, b.position.clone()])) }); g.userData.pose = (m, t) => pose(g, m, t); return g;
  }
  const src0 = g => g.userData.hat || 0;
  async function arm(r, i, how) { const d = (await Models.json('weapons')).realms[r], w = d.list[i], b = await Models.get(`weapon-${d.id}-${w.id}.bin`), [at, v, t] = w.b, geo = Models.read(b, at, v, t, 1), slots = w.s.map(s => s.replace('~', '')), colors = Object.fromEntries(Object.entries(w.colors).map(([k, h]) => [k.replace('~', ''), h])), m = how ? Hero.dress(geo, slots, colors, { level: 2, scale: .34, most: 500, vivid: 1.1 }) : Models.now(geo, slots, colors), g = new T.Group(); g.add(m); g.userData = { w, tip: V(0, w.size * .9, 0) }; return g; }
  const LONG = { strike: 1.0, cheer: 2.4 };
  function pose(g, m, t) {
    const u = g.userData, K = u.K, rich = u.how > 0, r = (n, x = 0, y = 0, z = 0) => K[n] && K[n].rotation.set(x, y, z), B = K.root, up = y => { B.position.y = y; }; let sp = 0; for (const n in K) K[n].rotation.set(0, 0, 0); B.position.set(0, 0, 0); g.position.y = 0;
    if (!rich) { /* the movements of the game */ if (m == 'walk' || m == 'run') { const f = m == 'run', w = S(t * (f ? 19 : 13)) * (f ? .95 : .75); r('ll', w); r('lr', -w); r('al', -w * .7); r('ar', w * .7); B.position.y = Math.abs(S(t * (f ? 19 : 13))) * .03; } else if (m == 'strike') { const k = cl(t / .45); r('ar', -2.4 * S(k * PI)); } else if (m == 'cheer') { r('al', -2.6 + .2 * S(t * 12)); r('ar', -2.6 - .2 * S(t * 12)); } }
    else if (m == 'walk' || m == 'run') {
      const f = m == 'run', hz = f ? 2.3 : 1.35, w = t * hz * PI * 2, A = f ? .95 : .55; sp = f ? .85 : .28;
      for (const [s, o] of [['l', 0], ['r', PI]]) { const a = S(w + o); r('l' + s, -A * a * .95 - (f ? .12 : 0)); r('l' + s + '2', (f ? 1.25 : .75) * Math.max(0, C(w + o + .25)) + .06); r('a' + s, A * a * .85, 0, (s == 'l' ? -1 : 1) * (f ? .22 : .08)); r('a' + s + '2', -(f ? 1.15 : .35) - .2 * a * A, 0, 0); }
      r('root', f ? .20 : .05, .10 * S(w), .035 * S(w)); r('head', f ? -.14 : -.03, -.10 * S(w), -.03 * S(w)); up((f ? .045 : .018) * Math.abs(C(w)) - .012);
    } else if (m == 'strike') {
      const a = sm(t / .30), b = sm((t - .30) / .13), c = sm((t - .55) / .40), k = b * (1 - c), e = a * (1 - b); r('root', -.12 * e + .22 * k, .50 * e - .55 * k, 0); r('head', -.08 * k, -.35 * e + .38 * k); r('ar', -1.75 * e - 1.05 * k, 0, .30 * e - .25 * k); r('ar2', -.75 * e + 1.0 * k); r('al', .55 * e - .75 * e - .5 * k, 0, -.25); r('al2', -.9 * (e + k)); r('ll', -.45 * e - .55 * k); r('ll2', .55 * e + .35 * k); r('lr', .28 * k + .15 * e); up(.03 * e - .03 * k); sp = .5 * (e + k);
    } else if (m == 'cheer') { const k = sm(t / .25) * (1 - sm((t - 2.1) / .3)), w = t * 9; r('ar', (-2.85 + .12 * S(w)) * k, 0, .15 * k); r('ar2', -.15 * k); r('al', (-2.4 - .2 * S(w)) * k, 0, -.25 * k); r('al2', -.5 * k); r('head', -.16 * k, .1 * S(w * .5) * k); const j = Math.abs(S(w * .5)); up(.10 * j * k); r('ll2', .5 * (1 - j) * k); r('lr2', .5 * (1 - j) * k); r('ll', -.3 * (1 - j) * k); r('lr', -.3 * (1 - j) * k); sp = .3 * k; }
    else { const b = S(t * 2.1), i = Math.floor(t / 2.6), L = [0, .42, -.36, .12, -.5, .25], e = sm((t / 2.6 - i) / .22), y = L[i % 6] + (L[(i + 1) % 6] - L[i % 6]) * e; r('root', .012 * b, y * .22, 0); r('head', -.02 * b + .05 * S(t * .7), y * .75, .05 * S(t * .9)); r('al', .06 + .04 * b, 0, -.10 - .025 * b); r('ar', -.10 - .04 * b, 0, .10 + .025 * b); r('al2', -.22); r('ar2', -.30); up(.004 * b); }
  }
  /* the poses move the body itself, so it stands in a group of its own that can be put anywhere */
  const placed = async (...a) => { const p = await person(...a), w = new T.Group(); w.add(p); w.userData = p.userData; return w; };
  return { person: placed, arm, pose, LONG, back };
})();
