/* The henchmen of the mini games: every realm has five, and each one stars in one Player vs NPC game.
   (The henchmen you meet in the open world are in js/island/beasts.js and js/foes.js.)
   Each realm has a file with its cast. A mini game uses them like this:
     const h = Henchmen.make('snapbud'); scene.add(h.g);      a henchman, facing +z, feet at y = 0
     h.play('stomp', { hit: () => wave() });                  do a move. `hit` runs at the moment it lands, `end` when it is over
     h.tick(dt);                                              every frame, in seconds
     h.say('win');                                            the next line of that kind, as plain text
     Henchmen.plan('snapbud', 1, seed);                       everything they will do in a 45 second game: level 0 easy, 1 normal, 2 hard
   The same seed gives the same plan, so every player gets the same challenge. */
const Henchmen = (() => {
  const T = THREE, all = {}, LEN = 45, LEVELS = ['Easy', 'Normal', 'Hard'];
  const ease = (x, a, b) => { x = Math.max(0, Math.min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
  const pulse = (x, a, b, c, d) => ease(x, a, b) - ease(x, c, d);
  const lots = seed => () => { seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const add = (realm, list) => { for (const c of list) all[c.id] = { ...c, realm }; };

  /* Joins the still pieces of every joint, so a henchman takes a few draw calls and not a hundred */
  const mats = {}, matOf = m => { const k = m.roughness + '/' + m.metalness; return mats[k] = mats[k] || new T.MeshStandardMaterial({ vertexColors: true, roughness: m.roughness, metalness: m.metalness, side: T.DoubleSide }); };
  function pack(actor) {
    const groups = []; actor.traverse(o => { if (o !== actor && o.isGroup) groups.push(o); });
    const v = new T.Vector3(), nm = new T.Matrix3();
    for (const p of groups) {
      const sets = new Map(); for (const m of p.children) if (m.isMesh && !m.children.length) { const k = matOf(m.material); sets.has(k) || sets.set(k, []); sets.get(k).push(m); }
      for (const [mat, list] of sets) {
        const P = [], N = [], C = [], I = [];
        for (const m of list) {
          m.updateMatrix(); nm.getNormalMatrix(m.matrix); const g = m.geometry, a = g.attributes, at = P.length / 3, c = m.material.color;
          for (let i = 0; i < a.position.count; i++) { v.fromBufferAttribute(a.position, i).applyMatrix4(m.matrix); P.push(v.x, v.y, v.z); v.fromBufferAttribute(a.normal, i).applyMatrix3(nm).normalize(); N.push(v.x, v.y, v.z); C.push(c.r * (a.color ? a.color.getX(i) : 1), c.g * (a.color ? a.color.getY(i) : 1), c.b * (a.color ? a.color.getZ(i) : 1)); }
          if (g.index) for (let i = 0; i < g.index.count; i++) I.push(at + g.index.getX(i)); else for (let i = 0; i < a.position.count; i++) I.push(at + i);
          p.remove(m); g.dispose();
        }
        const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.setIndex(I);
        const o = new T.Mesh(g, mat); o.castShadow = o.receiveShadow = true; p.add(o);
      }
    }
    return actor;
  }

  /* One body: the model, a pivot to throw it around with, and its joints by name */
  function body(model) {
    const pivot = new T.Group(), actor = pack(model), j = {}, rest = []; pivot.add(actor);
    actor.traverse(o => { if (o.isGroup && o.name && o !== actor) { j[o.name] = o; rest.push([o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]); } });
    return { pivot, actor, j, rest, home: Object.fromEntries(rest.map(r => [r[0].name, r[1]])),
      reset() { pivot.position.set(0, 0, 0); pivot.rotation.set(0, 0, 0); pivot.scale.set(1, 1, 1); for (const [o, p, q, s] of rest) { o.position.copy(p); o.quaternion.copy(q); o.scale.copy(s); } },
      /* k above 0 flattens, below 0 stretches */
      squash(k) { pivot.scale.x *= 1 + k * .55; pivot.scale.z *= 1 + k * .55; pivot.scale.y *= 1 - k; },
      /* 1 is open, 0 is shut, more is a surprised stare */
      eyes(k, only) { for (const s of [-1, 1]) if (!only || only === s) { const e = j['eye' + s]; if (k > 1) e.scale.setScalar(k); else e.scale.y *= Math.max(.07, k); } } };
  }

  /* Cartoon extras that all of them share: stars around the head, tears, and sleepy letters */
  let zTex = null; const drawZ = () => { if (zTex) return zTex; const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); x.font = '900 54px system-ui,sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineWidth = 9; x.lineJoin = 'round'; x.strokeStyle = '#2a4a55'; x.fillStyle = '#fffbe8'; x.strokeText('Z', 32, 34); x.fillText('Z', 32, 34); zTex = new T.CanvasTexture(c); zTex.encoding = T.sRGBEncoding; return zTex; };
  function extras(g) {
    const paint = (c, k = 0) => new T.MeshStandardMaterial({ color: new T.Color(c).convertSRGBToLinear(), roughness: .4, emissive: new T.Color(c).convertSRGBToLinear(), emissiveIntensity: k });
    const s = new T.Shape(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5, r = i % 2 ? .07 : .16; s[i ? 'lineTo' : 'moveTo'](Math.sin(a) * r, Math.cos(a) * r); } s.closePath();
    const star = new T.ExtrudeGeometry(s, { depth: .05, bevelEnabled: true, bevelSize: .02, bevelThickness: .02, bevelSegments: 2 }), gold = paint('#ffcf3a', .45), drop = new T.SphereGeometry(.06, 10, 8), wet = paint('#7fd8ff', .25), bub = new T.SphereGeometry(1, 20, 14), film = new T.MeshStandardMaterial({ color: '#6fd0ff', transparent: true, opacity: .72, roughness: .05, depthWrite: false });
    const stars = [...Array(5)].map(() => new T.Mesh(star, gold)), tears = [...Array(8)].map(() => new T.Mesh(drop, wet)), zs = [...Array(3)].map(() => new T.Sprite(new T.SpriteMaterial({ map: drawZ(), transparent: true, depthWrite: false }))), bubble = new T.Mesh(bub, film), list = [...stars, ...tears, ...zs, bubble];
    g.add(...list); const hide = () => { for (const o of list) o.visible = false; }; hide();
    return { hide, free() { for (const o of [star, gold, drop, wet, bub, film]) o.dispose(); zs.forEach(o => o.material.dispose()); },
      stars(t, k, x, y, z, r = .7) { if (k <= .01) return; stars.forEach((o, i) => { const a = t * 5 + i * 1.2566; o.visible = true; o.position.set(x + Math.cos(a) * r, y + Math.sin(a * 2 + i) * .08, z + Math.sin(a) * r); o.rotation.y = -a + 1.57; o.scale.setScalar(k); }); },
      tears(t, x, y, z, w = .3) { tears.forEach((o, i) => { const u = (t * 1.3 + i * .27) % 1, d = i % 2 ? 1 : -1; o.visible = true; o.position.set(x + d * (w + u * .7), Math.max(.05, y + u * 1.1 - u * u * 2.6), z + u * .3); o.scale.setScalar(1.3 - u * .6); }); },
      snore(t, x, y, z) { zs.forEach((o, i) => { const u = (t * .38 + i / 3) % 1; o.visible = true; o.position.set(x + u * .75 + Math.sin(u * 7) * .1, y + u * 1.25, z); o.scale.setScalar(.2 + u * .34); o.material.opacity = Math.min(1, u * 6, (1 - u) * 3); }); },
      bubble(r, x, y, z) { bubble.visible = r > .01; bubble.position.set(x, y, z); bubble.scale.setScalar(Math.max(.01, r)); } };
  }

  function make(id) {
    const c = all[id], g = new T.Group(), bodies = c.build().map(body), fx = extras(g), said = {}; g.name = c.n; for (const b of bodies) g.add(b.pivot);
    let t = 0, act = 'idle', at = 0, on = {}, opts = {}, fired = 0, from = null, wait = null; const h = { g, id, cast: c, bodies, fx, get act() { return act; } };
    const snap = () => bodies.map(b => [b.pivot, ...b.rest.map(r => r[0]).filter(o => o.name != 'main')].map(o => [o, o.position.clone(), o.quaternion.clone(), o.scale.clone()]));
    const q = new T.Quaternion(), v = new T.Vector3();
    h.play = (name, o = {}) => { if (!c.acts[name]) throw Error(c.n + ' has no move called ' + name); from = act == name && c.acts[name].loop ? null : snap(); act = name; at = t; on = c.acts[name]; opts = o; fired = 0; return h; };
    /* How long a move takes, and the moments it lands, in seconds */
    h.time = name => timing(id, name);
    h.say = kind => { const l = c.lines[kind] || []; said[kind] = (said[kind] ?? -1) + 1; return l[said[kind] % l.length] || ''; };
    h.tick = dt => {
      t += dt; let d = opts.d || on.d, u = (t - at) / d;
      const hits = on.hits || []; while (fired < hits.length && u >= hits[fired]) { fired++; opts.hit && opts.hit(fired - 1); }
      if (u >= 1) { if (on.loop && !opts.d) u %= 1; else if (on.stay) u = 1; if ((!on.loop || opts.d) && !opts.done) { opts.done = 1; const o = opts; if (!on.stay) { h.play(on.next || 'idle'); d = on.d; u = 0; } o.end && o.end(); d = opts.d || on.d; if (!on.stay) u = Math.min(1, (t - at) / d); } }
      fx.hide(); for (const b of bodies) b.reset();
      bodies.forEach((b, i) => { b.actor.pose(t + i * .7, on.p ? on.p(u) : 0); on.f && on.f(b, u, t, h, i, opts); });
      if (on.fx) on.fx(fx, u, t, h);
      if (from) { const k = (t - at) / .14; if (k >= 1) from = null; else for (const l of from) for (const [o, p, r, s] of l) { o.position.lerpVectors(p, v.copy(o.position), k); o.quaternion.copy(q.copy(r).slerp(o.quaternion, k)); o.scale.lerpVectors(s, v.copy(o.scale), k); } }
    };
    h.free = () => { g.parent && g.parent.remove(g); fx.free(); for (const b of bodies) b.actor.traverse(o => { if (o.isMesh) { o.geometry.dispose(); Object.values(mats).includes(o.material) || o.material.dispose(); } }); };
    on = c.acts.idle; h.tick(0); return h;
  }
  const timing = (id, name) => { const a = all[id].acts[name]; return { d: a.d, hits: (a.hits || []).map(x => x * a.d) }; };
  const plan = (id, level = 1, seed = 1) => all[id].plan(Math.max(0, Math.min(2, level | 0)), lots(seed), LEN).map(m => ({ ...m, t: Math.round(m.t * 100) / 100 }));
  return { add, make, plan, timing, ease, pulse, LEN, LEVELS, get: id => all[id], list: realm => Object.values(all).filter(c => !realm || c.realm == realm) };
})();
