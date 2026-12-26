/* The henchmen of the mini games: every realm has five, and each one stars in one Player vs NPC game. All of them are menacing.
   (The henchmen you meet in the open world are in js/island/beasts.js and js/foes.js.)
   A realm is only loaded when it is needed. A mini game uses them like this:
     await Henchmen.load('volcano');                          one realm: its shapes, moves and lines
     const h = Henchmen.make('kilnguard'); scene.add(h.g);    a henchman, facing +z, feet at y = 0
     h.play('strike', { hit: () => boom() });                 do a move. `hit` runs at the moment it lands, `end` when it is over
     h.tick(dt);                                              every frame, in seconds
     h.say('win');                                            the next line of that kind, as plain text
     Henchmen.plan('kilnguard', 1, seed);                     everything they will do in a 45 second game: level 0 easy, 1 normal, 2 hard
   The same seed gives the same plan, so every player gets the same challenge.
   Bodies never squash or stretch. Weight comes from slow wind-ups, sudden strikes and holding still. */
const Henchmen = (() => {
  const T = THREE, PI = Math.PI, sin = Math.sin, cos = Math.cos, all = {}, models = {}, LEN = 45, LEVELS = ['Easy', 'Normal', 'Hard'], base = document.currentScript.src.replace(/[^/]*$/, '');
  const REALMS = { mushroom: 'Mushroom forest', greek: 'Greek and Roman', china: 'Chinese temple', jungle: 'Jungle', desert: 'Desert', viking: 'Viking', pirate: 'Pirate cove', volcano: 'Volcano forge', sky: 'Sky islands', sea: 'Undersea' };
  const clamp = x => Math.max(0, Math.min(1, x)), ease = (x, a, b) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
  const pulse = (x, a, b, c, d) => ease(x, a, b) - ease(x, c, d), slam = (x, a, b) => clamp((x - a) / (b - a)) ** 3;
  /* A line through points [time, value] */
  const keys = (...k) => u => { let i = 1; while (i < k.length - 1 && u > k[i][0]) i++; const [a, x] = k[i - 1], [b, y] = k[i]; return x + (y - x) * clamp((u - a) / (b - a)); };
  const lots = seed => () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };

  /* ---------- Loading ---------- */
  const got = {}, script = f => got[f] = got[f] || new Promise((ok, no) => { const s = document.createElement('script'); s.src = base + f; s.onload = ok; s.onerror = () => { delete got[f]; no(Error('Could not load ' + f)); }; document.head.append(s); });
  const load = async realm => { if (['pirate', 'volcano', 'sky', 'sea'].includes(realm)) await script('creatures.js'); await script(realm + '-models.js'); await script(realm + '.js'); return list(realm); };

  /* ---------- Bodies ---------- */
  const mats = {}, matOf = m => { const k = m.roughness + '/' + m.metalness; return mats[k] = mats[k] || new T.MeshStandardMaterial({ vertexColors: true, roughness: m.roughness, metalness: m.metalness, side: T.DoubleSide }); };
  /* Joins all pieces of a joint that never move on their own, so a henchman takes a few draw calls and not a hundred */
  function pack(actor) {
    const all = [], print = m => [m.visible, m.geometry.attributes.position.version, m.material.opacity, m.material.emissiveIntensity, ...m.position.toArray(), ...m.quaternion.toArray(), ...m.scale.toArray()].join();
    actor.traverse(o => { if (o.isMesh && !o.isInstancedMesh && !o.name && o.parent !== actor && !o.children.length && o.material.isMeshStandardMaterial && !o.material.transparent && !o.material.map) all.push(o); });
    const was = all.map(print), moves = new Set(); for (let i = 0; i < 14; i++) { actor.pose(i * .37, i < 11 ? i / 10 : 0, i > 11); all.forEach((m, k) => { if (!moves.has(m) && print(m) != was[k]) moves.add(m); }); } actor.pose(0, 0, false);
    const by = new Map(); for (const m of all) if (!moves.has(m)) { const k = m.parent.uuid + matOf(m.material).uuid; by.has(k) || by.set(k, []); by.get(k).push(m); }
    const v = new T.Vector3(), nm = new T.Matrix3();
    for (const set of by.values()) {
      const P = [], N = [], C = [], I = [], home = set[0].parent, mat = matOf(set[0].material);
      for (const m of set) {
        m.updateMatrix(); nm.getNormalMatrix(m.matrix); const g = m.geometry, a = g.attributes, at = P.length / 3, c = m.material.color, tint = a.color && m.material.vertexColors;
        for (let i = 0; i < a.position.count; i++) { v.fromBufferAttribute(a.position, i).applyMatrix4(m.matrix); P.push(v.x, v.y, v.z); v.fromBufferAttribute(a.normal, i).applyMatrix3(nm).normalize(); N.push(v.x, v.y, v.z); C.push(c.r * (tint ? a.color.getX(i) : 1), c.g * (tint ? a.color.getY(i) : 1), c.b * (tint ? a.color.getZ(i) : 1)); }
        if (g.index) for (let i = 0; i < g.index.count; i++) I.push(at + g.index.getX(i)); else for (let i = 0; i < a.position.count; i++) I.push(at + i);
        home.remove(m);
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.setIndex(I);
      const o = new T.Mesh(g, mat); o.castShadow = o.receiveShadow = true; home.add(o);
    }
    return actor;
  }
  let glowTex = null; const soft = () => { if (glowTex) return glowTex; const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), q = x.createRadialGradient(32, 32, 0, 32, 32, 32); q.addColorStop(0, '#fff'); q.addColorStop(.25, '#ffffffb0'); q.addColorStop(1, '#ffffff00'); x.fillStyle = q; x.fillRect(0, 0, 64, 64); return glowTex = new T.CanvasTexture(c); };
  /* One body: the model, a pivot to throw it around with, and its joints by name */
  function body(model) {
    const lights = [], hsl = {}; model.traverse(m => { if (m.isMesh && m.userData.glow) { const c = m.material.color.clone(); c.getHSL(hsl); if (hsl.l < .12) c.set('#ff2a12'); else c.setHSL(hsl.h, 1, .5); lights.push([m.parent, m.position.clone(), Math.max(m.scale.x, m.scale.y), m.scale.z, c]); } });
    const pivot = new T.Group(), actor = pack(model), j = {}, rest = []; pivot.add(actor);
    const glow = lights.map(([p, at, r, d, c]) => { const s = new T.Sprite(new T.SpriteMaterial({ map: soft(), color: c, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending })); s.position.copy(at); s.position.z += d + .1; s.scale.setScalar(r * 3.7); s.visible = false; p.add(s); return s; });
    actor.traverse(o => { if (o.isGroup && o.name && o !== actor) { j[o.name] = o; rest.push([o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]); } });
    const warn = []; actor.traverse(o => { if (o.name == 'warn') warn.push(o); });
    const box = new T.Box3(), q = new T.Box3(); pivot.updateMatrixWorld(true); actor.traverse(o => { if (o.isMesh && o.visible && o.parent !== actor && !/wing|fan|arm|palm|claw|thumb|plume|tail|train|tentacle/.test(o.parent.name)) { o.geometry.computeBoundingBox(); box.union(q.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld)); } });
    const lids = Object.keys(j).filter(n => /^(lid|eye)-?1/.test(n)).map(n => j[n]);
    return { pivot, actor, j, rest, home: Object.fromEntries(rest.map(r => [r[0].name, r[1]])), size: { w: Math.min(1.2, Math.max(box.max.x, -box.min.x)), h: box.max.y, d: Math.min(1.4, -box.min.z), front: Math.min(1.4, box.max.z), low: Math.max(0, box.min.y) },
      reset() { pivot.position.set(0, 0, 0); pivot.rotation.set(0, 0, 0); pivot.scale.set(1, 1, 1); for (const [o, p, r, s] of rest) { o.position.copy(p); o.quaternion.copy(r); o.scale.copy(s); } },
      quiet() { for (const o of warn) o.visible = false; },
      /* 1 is open, 0 is shut */
      eyes(k) { for (const o of lids) o.scale.y *= Math.max(.07, k); },
      glow(k) { for (const s of glow) { s.visible = k > .01; s.material.opacity = Math.min(1, k); } },
      /* Turns the whole body around its middle, c high, and not around its feet */
      spin(axis, a, c) { pivot.rotation[axis] += a; pivot.position.y += c * (1 - cos(a)); pivot.position[axis == 'z' ? 'x' : 'z'] += (axis == 'z' ? 1 : -1) * c * sin(a); },
      /* Falls over its own edge: 'left', 'right', 'back' or 'front' */
      topple(way, a) { const s = this.size, x = way == 'left' || way == 'right', sign = way == 'left' || way == 'front' ? 1 : -1, e = x ? s.w : way == 'back' ? s.d : s.front; if (x) { pivot.rotation.z += sign * a; pivot.position.x -= sign * e * (1 - cos(a)); pivot.position.y += e * sin(a); } else { pivot.rotation.x += sign * a; pivot.position.z += sign * e * (1 - cos(a)); pivot.position.y += e * sin(a); } pivot.position.y -= s.low * Math.min(1, a) * .9; } };
  }

  /* Dust, a shock wave over the ground, and sparks */
  function extras(g) {
    const puff = new T.MeshStandardMaterial({ color: new T.Color('#b9a78c').convertSRGBToLinear(), roughness: 1, transparent: true, opacity: .85 }), ball = new T.IcosahedronGeometry(.17, 1), wave = new T.MeshBasicMaterial({ color: new T.Color('#fff1d0').convertSRGBToLinear(), transparent: true, side: T.DoubleSide, depthWrite: false });
    const dust = [...Array(14)].map(() => new T.Mesh(ball, puff)), ring = new T.Mesh(new T.RingGeometry(.9, 1, 48).rotateX(-PI / 2), wave), list = [...dust, ring]; g.add(...list); const hide = () => { for (const o of list) o.visible = false; }; hide();
    return { hide, free() { ball.dispose(); puff.dispose(); wave.dispose(); ring.geometry.dispose(); },
      /* u runs from 0 to 1 after the moment of impact */
      dust(u, x = 0, z = 0, k = 1) { if (u <= 0 || u >= 1) return; dust.forEach((o, i) => { const a = i * 2.4, r = (.7 + (i % 3) * .25) * k * (.5 + 1.2 * Math.sqrt(u)); o.visible = true; o.position.set(x + sin(a) * r, .1 + (.35 + (i % 4) * .18) * k * sin(PI * u), z + cos(a) * r); o.scale.setScalar(k * (1.25 - u) * (.8 + (i % 3) * .3)); }); },
      ring(u, x = 0, z = 0, r = 3.6) { if (u <= 0 || u >= 1) return; ring.visible = true; ring.position.set(x, .04, z); ring.scale.setScalar(.5 + r * Math.sqrt(u)); wave.opacity = .75 * (1 - u); } };
  }

  /* ---------- Moves ----------
     A henchman is described by its body and its own attack, and gets its moves from that:
       kind   beast (four feet), brute (two feet), fly, swim or creep (low, many legs)
       d      seconds of its own attack.   hit  the parts of it (0 to 1) at which it lands.   w  how far into it the wind-up goes
       head, jaw, arms, wings, tail       names of joints.   open  how far the jaw turns.   r  a part of the attack that looks good in a roar (rearing up, fists in the air)
       enter  drop, rise, swoop or stalk.   fall  how it goes down
       turn, bite, place   own ways to move the head and the mouth, and where each one stands if there are several
       acts   more moves, for its own game.   plan  its own game pattern
       sig    [name, seconds, hits, movement]   a move that only this one has */
  function moves(c) {
    const { d, hit, w = .28 } = c, air = c.kind == 'fly' || c.kind == 'swim', H = c.hover || 0, last = hit[hit.length - 1], names = x => x ? [].concat(x) : [];
    const limb = (b, list, x, y, z) => names(list).forEach((n, i) => { const o = b.j[n], s = i % 2 ? 1 : -1; if (o) { o.rotation.x += x; o.rotation.y += s * y; o.rotation.z += s * z; } });
    const kit = { ease, pulse, slam, sin, cos, PI,
      head(b, x, y = 0, z = 0) { if (c.turn) return c.turn(b, x, y, z); const l = names(c.head); if (l.length) for (const n of l) { const o = b.j[n]; o.rotation.x += x; o.rotation.y += y; o.rotation.z += z; } else { b.pivot.rotation.x += x * .45; b.pivot.rotation.y += y * .8; b.pivot.rotation.z += z * .5; } },
      jaw(b, k) { if (c.bite) c.bite(b, k); else if (c.jaw) b.j[c.jaw].rotation.x += (c.open || .6) * k; },
      arms(b, x, z = 0, y = 0) { limb(b, c.arms, x, y, z); }, wings(b, z, y = 0, x = 0) { limb(b, c.wings, x, y, z); }, tail(b, k) { if (c.tail) b.j[c.tail].rotation.y += k; },
      shake(b, t, k) { b.pivot.position.x += .035 * k * sin(t * 71); b.pivot.rotation.z += .014 * k * sin(t * 57); } }, k = kit;
    /* Shows size: chest out, arms or wings wide, mouth open */
    const loom = (b, t, x) => { k.head(b, -.2 * x); k.jaw(b, x); k.wings(b, .55 * x, 0); k.arms(b, -.25 * x, .6 * x); b.pivot.rotation.x -= .1 * x; };
    const glare = (b, x) => { k.head(b, .16 * x); b.glow(x); b.eyes(1 - .3 * x); };
    const E = {
      drop: { d: 2.3, f(b, u, t) { const f = slam(u, .04, .3); b.pivot.position.y += 8 * (1 - f) - .12 * pulse(u, .3, .32, .34, .5); const low = pulse(u, .28, .32, .5, .72); k.head(b, .42 * low); b.pivot.rotation.x += .12 * low; k.arms(b, -.5 * (1 - f) + .3 * low, .3 * low); k.shake(b, t, pulse(u, .3, .31, .34, .44) * 2); b.glow(pulse(u, .52, .62, .85, 1)); }, fx(x, u) { const q = (u - .3) / .4; x.dust(q, 0, 0, 1.25); x.ring((u - .3) / .28, 0, 0, 5); } },
      rise: { d: 2.8, f(b, u, t) { const r = ease(u, .06, .66); b.pivot.position.y -= (b.size.h + .5) * (1 - r); k.shake(b, t, 1.6 * pulse(u, .02, .1, .55, .68)); k.head(b, .4 * (1 - ease(u, .6, .8))); loom(b, t, pulse(u, .7, .8, .88, 1)); b.glow(pulse(u, .3, .5, .88, 1)); }, fx(x, u) { x.dust((u * 2.2) % 1 * (u < .66 ? 1 : 0), 0, 0, 1.2); } },
      swoop: { d: 2.4, f(b, u, t) { const r = 1 - ease(u, 0, .62), q = pulse(u, .56, .68, .8, 1); b.pivot.position.y += 4.2 * r * r; b.pivot.position.z -= 7 * r; b.pivot.position.x += 2.6 * sin(r * 3.1); b.pivot.rotation.z += .75 * sin(r * 3.1); b.pivot.rotation.x += .5 * r - .28 * q; k.wings(b, .5 * q); k.jaw(b, q); b.glow(.4 + .6 * q - .9 * ease(u, .9, 1)); } },
      stalk: { d: 3.2, walk: u => u < .68, f(b, u, t) { const r = 1 - clamp(u / .7), q = pulse(u, .7, .78, .88, 1); b.pivot.position.z -= 5.5 * r; k.head(b, .22 * (1 - q)); loom(b, t, q); b.glow(.75 * (1 - ease(u, .92, 1))); k.shake(b, t, q); }, fx(x, u) { x.ring((u - .74) / .2, 0, .4, 3); } }
    };
    const hits = map => { const out = []; let a = map(0); for (let i = 1; i <= 600; i++) { const b = map(i / 600); for (const h of hit) if (a < h && b >= h) out.push(i / 600); a = b; } return out; };
    const act = (sec, map, f, fx) => { const at = hits(map); return { d: Math.round(sec * 100) / 100, hits: at, p: map, f, fx: fx || ((x, u) => { for (const h of at) x.dust((u - h) / .2, 0, c.far || 3, .8); }) }; };
    const twice = keys([0, 0], [.38, Math.min(.96, last + .05)], [.52, w], [.72, Math.min(.96, last + .05)], [1, 1]), slow = keys([0, 0], [.3, w], [.6, w * 1.04], [.72, hit[0]], [1, 1]), feint = keys([0, 0], [.3, w], [.72, w * 1.05], [1, 0]);
    const A = {
      idle: { d: 4, loop: 1, f(b, u, t) { k.head(b, .1, .16 * sin(t * .7)); k.tail(b, .12 * sin(t * 1.1)); b.glow(.22 + .16 * sin(t * 1.6)); } },
      walk: { d: 3, loop: 1, walk: () => 1, f(b, u, t) { k.head(b, .2); b.glow(.45); b.pivot.rotation.x += air ? .1 : .05; } },
      enter: E[c.enter || (c.kind == 'fly' || c.kind == 'swim' ? 'swoop' : c.kind == 'brute' ? 'drop' : 'stalk')],
      threat: { d: 2.2, p: feint, f(b, u, t) { const q = pulse(u, .12, .3, .72, .95); glare(b, q); k.shake(b, t, .9 * q); } },
      roar: { d: 2.2, p: c.r ? u => c.r * pulse(u, .12, .34, .68, .92) : 0, quiet: 1, f(b, u, t) { const low = pulse(u, 0, .16, .2, .34), q = pulse(u, .24, .36, .7, .92); k.head(b, .32 * low); b.pivot.rotation.x += .14 * low; loom(b, t, c.r ? .5 * q : q); k.head(b, 0, .1 * sin(t * 23) * q); k.shake(b, t, 1.3 * q); b.glow(1.1 * pulse(u, .1, .3, .75, 1)); if (air) b.pivot.position.y += .3 * q; }, fx(x, u) { x.ring((u - .32) / .3, 0, 0, 4.6); x.ring(u > .62 ? (u - .62) / .3 : 0, 0, 0, 4.6); x.dust((u - .33) / .4, 0, 0, air ? 0 : 1); } },
      strike: act(d, u => u, (b, u) => { b.glow(pulse(u, 0, .15, last, .9)); }),
      combo: act(d * 1.6, twice, (b, u) => b.glow(pulse(u, 0, .12, .75, .95))),
      heavy: act(d * 1.5, slow, (b, u, t) => { const q = pulse(u, .15, .32, .58, .66); glare(b, q); k.shake(b, t, 1.7 * q); }, (x, u) => { const q = u - .72; x.dust(q / .26, 0, c.far || 3, 1.35); x.ring(q / .2, 0, c.far || 3, 3.2); }),
      sig: { d: c.sig[1], hits: c.sig[2], quiet: 1, f(b, u, t, i) { b.glow(pulse(u, 0, .2, .75, 1)); c.sig[3](b, u, k, t, i); }, fx: c.sig[4] || ((x, u) => { for (const h of c.sig[2]) { x.dust((u - h) / .25, 0, .4, 1.1); x.ring((u - h) / .2, 0, .4, 4.4); } }) },
      hurt: { d: 1, f(b, u, t) { const q = pulse(u, 0, .08, .2, .62); b.pivot.position.z -= .5 * q; b.pivot.rotation.x -= .24 * q; k.head(b, -.3 * q + .28 * pulse(u, .45, .65, .8, 1), .35 * q); k.arms(b, .3 * q, .3 * q); b.eyes(1 - .8 * pulse(u, 0, .06, .22, .4)); b.glow(1.2 * pulse(u, .45, .62, .8, 1)); } },
      stun: { d: 3, f(b, u, t) { const q = pulse(u, 0, .14, .74, .86); k.head(b, .5 * q, .12 * sin(t * 1.7) * q); b.pivot.rotation.x += .16 * q; b.pivot.rotation.z += .1 * sin(t * 2.2) * q; b.pivot.position.y -= air ? .45 * q : 0; k.arms(b, .25 * q); k.wings(b, -.45 * q); b.eyes(1 - .62 * q); b.glow(1.1 * pulse(u, .8, .88, .92, 1)); }, fx(x, u) { x.dust(u / .3, 0, 0, .8); } },
      win: { d: 4, loop: 1, quiet: 1, walk: u => u < .4, p: c.r ? u => c.r * pulse(u, .46, .58, .8, .92) : 0, f(b, u, t) { b.pivot.position.z += 1.1 * (ease(u, 0, .4) - ease(u, .9, 1)); const q = pulse(u, .44, .56, .82, .94); k.head(b, .24 * (1 - q)); loom(b, t, c.r ? .5 * q : q); k.shake(b, t, q); b.glow(.6 + .5 * q); }, fx(x, u) { x.ring((u - .54) / .22, 0, 1.1, 4.6); } },
      lose: { d: 3, stay: 1, f(b, u, t) { const way = c.fall || (air ? 'right' : c.kind == 'brute' ? 'back' : 'left'), up = pulse(u, 0, .12, .2, .34); k.head(b, -.35 * up + .2 * ease(u, .3, .6)); k.jaw(b, .8 * up); k.arms(b, -.4 * up, .5 * up); const f = slam(u, .26, .58), a = (c.flat || (way == 'back' || way == 'front' ? 1.45 : 1.35)) * f - .1 * pulse(u, .58, .64, .64, .74); if (way == 'sink') { b.pivot.position.y -= (c.sink || .62) * f * b.size.h; b.pivot.rotation.z += .22 * f; } else { b.pivot.position.y -= b.base * f; b.topple(way, a); } k.wings(b, -.5 * f); b.eyes(1 - .95 * ease(u, .5, .75)); b.glow(1 - ease(u, .2, .6)); }, fx(x, u) { x.dust((u - .57) / .35, c.fall == 'left' || c.kind == 'beast' ? -1 : 0, 0, 1.3); x.ring((u - .57) / .22, 0, 0, 3.6); } }
    };
    if (c.acts) Object.assign(A, c.acts(k, act, loom, glare));
    return A;
  }
  const NAMES = { idle: 'Stand', walk: 'Stalk', enter: 'Enter', threat: 'Threaten', roar: 'Roar', strike: 'Strike', combo: 'Double strike', heavy: 'Heavy strike', hurt: 'Get hit', stun: 'Staggered', win: 'Win', lose: 'Fall' };
  const add = (realm, list) => list.forEach((c, i) => { c.realm = realm; c.build = c.build || (() => [models[realm].make(i, true)]); c.moves = moves(c); c.names = { ...NAMES, strike: c.own[0], heavy: c.own[1], sig: c.sig[0], ...c.names }; c.plan = c.plan || pattern; all[c.id] = c; });

  function make(id) {
    const c = all[id], g = new T.Group(), bodies = c.build().map(body), fx = extras(g), said = {}; g.name = c.n; for (const b of bodies) g.add(b.pivot);
    let t = 0, act = 'idle', at = 0, on = c.moves.idle, opts = {}, fired = 0, from = null; const h = { g, id, cast: c, bodies, fx, get act() { return act; } };
    /* A new move starts from the pose of the last one */
    const snap = () => bodies.map(b => [b.pivot, ...b.rest.map(r => r[0]).filter(o => o.name != 'main')].map(o => [o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]));
    const q = new T.Quaternion(), v = new T.Vector3();
    h.play = (name, o = {}) => { if (!c.moves[name]) throw Error(c.n + ' has no move called ' + name); from = act == name && c.moves[name].loop ? null : snap(); act = name; at = t; on = c.moves[name]; opts = o; fired = 0; return h; };
    h.time = name => timing(id, name);
    h.say = kind => { const l = c.lines[kind] || []; said[kind] = (said[kind] ?? -1) + 1; return l[said[kind] % l.length] || ''; };
    h.tick = dt => {
      t += dt; let u = (t - at) / (opts.d || on.d); const list = on.hits || [];
      while (fired < list.length && u >= list[fired]) { fired++; opts.hit && opts.hit(fired - 1); }
      if (u >= 1 && !(on.loop && !opts.d)) { if (on.stay) { u = 1; if (!opts.done) { opts.done = 1; opts.end && opts.end(); } } else { const end = opts.end; h.play(on.next || 'idle'); end && end(); u = 0; } } else u %= 1;
      fx.hide(); const walk = !!(on.walk && on.walk(u));
      bodies.forEach((b, i) => { b.reset(); c.place && c.place(b, i); b.base = b.pivot.position.y; b.glow(0); b.actor.pose(t + i * .7, on.p ? on.p(u) : 0, walk); if (on.quiet) b.quiet(); on.f && on.f(b, u, t, i, opts); });
      if (on.fx) on.fx(fx, u, t);
      if (from) { const k = (t - at) / .16; if (k >= 1) from = null; else for (const l of from) for (const [o, p, r, s] of l) { o.position.lerpVectors(p, v.copy(o.position), k); o.quaternion.copy(q.copy(r).slerp(o.quaternion, k)); o.scale.lerpVectors(s, v.copy(o.scale), k); } }
    };
    h.free = () => { g.parent && g.parent.remove(g); fx.free(); for (const b of bodies) b.actor.traverse(o => { if (o.isMesh) { o.geometry.dispose(); Object.values(mats).includes(o.material) || o.material.dispose(); } else if (o.isSprite) o.material.dispose(); }); };
    h.tick(0); return h;
  }

  /* ---------- What they do in a game ----------
     Attacks aim at one of 12 directions around them (0 is straight ahead). Two attacks in a row are at most 3 apart, so there is always time to get away.
     mix: how much a henchman likes each move. rest: attacks between two moments in which it is staggered and open to a hit. */
  function pattern(L, r, LEN, c) {
    const o = [], gap = [1.4, .85, .4][L] * (c.pace || 1), mix = { strike: 3, sig: 2, heavy: 1, combo: L, ...(c.mix || {}) }; if (!L) mix.combo = 0; const bag = Object.entries(mix), sum = bag.reduce((s, m) => s + m[1], 0), rest = [3, 4, 6][L]; let t = 1.2, n = 0, aim = 0, was = '';
    o.push({ t: 0, act: 'threat' }); t = c.moves.threat.d + .2;
    while (t < LEN - 1) {
      let act; if (n && n % rest == 0 && was != 'stun') act = 'stun'; else if (L && was != 'threat' && r() < [0, .12, .22][L]) act = 'threat'; else { let x = r() * sum; act = bag[0][0]; for (const [a, k] of bag) { if ((x -= k) <= 0) { act = a; break; } } n++; }
      if (t + c.moves[act].d > LEN) break; was = act; const e = { t, act }; if (act != 'stun') { aim = (aim + Math.floor(r() * 7) - 3 + 12) % 12; e.aim = aim; } o.push(e); t += c.moves[act].d + (act == 'stun' || act == 'threat' ? .2 : gap * (1 - .35 * t / LEN));
    }
    return o;
  }
  const timing = (id, name) => { const a = all[id].moves[name]; return { d: a.d, hits: (a.hits || []).map(x => x * a.d) }; };
  const plan = (id, level = 1, seed = 1) => all[id].plan(Math.max(0, Math.min(2, level | 0)), lots(seed), LEN, all[id]).map(m => ({ ...m, t: Math.round(m.t * 100) / 100 }));
  const list = realm => Object.values(all).filter(c => !realm || c.realm == realm);
  return { REALMS, models, load, add, make, plan, timing, list, get: id => all[id], ease, pulse, slam, keys, LEN, LEVELS };
})();
