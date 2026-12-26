/* Shapes the realm plants are made of. Needs three.js r128, the version the game uses.
   A plant is a function (k, F): k is the kit below, F is true when the plant is fully grown and false when it is half grown. */
const T = THREE, TAU = Math.PI * 2, S = Math.sin, C = Math.cos;
const V = (x, y, z) => new T.Vector3(x, y, z), vec = p => p.isVector3 ? p.clone() : V(...p);
const seeded = s => () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const UP = V(0, 1, 0);

/* Shared materials. Colors sit in the shapes themselves. glow.value goes up at night. */
const glow = { value: .25 }, hue = { value: 0 };
const MAT = (() => {
  const m = o => new T.MeshStandardMaterial(Object.assign({ vertexColors: true, side: T.DoubleSide, roughness: .68 }, o));
  const lit = m({ roughness: .5 }); lit.onBeforeCompile = s => { s.uniforms.uGlow = glow; s.fragmentShader = 'uniform float uGlow;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance += vColor * uGlow;'); };
  /* Colors that keep changing: the shape holds a place in the rainbow, hue.value moves it along */
  const rain = m({ roughness: .4 }); rain.onBeforeCompile = s => { s.uniforms.uHue = hue; s.fragmentShader = 'uniform float uHue;\n' + s.fragmentShader.replace('#include <color_fragment>', 'vec3 w=.5+.5*cos(6.2832*(vColor.r+uHue+vec3(0.,.67,.33)));diffuseColor.rgb=mix(w*w,vec3(1.),.06);'); };
  return { n: m({}), s: m({ roughness: .3 }), m: m({ metalness: .55, roughness: .28 }), x: m({ roughness: .08, metalness: .25 }), g: lit, t: m({ transparent: true, opacity: .45, roughness: .15, depthWrite: false }), h: rain };
})();
const haloTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, 'rgba(255,255,255,.9)'); g.addColorStop(.35, 'rgba(255,255,255,.3)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new T.CanvasTexture(c); })();

/* A closed tube through points. side: how wide, flat: how thick (both 0..1 along the length) */
function sweep(P, wide, thick, sideOf, cup, ring) {
  const pos = [], idx = [], t = [], n = P.length;
  for (let i = 0; i < n; i++) {
    const a = P[Math.max(0, i - 1)], b = P[Math.min(n - 1, i + 1)], tan = b.clone().sub(a).normalize(), side = sideOf(i, tan), nor = side.clone().cross(tan).normalize(), u = i / (n - 1), w = wide(u), h = thick(u);
    for (let j = 0; j < ring; j++) { const q = j / ring * TAU, c = C(q), s = S(q), up = s * h + (cup || 0) * w * c * c; pos.push(P[i].x + side.x * c * w + nor.x * up, P[i].y + side.y * c * w + nor.y * up, P[i].z + side.z * c * w + nor.z * up); t.push(u); }
  }
  for (let i = 0; i < n - 1; i++) for (let j = 0; j < ring; j++) { const a = i * ring + j, b = i * ring + (j + 1) % ring; idx.push(a, a + ring, b, b, a + ring, b + ring); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); g.userData.t = t; return g;
}
const WIDE = { leaf: u => Math.pow(S(Math.PI * Math.pow(u * .97 + .015, .8)), .8), petal: u => .12 + .88 * Math.pow(Math.max(0, S(Math.PI * Math.pow(u * .96, 1.5))), .7), strap: u => u > .97 ? .1 : (.7 + .3 * S(Math.PI * u)) * Math.pow(1 - Math.pow(u, 4), .7), spike: u => Math.max(.02, 1 - u), paddle: u => .25 + .75 * Math.pow(Math.max(0, S(Math.PI * Math.min(1, .08 + u * .9))), .5) };

function makeKit(seed) {
  const rnd = seeded(seed), anims = [], halos = [], root = new T.Group();
  let node = { g: root, b: {} }, M = new T.Matrix4(); const nodes = [node];
  const col = new T.Color(), cA = new T.Color(), cB = new T.Color();
  function add(geo, c, o = {}) {
    const g = geo.index ? geo : geo, p = g.attributes.position, n = p.count, rgb = new Float32Array(n * 3); let t = g.userData.t; g.computeBoundingBox(); const y0 = g.boundingBox.min.y, y1 = g.boundingBox.max.y - y0 || 1;
    cA.set(c).convertSRGBToLinear(); if (o.c2) cB.set(o.c2).convertSRGBToLinear(); else cB.copy(cA), o.m == 'g' || cA.multiplyScalar(.72);
    for (let i = 0; i < n; i++) { const u = t ? t[i] : (p.getY(i) - y0) / y1; col.copy(cA).lerp(cB, u); rgb[i * 3] = col.r; rgb[i * 3 + 1] = col.g; rgb[i * 3 + 2] = col.b; }
    g.setAttribute('color', new T.BufferAttribute(rgb, 3)); g.applyMatrix4(M); (node.b[o.m || 'n'] = node.b[o.m || 'n'] || []).push(g);
  }
  const k = {
    rnd, anims, root, C, S, TAU, V,
    r: (a, b) => a + (b - a) * rnd(),
    ball(c, p, r, o = {}) { const g = new T.SphereGeometry(1, o.seg || 14, (o.seg || 14) * .7 | 0), R = r.length ? r : [r, r, r]; if (o.lump) { const q = g.attributes.position, s = o.freq || 3; for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i), z = q.getZ(i), f = 1 + o.lump * (S(x * s + seed) + S(y * s * 1.3 + 2) + S(z * s * 1.1 + 4)) / 3; q.setXYZ(i, x * f, y * f, z * f); } g.computeVertexNormals(); } g.scale(...R); if (o.rot) g.applyMatrix4(new T.Matrix4().makeRotationFromEuler(new T.Euler(...o.rot))); g.translate(...(p.isVector3 ? p.toArray() : p)); add(g, c, o); },
    rock(c, p, r, o = {}) { const g = new T.IcosahedronGeometry(1, 1), q = g.attributes.position; for (let i = 0; i < q.count; i++) { const x = q.getX(i), y = q.getY(i), z = q.getZ(i), f = 1 + .22 * S(x * 5 + seed + r * 9) * C(z * 4 + y * 3); q.setXYZ(i, x * f * r, y * f * r * (o.flat || .75), z * f * r); } g.computeVertexNormals(); g.translate(...p); add(g, c, o); },
    turn(c, prof, p = [0, 0, 0], o = {}) { const cv = o.hard ? null : new T.CatmullRomCurve3(prof.map(q => V(q[1], q[0], 0))), pts = cv ? cv.getPoints(prof.length * 4) : prof.map(q => V(q[1], q[0], 0)), g = new T.LatheGeometry(pts.map(q => new T.Vector2(Math.max(0, q.x), q.y)), o.seg || 22); if (o.rib) { const q = g.attributes.position; for (let i = 0; i < q.count; i++) { const x = q.getX(i), z = q.getZ(i), f = 1 + (o.depth || .1) * C(Math.atan2(z, x) * o.rib); q.setX(i, x * f); q.setZ(i, z * f); } g.computeVertexNormals(); } g.translate(...(p.isVector3 ? p.toArray() : p)); add(g, c, o); },
    tube(c, pts, r0, r1, o = {}) { const cv = new T.CatmullRomCurve3(pts.map(vec)), n = o.n || pts.length * 4, P = cv.getPoints(n); let ref = V(1, 0, .13).normalize(); const w = typeof r0 == 'function' ? r0 : u => r0 + (r1 - r0) * u; add(sweep(P, w, w, (i, tan) => { const s = ref.clone().addScaledVector(tan, -ref.dot(tan)); if (s.lengthSq() < .001) s.set(0, 0, 1); s.normalize(); ref = s; return s.clone(); }, 0, o.ring || 8), c, o); return cv; },
    /* A chunky leaf or petal. a: way it points, up: first slope, bend: change of slope along it */
    leaf(c, p, a, o = {}) { const l = o.l || .4, w = o.w || .08, n = o.n || 7, P = [vec(p)], d = V(C(a), 0, S(a)); for (let i = 0; i < n; i++) { const e = (o.up == null ? .7 : o.up) + (o.bend || 0) * i / n; P.push(P[i].clone().addScaledVector(d, C(e) * l / n).addScaledVector(UP, S(e) * l / n)); } const f = WIDE[o.shape || 'leaf'], th = o.th || Math.min(.022, w * .22), roll = o.roll || 0, h = V(-S(a), 0, C(a)); add(sweep(P, u => w * f(u), u => th * (1 - .75 * u), (i, tan) => h.clone().applyAxisAngle(tan, roll), o.cup || 0, 6), c, o); return P[n]; },
    at(p, dir, s, fn) { const old = M; M = old.clone().multiply(new T.Matrix4().compose(vec(p), new T.Quaternion().setFromUnitVectors(UP, vec(dir).normalize()), V(s, s, s))); fn(k); M = old; },
    spin(p, a, fn) { const old = M; M = old.clone().multiply(new T.Matrix4().makeRotationY(a).setPosition(...(p.isVector3 ? p.toArray() : p))); fn(k); M = old; },
    /* A part that moves by itself. move(group, time, night) */
    part(p, fn, move, dir) { const oN = node, oM = M, g = new T.Group(), m = oM.clone().multiply(new T.Matrix4().compose(vec(p), new T.Quaternion().setFromUnitVectors(UP, vec(dir || [0, 1, 0]).normalize()), V(1, 1, 1))), inner = new T.Group(); m.decompose(g.position, g.quaternion, g.scale); g.add(inner); oN.g.add(g); node = { g: inner, b: {} }; nodes.push(node); M = new T.Matrix4(); fn(k); node = oN; M = oM; if (move) anims.push((t, night) => move(inner, t, night)); return inner; },
    flower(p, dir, o) { k.at(p, dir, 1, () => { const L = o.rows || 1; for (let j = 0; j < L; j++) for (let i = 0; i < o.n; i++) k.leaf(o.c, [0, j * .004, 0], (i + j * .5) / o.n * TAU, { l: o.l * (1 - j * .16), w: o.w, up: (o.up == null ? .35 : o.up) + j * (o.step || .32), bend: o.bend == null ? -.4 : o.bend, shape: o.shape || 'petal', cup: o.cup, c2: o.c2, m: o.m, n: o.seg || 5, th: o.th }); if (o.ctr) k.ball(o.ctr, [0, o.cy || .01, 0], o.cr || o.l * .2, { seg: 8, m: o.cm }); }); },
    /* A round mass of leaves */
    clump(c, p, r, n, o = {}) { const q = vec(p), sq = o.sq || .85; k.ball(o.in || c, p, [r * .86, r * .86 * sq, r * .86], { lump: .16, seg: 12, c2: o.in ? c : undefined }); for (let i = 0; i < n; i++) { const y = 1 - (i + .5) / n * 1.7, s = Math.sqrt(Math.max(0, 1 - y * y)), a = i * 2.39996 + seed; k.leaf(o.c3 && i % 3 == 0 ? o.c3 : c, [q.x + C(a) * s * r * .78, q.y + y * r * .78 * sq, q.z + S(a) * s * r * .78], a, { l: r * (o.l || .5), w: r * (o.w || .15), up: y * 1.1 + .25, bend: -.9, c2: o.c2, n: 4, m: o.m }); } },
    /* A point on the outside of such a mass */
    on(p, r, i, n, sq = .85, low = 1.5) { const y = 1 - (i + .5) / n * low, s = Math.sqrt(Math.max(0, 1 - y * y)), a = i * 2.39996 + 1, d = V(C(a) * s, y, S(a) * s); return { p: V(p[0] + d.x * r, p[1] + d.y * r * sq, p[2] + d.z * r), d }; },
    /* A mushroom hat */
    cap(c, p, r, h, o = {}) { k.at(p, o.dir || [0, 1, 0], 1, () => { k.turn(c, [[0, r * .9], [-h * .06, r], [h * .12, r * .99], [h * .5, r * .78], [h * .85, r * .4], [h, 0]], [0, 0, 0], { m: o.m, c2: o.c2 }); k.turn(o.under || '#f3e3c8', [[h * .12, r * .1], [0, r * .5], [-h * .02, r * .93]], [0, 0, 0], { m: o.m && o.um !== 0 ? o.m : 'n', rib: 18, depth: .03, seg: 54 }); const n = o.spots || 0; for (let i = 0; i < n; i++) { const u = i ? .25 + .6 * ((i * .618) % 1) : .02, a = i * 2.4, R = r * u, E = [[0, 1], [.4, .85], [.78, .5], [.99, .12]], j = u < .4 ? 0 : u < .78 ? 1 : 2, f = (u - E[j][0]) / (E[j + 1][0] - E[j][0]), y = h * (E[j][1] + (E[j + 1][1] - E[j][1]) * f + .04 * S(Math.PI * f)), sl = (E[j][1] - E[j + 1][1]) * h / ((E[j + 1][0] - E[j][0]) * r) * (j ? 1 : .4 + f * .6); k.at([C(a) * R, y, S(a) * R], [C(a) * sl * (i ? 1 : 0), 1, S(a) * sl * (i ? 1 : 0)], 1, () => k.ball(o.sc || '#fff6e4', [0, 0, 0], [r * (.09 + .05 * (i % 3)), r * .035, r * (.09 + .05 * (i % 3))], { seg: 10, m: o.sm })); } }); },
    halo(c, p, s) { const m = new T.SpriteMaterial({ map: haloTex, color: c, blending: T.AdditiveBlending, transparent: true, depthWrite: false, opacity: 0 }), q = new T.Sprite(m); q.position.copy(vec(p).applyMatrix4(M)); q.scale.set(s, s, 1); node.g.add(q); halos.push(q); },
    /* Small things that rise or fall in a loop: smoke, bubbles, ash, sparks */
    drift(c, o) { const g = new T.SphereGeometry(1, 8, 6), m = o.shine ? new T.MeshStandardMaterial({ color: c, transparent: true, opacity: o.op || .5, roughness: .05, metalness: .1, emissive: c, emissiveIntensity: .15, depthWrite: false }) : new T.MeshBasicMaterial({ color: c, transparent: true, opacity: o.op || .5, depthWrite: false }), base = vec(o.p).applyMatrix4(M), L = []; for (let i = 0; i < o.n; i++) { const q = new T.Mesh(g, m); q.userData.free = 1; node.g.add(q); L.push([q, rnd(), rnd() * TAU, .5 + rnd() * .5]); } anims.push(t => { for (const [q, f, a, z] of L) { const u = (t * (o.sp || .2) + f) % 1; q.position.set(base.x + C(a + u * 2) * (o.r || .1) * (o.fall ? 1 : .3 + u), base.y + (o.fall ? -1 : 1) * u * o.h, base.z + S(a + u * 2) * (o.r || .1) * (o.fall ? 1 : .3 + u)); q.scale.setScalar(o.s * z * (o.grow ? .4 + u * 1.4 : 1) * Math.min(1, u * 6, (1 - u) * 4)); } }); },
    done() {
      for (const nd of nodes) for (const key in nd.b) {
        const L = nd.b[key]; let nv = 0, ni = 0; for (const g of L) { nv += g.attributes.position.count; ni += g.index ? g.index.count : g.attributes.position.count; }
        const p = new Float32Array(nv * 3), n = new Float32Array(nv * 3), c = new Float32Array(nv * 3), ix = new Uint32Array(ni); let a = 0, b = 0;
        for (const g of L) { const q = g.attributes, m = q.position.count; p.set(q.position.array, a * 3); n.set(q.normal.array, a * 3); c.set(q.color.array, a * 3); if (g.index) for (let i = 0; i < g.index.count; i++) ix[b++] = g.index.array[i] + a; else for (let i = 0; i < m; i++) ix[b++] = i + a; a += m; }
        const G = new T.BufferGeometry(); G.setAttribute('position', new T.BufferAttribute(p, 3)); G.setAttribute('normal', new T.BufferAttribute(n, 3)); G.setAttribute('color', new T.BufferAttribute(c, 3)); G.setIndex(new T.BufferAttribute(ix, 1));
        const me = new T.Mesh(G, MAT[key]); me.castShadow = key != 't'; me.receiveShadow = key == 'n'; nd.g.add(me);
      }
      anims.push((t, night) => { for (const h of halos) h.material.opacity = night * .55; }); return { group: root, anims };
    }
  };
  return k;
}
