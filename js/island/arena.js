/* The Arena: a floating island above a whirlpool, built inside the skeleton of an ancient sea monster.
   The floor is at ARENA_Y. The gate, where you arrive, is on the south side. */
const Colosseum = (() => {
  const K = Kit, T = THREE, PI = Math.PI, B = K.box, C = K.cyl, S = K.ball, tube = K.tube, Y = ARENA_Y, bone = '#e9dfc6', bone2 = '#cdbf9f', stone = '#6f6478', stone2 = '#8b8096', gold = '#e8b53a', fire = ['#ff8a2a', 2.4];
  let beam, whirl, halo, eyes = [], flames = [], stage;
  const gate = a => Math.abs(Math.atan2(Math.sin(a - PI / 2), Math.cos(a - PI / 2)));
  function build(l) {
    const at = (x, z) => localHeight(l, x, z);
    const g = K.make(() => {
      // Sand floor marks and the golden stage
      C(1.75, 1.95, .16, '#3b2f4a', 0, Y + .3, 0, 40); C(1.55, 1.6, .1, gold, 0, Y + .45, 0, 40); C(1.35, 1.35, .03, '#fff0c0', 0, Y + .55, 0, 40); K.add(new T.TorusGeometry(1.0, .05, 8, 40), ['#ffb52e', 1.6], 0, Y + .59, 0, o => o.rotation.x = PI / 2);
      for (let i = 0; i < 10; i++) { const a = i * TAU / 10; S(.09, [REALMS[i].c, 1.5], Math.cos(a) * 1.45, Y + .6, Math.sin(a) * 1.45, 1, .6, 1); }
      // Stands: three steps all around, open at the gate, full of people
      const seg = 60; for (let k = 0; k < 3; k++) for (let i = 0; i < seg; i++) { const a = (i + .5) / seg * TAU; if (gate(a) < .3) continue; const r = 6.15 + k * .95, w = TAU / seg * (r + .5) + .03; B(w, .55 + k * .62, 1, k % 2 ? stone2 : stone, Math.cos(a) * r, Y, Math.sin(a) * r, -a + PI / 2); }
      const r0 = rng(77), looks = ['#e8b48c', '#c98a5a', '#8a5a3a', '#f0c8a4', '#5a3a28']; for (let k = 0; k < 3; k++) for (let i = 0; i < 74; i++) { const a = (i + .5 * (k % 2)) / 74 * TAU + r0() * .03; if (gate(a) < .34 || r0() < .1) continue; const r = 6.1 + k * .95, y = Y + .55 + k * .62, x = Math.cos(a) * r, z = Math.sin(a) * r, c = REALMS[Math.floor(a / TAU * 10) % 10].c; K.add(new T.CylinderGeometry(.09, .14, .32, 6), r0() < .75 ? c : '#f3ead6', x, y + .16, z); K.add(new T.SphereGeometry(.105, 7, 5), looks[r0() * 5 | 0], x, y + .42, z); }
      // Outer wall with arches and a banner for every realm
      for (let i = 0; i < 40; i++) { const a = (i + .5) / 40 * TAU; if (gate(a) < .3) continue; const x = Math.cos(a) * 9.05, z = Math.sin(a) * 9.05; B(1.46, 2.9, .4, i % 2 ? '#5b5166' : '#665b72', x, Y, z, -a + PI / 2); B(1.5, .2, .55, gold, x, Y + 2.9, z, -a + PI / 2); if (i % 2) B(.4, .4, .4, '#665b72', x, Y + 3.1, z, -a + PI / 2); }
      for (let i = 0; i < 10; i++) { const a = PI / 2 + .42 + i * (TAU - .84) / 9, x = Math.cos(a) * 8.75, z = Math.sin(a) * 8.75, c = Realms.STYLE[i].cloth; K.group(x, Y + 2.6, z, { r: -a - PI / 2 }, () => { C(.05, .06, 3.1, gold, 0, .3, 0, 8); B(1.1, .08, .08, gold, 0, 3.1, .08); B(1, 2.3, .04, c[0], 0, .8, .1); B(.62, 1.5, .05, c[1], 0, 1.25, .11); S(.2, gold, 0, 2.05, .13, 1, 1, .3); K.add(new T.ConeGeometry(.5, .5, 3), c[0], 0, .62, .1, o => { o.rotation.x = PI; o.scale.z = .08; }); S(.13, gold, 0, 3.5); }); }
      // The monster: skull behind the north side, spine overhead, ribs reaching down around the ring, tail over the gate
      const sp = t => [Math.sin(t * 7) * .5, Y + 7.6 + Math.sin(t * PI) * 1.6 - Math.pow(t, 3) * 2.2, -8.2 + t * 17.6]; tube([...Array(16)].map((_, i) => sp(i / 15)), .26, bone2, 60); for (let i = 0; i < 27; i++) { const p = sp(i / 26), q = 1 - i / 34; S(.42 * q, bone, ...p, .8, 1, .55); K.add(new T.ConeGeometry(.17 * q, 1.0 * q, 5), bone, p[0], p[1] + .75 * q, p[2]); }
      for (let i = 0; i < 9; i++) { const t = .07 + i * .088, p = sp(t), w = 9.9 - Math.pow((i - 4) / 4, 2) * 1.6, zz = p[2]; for (const s of [-1, 1]) tube([[p[0], p[1] - .1, zz], [s * w * .52, p[1] + .5, zz + .1], [s * w * .92, Y + 5.6, zz + .2], [s * w * 1.04, Y + 2.4, zz + .1], [s * w * .96, Y - .4, zz]], .2 - .008 * i, bone, 26); }
      for (let i = 0; i < 7; i++) { const t = i / 6; S(.32 - t * .22, bone, .3 + Math.sin(t * 5) * .6, Y + 7 - t * 4.4 - Math.sin(t * 3) * .4, 9.4 + t * 2.6, .9, 1.2, .9); }
      K.group(0, Y + 2.9, -10.4, { s: 1.75 }, () => { // skull, looking south over the ring
        S(1.7, bone, 0, 2.1, -.2, 1, .82, 1.05); S(1.15, bone, 0, 1.45, 1.35, .95, .6, 1.25); B(1.7, .34, 1.9, bone2, 0, .82, 1.25); for (const s of [-1, 1]) { S(.55, '#1a1016', s * .78, 2.05, 1.12, .9, 1, .7); S(.2, '#1a1016', s * .28, 1.72, 2.6, .8, 1, .6); tube([[s * 1.1, 2.9, -.3], [s * 2.0, 3.9, -.6], [s * 2.3, 5.1, .1], [s * 1.9, 6.0, .9]], .24, bone2, 18); tube([[s * 1.45, 1.8, -.6], [s * 2.2, 1.7, -1.2], [s * 2.6, 2.3, -1.6]], .17, bone2, 12); S(.42, bone, s * 1.15, 2.62, .85, 1.1, .5, .9); }
        for (let i = 0; i < 9; i++) { const a = (i - 4) * .3, x = Math.sin(a) * .98, z = 1.35 + Math.cos(a) * 1.3; K.add(new T.ConeGeometry(.12, .62 - .1 * (i % 2), 6), '#fff8e4', x, .72, z, o => o.rotation.x = PI); } tube([[-1.3, .7, -.4], [-1.15, -.35, 1.2], [0, -.62, 2.5], [1.15, -.35, 1.2], [1.3, .7, -.4]], .26, bone, 30); for (let i = 0; i < 9; i++) { const a = (i - 4) * .27, x = Math.sin(a) * 1.05, z = 1.2 + Math.cos(a) * 1.2; K.add(new T.ConeGeometry(.1, .46, 6), '#fff8e4', x, -.08 - .22 * Math.cos(a), z); } });
      // Gate: two claws, steps and lamps
      for (const s of [-1, 1]) { tube([[s * 2.9, Y - .3, 8.8], [s * 3.2, Y + 2.2, 9.1], [s * 2.3, Y + 4.2, 9.2], [s * .75, Y + 4.9, 9.1]], .32, bone, 24); K.add(new T.ConeGeometry(.32, 1.0, 7), bone, s * .3, Y + 4.95, 9.05, o => o.rotation.z = s * PI / 2); B(.9, 1.1, .9, stone, s * 2.35, Y, 8.4); for (let i = 0; i < 4; i++) { const z = 7.6 - i * 1.3; C(.09, .12, .75, stone2, s * 1.5, Y, z, 8); S(.13, fire, s * 1.5, Y + .85, z); } }
      B(2.7, .06, 5.6, '#7a2f3a', 0, Y + .0, 5.2); B(2.9, .05, 5.7, gold, 0, Y - .0, 5.2);
      // Broken stones hanging below, and chains to rocks in the sea
      const r1 = rng(5); for (let i = 0; i < 22; i++) { const a = r1() * TAU, d = 2 + r1() * 7.5; K.rock(Math.cos(a) * d, Y - 5.4 + d * .32 - r1() * 1.6, Math.sin(a) * d, .25 + r1() * .5, '#5a5064'); }
      for (let i = 0; i < 4; i++) { const a = PI / 4 + i * PI / 2, x = Math.cos(a), z = Math.sin(a); K.rock(x * 16.6, -.6, z * 16.6, 1.7, '#5a5064'); for (let j = 0; j < 17; j++) { const u = j / 16, d = 9 + u * 7.4; K.add(new T.TorusGeometry(.3, .09, 6, 12), j % 2 ? '#7d7466' : '#5f584e', x * d, Y - .8 - u * (Y - 1.4) - Math.sin(u * PI) * .9, z * d, o => o.rotation.set(j % 2 ? PI / 2 : 0, -a, .6)); } }
    });
    scene.add(g);
    for (const s of [-1, 1]) { const e = new T.Mesh(new T.SphereGeometry(.62, 16, 12), new T.MeshBasicMaterial({ color: 0x7dfff0, fog: false })); e.position.set(s * 1.36, Y + 2.9 + 3.6, -8.3); scene.add(e); eyes.push(e); }
    for (let i = 0; i < 12; i++) { const a = PI / 2 + .5 + i * (TAU - 1) / 11, f = new T.Mesh(new T.ConeGeometry(.3, 1.15, 7), new T.MeshBasicMaterial({ color: 0xffa040 })); f.position.set(Math.cos(a) * 9.05, Y + 3.95, Math.sin(a) * 9.05); scene.add(f); flames.push(f); }
    const add = (geo, code, c) => { const m = new T.Mesh(geo, K.wear(new T.MeshBasicMaterial({ color: c, transparent: true, depthWrite: false, side: T.DoubleSide, blending: T.AdditiveBlending, fog: false }), code)); m.renderOrder = 4; scene.add(m); return m; };
    beam = add(new T.CylinderGeometry(3.2, 1.3, 95, 40, 1, true), 'diffuseColor.a*=.5*pow(1.-clamp((vL.y+47.5)/95.,0.,1.),1.3)*(.75+.25*sin(vL.y*.35-tM*2.5));', 0xffc860); beam.position.set(0, Y + 47.9, 0);
    halo = add(new T.TorusGeometry(12.6, .22, 8, 90), 'diffuseColor.a=.5+.4*sin(atan(vL.y,vL.x)*6.-tM*1.7);', 0xffb040); halo.rotation.x = PI / 2; halo.position.y = Y + 5;
    // Whirlpool: a funnel in the sea
    { const A = 90, N = 26, v = [0, -5.2, 0], ix = []; for (let i = 1; i <= N; i++) for (let j = 0; j < A; j++) { const a = j / A * TAU, r = (WHIRL + .15) * i / N; v.push(Math.cos(a) * r, -5.2 * Math.pow(1 - i / N, 1.7), Math.sin(a) * r); } const id = (i, j) => i ? 1 + (i - 1) * A + j % A : 0; for (let j = 0; j < A; j++) ix.push(0, id(1, j + 1), id(1, j)); for (let i = 1; i < N; i++) for (let j = 0; j < A; j++) ix.push(id(i, j), id(i, j + 1), id(i + 1, j), id(i, j + 1), id(i + 1, j + 1), id(i + 1, j)); const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(v, 3)); q.setIndex(ix); q.computeVertexNormals();
      whirl = new T.Mesh(q, K.wear(new T.MeshStandardMaterial({ roughness: .3, side: T.DoubleSide }), `float r1=length(vL.xz),a1=atan(vL.z,vL.x);float s1=fract(a1*.4775+log(r1+.4)*1.25+tM*.32);float n1=texture2D(tN,vec2(a1*.4775+log(r1+.4)*.8+tM*.1,r1*.09-tM*.05)).g;float f1=smoothstep(.62,.95,s1)*smoothstep(.35,.6,n1);diffuseColor.rgb=mix(vec3(.004,.03,.06),vec3(.01,.13,.2),clamp(r1/${WHIRL}.,0.,1.))*(.7+.6*n1);diffuseColor.rgb+=f1*vec3(.35,.6,.62)*smoothstep(.5,3.,r1);`)); scene.add(whirl); }
    // The stands and walls stop you, except at the gate
    for (let i = 0; i < 40; i++) { const a = (i + .5) / 40 * TAU; if (gate(a) < .24) continue; for (const [r, s] of [[6.35, .72], [7.6, .9]]) l.solid.push([Math.cos(a) * r, Math.sin(a) * r, s]); }
    for (const s of [-1, 1]) l.solid.push([s * 2.35, 8.4, .6]);
    return g;
  }
  function frame(t) { beam.material.opacity = pos.x < 500 && !far && Math.hypot(pos.x, pos.z) < 12 ? .16 : 1; const k = .8 + .2 * Math.sin(t * 2.1); eyes.forEach(e => { e.scale.setScalar(.85 + .15 * k); e.material.color.setRGB(.35 * k, k, .92 * k); }); flames.forEach((f, i) => { f.scale.set(1, .8 + .3 * Math.sin(t * 9 + i * 2), 1); f.rotation.y = t * 2 + i; }); if (halo && !calm) halo.rotation.z = t * .12; }
  return { build, frame, top: () => { let b = null; for (const i in players) { const p = i == me ? my : players[i]; if (num(p?.wins) > num(b?.wins)) b = p; } return b; } };
})();
