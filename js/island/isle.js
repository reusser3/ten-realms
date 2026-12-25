/* The Castle island, three small islands around it, the sea and the wooden tray it all sits in. */
const Isle = (() => {
  const K = Kit, T = THREE, PI = Math.PI, SEA = 25;
  const LANDS = [
    { n: 'Castle island', x: 0, z: 0, R: 5.35, k: 0, top: ['#7fa24a', '#93b257'] },
    { n: 'Timber island', x: -14.5, z: 7, R: 2.5, k: 1, top: ['#6d9a44', '#7fae50'] },
    { n: 'Quarry island', x: 14, z: 9, R: 2.4, k: 2, top: ['#a3a27a', '#b4b088'] },
    { n: 'Crystal island', x: 9, z: -13.5, R: 2.3, k: 3, top: ['#8f86b0', '#a197c2'] }];
  // 0 at the middle of a land, about 1 at its shore
  const rim = (I, x, z) => { const dx = x - I.x, dz = z - I.z, a = Math.atan2(dz, dx); return Math.hypot(dx, dz) / (I.R * (.86 + .3 * K.fbm(Math.cos(a) * 1.5 + I.k * 9 + 4, Math.sin(a) * 1.5 + I.k * 5 + 4))); };
  function height(x, z) {
    let best = -1.2; for (const I of LANDS) {
      const r = rim(I, x, z); if (r > 1.15) continue; let y = -1.2 + 1.32 * (1 - K.ease(.93, 1.12, r)) + .38 * (1 - K.ease(.76, .84, r));
      if (!I.k) { const d = Math.hypot((x + .3) * .9, z + 1.6), hill = 1 - K.ease(2.3, 2.75, d + .35 * (K.vn(x * 2, z * 2) - .5)), ramp = (1 - Math.min(1, Math.max(0, (d - 2.1) / 1.7))) * (1 - K.ease(.34, .6, Math.abs(x - .4))); y += .62 * Math.max(hill, ramp); }
      best = Math.max(best, y);
    } return best;
  }
  const near = (x, z) => LANDS.reduce((a, I) => { const d = Math.hypot(x - I.x, z - I.z) - I.R; return d < a.d ? { I, d } : a; }, { d: 99 });
  const DOCK = { x: .55, z0: 4.4, z1: 6.75, w: .42, y: .34 };
  const onDock = (x, z) => Math.abs(x - DOCK.x) < DOCK.w && z > DOCK.z0 && z < DOCK.z1 + .1;
  const ground = (x, z) => onDock(x, z) ? Math.max(DOCK.y, height(x, z)) : height(x, z);
  // Round things you cannot walk through: [x, z, radius]
  const solid = []; let seed = 7; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
  const path = (x, z) => z > .3 && Math.abs(x - (.45 + Math.sin(z * 1.1) * .3)) < .27;
  function build(scene) {
    const put = (n, x, z, o = {}, r = 0) => { K.put(n, x, z, { ...o, y: height(x, z) + (o.dy || 0) }); if (r) solid.push([x, z, r]); };
    const rock = (x, z, r, c) => K.add(new T.DodecahedronGeometry(r, 1), c, x, height(x, z) + r * .3, z, o => { const g = o.geometry, p = g.attributes.position; for (let i = 0; i < p.count; i++) { const k = .8 + .4 * K.vn(p.getX(i) * 9 + 5, p.getY(i) * 9 + p.getZ(i) * 7); p.setXYZ(i, p.getX(i) * k, p.getY(i) * k * .8, p.getZ(i) * k); } g.computeVertexNormals(); });
    const root = K.make(() => {
      for (const I of LANDS) { // ground
        const s = I.R * 3, n = I.k ? 70 : 170, g = new T.PlaneGeometry(s, s, n, n).rotateX(-PI / 2), p = g.attributes.position, c = new Float32Array(p.count * 3), q = new T.Color(), C = I.top.map(K.col), sand = K.col('#dcc48d'), cliff = K.col(I.k == 3 ? '#6f668f' : '#8b7355'), way = K.col('#c7a46c');
        for (let i = 0; i < p.count; i++) { const x = p.getX(i) + I.x, z = p.getZ(i) + I.z, y = height(x, z); p.setXYZ(i, x, y, z); const e = Math.abs(height(x + .07, z) - y) + Math.abs(height(x, z + .07) - y); q.copy(C[0]).lerp(C[1], K.ease(.46, .54, K.fbm(x * .9, z * .9))); if (y < .2) q.copy(sand); else if (e > .075) q.copy(cliff); if (!I.k && y > .15 && path(x, z)) q.copy(way); q.toArray(c, i * 3); }
        g.setAttribute('color', new T.BufferAttribute(c, 3)); g.computeVertexNormals(); K.add(g, '#fff');
      }
      put('building_castle_blue', -.3, -1.9, { s: 1.15, r: .25 }, 1.35); put('building_tower_A_blue', -2, -1, { s: .9, r: .3 }, .55); put('building_tower_A_blue', 1.45, -1.05, { s: .9, r: .2 }, .55);
      put('building_church_blue', -1.5, 1.3, { r: .5 }, .6); put('building_home_A_blue', 1.75, 1.45, { r: -.5 }, .5); put('building_home_B_blue', -.62, 1.95, { r: .4 }, .48); put('building_market_blue', 1.85, 2.95, { r: PI + .1, s: .85 }, .62); put('building_blacksmith_blue', -2.7, 1.9, { r: .35 }, .62);
      put('building_windmill_blue', 3.5, .3, { r: .5, s: 1.3, dy: .6 }, .72); put('building_grain', 3, -1.4, { s: .7 }); put('building_well_blue', -.5, 3.25, { s: .9 }, .36); put('mountain_B_grass_trees', -2.9, -3.2, { s: .85 }, .85); put('mountain_C_grass', 1.4, -3.8, { s: .8, r: 2 }, .78);
      put('barrel', 2.55, 3.05, { s: 1.2 }, .15); put('crate_A_big', 2.6, 2.75, { s: 1.2 }, .16); put('wheelbarrow', -.95, 2.75, { s: 1.1, r: 1 }, .2); put('flag_blue', -.1, .8, { s: 1.6 }, .08); put('flag_blue', .95, .8, { s: 1.6 }, .08);
      let k = 0, t = 0; while (k < 34 && t++ < 900) { const a = rnd() * 6.28, r = 3 + rnd() * 1.8, x = Math.cos(a) * r, z = Math.sin(a) * r; if (rim(LANDS[0], x, z) < .77 && !path(x, z) && Math.hypot((x + .3) * .9, z + 1.6) > 2.8 && !(x > 1 && z < 2 && z > -2.6) && !(z > .6 && x > -3.2 && x < 2.9) && solid.every(s => Math.hypot(s[0] - x, s[1] - z) > s[2] + .15)) { put(k % 2 ? 'tree_single_A' : 'tree_single_B', x, z, { s: .6 + rnd() * .35, r: rnd() * 6 }, .14); k++; } }
      for (let i = 0; i < 16; i++) { const a = rnd() * 6.28; if (Math.abs(a - PI / 2) < .25) continue; put('rock_single_' + 'ACDE'[i % 4], Math.cos(a) * (4.2 + rnd()), Math.sin(a) * (4.2 + rnd()), { s: 1.1 + rnd() }); }
      for (let i = 0; i < 11; i++) K.box(.8, .07, .2, i % 2 ? '#8a5a34' : '#a97444', DOCK.x, .27, 4.5 + i * .225); for (let i = 0; i < 4; i++) for (const s of [-1, 1]) K.cyl(.05, .055, 1.05, '#7a4e2c', DOCK.x + s * .38, -.45, 4.6 + i * .72, 8);
      // Timber island
      const at = (I, x, z) => [LANDS[I].x + x, LANDS[I].z + z]; put('building_lumbermill_blue', ...at(1, .2, -.1), { s: .85, r: .5 }, .65); put('trees_A_medium', ...at(1, -1.05, -.6), { s: .7 }, .5); put('trees_B_medium', ...at(1, .7, -1.25), { s: .6 }, .45); for (let i = 0; i < 9; i++) { const a = 1.2 + i * .62, q = at(1, Math.cos(a) * 1.55, Math.sin(a) * 1.5); if (height(...q) > .3) put(i % 2 ? 'tree_single_A' : 'tree_single_B', ...q, { s: .7 + rnd() * .3 }, .13); } put('resource_lumber', ...at(1, -.6, .75), { s: 1, r: 1 }, .28);
      // Quarry island
      put('building_mine_blue', ...at(2, .1, -.5), { s: .9, r: .2 }, .8); put('mountain_A', ...at(2, -1.1, -.75), { s: .6 }, .55); put('mountain_A_grass_trees', ...at(2, 1.2, -.3), { s: .5, r: 2 }, .45); put('resource_stone', ...at(2, .85, .75), { s: 1 }, .26); for (let i = 0; i < 10; i++) { const a = i * .63, q = at(2, Math.cos(a) * 1.6, Math.sin(a) * 1.6); rock(...q, .1 + rnd() * .16, '#9a978c'); }
      // Crystal island
      for (let i = 0; i < 26; i++) { const a = i * 2.4, r = .3 * Math.sqrt(i) * (.9 + .2 * rnd()), [x, z] = at(3, Math.cos(a) * r, Math.sin(a) * r); if (height(x, z) < .25) continue; const h = (1.5 - r * .55) * (.6 + rnd() * .5); K.add(new T.CylinderGeometry(0, .1 + h * .12, h, 6), ['#9b6cff', '#7a4be0', '#c49bff'][i % 3], x, height(x, z) + h * .42, z, o => o.rotation.set((z - LANDS[3].z) * .28, rnd() * 3, -(x - LANDS[3].x) * .28)); solid.push([x, z, .16]); }
    });
    scene.add(root);
    // Windmill sails turn
    const info = K.info('building_windmill_blue#fan'), hub = new T.Group(); hub.position.set(3.5, height(3.5, .3) + .78, .3); hub.rotation.y = .5; hub.scale.setScalar(1.3);
    const fan = new T.Mesh(K.geo('building_windmill_blue#fan'), K.model); fan.position.set(...info.at); hub.position.y = height(3.5, .3) + .6; hub.add(fan); scene.add(hub);
    // Sea: shallow color is stored per corner, so the phone only has to add the ripples
    const sg = new T.RingGeometry(.01, SEA, 150, 90).rotateX(-PI / 2), sp = sg.attributes.position, sc = new Float32Array(sp.count * 3), a = new T.Color(.12, .5, .5), b = new T.Color(.012, .15, .25), q = new T.Color(); for (let i = 0; i < sp.count; i++) q.copy(a).lerp(b, K.ease(-.4, 3.2, near(sp.getX(i), sp.getZ(i)).d + .9 * (K.fbm(sp.getX(i) * .55, sp.getZ(i) * .55) - .5))).toArray(sc, i * 3); sg.setAttribute('color', new T.BufferAttribute(sc, 3));
    const sea = new T.Mesh(sg, K.wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .22 }), 'float n1=texture2D(tN,vW.xz*vec2(.07,.13)+vec2(tM*.006,tM*.01)).r,n2=texture2D(tN,vW.xz*vec2(.11,.23)-vec2(tM*.009,0.)+n1*.25).g;diffuseColor.rgb*=.8+.45*n1;diffuseColor.rgb+=smoothstep(.66,.74,n2)*.055;')); sea.receiveShadow = true; scene.add(sea);
    // Tray and table
    const wood = (d, l, s) => `float g1=texture2D(tN,${s}).g;diffuseColor.rgb=mix(vec3(${d}),vec3(${l}),smoothstep(.25,.75,g1));`;
    const tray = new T.Mesh(new T.LatheGeometry([[0, -1.2], [.0, .5], [.25, .9], [1.3, .9], [1.7, .5], [1.9, -2.4]].map(p => new T.Vector2(SEA + p[0], p[1])), 150), K.wear(new T.MeshStandardMaterial({ roughness: .5, side: T.DoubleSide }), wood('.2,.085,.035', '.42,.21,.09', 'vec2(atan(vW.z,vW.x)*3.,length(vW.xz)*.25+vW.y*.4)'))); tray.receiveShadow = true; scene.add(tray);
    const table = new T.Mesh(new T.PlaneGeometry(260, 260).rotateX(-PI / 2), K.wear(new T.MeshLambertMaterial(), wood('.055,.026,.014', '.17,.085,.045', 'vec2(vW.x*.12+floor(vW.x/9.)*.37,vW.z*.012)'))); table.position.y = -2.4; scene.add(table);
    return { fan };
  }
  return { LANDS, SEA, DOCK, height, ground, near, rim, onDock, solid, build };
})();
