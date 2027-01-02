/* Carved wood, stone blocks, shining metal, soft shade in the folds, and real roof tiles, leaves and snow on the things that stand in the world.
   Ethan approved the look on 2026-12-31 (tools/studio/version2 on the branch version-2-ideas). Same shapes as before; mushroom caps stay smooth.
     Look.mat(o)     the material. A shape without `aL` is drawn plain, as before. o.skin: bent by bones, o.sail: cloth moves in the wind, o.both: thin leaves, lit the same from both sides
     Look.dress(g, k, slots, o)  gives a shape its look: k is the part of every point. o.unit: how long one unit of the studio is in this shape, o.rich: also tiles and leaves,
                     o.scale: makes those smaller, o.coat: other rules for some parts, o.skip(p): places that stay free.
                     Gives a promise with the shape. The work is done in small steps between two pictures, so the game never stops for it. What is close goes first.
   `aL` holds four numbers for every point: what it is made of (Coat.kind; 9 is a tile or leaf, 10 a roof seen from far), the unit, how dark, and how far the wind moves it. */
const Look = (() => {
  const T = THREE, S = Math.sin, V = (x, y, z) => new T.Vector3(x, y, z), time = { value: 0 }, night = { value: 0 }, HSL = { h: 0, s: 0, l: 0 };

  /* ---------- The material ---------- */
  const PLAIN = /^(Glow|Lamp|Fire|Core|Lava|Bolt|Jelly|Crys|Glass|Water|Pond|Ice|Bubble|Steam|Flame)$/, ROOF = /^(Roof2?|Shingle2?|Dome)$/;
  function mat(o = {}) {
    const m = new T.MeshStandardMaterial({ vertexColors: true, roughness: o.both ? 1 : .66, skinning: !!o.skin, side: o.both ? T.DoubleSide : T.FrontSide });
    m.onBeforeCompile = s => {
      s.uniforms.uN = night; s.uniforms.uT = time;
      s.vertexShader = 'attribute float aG;attribute vec4 aL;varying float vG,vK,vD,vU;varying vec3 vP,vO;uniform float uT;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>
 vG=aG;vK=aL.x;vD=aL.z/255.;float un=max(.05,aL.y/32.);vP=position/un;vO=normal;mat4 mw=modelMatrix;
#ifdef USE_INSTANCING
 mw=modelMatrix*instanceMatrix;
#endif
 vU=un*length(mw[0].xyz);if(aL.w>1.5){vec3 w0=(mw*vec4(position,1.)).xyz;float q=sin(uT*1.9+w0.x*2.1+w0.z*1.7+w0.y)+.5*sin(uT*3.7+w0.x*5.+w0.z*4.);transformed+=vec3(.6,1.,0.)*(q*un*.055*aL.w/255.);}${o.sail ? 'if(abs(aL.x-4.)<.1){float q=position.y*3.2+position.z*2.4;transformed.x+=.030*sin(uT*2.1-q)+.014*sin(uT*4.3+q*1.7);transformed.z+=.010*sin(uT*2.7+position.y*6.);}' : ''}`);
      s.fragmentShader = 'uniform float uN;varying float vG,vK,vD,vU;varying vec3 vP,vO;\n' + Coat.NOISE + s.fragmentShader
        .replace('#include <color_fragment>', `#include <color_fragment>
 float K=floor(vK+.5),H=0.,near0=1.-smoothstep(.014,.05,length(fwidth(vP)));
 if(K>.5&&K<8.5){float tint=.95;if(near0>0.)H=carve(vP,normalize(vO),K,tint);diffuseColor.rgb*=mix(K==2.?.88:K==8.?.80+.26*smoothstep(-.15,.95,normalize(vO).y):.94,tint,near0);}
 if(K==10.){vec3 a=abs(vO);float al=a.x>a.z?vP.z:vP.x,r=vP.y/.085,id=floor(r);vec2 f=vec2(fract(al/.094+.5*mod(id,2.)),fract(r));diffuseColor.rgb*=mix(.92,(.62+.42*smoothstep(0.,.45,f.y))*(.80+.2*smoothstep(0.,.16,min(f.x,1.-f.x))),near0);}
 diffuseColor.rgb*=mix(vec3(1.),vec3(.50,.42,.50),vD);`)
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=K==3.?.34:K==8.?.42:roughness;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=K==3.?.25:0.;')
        .replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>' + (o.both ? '\n normal=normalize(vNormal);' : '')).replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 {vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition);vec2 dH=vec2(dFdx(H),dFdy(H))*.0052*vU*(1.-smoothstep(.008,.032,length(fwidth(vP))));vec3 qa=cross(dy,normal),qb=cross(normal,dx);float det=dot(dx,qa);vec3 g=sign(det)*(dH.x*qa+dH.y*qb);normal=normalize(abs(det)*normal-g);}`)
        .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=vColor*vG*(.15+1.25*uN);')
        .replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );', `if(K>.5){vec3 v0=normalize(vViewPosition);float rim=pow(1.-max(0.,dot(normal,v0)),3.2);outgoingLight+=diffuseColor.rgb*rim*vec3(.55,.62,.75)*(1.-.75*uN)*.7;
 /* metal shows the sky, the sea and the sun */if(K==3.){vec3 r=(vec4(reflect(-v0,normal),0.)*viewMatrix).xyz;vec3 e=r.y>0.?mix(vec3(1.,.93,.80),vec3(.45,.68,.98),min(1.,r.y*1.6)):mix(vec3(1.,.93,.80),vec3(.30,.24,.18),min(1.,-r.y*3.));e+=vec3(3.,2.6,1.9)*pow(max(0.,dot(r,normalize(vec3(-.45,.8,.4)))),40.);outgoingLight+=diffuseColor.rgb*e*.55*(1.-.85*uN)*(1.-.6*vD);}}
gl_FragColor = vec4( outgoingLight, diffuseColor.a );`);
    };
    m.customProgramCacheKey = () => 'look' + (o.sail ? '-sail' : '') + (o.both ? '-both' : ''); return m;
  }

  /* ---------- Work in small steps ---------- */
  const jobs = []; let busy = false, last = 0;
  /* rank: how soon it is needed, a number or a function that gives one. The smallest goes first: what stands close to you before what is far away */
  const run = (gen, rank = 0) => new Promise((ok, no) => { jobs.unshift({ g: gen, ok, no, r: typeof rank == 'function' ? rank : () => rank }); if (!busy) { busy = true; setTimeout(work); } });
  function work() { const t0 = performance.now(); const next = () => { let b = 1e9; now = null; for (const j of jobs) { const r = j.r() - (j.on ? 4 : 0); /* what is half done is finished first */ if (!now || r < b) { now = j; b = r; } } return b; }, end = () => jobs.splice(jobs.indexOf(now), 1); let now = null; const first = next(), /* a fifth of the time, also where pictures are slow, and a bit more for what you can see from close by */ most = first < 50 && (typeof view == 'undefined' || view == 'start') ? 14 : first < 14 ? Math.max(7, Math.min(70, (t0 - last) * .3)) : Math.max(5, Math.min(50, (t0 - last) * .2));
    while (jobs.length && performance.now() - t0 < most) { try { now.on = 1; const q = now.g.next(); if (q.done) { end(); now.ok(q.value); next(); } } catch (e) { end(); now.no(e); next(); } } last = performance.now(); if (jobs.length) setTimeout(work, 8); else busy = false; }

  /* ---------- Small pieces. Root at 0, along +z, top is +y ---------- */
  const lerp = Coat.lerp, solid = (g, f) => { const p = g.attributes.position, c = []; for (let i = 0; i < p.count; i++) c.push(f(p.getX(i), p.getY(i), p.getZ(i))); g.setAttribute('aShade', new T.Float32BufferAttribute(c, 1)); g.setAttribute('aSway', new T.Float32BufferAttribute(c.map(() => 0), 1)); return g; };
  const L3 = [0, .42, 1], blade = (w, y, th) => () => Coat.strip(L3, w, y, th), BIT = {
    leaf: blade(t => .27 * lerp(t, L3, [.3, 1, .03]), t => .10 * S(t * 2.6) - .10 * t * t, .22), round: blade(t => .36 * lerp(t, L3, [.4, 1, .42]), t => .10 * S(t * 2.8), .16), needle: blade(t => .11 * lerp(t, L3, [.7, 1, .02]), t => .12 * t - .16 * t * t, .5), fur: blade(t => .19 * lerp(t, L3, [.8, 1, .02]), t => .16 * S(t * 2.4) - .05 * t, .45),
    /* a roof tile with a round end, thick enough to throw a shadow */
    tile: () => { const v = [], ix = [], c = [], W = [.48, .47, .27]; [-.12, .72, 1].forEach((z, i) => { for (const [x, y] of [[-1, -.04], [0, .115], [1, -.04]]) { v.push(x * W[i], y - (i == 2 ? .02 : 0), z); c.push(.60 + .44 * Math.max(0, z)); } if (i < 2) for (let j = 0; j < 2; j++) { const a = i * 3 + j; ix.push(a, a + 3, a + 1, a + 1, a + 3, a + 4); } }); for (let j = 0; j < 3; j++) { v.push(v[(6 + j) * 3], v[(6 + j) * 3 + 1] - .1, .98); c.push(.5); if (j < 2) ix.push(6 + j, 9 + j, 7 + j, 7 + j, 9 + j, 10 + j); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); g.setAttribute('aShade', new T.Float32BufferAttribute(c, 1)); g.setAttribute('aSway', new T.Float32BufferAttribute(c.map(() => 0), 1)); return g; },
    spike: () => { const g = new T.ConeGeometry(.17, 1, 5, 1, true).rotateX(Math.PI / 2).translate(0, 0, .5), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, p.getY(i) - .16 * p.getZ(i) ** 2); g.computeVertexNormals(); return solid(g, (x, y, z) => .6 + .5 * z); },
    stud: () => solid(new T.SphereGeometry(.5, 6, 3, 0, Math.PI * 2, 0, Math.PI / 2).scale(1, .72, 1), (x, y) => .8 + .4 * y), puff: () => solid(new T.SphereGeometry(.5, 7, 5), (x, y) => .9 + .2 * y),
    grass: () => { const v = [], n = [], c = [], s = [], ix = []; for (let i = 0; i < 5; i++) { const a = i * 2.51, h = .7 + .12 * ((i * 3) % 5), b = .30 + .1 * (i % 3), X = Math.cos(a), Z = S(a), k = v.length / 3; for (const [w, y, o] of [[-.07, 0, 0], [.07, 0, 0], [-.05, h * .55, b * .3], [.05, h * .55, b * .3], [0, h, b]]) { v.push(X * (.05 + o) - Z * w, y, Z * (.05 + o) + X * w); n.push(X * .5, .8, Z * .5); c.push(.62 + .5 * y); s.push(y * y); } ix.push(k, k + 2, k + 1, k + 1, k + 2, k + 3, k + 2, k + 4, k + 3); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); g.setAttribute('aShade', new T.Float32BufferAttribute(c, 1)); g.setAttribute('aSway', new T.Float32BufferAttribute(s, 1)); g.setIndex(ix); return g; } }, bits = {};
  const bit = n => { if (bits[n]) return bits[n]; const g = BIT[n](), a = q => g.attributes[q].array; return bits[n] = { p: a('position'), n: a('normal'), s: a('aShade'), w: a('aSway'), c: g.attributes.position.count, i: g.index.array }; };
  /* Which parts get what. d: distance between two, l: length, w: width, lift: how far it stands off, rows: in straight rows, out: standing on the surface, up: growing upward */
  const COAT = [
    [ROOF, { bit: 'tile', d: .088, l: .125, w: .094, lift: .12, rows: 1 }],
    [/^Pink$/, { bit: 'round', d: .066, l: .125, w: .13, lift: .30 }],
    [/^Moss$/, { bit: 'grass', d: .06, l: .07, w: .11, up: 1 }],
    [/^(Pine2?|Fern2?|Heath)$/, { bit: 'needle', d: .038, l: .16, w: .16, lift: .42 }],
    [/^(Leaf\w*|Tree2?|Olive|BLeaf|Ember2?|Pink2|LeafP2?|Dry2?|Weed2?|Cactus2?)$/, { bit: 'leaf', d: .050, l: .135, w: .135, lift: .42 }],
    [/^(Shell2?|Fan2?)$/, { bit: 'round', d: .066, l: .10, w: .125, lift: .07 }],
    [/^(Coral\d?|Brain|Anem2?|Tube2?)$/, { bit: 'stud', d: .058, l: .036, w: .036, out: 1 }],
    [/^Snow$/, { bit: 'puff', d: .12, l: .10, w: .12, out: 1 }],
    [/^Lav$/, { bit: 'round', d: .03, l: .07, w: .07, lift: .6 }],
    [/^(Thatch|Straw)/, { bit: 'fur', d: .05, l: .18, w: .10, lift: .12 }]];
  function rule(n, own, c) { const o = own && own[n]; if (o === 0) return null; if (o) return o; const q = COAT.find(a => a[0].test(n))?.[1]; /* some yellow and red feathers are named like a tree */ if (q?.bit == 'needle') { c.getHSL(HSL); if (HSL.h < .16 || HSL.h > .5) return null; } return q; }
  /* The rows of a roof follow its height, so they are level all around. at(y) gives the row at a height, and how long a row is on the slope there. turn: the direction of the walls, when the roof has straight sides */
  function rows(tri, P, I, d) {
    let y0 = 1e9, y1 = -1e9, c4 = 0, s4 = 0, sum = 0; const M = 48, A = new Float32Array(M), B = new Float32Array(M), a = V(), b = V(), c = V(), L = []; for (const [t] of tri) { a.fromArray(P, I[t] * 3); b.fromArray(P, I[t + 1] * 3); c.fromArray(P, I[t + 2] * 3); const y = (a.y + b.y + c.y) / 3; b.sub(a).cross(c.sub(a)); const ar = b.length(); if (!ar || b.y / ar < .1) continue; y0 = Math.min(y0, y, P[I[t] * 3 + 1], P[I[t + 1] * 3 + 1], P[I[t + 2] * 3 + 1]); y1 = Math.max(y1, y); const sl = Math.hypot(b.x, b.z) / ar, an = Math.atan2(b.z, b.x) * 4; c4 += ar * sl * Math.cos(an); s4 += ar * sl * S(an); sum += ar * sl; L.push([y, sl, ar]); }
    const w = (y1 - y0) / M || 1; for (const [y, sl, ar] of L) { const i = Math.min(M - 1, (y - y0) / w | 0); A[i] += sl * ar; B[i] += ar; } const sn = i => { let u = 0, v = 0; for (let j = Math.max(0, i - 3); j < Math.min(M, i + 4); j++) { u += A[j]; v += B[j]; } return v ? Math.max(.12, u / v) : .5; }, acc = [1.2] /* the last row hangs over the edge a little */, st = []; for (let i = 0; i < M; i++) { st.push(sn(i)); acc.push(acc[i] - w / st[i] / d); }
    /* round roofs: the middle, and the outside looks away from it */ let x = 0, z = 0, k = 0; const Q = new Set(); for (const [t] of tri) for (let i = 0; i < 3; i++) Q.add(I[t + i]); let lx = 1e9, hx = -1e9, lz = 1e9, hz = -1e9; for (const i of Q) { lx = Math.min(lx, P[i * 3]); hx = Math.max(hx, P[i * 3]); lz = Math.min(lz, P[i * 3 + 2]); hz = Math.max(hz, P[i * 3 + 2]); } x = (lx + hx) / 2; z = (lz + hz) / 2; k = Math.abs(hx - lx - hz + lz) < .22 * (hx - lx);
    return { turn: Math.hypot(c4, s4) > .55 * sum ? Math.atan2(s4, c4) / 4 : null, x: k ? x : null, z: k ? z : null, at: y => { const u = (y - y0) / w, i = Math.max(0, Math.min(M - 1, u | 0)); return [acc[i] + (acc[i + 1] - acc[i]) * (u - i), d]; } };
  }
  /* Every roof that stands on its own has its own rows. Gives them for every triangle */
  function parts(tri, P, I, d) {
    const up = new Map(), key = i => Math.round(P[i * 3] * 400) + ',' + Math.round(P[i * 3 + 1] * 400) + ',' + Math.round(P[i * 3 + 2] * 400), top = k => { while (up.get(k) != k) { up.set(k, up.get(up.get(k))); k = up.get(k); } return k; }, by = new Map(), out = new Map();
    for (const [t] of tri) { const K = [0, 1, 2].map(j => key(I[t + j])); for (const k of K) if (!up.has(k)) up.set(k, k); up.set(top(K[1]), top(K[0])); up.set(top(K[2]), top(K[0])); }
    for (const q of tri) { const k = top(key(I[q[0]])); by.has(k) ? by.get(k).push(q) : by.set(k, [q]); } for (const L of by.values()) { const r = rows(L, P, I, d); for (const [t] of L) out.set(t, r); } return out;
  }
  /* Puts a coat on the parts of a shape */
  function* coat(P, N, I, K, slots, pal, ao, o, out) {
    const r = Coat.rng(o.seed || 11), by = {}, z = o.unit * (o.scale || 1), zb = o.unit, e1 = V(), e2 = V(), e3 = V(), nm = V(), p = V(), down = V(), side = V(), dir = V(), UP = V(0, 1, 0), at = V(), k0 = new T.Color();
    slots.forEach((n, k) => { const q = rule(n, o.coat, pal[k]); if (q) by[k] = { q, tri: [], area: 0 }; }); let n0 = P.length / 3;
    for (let t = 0; t < I.length; t += 3) { if (t % 6144 == 0) yield; const b = by[K[I[t]]]; if (!b) continue; const i = I[t] * 3, j = I[t + 1] * 3, k = I[t + 2] * 3; e1.set(P[j] - P[i], P[j + 1] - P[i + 1], P[j + 2] - P[i + 2]); e2.set(P[k] - P[i], P[k + 1] - P[i + 1], P[k + 2] - P[i + 2]); b.area += e3.crossVectors(e1, e2).length() / 2; b.tri.push([t, b.area]); }
    for (const k in by) {
      const { q, tri, area } = by[k], b = bit(q.bit), most = Math.min(o.most || 1500, (o.tris || 11000) / (b.i.length / 3)), gr = Math.max(1, Math.sqrt(area * (q.out || q.up ? .5 : .62) / most) / (q.d * z)) * Math.max(.5, Math.min(1, Math.sqrt(area / 150) / (q.d * z))), d = q.d * z * gr, l = q.l * z * gr, w = q.w * z * gr, max = Math.min(most * 1.35, Math.ceil(area / (d * d) * 1.5)); if (!tri.length || area < d * d * 2) continue;
      const cell = new Map(), key = (x, y, c) => (Math.floor(x / d) * 73856093) ^ (Math.floor(y / d) * 19349663) ^ (Math.floor(c / d) * 83492791), near = m => { for (let a = -1; a < 2; a++) for (let e = -1; e < 2; e++) for (let c = -1; c < 2; c++) { const L = cell.get(key(p.x + a * d, p.y + e * d, p.z + c * d)); if (L) for (const s of L) if (s[0].distanceToSquared(p) < m * m && s[1].dot(nm) > .2) return true; } return false; }; let have = 0;
      const lines = q.rows && parts(tri, P, I, d * .80); for (let a = 0; a < max * 14 && have < max; a++) {
        if (a % 256 == 0) yield; const u0 = r() * area; let lo = 0, hi = tri.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (tri[m][1] < u0) lo = m + 1; else hi = m; } const t = tri[lo][0]; let u = r(), v = r(); if (u + v > 1) { u = 1 - u; v = 1 - v; } const s = 1 - u - v, i = I[t] * 3, j = I[t + 1] * 3, h = I[t + 2] * 3, on = (A, c) => A[i + c] * s + A[j + c] * u + A[h + c] * v;
        p.set(on(P, 0), on(P, 1), on(P, 2)); nm.set(on(N, 0), on(N, 1), on(N, 2)).normalize(); if (q.rows) { /* tiles lie flat on their piece of roof */ e1.set(P[j] - P[i], P[j + 1] - P[i + 1], P[j + 2] - P[i + 2]); e2.set(P[h] - P[i], P[h + 1] - P[i + 1], P[h + 2] - P[i + 2]); e3.crossVectors(e1, e2).normalize(); if (e3.dot(nm) < 0) e3.negate(); nm.copy(e3); } if (q.rows && nm.y < (q.min || .16) || q.up && nm.y < .35 || !q.out && !q.rows && nm.y < -.45 || o.skip && o.skip(p)) continue;
        down.set(0, -1, 0).addScaledVector(nm, nm.y); if (down.length() < .12) down.set(p.x, 0, p.z).addScaledVector(nm, -nm.dot(e1.set(p.x, 0, p.z))); if (down.lengthSq() < 1e-6) down.set(0, 0, 1); down.normalize(); side.crossVectors(nm, down).normalize();
        if (q.rows) { /* straight rows: move to the nearest place of the pattern on this slope */ const line = lines.get(t), h = Math.hypot(down.x, down.z) || 1, rx = p.x - line.x, rz = p.z - line.z, an = line.turn == null && line.x != null ? Math.atan2(rz, rx) : Math.atan2(down.z, down.x), a4 = line.turn == null ? an : line.turn + Math.round((an - line.turn) / (Math.PI / 2)) * Math.PI / 2; if (Math.abs(a4 - an) > .5) continue; down.set(Math.cos(a4) * h, down.y, Math.sin(a4) * h); side.set(-Math.sin(a4), 0, Math.cos(a4)); nm.crossVectors(down, side); if (nm.y < 0) nm.negate();
          const [s0, step] = line.at(p.y), ro = Math.round(s0); if (ro > 0) continue; const half = .5 * (ro & 1); e1.copy(p); p.addScaledVector(down, (ro - s0) * step); if (line.turn != null) { const sc = p.dot(side) / d; p.addScaledVector(side, (Math.round(sc - half) + half - sc) * d); } else if (line.x != null) { const R0 = Math.hypot(p.x - line.x, p.z - line.z), m = Math.max(5, Math.round(Math.PI * 2 * R0 / d)), sc = an / Math.PI / 2 * m; p.addScaledVector(side, (Math.round(sc - half) + half - sc) * Math.PI * 2 * R0 / m); } if (p.distanceTo(e1) > d * .6) continue; }
        if (near(q.rows ? d * .55 : d)) continue; const kk = key(p.x, p.y, p.z), kept = [p.clone(), nm.clone()]; cell.has(kk) ? cell.get(kk).push(kept) : cell.set(kk, [kept]);
        const f = 1 + (r() - .5) * (q.rows ? .08 : .5), sh = (.42 + .62 * ao.at(p.x, p.y, p.z, nm.x, nm.y, nm.z)) * (.86 + .28 * r()), am = q.rows ? .75 : 1; at.copy(p).addScaledVector(nm, -.012 * z); let up = nm;
        if (q.up) { dir.set(r() - .5, 0, r() - .5); up = UP; } else if (q.out) dir.copy(side); else dir.copy(down).addScaledVector(nm, (q.lift || .2) * (q.rows ? 1 : .5 + r())).addScaledVector(side, q.rows ? 0 : (r() - .5) * .7);
        k0.copy(pal[k]).getHSL(HSL); k0.setHSL((HSL.h + (r() - .5) * .035 * am + 1) % 1, Math.min(1, HSL.s * (1.02 + .16 * r())), Math.min(.95, HSL.l * (1 + (r() - .42) * .42 * am))).multiplyScalar(sh);
        const first = n0, c0 = i / 3; Coat.piece(b, at, dir, up, l * f, w * f, q.up ? l * f : w * f, (c, x, y, e, a, g, m, sd) => { out.P.push(x, y, e); out.N.push(a * 127, g * 127, m * 127); out.C.push(k0.r * sd, k0.g * sd, k0.b * sd); out.L.push(9, zb * 32, 0, q.rows || q.out ? 0 : b.w[c] * 255); out.V.push(c0); }); for (const c of b.i) out.I.push(c + first); n0 += b.c; have++;
      }
    }
  }
  /* Mushroom caps are made of flat pieces: turn them into one round surface, but keep the edge at the rim */
  function round(P, N, I, K, slots, z) {
    const cap = slots.map(s => Coat.kind(s) == 8), q0 = 500 / z; if (!cap.includes(true)) return; const at = new Map(), k = i => K[i] + '|' + Math.round(P[i * 3] * q0) + '|' + Math.round(P[i * 3 + 1] * q0) + '|' + Math.round(P[i * 3 + 2] * q0), a = V(), b = V(), c = V();
    for (let t = 0; t < I.length; t += 3) { if (!cap[K[I[t]]]) continue; const T3 = [I[t], I[t + 1], I[t + 2]]; a.fromArray(P, T3[0] * 3); b.fromArray(P, T3[1] * 3).sub(a); c.fromArray(P, T3[2] * 3).sub(a); const f = b.clone().cross(c); for (const q of T3) { const e = k(q); at.has(e) ? at.get(e).push(f) : at.set(e, [f]); } }
    for (let i = 0; i < K.length; i++) { const L = cap[K[i]] && at.get(k(i)); if (!L) continue; a.fromArray(N, i * 3).normalize(); b.set(0, 0, 0); for (const f of L) if (f.dot(a) > .35 * f.length()) b.add(f); if (b.lengthSq() > 1e-12) { b.normalize().multiplyScalar(127); N[i * 3] = b.x; N[i * 3 + 1] = b.y; N[i * 3 + 2] = b.z; } }
  }
  function* dressing(g, K, slots, o) {
    const P = g.attributes.position.array, n = P.length / 3, n0 = g.attributes.normal, N = n0.array instanceof Int8Array ? Int8Array.from(n0.array) : Int8Array.from(n0.array, v => v * 127), C = g.attributes.color.array, G = g.attributes.aG?.array, I = g.index.array, z = o.unit || 1, Q = new Uint8Array(n * 4), pal = [], first = {};
    for (let i = 0; i < n; i++) if (first[K[i]] === undefined) first[K[i]] = i; slots.forEach((s, k) => { const i = first[k] ?? 0; pal.push(new T.Color(C[i * 3], C[i * 3 + 1], C[i * 3 + 2])); });
    /* a little deeper colors */ pal.forEach((c, k) => { if (PLAIN.test(slots[k])) return; c.getHSL(HSL); c.setHSL(HSL.h, Math.min(1, HSL.s * 1.12), HSL.l * .94); }); for (let i = 0; i < n; i++) pal[K[i]].toArray(C, i * 3);
    const what = slots.map(s => PLAIN.test(s) ? 9 : ROOF.test(s) && !o.rich && !(o.coat && o.coat[s] === 0) ? 10 : Coat.kind(s)); for (let i = 0; i < n; i++) { Q[i * 4] = what[K[i]]; Q[i * 4 + 1] = z * 32; }
    round(P, N, I, K, slots, z); g.setAttribute('normal', new T.BufferAttribute(N, 3, true)); const aL = new T.BufferAttribute(Q, 4); g.setAttribute('aL', aL); yield;
    const ao = yield* Coat.shades(P, N, I, o.rich ? 46 : 26); for (let i = 0; i < n; i++) if (!(G && G[i])) Q[i * 4 + 2] = 255 - ao.out[i]; aL.needsUpdate = true; if (!o.rich) return g;
    const out = { P: [], N: [], C: [], L: [], I: [], V: [] /* the point it hangs on */ }; yield* coat(P, N, I, K, slots, pal, ao, { ...o, unit: z }, out); if (!out.I.length) return g; yield;
    const all = n + out.P.length / 3, join = (A, B, Kind, s, norm) => { const q = new Kind(all * s); q.set(A); q.set(B, A.length); return new T.BufferAttribute(q, s, norm); }, h = new T.BufferGeometry(); h.setAttribute('position', join(P, out.P, Float32Array, 3)); h.setAttribute('normal', join(N, out.N, Int8Array, 3, true)); yield; h.setAttribute('color', join(C, out.C, Float32Array, 3)); if (G) h.setAttribute('aG', join(G, [], Uint8Array, 1, true)); h.setAttribute('aL', join(Q, out.L, Uint8Array, 4));
    for (const a of ['skinIndex', 'skinWeight']) { const A = g.attributes[a]; if (!A) continue; const q = new Uint8Array(all * 4); q.set(A.array); out.V.forEach((v, i) => { for (let c = 0; c < 4; c++) q[(n + i) * 4 + c] = A.array[v * 4 + c]; }); h.setAttribute(a, new T.BufferAttribute(q, 4, a == 'skinWeight')); }
    const J = new (all > 65535 ? Uint32Array : Uint16Array)(I.length + out.I.length); J.set(I); J.set(out.I, I.length); h.setIndex(new T.BufferAttribute(J, 1)); h.userData = { k: K, tris: I.length }; return h;
  }
  /* Several shapes with a look in one */
  function join(L) {
    let n = 0, t = 0; for (const g of L) { n += g.attributes.position.count; t += g.index.count; } const out = new T.BufferGeometry(), I = new (n > 65535 ? Uint32Array : Uint16Array)(t); for (const [a, s, Kind, norm] of [['position', 3, Float32Array], ['normal', 3, Int8Array, true], ['color', 3, Float32Array], ['aG', 1, Uint8Array, true], ['aL', 4, Uint8Array]]) { const q = new Kind(n * s); let o = 0; for (const g of L) { const A = g.attributes[a]; if (A) { if (Kind == Int8Array && !(A.array instanceof Int8Array)) for (let i = 0; i < A.array.length; i++) q[o + i] = A.array[i] * 127; else if (a == 'aG' && !(A.array instanceof Uint8Array)) for (let i = 0; i < A.array.length; i++) q[o + i] = A.array[i] * 255; else q.set(A.array, o); } o += g.attributes.position.count * s; } out.setAttribute(a, new T.BufferAttribute(q, s, !!norm)); }
    let a = 0, b = 0; for (const g of L) { const J = g.index.array; for (let i = 0; i < J.length; i++) I[a + i] = J[i] + b; a += J.length; b += g.attributes.position.count; } out.setIndex(new T.BufferAttribute(I, 1)); return out;
  }
  /* A plain shape of three.js as a piece for join. kind: what it is made of, shine: how much it shines at night */
  function piece(g, color, kind, shine = 0) { const n = g.attributes.position.count, c = Kit.col(color), C = new Float32Array(n * 3), L = new Uint8Array(n * 4), G = new Uint8Array(n).fill(shine * 255); for (let i = 0; i < n; i++) { c.toArray(C, i * 3); L[i * 4] = kind; L[i * 4 + 1] = 32; } g.setAttribute('color', new T.BufferAttribute(C, 3)); g.setAttribute('aL', new T.BufferAttribute(L, 4)); g.setAttribute('aG', new T.BufferAttribute(G, 1, true)); if (!g.index) g.setIndex([...Array(n).keys()]); return g; }
  /* The same shape in shining gold. Dark eyes stay dark */
  function gold(g) { const q = g.clone(), A = g.attributes.color.array, C = new Float32Array(A.length), n = A.length / 3, L = new Uint8Array(n * 4); for (let i = 0; i < n; i++) { const l = Math.min(1, (.3 * A[i * 3] + .59 * A[i * 3 + 1] + .11 * A[i * 3 + 2]) * 1.3), k = l < .02 ? .04 : .40 + .48 * Math.sqrt(l); C[i * 3] = k; C[i * 3 + 1] = .46 * k; C[i * 3 + 2] = .03 * k + .02 * l * l; L[i * 4] = 3; L[i * 4 + 1] = 32; } q.setAttribute('color', new T.BufferAttribute(C, 3)); q.setAttribute('aL', new T.BufferAttribute(L, 4)); return q; }
  const dress = (g, k, slots, o = {}) => run(dressing(g, k, slots, o), o.rank ?? (o.rich ? 0 : 30));
  return { mat, dress, bit, run, join, piece, gold, time, night };
})();
