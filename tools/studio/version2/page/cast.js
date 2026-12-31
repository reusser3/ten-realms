/* The people of version 2. how: 0 as they are now, 1 rich costume, 2 hero build, 3 battle gear, 4 pet knight, 5 everything together */
const Cast = (() => {
  const { T, V, lerp, col } = Hero, S = Math.sin, C = Math.cos, PI = Math.PI, cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), sm = u => { u = cl(u); return u * u * (3 - 2 * u); };
  const Y0 = [0, .06, .25, .57, .95, 1.6], Y1 = [0, .075, .39, .745, 1.085, 1.68], XY = [0, .05, .10, .20, .28, .36, .46, .53, .60, .70, .90, 1.6], XF = [1.20, 1.22, 1.06, 1.0, .82, .85, .98, 1.02, 1.00, .955, .90, .88];
  const bend = v => { const f = lerp(cl(v.y, 0, 1.59), XY, XF), arm = cl((Math.abs(v.x) - .20) / .10); v.x *= f * (1 - arm) + (1.10 + .02 * arm) * arm; v.z *= f * (1 - arm) + 1.22 * arm; v.y = lerp(cl(v.y, 0, 1.59), Y0, Y1); };
  const COAT = { Hair: { bit: 'fur', d: .024, l: .070, w: .060, lift: .16 }, Leaves: { bit: 'leaf', d: .030, l: .062, w: .080, lift: .30 }, Moss: { bit: 'leaf', d: .03, l: .06, w: .07, lift: .3 } }, FUR = { bit: 'fur', d: .022, l: .046, w: .055, lift: .42 }, FURRY = /^(Wool|Fur2?|Fleece|Mane|Beard|Pelt)$/, FEATHER = /^(Feather\d?|Plume\d?|Wing\d?)$/;
  const back = r => [[/^shell$/, 'shell', .52, [0, .22, -.16], 0], [/^w/, 'wl', .62, [0, .50, -.17], -.25], [/^(s\d|tip)$/, 's1', .52, [0, .28, -.18], 0], [/^w/, 'wl', .58, [0, .50, -.16], -.25], [/^s\d/, 's1', .50, [0, .30, -.18], 0], null, [/^w/, 'wl', .58, [0, .50, -.16], -.25], null, [/^w/, 'wl', .50, [0, .52, -.16], 1.15], [/^(f|d)/, 'fl', .80, [0, .48, -.12], 0]][r];
  /* Size, height and depth of the pet's head when it is a hood */
  const HOOD = [[.94, .88, -.05], [1.24, .80, -.06], [1.22, .80, -.12], [1.16, .82, -.05], [.92, .95, -.10], [.80, .90, -.10], [1.16, .80, -.08], [.90, .92, -.16], [.86, .97, -.10], [1.10, .80, -.10]];
  async function person(r, how = 0, fit = 'starter', weapon = 0) {
    const g = new T.Group(), q = Gear.SET[r], big = how == 2 || how == 5, gear = how == 3 || how == 5, knight = how == 4 || how == 6; let G;
    if (!how) { G = await Folk.person(r, fit, 0); g.add(G); }
    else {
      const w = v => { if (big) bend(v); return v; }, list = Folk.KNEES.map(b => { const v = w(V(b[2], b[3], b[4])); return [b[0], b[1], v.x, v.y, v.z]; }), L = Folk.LOOKS[r], look = gear && q.crest == 'hat' || knight ? [9, L[1], L[2], L[3]] : L, coat = { ...COAT }, src = await Folk.parts(r, fit, look); for (const s of src.slots) { if (FURRY.test(s)) coat[s] = FUR; if (FEATHER.test(s)) coat[s] = { bit: 'round', d: .03, l: .07, w: .08, lift: .14 }; }
      G = await Folk.person(r, fit, 1, { look, list, rig: Folk.knees, warp: big ? bend : null, coat, most: 700, skip: (p, n) => 0 }); g.add(G); const K = G.userData.K, R = G.userData.R, put = (b, m, x, y, z) => { const v = w(V(x, y, z)), o = R[b]; m.position.set(v.x - o[0], v.y - o[1], v.z - o[2]); K[b].add(m); return m; };
      if (gear || knight) {
        for (const [b, s] of [['al', 1], ['ar', -1]]) { const m = Gear.shoulder(q, r); m.scale.set(s * 1.0, 1, 1); if (s < 0) m.material = Hero.mat({ carve: .6, two: 1 }); put(b, m, -s * .215, .505, 0); const c = Gear.cuff(q, .058, .085); c.rotation.z = -s * .72; c.rotation.x = PI; c.rotation.z = s * .72; put(b + '2', c, -s * .285, .352, 0); }
        for (const [b, s] of [['ll', -1], ['lr', 1]]) put(b + '2', Gear.cuff(q, .078, .085), s * .092, .070, 0);
        const bk = Gear.buckle(q); put('root', bk, 0, .335, .235);
      }
      if (gear) { const c = Gear.crest(q); const hat = src.hat ? .08 : 0; put('head', c, 0, .815 + hat, 0); g.userData.cloak = Gear.cloak(q, big ? .60 : .47, 1); put('root', g.userData.cloak, 0, .545, .0); }
      if (knight) { const h = await Beast.head(r), [k, y, z] = HOOD[r]; const wd = h.userData.hi.x - h.userData.lo.x; h.scale.setScalar(k * .92); h.rotation.x = -.16; put('head', h, 0, y, z); const o = coif(r); put('head', o, 0, .60, 0); if (r == 5) { const f = coif(r); f.scale.set(.80, .62, .80); f.rotation.x = 1.25; put('head', f, 0, .86, -.02); put('head', Gear.mesh(Gear.join([1, -1].map(s => Gear.horn([[s * .20, 0, .02], [s * .36, -.03, .06], [s * .43, .12, .12], [s * .36, .27, .16]], [.050, .046, .032, .001], '#f6ecd6', 6, '#e8b53a')))), 0, .84, 0); } const B = back(r); if (B) { const p = await Beast.part(r, B[0], B[1], B[2]); p.rotation.x = B[4]; put('root', p, ...B[3]); g.userData.part = p; } else { g.userData.cloak = Gear.cloak({ ...q, coat: r == 5 ? ['fur', '#8a5a34'] : ['round', '#5a4f58'] }, .47, 1.05); put('root', g.userData.cloak, 0, .545, 0); } }
    }
    const u = G.userData; if (weapon != null) { const W = await arm(r, weapon, how); const b = how ? 'ar2' : 'ar', o = u.R[b], v = V(.345, .275, .03); if (big) bend(v); W.position.set(v.x - o[0], v.y - o[1], v.z - o[2]); W.rotation.set(.95, 0, -.62); if (how && big) W.scale.setScalar(1.15); u.K[b].add(W); g.userData.weapon = W; }
    Object.assign(g.userData, { K: u.K, R: u.R, how, big, r, base: Object.fromEntries(Object.entries(u.K).map(([n, b]) => [n, b.position.clone()])) }); g.userData.pose = (m, t) => pose(g, m, t); return g;
  }
  /* The back of the hood, so that no bald head shows */
  const SKIN = ['#dcb982', '#fff3dc', '#2f9f7a', '#232a3c', '#2f5fae', '#6e4024', '#d8352c', '#4b4249', '#3f86d0', '#ff9a4a'], KINDC = ['round', 'round', 'round', 'round', 'round', 'fur', 'round', 'round', 'round', 'round'];
  function coif(r) { const g = new T.SphereGeometry(1, 26, 16, PI * .80 + PI / 2 * 0, PI * 1.4, 0, PI * .80), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), a = p.getX(i), b = p.getZ(i); p.setXYZ(i, a * .262, .10 + y * .275, b * .262); } g.computeVertexNormals(); g.userData.k = new Uint8Array(p.count); return Hero.dress(g, ['Hood'], { Hood: SKIN[r] }, { level: 2, noShade: 1, mat: { two: 1 }, coat: { Hood: { bit: KINDC[r], d: .042, l: .10, w: .10, lift: .16 } } }); }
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
    /* feet stay on the ground when the knees bend */
    if (u.cloak) u.cloak.userData.bend(t, sp); if (u.part) u.part.userData.pose(m == 'run' ? 'run' : m == 'walk' ? 'walk' : 'stand', t);
  }
  /* the poses move the body itself, so it stands in a group of its own that can be put anywhere */
  const placed = async (...a) => { const p = await person(...a), w = new T.Group(); w.add(p); w.userData = p.userData; return w; };
  return { person: placed, arm, pose, LONG, HOOD, back };
})();
