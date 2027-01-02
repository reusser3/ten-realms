/* The Arena: the dark temple of the Leviathan, on a floating rock above a whirlpool. Its stone body lies around the walls,
   with the head over the north side and an arch over the gate in the south. The floor is at ARENA_Y.
   You arrive from below, through a shaft in the rock under the stage. js/lift.js has the ride itself.
   The whole floor is the stage. It is made of tiles that flip over, rise and sink, so it can become the ground of every mini game. See SHAPES. */
const Colosseum = (() => {
  const K = Kit, T = THREE, PI = Math.PI, B = K.box, C = K.cyl, S = K.ball, tube = K.tube, Y = ARENA_Y;
  const black = '#171b30', stone = '#262d4a', stone2 = '#343d60', stone3 = '#465178', bone = '#e2d8bd', fin = '#6a1838', gold = '#c9973a', rune = ['#0cc4f0', 1.5], ember = ['#ff4a1c', 2];
  let sharp, close = false, beam, whirl, spout, eyes = [], flames = [], glow = 0;
  const gate = a => Math.abs(Math.atan2(Math.sin(a - PI / 2), Math.cos(a - PI / 2))), GAP = .29;

  /* A tapering body along a path. path(t) gives a point, rad(t) how thick it is, tone(t, up) the color. `ref` is a direction the path never follows. */
  function taper(path, rad, tone, n, m, ref = [0, 1, 0]) {
    if (K.lite) { const t0 = tone, k = n / Math.ceil(n / 2.2); n = Math.ceil(n / 2.2); m = Math.max(5, Math.ceil(m * .55)); tone = (t, u, i) => t0(t, u, Math.round(i * k)); }
    const v = [], c = [], ix = [], P = [...Array(n + 1)].map((_, i) => new T.Vector3(...path(i / n))), side = new T.Vector3(), up = new T.Vector3(), d = new T.Vector3(), q = new T.Vector3(...ref);
    for (let i = 0; i <= n; i++) { d.subVectors(P[Math.min(n, i + 1)], P[Math.max(0, i - 1)]).normalize(); side.crossVectors(d, q).normalize(); up.crossVectors(side, d); const r = rad(i / n); for (let j = 0; j < m; j++) { const a = j / m * TAU, k = tone(i / n, Math.sin(a), i); v.push(P[i].x + (side.x * Math.cos(a) + up.x * Math.sin(a)) * r, P[i].y + (side.y * Math.cos(a) + up.y * Math.sin(a)) * r, P[i].z + (side.z * Math.cos(a) + up.z * Math.sin(a)) * r); c.push(k.r, k.g, k.b); } }
    for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * m + j, b = i * m + (j + 1) % m; ix.push(a, b, a + m, b, b + m, a + m); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.setIndex(ix); g.computeVertexNormals(); return K.add(g, '#fff');
  }
  const spike = (r, h, c, x, y, z, f) => K.add(new T.ConeGeometry(r, h, 6), c, x, y, z, f);
  /* The body of the Leviathan: t = 0 behind the head, over the gate at t = .5, the tip of the tail at t = 1 */
  const bodyAt = t => { const a = -PI / 2 + .16 + t * (TAU - .5), arch = Math.exp(-Math.pow(gate(a) / .3, 2)); const r = 11 + .3 * Math.sin(t * 40) * (1 - arch); return [Math.cos(a) * r, Y + 3.75 + .28 * Math.sin(t * 31) * (1 - arch) + arch * 2.2, Math.sin(a) * r]; };
  const bodyR = t => .95 * Math.pow(1 - t, .55) * (1 - .25 * Math.exp(-Math.pow((t - .5) / .1, 2))) + .06;
  const mark = (x, y, z, r, k) => K.group(x, y, z, { r }, () => { const b = (w, d, u, v) => B(w, .02, d, rune, u, 0, v); b(.05, .5, 0, 0); if (k % 2) b(.26, .05, .1, -.18); if (k % 3) b(.26, .05, -.1, .05); if (k % 4 > 1) b(.05, .22, .2, .12); if (k % 5 > 2) b(.05, .2, -.2, -.1); });

  /* The stone gets a carved face, gold shines, bone has its grain (js/island/look.js). Lamps stay lamps */
  let hard = null; function carved(g) {
    const of = [[gold, 3], [bone, 7], ...[black, stone, stone2, stone3, '#1f2540', '#262a35'].map(c => [c, 2])].map(([c, k]) => [K.col(c), k]); if (!hard) { hard = Look.mat(); hard.side = T.DoubleSide; }
    g.traverse(o => { const c = o.geometry?.attributes.color; if (!c) return; const n = c.count, L = new Uint8Array(n * 4), G = new Uint8Array(n); for (let i = 0; i < n; i++) { const r = c.getX(i), y = c.getY(i), b = c.getZ(i), k = of.find(([q]) => Math.abs(q.r - r) + Math.abs(q.g - y) + Math.abs(q.b - b) < .004); L[i * 4] = k ? k[1] : 9; L[i * 4 + 1] = 51; if (Math.max(r, y, b) > 1.05) G[i] = 150; } o.geometry.setAttribute('aL', new T.BufferAttribute(L, 4)); o.geometry.setAttribute('aG', new T.BufferAttribute(G, 1, true)); o.material = hard; }); return g;
  }

  function build(l) {
    const temple = () => K.make(() => {
      // Under the tiles: a dark bed with a hole for the shaft, and a wall around it
      const r0 = rng(77); K.add(new T.RingGeometry(3.7, STAGE_R + .15, 72), '#10131f', 0, Y - 1.5, 0, o => o.rotation.x = -PI / 2); K.add(new T.CylinderGeometry(STAGE_R + .12, STAGE_R + .12, 1.55, 90, 1, true), stone2, 0, Y - .775, 0);
      // Stands: three steps all around, open at the gate
      const seg = 64; for (let k = 0; k < 3; k++) for (let i = 0; i < seg; i++) { const a = (i + .5) / seg * TAU; if (gate(a) < GAP) continue; const r = 8.05 + k * .95, w = TAU / seg * (r + .5) + .03; B(w, .55 + k * .62, 1, k % 2 ? stone2 : stone, Math.cos(a) * r, Y, Math.sin(a) * r, -a + PI / 2); if (!k && i % 2) B(.1, .3, .03, rune, Math.cos(a) * 7.54, Y + .13, Math.sin(a) * 7.54, -a + PI / 2); }
/* Who sits there: js/island/crowd.js */
      // Outer wall, leaning out, with a glowing slit in every other block
      for (let i = 0; i < 48; i++) { const a = (i + .5) / 48 * TAU; if (gate(a) < GAP) continue; const c = Math.cos(a), s = Math.sin(a), q = -a + PI / 2; B(1.5, 3.1, .5, i % 2 ? black : '#1f2540', c * 11, Y, s * 11, q); B(1.52, .16, .66, stone3, c * 11, Y + 2.95, s * 11, q); if (i % 2) B(.12, 1.2, .56, rune, c * 11, Y + .9, s * 11, q); else B(.5, 2.4, .3, stone, c * 11.35, Y - .1, s * 11.35, q); }
      // Ten great fangs with the banner of every realm
      const dark = K.col(black), pale = K.col(bone), mix = new T.Color();
      for (let i = 0; i < 10; i++) { const a = PI / 2 + .5 + i * (TAU - 1) / 9, c = Math.cos(a), s = Math.sin(a), cloth = Realms.STYLE[i].cloth;
        taper(t => { const r = 11.9 + 1.5 * Math.sin(t * 2.4) - 4.4 * t * t; return [c * r, Y - 1.4 + 10.6 * t, s * r]; }, t => .62 * Math.pow(1 - t, .75) + .02, t => mix.copy(dark).lerp(pale, K.ease(.45, .85, t)), 22, 9, [-s, 0, c]);
        K.group(c * 9.65, Y + 2.2, s * 9.65, { r: -a - PI / 2 }, () => { C(.05, .06, 3, gold, 0, .1, 0, 8); B(1.1, .08, .08, gold, 0, 2.9, .08); B(1, 2.2, .04, cloth[0], 0, .7, .1); B(.62, 1.4, .05, cloth[1], 0, 1.15, .11); S(.2, gold, 0, 1.9, .13, 1, 1, .3); K.add(new T.ConeGeometry(.5, .5, 3), cloth[0], 0, .52, .1, o => { o.rotation.x = PI; o.scale.z = .08; }); }); }
      // Gate: a black road with lamps, between two clawed pillars
      B(5.2, .3, 1.7, stone, 0, Y - .28, 8.42); B(2.7, .06, 4.7, black, 0, Y - .02, 9.75); for (const s of [-1, 1]) { B(.07, .06, 4.7, gold, s * 1.36, Y - .01, 9.75); for (let i = 0; i < 4; i++) mark(s * .95, Y + .045, 8 + i * 1.15, 0, i * 5 + s + 2);
        B(1.1, 4.2, 1.2, stone, s * 2.75, Y - .2, 10.9); B(1.35, .3, 1.45, stone3, s * 2.75, Y + 3.9, 10.9); B(1.35, .35, 1.45, stone3, s * 2.75, Y - .1, 10.9); B(.14, 2.3, .06, rune, s * 2.75, Y + .9, 11.52); for (let i = 0; i < 4; i++) tube([[s * 2.75 + (i - 1.5) * .34, Y + 5.3, 11], [s * 2.75 + (i - 1.5) * .36, Y + 4.5, 11.75], [s * 2.75 + (i - 1.5) * .3, Y + 3.7, 11.68]], .11, black, 8), spike(.11, .5, bone, s * 2.75 + (i - 1.5) * .29, Y + 3.45, 11.66, o => o.rotation.x = PI);
        for (const z of [8.1, 9.5]) { C(.08, .13, .7, stone3, s * 1.6, Y, z, 8); S(.12, rune, s * 1.6, Y + .8, z); } }
      // Fire bowls held by claws, on the first step
      for (let i = 0; i < 8; i++) { const [x, z] = bowl(i); K.group(x, Y + .55, z, { s: .85 }, () => { C(.16, .26, .22, stone3, 0, 0, 0, 8); C(.07, .1, .5, stone2, 0, .2, 0, 7); C(.3, .14, .2, stone3, 0, .66, 0, 10); for (let j = 0; j < 5; j++) { const a = j * TAU / 5; spike(.05, .36, bone, Math.cos(a) * .3, .92, Math.sin(a) * .3, o => o.rotation.set(-Math.sin(a) * .3, 0, Math.cos(a) * .3)); } }); }
      // Below: hanging teeth of rock and crystals, and the shaft up to the stage with glowing rings
      const r1 = rng(5); for (let i = 0; i < 34; i++) { const a = r1() * TAU, d = 4.6 + r1() * 5.9, h = 1.7 + r1() * 2.6, y = Y + .3 - 4.3 * Math.pow((1 - d / 13) / .72, 1.3) /* just inside the rock */; spike(.3 + r1() * .4, h, i % 4 ? '#262a35' : ['#1fb4d8', 1.3], Math.cos(a) * d, y - h * .5, Math.sin(a) * d, o => o.rotation.x = PI); }
      K.lathe([[3.75, Y - 1.48], [3.7, Y - 3.4], [3.45, .9], [4.3, 1.5]], stone, 0, 0, 0, 48); for (let i = 0; i < 4; i++) K.add(new T.TorusGeometry(3.78 - i * .07, .05, 6, 60), rune, 0, Y - 2.1 - i * 1.15, 0, o => o.rotation.x = PI / 2); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; B(.09, 4.6, .06, i % 3 ? stone3 : rune, Math.cos(a) * 3.66, 1.3, Math.sin(a) * 3.66, -a + PI / 2); }
    });
    /* The Leviathan stays exactly as it was */
    const creature = () => K.make(() => {
      // The body: black scales above, pale plates below, fins on its back and lights along its side
      const back = K.col('#141824'), back2 = K.col('#232b3a'), belly = K.col('#7b7a6c');
      taper(bodyAt, bodyR, (t, u, i) => u < -.55 ? (i % 3 ? belly : back2) : i % 4 < 2 ? back : back2, 190, 12);
      for (let i = 0; i < 74; i++) { const t = .015 + i / 74 * .96, p = bodyAt(t), r = bodyR(t), h = r * (1.15 + .35 * Math.sin(i * 2.1)), n = bodyAt(t + .004), y = Math.atan2(-(n[2] - p[2]), n[0] - p[0]); spike(r * .5, h, fin, p[0], p[1] + r * .85 + h * .4, p[2], o => { o.rotation.set(0, y, .45, 'YXZ'); o.scale.z = .22; }); if (i % 2) { const d = Math.hypot(p[0], p[2]); S(r * .15, rune, p[0] * (1 - r * .97 / d), p[1] + r * .15, p[2] * (1 - r * .97 / d), 1, 1, 1); } }
      { const p = bodyAt(1); for (const s of [-1, 1]) spike(.35, 1.7, fin, p[0], p[1] + .3, p[2], o => { o.rotation.set(s * .9, 0, 0); o.scale.x = .2; }); }
      head();
    });
    /* From far away both are drawn with fewer corners (`frame` changes them) */
    const g = carved(temple()), beast = creature(); K.lite = true; const g1 = carved(temple()), beast1 = creature(); K.lite = false; scene.add(g, beast, g1, beast1); sharp = Soft.pair([g1, beast1], [g, beast]); sharp(false);
    for (const [x, y, z, r] of EYES) for (const s of [-1, 1]) { const e = new T.Mesh(new T.SphereGeometry(r, 14, 10), new T.MeshBasicMaterial({ color: 0xffd23a, fog: false })); e.position.set(s * x, y, z).applyAxisAngle(new T.Vector3(1, 0, 0), HEAD.tilt).multiplyScalar(HEAD.s).add(new T.Vector3(0, HEAD.y, HEAD.z)); e.scale.setScalar(HEAD.s); scene.add(e); eyes.push(e); }
    for (let i = 0; i < 8; i++) { const [x, z] = bowl(i), f = new T.Mesh(new T.ConeGeometry(.2, .8, 7), new T.MeshBasicMaterial({ color: 0x5ff0ff })); f.position.set(x, Y + 1.57, z); scene.add(f); flames.push(f); }
    const add = (geo, code, c) => { const m = new T.Mesh(geo, K.wear(new T.MeshBasicMaterial({ color: c, transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.AdditiveBlending, fog: false }), code)); m.renderOrder = 4; scene.add(m); return m; };
    beam = add(new T.CylinderGeometry(3.6, 2.2, 95, 40, 1, true), 'diffuseColor.a*=.42*pow(1.-clamp((vL.y+47.5)/95.,0.,1.),1.3)*(.75+.25*sin(vL.y*.35-tM*2.5));', 0x59e8ff); beam.position.set(0, Y + 47.9, 0);
    // The column of water that lifts people up, only seen while someone rides it
    spout = add(new T.CylinderGeometry(1.0, .6, 1, 28, 1, true), 'float w1=texture2D(tN,vec2(atan(vL.z,vL.x)*.4775+vW.y*.09-tM*.5,vW.y*.12-tM*.55)).g;diffuseColor.a*=(.1+.5*smoothstep(.45,.75,w1))*smoothstep(-.5,-.3,vL.y)*(1.-smoothstep(.2,.5,vL.y));', 0x7de8ff); spout.visible = false;
    // Whirlpool: a funnel in the sea
    { const A = 90, N = 26, v = [0, -5.2, 0], ix = []; for (let i = 1; i <= N; i++) for (let j = 0; j < A; j++) { const a = j / A * TAU, r = (WHIRL + .15) * i / N; v.push(Math.cos(a) * r, -5.2 * Math.pow(1 - i / N, 1.7), Math.sin(a) * r); } const id = (i, j) => i ? 1 + (i - 1) * A + j % A : 0; for (let j = 0; j < A; j++) ix.push(0, id(1, j + 1), id(1, j)); for (let i = 1; i < N; i++) for (let j = 0; j < A; j++) ix.push(id(i, j), id(i, j + 1), id(i + 1, j), id(i, j + 1), id(i + 1, j + 1), id(i + 1, j)); const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(v, 3)); q.setIndex(ix); q.computeVertexNormals();
      whirl = new T.Mesh(q, K.wear(new T.MeshStandardMaterial({ roughness: .3, side: T.DoubleSide }), `float r1=length(vL.xz),a1=atan(vL.z,vL.x);float s1=fract(a1*.4775+log(r1+.4)*1.25+tM*.32);float n1=texture2D(tN,vec2(a1*.4775+log(r1+.4)*.8+tM*.1,r1*.09-tM*.05)).g;float f1=smoothstep(.62,.95,s1)*smoothstep(.35,.6,n1);diffuseColor.rgb=mix(vec3(.002,.02,.05),vec3(.006,.1,.17),clamp(r1/${WHIRL}.,0.,1.))*(.7+.6*n1);diffuseColor.rgb+=f1*vec3(.22,.6,.68)*smoothstep(.5,3.,r1);diffuseColor.rgb+=vec3(0.,.5,.65)*(1.-smoothstep(0.,4.5,r1));`)); scene.add(whirl); }
    // The stands and the gate stop you, and nobody can walk around the outside
    for (let i = 0; i < 60; i++) { const a = (i + .5) / 60 * TAU; if (gate(a) > GAP - .03) l.solid.push([Math.cos(a) * 8.3, Math.sin(a) * 8.3, .95]); }
    for (const s of [-1, 1]) for (let z = 8.6; z < 13; z += .7) l.solid.push([s * 2.55, z, .85]);
    tiles3d(l); Crowd.build(); return g;
  }
  const bowl = i => { const a = PI / 2 + .45 + i * (TAU - .9) / 7; return [Math.cos(a) * 7.92, Math.sin(a) * 7.92]; };
  /* The head, in its own units, looking south over the stage */
  const HEAD = { y: Y + 4.1, z: -11, s: 1.3, tilt: .3 }, EYES = [[.8, 2.12, 1.12, .34], [1.28, 1.85, .95, .2], [.5, 2.0, 1.75, .15]];
  function head() {
    const h = K.group(0, HEAD.y, HEAD.z, { s: HEAD.s }, () => {
      const SK = '#171b27', SK2 = '#28303f';
      S(1, SK, 0, 1.1, -.3, 1.75, 1.35, 1.9); S(1, SK, 0, 1.1, 1.7, 1.25, .7, 2.1); S(1, SK2, 0, 1.3, 2.4, .75, .42, 1.3); S(1, SK, 0, -.55, 1.5, 1.15, .42, 2.1); S(1, ['#ff3a12', 1.5], 0, .25, .55, 1.0, .6, 1.5);
      tube([[0, -.35, .6], [0, -.2, 1.7], [.1, -.02, 2.6], [.35, .1, 3.2]], .17, ['#7a1420', 1], 16);
      for (const s of [-1, 1]) {
        for (const [x, y, z, r] of EYES) S(r * 1.35, '#05070a', s * (x - .03), y, z - .12); S(.1, '#05070a', s * .32, 1.5, 3.55, 1, .7, 1);
        tube([[s * 1.75, 2.3, .1], [s * 1.3, 2.62, .95], [s * .75, 2.42, 1.5], [s * .3, 1.95, 2.0]], .2, SK2, 20); tube([[s * .3, 1.75, 2.0], [s * .42, 1.65, 2.8], [s * .3, 1.4, 3.5]], .12, SK2, 12);
        taper(t => [s * (1.0 + 2.1 * Math.sin(t * 1.9)), 2 + 3.3 * t, -.8 - 1.9 * Math.sin(t * 2.6)], t => .36 * Math.pow(1 - t, .8) + .015, t => K.col(t > .6 ? bone : t > .35 ? '#8d8673' : '#3a3644'), 18, 8);
        taper(t => [s * (1.5 + 1.7 * t), .9 + .9 * t * t, -.5 - .9 * t], t => .26 * (1 - t) + .01, t => K.col(t > .55 ? bone : '#3a3644'), 10, 7);
        for (let i = 0; i < 4; i++) K.rod([s * 1.5, .7, -.7], [s * (3 - i * .15), 2 - i * .95, -1.5], .05, SK2); { const v = []; for (let i = 0; i < 3; i++) v.push(s * 1.5, .7, -.7, s * (3 - i * .15), 2 - i * .95, -1.5, s * (2.85 - i * .15), 1.05 - i * .95, -1.5); const f = new T.BufferGeometry(); f.setAttribute('position', new T.Float32BufferAttribute(v, 3)); f.computeVertexNormals(); K.add(f, fin); }
        for (let i = 0; i < 9; i++) { const u = i / 8, z = .4 + 3.2 * u, x = s * 1.14 * Math.sqrt(1 - Math.pow(u, 3) * .9), h = (i % 3 ? .5 : .95) * (1 - .25 * u); spike(.12, h, bone, x, .78 - h / 2, z, o => o.rotation.x = PI); if (i < 8) spike(.1, h * .8, bone, x * .92, -.4 + h * .4, z - .15); }
      }
      for (let i = 0; i < 5; i++) spike(.32 - i * .04, 1.3 - i * .18, fin, 0, 2.6 - i * .12, -.9 + i * .75, o => { o.rotation.x = -.55; o.scale.x = .2; });
    }); h.rotation.x = HEAD.tilt;
    // It rests on a stepped altar behind the stands
    K.group(0, HEAD.y, HEAD.z, { s: HEAD.s }, () => {
      for (let i = 0; i < 3; i++) B(4.6 - i * .7, .5, 2.6 - i * .4, i % 2 ? stone2 : stone, 0, -3 + i * .7, -.2); B(3, 1, 2, stone, 0, -1.6, -.2); for (const s of [-1, 1]) B(.12, 1.1, .06, rune, s * 1.05, -2.4, 1.13);
    });
  }

  /* The stage floor. A shape gets the place of a tile (x, z), how far it is from the middle (d), its direction (a), a number from 0 to 1 that
     is the same for everyone (r), and its ring (q). It gives how high the tile stands (0 is flat, up to about 1.4, or down to -1.3) and its color.
     People can walk over steps up to .05 high. Higher ones are walls. */
  const HEX = .42, dim = '#303a5c', dim2 = '#262e4c', deepC = '#0c5a70', wave = a => Math.atan2(Math.sin(a), Math.cos(a));
  const SHAPES = {
    temple: { n: 'Temple floor', f: p => [0, p.q == 0 ? rune : p.d > 6.95 ? stone3 : p.d > 4.05 && p.d < 4.75 ? '#8f6a26' : p.d < 3.9 && Math.abs(wave(p.a * 3 - p.d * 1.7)) < .62 ? ['#0a9ccc', 1.1] : p.d > 5.3 && p.d < 6.4 && p.r < .24 ? ['#0a9ccc', 1.1] : p.r < .5 ? dim : dim2] },
    comb: { n: 'Honeycomb', f: p => (p.i - p.j) % 3 ? [0, p.r < .5 ? '#6a4a1c' : '#5a3d18'] : [.05, ['#ffb52e', 1.25]] },
    mound: { n: 'Hill', f: p => [.05 * Math.max(0, 10 - p.q), p.q % 2 ? '#4a5060' : ['#8a5cff', .8]] },
    pit: { n: 'Pit', f: p => p.q < 7 ? [-.17 * (7 - p.q), p.q ? '#3a2030' : ember] : [0, p.r < .5 ? dim : dim2] },
    islands: { n: 'Islands', f: p => { const c = [[0, 0], ...[...Array(6)].map((_, i) => [Math.cos(i * TAU / 6 + PI / 6) * 4.9, Math.sin(i * TAU / 6 + PI / 6) * 4.9])].some(q => Math.hypot(p.x - q[0], p.z - q[1]) < 1.6); return c ? [0, p.r < .4 ? '#5f8a5a' : '#4f7550'] : [-1.15, deepC]; } },
    bridges: { n: 'Bridges', f: p => p.d > 6.6 || p.q < 2 || p.i == 0 || p.j == 0 || p.i + p.j == 0 ? [0, p.r < .5 ? '#7a5a3a' : '#6a4c30'] : [-1.15, deepC] },
    pillars: { n: 'Pillars', f: p => p.q > 1 && p.i % 2 == 0 && p.j % 2 == 0 ? [.45 + p.r * .9, p.r < .3 ? rune : stone3] : [0, dim2] },
    maze: { n: 'Maze', f: p => p.q > 1 && p.q < 10 && p.q % 2 == 0 && Math.abs(wave(p.a - p.q * 2.2)) > .3 && Math.abs(wave(p.a - p.q * 2.2 - 2.4)) > .26 ? [.6, '#5b4a78'] : [0, dim2] },
    crown: { n: 'Crown', f: p => { const k = Math.round((p.a + PI) / TAU * 54) % 3; return p.q == 9 ? [k ? .25 : .9, k ? '#7a5a20' : ['#ffb52e', 1.1]] : [0, p.q < 4 ? '#7a2438' : dim]; } } };
  const tilesOf = []; const find = {}; let inst, now = 'temple', run = 9, lid = 0, wasOpen = false;
  function tiles3d(l) {
    const w = HEX * Math.sqrt(3), r = rng(4242); for (let i = -12; i <= 12; i++) for (let j = -12; j <= 12; j++) { const q = Math.max(Math.abs(i), Math.abs(j), Math.abs(i + j)); const x = w * (i + j / 2), z = HEX * 1.5 * j, d = Math.hypot(x, z), t = { i, j, q, x, z, d, a: Math.atan2(z, x), r: r(), h: 0, h0: 0, h1: 0, u: 0, c: new T.Color(), c0: new T.Color(), c1: new T.Color() }; if (d > STAGE_R + .38) continue; find[i + ',' + j] = t; tilesOf.push(t); }
    const v = [], c = [], put = (a, b, k) => { const s = PI / 3, o = PI / 6, P = (i, q) => [Math.cos(i * s + o) * HEX * q[0], q[1], Math.sin(i * s + o) * HEX * q[0]]; for (let i = 0; i < 6; i++) { const A = P(i, a), B1 = P(i + 1, a), C1 = P(i, b), D = P(i + 1, b); v.push(...A, ...C1, ...B1, ...B1, ...C1, ...D); for (let n = 0; n < 18; n++) c.push(k); } };
    put([0, 0], [.82, 0], 1); put([.82, 0], [.86, .012], .5); put([.86, .012], [.94, .012], .75); put([.94, .012], [.985, -.03], 1.1); put([.985, -.03], [.985, -.45], .5); put([.985, -.45], [.985, -1.5], .25); put([.985, -1.5], [0, -1.5], .4);
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.computeVertexNormals();
    inst = new T.InstancedMesh(g, K.wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .5, side: T.DoubleSide })), tilesOf.length); inst.castShadow = inst.receiveShadow = true; inst.frustumCulled = false; scene.add(inst);
    aim('temple'); for (const t of tilesOf) { t.h = t.h0 = t.h1; t.c.copy(t.c1); } draw();
    /* Which tile is under a spot */
    stageLift = (x, z) => { const j = z / (HEX * 1.5), i = x / w - j / 2, k = -i - j; let a = Math.round(i), b = Math.round(j); const n = Math.round(k), da = Math.abs(a - i), db = Math.abs(b - j), dn = Math.abs(n - k); if (da > db && da > dn) a = -b - n; else if (db > dn) b = -a - n; return find[a + ',' + b]?.h || 0; };
  }
  const realmOf = s => typeof s == 'string' && /^realm\d$/.test(s) ? +s[5] : null;
  function aim(s) { const f = typeof s == 'function' ? s : realmOf(s) != null ? Grounds.shape(realmOf(s)) : (SHAPES[s] || SHAPES.temple).f; for (const t of tilesOf) { const [h, c] = f(t); t.h0 = t.h; t.h1 = Math.max(-1.2, Math.min(t.d > 6.95 ? .4 : 1.6, h)); /* low at the edge, where people sit */ t.c0.copy(t.c); t.c1.copy(Array.isArray(c) ? K.col(c[0]).multiplyScalar(c[1]) : K.col(c)); } }
  /* While someone rides up, the tiles in the middle fly up, turn over and hang in a ring. lid goes from 0 (closed) to 1 (open).
     A tile reaches down to the bed, however high it stands. In the air, and while it flips, it is a thin plate. */
  const M = new T.Matrix4(), Pv = new T.Vector3(), Qv = new T.Quaternion(), Sv = new T.Vector3(1, 1, 1), Ax = new T.Vector3(), HOLE = 3;
  function draw() { tilesOf.forEach((t, i) => { const y = Y + t.h, tall = (t.h + 1.5) / 1.5;
    if (lid > 0 && t.q <= HOLE) { const late = (HOLE - t.q) * .09 + t.r * .12, u = Math.min(1, Math.max(0, (lid - late) / (1 - .4))), e = u * u * (3 - 2 * u), a = t.q ? t.a : t.r * 6, d = t.d + e * (3.3 - t.d * .5 + t.r * 1.1); Pv.set(Math.cos(a) * d, y + e * (.75 + t.r * 1.5) + Math.sin(e * PI) * .35, Math.sin(a) * d); Qv.setFromAxisAngle(Ax.set(Math.sin(a), 0, -Math.cos(a)), calm ? 0 : -e * (1.1 + t.r * 5)); Sv.y = tall * (1 - .88 * Math.min(1, e * 2.5)); inst.setMatrixAt(i, M.compose(Pv, Qv, Sv)); }
    else if (t.u > 0 && t.u < 1) { /* half a turn with the old side up, then half a turn with the new one */ const k = Math.sin(t.u * PI); Pv.set(t.x, y + k * .62, t.z); Qv.setFromAxisAngle(Ax.set(Math.sin(t.a), 0, -Math.cos(t.a)), (t.u < .5 ? t.u : t.u - 1) * PI); Sv.y = Math.max(.1, tall * (1 - Math.min(1, k * 3))); inst.setMatrixAt(i, M.compose(Pv, Qv, Sv)); }
    else inst.setMatrixAt(i, M.compose(Pv.set(t.x, y, t.z), Qv.set(0, 0, 0, 1), (Sv.y = tall, Sv)));
    inst.setColorAt(i, t.c); }); inst.instanceMatrix.needsUpdate = inst.instanceColor.needsUpdate = true; }
  /* Change the stage. The tiles flip over, from the middle outward. Each device does this for itself. 'realm3' is the ground of a realm. land and how: whose plants grow around another shape, see js/island/grounds.js */
  function stage(s, land = realmOf(s), how = 'walk') { Grounds.grow(land, how); if (s === now) return; now = s; aim(s); run = calm ? 9 : 0; if (calm) settle(); else glow = 1; }
  function settle() { for (const t of tilesOf) { t.h = t.h1; t.u = 0; t.c.copy(t.c1); } draw(); arena.grid = null; shade(); }

  /* riders: everyone who is on the way up or down now, as { y, open } */
  function frame(t, dt, riders = []) {
    const calmFloor = now == 'temple' || realmOf(now) != null, open = calmFloor && riders.some(q => q.open), top = Math.max(-9, ...riders.map(q => q.y)); if (open != lid > 0 || open && lid < 1 || !open && lid > 0) { lid = Math.min(1, Math.max(0, lid + (open ? dt / 1.25 : -dt / 1.05))); if (open && !wasOpen) glow = 1; wasOpen = open; draw(); if (lid == 0 || lid == 1) shade(); }
    spout.visible = top > -5; if (spout.visible) { const h = Math.max(.3, Math.min(top, Y + 1.6) + 5.4); spout.scale.y = h; spout.position.y = -5.2 + h / 2; }

    Grounds.frame(dt); if (calmFloor && !lid && !riders.length && my && !Games.live() && !Games.choosing && !inLobby && run >= 2.6) { const n = Grounds.turn(), s = n == null || far || pos.x > 500 || Math.hypot(pos.x, pos.z) > 70 ? 'temple' : 'realm' + n; if (s != now) stage(s); }
    /* Outside, the walls hide the stage and most of the stands. What nobody can see is not drawn */
    const big = far || mapK > 0, D = Math.hypot(cam.position.x, cam.position.z), gateway = gate(Math.atan2(cam.position.z, cam.position.x)) < .55; close = D < (close ? 50 : 46); sharp(close && !big, big); inst.visible = big || close || cam.position.y > Y + 3 || gateway && cam.position.y > Y - .3;
    Crowd.frame(t, dt, big || close || cam.position.y > Y + 3 ? 0 : gateway ? 1 : 2); const by = my && pos.x < 500 && !far ? Math.hypot(pos.x, pos.z) : 1e3; beam.material.opacity = Math.max(.07, Math.min(1, (by - 16) / 34)); glow = Math.max(0, glow - dt * .6);
    const k = .8 + .2 * Math.sin(t * 2.1) + glow; eyes.forEach(e => e.material.color.setRGB(k, .62 * k, .12 * k)); flames.forEach((f, i) => { f.scale.set(1 + glow * .4, .85 + .3 * Math.sin(t * 9 + i * 2) + glow, 1 + glow * .4); f.rotation.y = t * 2 + i; });
    if (run < 2.6) { run += dt; if (run >= 2.6) return settle(); for (const q of tilesOf) { const u = Math.min(1, Math.max(0, (run - q.d * .2 - q.r * .12) / .9)), e = u * u * (3 - 2 * u); q.u = e; q.h = q.h0 + (q.h1 - q.h0) * e; q.c.copy(e < .5 ? q.c0 : q.c1); } draw(); }
  }
  return { build, frame, stage, SHAPES, get lid() { return lid; }, get now() { return now; }, top: () => { let b = null; for (const i in players) { const p = i == me ? my : players[i]; if (num(p?.wins) > num(b?.wins)) b = p; } return b; } };
})();
