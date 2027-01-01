/* The detail on characters: hair, fur, feathers and leaves made of many small pieces, soft shade in the folds, and cloth, wood and metal you can see.
   Ethan approved the look on 2026-12-31 (tools/studio/version2 on the branch version-2-ideas). Everything becomes part of the one shape of a character, so it is still drawn in one go and bends with the same bones.
     Coat.grow(o, rich)   puts the pieces on a shape: o has X points, M directions (-127 to 127), Z the number of the part, B and W bones, I corners, names of the parts. Gives lists to add to it
     Coat.shade(P, N, I)  how dark every point is
     Coat.skin(mat)       gives a material the look of cloth, wood, stone and metal. Points need `aK`, see Coat.kind(name) */
const Coat = (() => {
  const T = THREE, S = Math.sin, V = (x, y, z) => new T.Vector3(x, y, z), rng = s => () => (s = s * 16807 % 2147483647) / 2147483647;
  const KIND = [[/^Cap(\d|[A-Z]\d?)?$/, 8], [/^(Gold|Brass|Iron2?|Bronze|Rail)$/, 3], [/^(Wood|Trim|Plank|Hull|Deck|Mast|Twig|Bark|Mast|Birch|Stump|Cut|Trunk)/, 1], [/^(Stone2?|Marble2?|Brick2?)$/, 2], [/^(Rock2?|Coal|Sand|Clay2?|Crys)$/, 5], [/^(Cloth2?|Sail2?|Flag|Rug\d?|Emblem|Rope|Canvas)$/, 4], [/^(Wall2?|Bone|White)$/, 7]];
  const kind = n => (KIND.find(k => k[0].test(n)) || [0, 6])[1];
  const NOISE = `float hh(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float nn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hh(i),hh(i+vec3(1,0,0)),f.x),mix(hh(i+vec3(0,1,0)),hh(i+vec3(1,1,0)),f.x),f.y),mix(mix(hh(i+vec3(0,0,1)),hh(i+vec3(1,0,1)),f.x),mix(hh(i+vec3(0,1,1)),hh(i+vec3(1,1,1)),f.x),f.y),f.z);}
float brick(vec2 u,out float id){u/=vec2(.17,.088);float r=floor(u.y);u.x+=.5*mod(r,2.)+.22*hh(vec3(r,3.,1.));vec2 c=floor(u),f=fract(u);id=hh(vec3(c,7.));vec2 e=min(f,1.-f)*vec2(.17,.088);return smoothstep(.001,.013,min(e.x,e.y));}
/* The height of the carving at a place, and a tint */
float carve(vec3 p,vec3 n,float k,out float tint){tint=1.;vec3 a=abs(n);vec2 u=a.y>.75?p.xz:(a.x>a.z?p.zy:p.xy);
 if(k<1.5&&k>.5){float w=.105,s=u.x/w,id=hh(vec3(floor(s),5.,2.)),f=fract(s);float g=nn(vec3(u.x*46.,u.y*4.+id*9.,id*7.));tint=.80+.26*id+.16*g;return smoothstep(0.,.10,min(f,1.-f))*.9+g*.45;}
 if(k<2.5&&k>1.5){float id,b=brick(u,id);tint=(.84+.26*id)*mix(.62,1.,b);return b*1.1+.35*nn(p*34.);}
 if(k<3.5&&k>2.5){float g=nn(p*42.);tint=.94+.1*g;return g*.35;}
 if(k<4.5&&k>3.5){tint=.93+.09*nn(p*9.);return .05*(sin(u.x*150.)*sin(u.y*150.))+.5*nn(p*5.);}
 if(k<5.5&&k>4.5){float g=nn(p*vec3(7.,13.,7.)),q=nn(p*27.);g=floor(g*5.)/5.*.6+g*.4;tint=.78+.34*g+.08*q;return g*1.6+q*.5;}
 if(k>7.5){/* smooth and a little shiny, lighter on the crown, darker at the rim, a few soft dimples */float g=nn(p*2.6),q=nn(p*9.);tint=(.80+.26*smoothstep(-.15,.95,n.y))*(.93+.12*g+.03*q);return g*.5+q*.14;}
 if(k>6.5){float g=nn(p*8.);tint=.94+.1*g;return smoothstep(.45,.6,g)*.35+.15*nn(p*50.);}
 float g=nn(p*6.);tint=.92+.14*g;return g*.25;}
`;
  function skin(m) {
    m.onBeforeCompile = s => {
      s.vertexShader = 'attribute float aK;varying float vK;varying vec3 vP,vO;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vK=aK;vP=position;vO=normal;');
      s.fragmentShader = 'varying float vK;varying vec3 vP,vO;\n' + NOISE + s.fragmentShader
        .replace('#include <color_fragment>', '#include <color_fragment>\n float tint,K=floor(vK+.5),H=K>8.5?0.:carve(vP,normalize(vO),K,tint);if(K>8.5)tint=1.;diffuseColor.rgb*=mix(1.,tint,.55);')
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=K==3.?.34:roughness;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor=K==3.?.22:0.;')
        .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n {vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition);float fade=1.-smoothstep(.004,.02,length(fwidth(vP)));vec2 dH=vec2(dFdx(H),dFdy(H))*.0029*fade;vec3 qa=cross(dy,normal),qb=cross(normal,dx);float det=dot(dx,qa);vec3 g=sign(det)*(dH.x*qa+dH.y*qb);normal=normalize(abs(det)*normal-g);}`)
        .replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );', '{float rim=pow(1.-max(0.,dot(normal,normalize(vViewPosition))),3.2);outgoingLight+=diffuseColor.rgb*rim*vec3(.55,.62,.75)*reflectedLight.indirectDiffuse.g*1.1;}\ngl_FragColor = vec4( outgoingLight, diffuseColor.a );');
    };
    m.customProgramCacheKey = () => 'coat'; return m;
  }

  /* Soft shade in the folds: the shape as small cubes, blurred. `shades` does it in steps (js/island/look.js), `shade` at once. cells: how fine */
  const shade = (P, N, I) => { const g = shades(P, N, I); let q; while (!(q = g.next()).done); return q.value; };
  function* shades(P, N, I, cells = 46) {
    const n = P.length / 3, lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < n * 3; i++) { lo[i % 3] = Math.min(lo[i % 3], P[i]); hi[i % 3] = Math.max(hi[i % 3], P[i]); }
    const L = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]), h = L / cells, D = [0, 1, 2].map(a => Math.ceil((hi[a] - lo[a]) / h) + 9), o = lo.map(v => v - 4 * h), G = new Float32Array(D[0] * D[1] * D[2]), at = (x, y, z) => x + D[0] * (y + D[1] * z), g = (v, a) => (v - o[a]) / h;
    for (let t = 0; t < I.length; t += 3) { if (t % 1536 == 0) yield; const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3, l = Math.max(Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]), Math.hypot(P[a] - P[c], P[a + 1] - P[c + 1], P[a + 2] - P[c + 2])), k = Math.min(40, Math.ceil(l / h) + 1); for (let i = 0; i <= k; i++) for (let j = 0; j <= k - i; j++) { const u = i / k, v = j / k, w = 1 - u - v; G[at(g(P[a] * w + P[b] * u + P[c] * v, 0) | 0, g(P[a + 1] * w + P[b + 1] * u + P[c + 1] * v, 1) | 0, g(P[a + 2] * w + P[b + 2] * u + P[c + 2] * v, 2) | 0)] = 1; } }
    const blur = (A, st, len) => { const B = new Float32Array(A.length); for (let i = 0; i < A.length; i++) { const q = Math.floor(i / st) % len; B[i] = (A[i] * 2 + (q ? A[i - st] : 0) + (q < len - 1 ? A[i + st] : 0)) / 4; } return B; }; let B = G; for (let r = 0; r < 4; r++) { B = blur(B, 1, D[0]); yield; B = blur(B, D[0], D[1]); yield; B = blur(B, D[0] * D[1], D[2]); yield; }
    const out = new Uint8Array(n), get = (x, y, z) => { x = Math.max(0, Math.min(D[0] - 1.01, g(x, 0) - .5)); y = Math.max(0, Math.min(D[1] - 1.01, g(y, 1) - .5)); z = Math.max(0, Math.min(D[2] - 1.01, g(z, 2) - .5)); const i = x | 0, j = y | 0, k = z | 0, a = x - i, b = y - j, c = z - k, q = at(i, j, k), X = 1, Y = D[0], Z = D[0] * D[1], m = (u, v, w) => u + (v - u) * w; return m(m(m(B[q], B[q + X], a), m(B[q + Y], B[q + X + Y], a), b), m(m(B[q + Z], B[q + X + Z], a), m(B[q + Y + Z], B[q + X + Y + Z], a), b), c); };
    for (let i = 0; i < n; i++) { if (i % 1024 == 0) yield; const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2], a = N[i * 3], b = N[i * 3 + 1], c = N[i * 3 + 2], r = 2.1 * h, r2 = 4.6 * h; const f = get(x + a * r, y + b * r, z + c * r) * 1.5 + get(x + a * r2, y + b * r2, z + c * r2) * 1.7; out[i] = 255 * Math.max(.04, Math.min(1, 1.16 - f * 1.25 - .22 * Math.max(0, 1 - (y - lo[1]) / (L * .10)) - .10 * Math.max(0, -b))); }
    return { out, at: (x, y, z, a, b, c) => Math.max(.1, Math.min(1, 1.12 - get(x + a * 2.6 * h, y + b * 2.6 * h, z + c * 2.6 * h) * 2.2)) };
  }

  /* Small shapes that are copied many times. Root at 0, along +z, top is +y */
  function strip(T0, w, y, thick = .10, round) { /* a leaf: w(t) is half the width, y(t) the bend. A ridge in the middle */
    const v = [], c = [], sw = [], ix = [], n = T0.length; T0.forEach((t, i) => { const q = w(t), h = y(t); v.push(-q, h - q * thick * 2, t, 0, h + q * thick * (round ? 2.6 : 1), t, q, h - q * thick * 2, t); const k = .58 + .46 * Math.min(1, t * 1.5); c.push(k * .96, k * 1.05, k * .96); sw.push(t * t, t * t, t * t); if (i < n - 1) { const a = i * 3; ix.push(a, a + 3, a + 1, a + 1, a + 3, a + 4, a + 1, a + 4, a + 2, a + 2, a + 4, a + 5); } });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); g.setAttribute('aShade', new T.Float32BufferAttribute(c, 1)); g.setAttribute('aSway', new T.Float32BufferAttribute(sw, 1)); return g; }
  const lerp = (x, X, Y) => { for (let i = 1; i < X.length; i++) if (x <= X[i]) return Y[i - 1] + (Y[i] - Y[i - 1]) * (x - X[i - 1]) / (X[i] - X[i - 1]); return Y[Y.length - 1]; };
  const SHAPE = { leaf: [[0, .22, .5, .78, 1], .27, [.25, .86, 1, .6, .02], t => .10 * S(t * 2.6) - .10 * t * t, .22], round: [[0, .3, .65, .9, 1], .36, [.3, .9, 1, .62, .1], t => .10 * S(t * 2.8), .16], fur: [[0, .3, .7, 1], .19, [.8, 1, .6, .01], t => .16 * S(t * 2.4) - .05 * t, .45] }, bits = {};
  function bit(n, rich) { const k = n + (rich ? 1 : 0); if (bits[k]) return bits[k]; const [A, w, W, y, th] = SHAPE[n], g = strip(rich ? A : [0, .45, 1], t => w * lerp(t, A, W), y, th), a = q => g.attributes[q].array; return bits[k] = { p: a('position'), n: a('normal'), s: a('aShade'), c: a('position').length / 3, i: g.index.array }; }
  /* One piece at p, along d, its top towards u: calls out(point number, x, y, z, nx, ny, nz, shade) */
  const ax = V(), ay = V(), az = V(); function piece(b, p, d, u, len, wid, hi, out) {
    az.copy(d).normalize(); ax.crossVectors(u, az).normalize(); ay.crossVectors(az, ax);
    for (let i = 0; i < b.c; i++) { const x = b.p[i * 3] * wid, y = b.p[i * 3 + 1] * hi, z = b.p[i * 3 + 2] * len, a = b.n[i * 3] / wid, e = b.n[i * 3 + 1] / hi, f = b.n[i * 3 + 2] / len, nx = ax.x * a + ay.x * e + az.x * f, ny = ax.y * a + ay.y * e + az.y * f, nz = ax.z * a + ay.z * e + az.z * f, l = Math.hypot(nx, ny, nz) || 1; out(i, p.x + ax.x * x + ay.x * y + az.x * z, p.y + ax.y * x + ay.y * y + az.y * z, p.z + ax.z * x + ay.z * y + az.z * z, nx / l, ny / l, nz / l, b.s[i]); }
  }
  /* Which parts get what. d: distance between two, l: length, w: width, lift: how far it stands off */
  const FUR = { bit: 'fur', d: .022, l: .046, w: .055, lift: .42 }, RULE = [[/^Hair$/, { bit: 'fur', d: .024, l: .070, w: .060, lift: .16 }], [/^Leaves$/, { bit: 'leaf', d: .030, l: .062, w: .080, lift: .30 }], [/^Moss$/, { bit: 'leaf', d: .03, l: .06, w: .07, lift: .3 }], [/^(Wool|Fur2?|Fleece|Mane|Beard|Pelt)$/, FUR], [/^(Feather\d?|Plume\d?|Wing\d?)$/, { bit: 'round', d: .03, l: .07, w: .08, lift: .14 }]];
  function grow({ X, M, Z, B, W, I, names }, rich, ao) {
    const out = { X: [], M: [], Z: [], B: [], W: [], E: [], I: [] }, e1 = V(), e2 = V(), e3 = V(), nm = V(), p = V(), down = V(), side = V(), dir = V(); let n0 = X.length / 3;
    const hair = names.indexOf('Hair'); names.forEach((name, k) => {
      const q = RULE.find(c => c[0].test(name))?.[1]; if (!q) return; const tri = []; let area = 0; for (let t = 0; t < I.length; t += 3) { if (Z[I[t]] != k) continue; const [i, j, h] = [I[t] * 3, I[t + 1] * 3, I[t + 2] * 3]; e1.set(X[j] - X[i], X[j + 1] - X[i + 1], X[j + 2] - X[i + 2]); e2.set(X[h] - X[i], X[h + 1] - X[i + 1], X[h + 2] - X[i + 2]); area += e3.crossVectors(e1, e2).length() / 2; tri.push([t, area]); }
      const r = rng(5 + k), most = rich ? 1300 : name == 'Hair' ? 420 : 620, gr = Math.max(1, Math.sqrt(area * .62 / most) / q.d) * Math.max(.5, Math.min(1, Math.sqrt(area / 150) / q.d)), d = q.d * gr, wide = rich ? 1 : 1.12, len = q.l * (rich ? gr : 1 + (gr - 1) * .45), wid = q.w * gr * wide, max = Math.min(most * 1.3, Math.ceil(area / (d * d) * 1.5)); if (!tri.length || area < d * d * 2) return;
      const b = bit(q.bit, rich), cell = new Map(), key = (x, y, z) => (Math.floor(x / d) * 73856093) ^ (Math.floor(y / d) * 19349663) ^ (Math.floor(z / d) * 83492791), near = () => { for (let a = -1; a < 2; a++) for (let c = -1; c < 2; c++) for (let e = -1; e < 2; e++) { const L = cell.get(key(p.x + a * d, p.y + c * d, p.z + e * d)); if (L) for (const s of L) if (s[0].distanceToSquared(p) < d * d && s[1].dot(nm) > .2) return true; } return false; };
      let have = 0; for (let a = 0; a < max * 14 && have < max; a++) {
        const u0 = r() * area; let lo = 0, hi = tri.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (tri[m][1] < u0) lo = m + 1; else hi = m; } const t = tri[lo][0]; let u = r(), v = r(); if (u + v > 1) { u = 1 - u; v = 1 - v; } const s = 1 - u - v, c0 = I[t], i = c0 * 3, j = I[t + 1] * 3, h = I[t + 2] * 3, at = (A, o) => A[i + o] * s + A[j + o] * u + A[h + o] * v;
        p.set(at(X, 0), at(X, 1), at(X, 2)); nm.set(at(M, 0), at(M, 1), at(M, 2)).normalize(); if (nm.y < -.45 || k == hair && nm.x * p.x + nm.y * (p.y - .70) + nm.z * p.z < .02 /* the inside of the hair, against the head */ || near()) continue; const kk = key(p.x, p.y, p.z), kept = [p.clone(), nm.clone()]; cell.has(kk) ? cell.get(kk).push(kept) : cell.set(kk, [kept]);
        down.set(0, -1, 0).addScaledVector(nm, nm.y); if (down.length() < .12) { e1.set(p.x, 0, p.z); down.copy(e1).addScaledVector(nm, -nm.dot(e1)); } if (down.lengthSq() < 1e-6) down.set(0, 0, 1); down.normalize(); side.crossVectors(nm, down).normalize(); const f = 1 + (r() - .5) * .5, lite = 1 + (r() - .42) * .42, sh = (.42 + .62 * ao.at(p.x, p.y, p.z, nm.x, nm.y, nm.z)) * (.86 + .28 * r()) * lite;
        dir.copy(down).addScaledVector(nm, q.lift * (.5 + r())).addScaledVector(side, (r() - .5) * .7); p.addScaledVector(nm, -.012); const n1 = n0; piece(b, p, dir, nm, len * f, wid * f, wid * f, (o, x, y, z, a, c, e, g) => { out.X.push(x, y, z); out.M.push(a * 127, c * 127, e * 127); out.Z.push(k); out.B.push(B[c0 * 4], B[c0 * 4 + 1], B[c0 * 4 + 2], B[c0 * 4 + 3]); out.W.push(W[c0 * 4], W[c0 * 4 + 1], W[c0 * 4 + 2], W[c0 * 4 + 3]); out.E.push(g * sh); }); for (const o of b.i) out.I.push(o + n1); n0 += b.c; have++;
      }
    }); return out;
  }
  /* The packed bodies are hollow behind each arm, which shows as a dark hole. This is a piece of wall over it, just inside the clothes, as round as the front of the body and in the color that covers most of it at that height */
  function lining({ X, M, Z, B, W, I, names }) {
    const NA = 9, NY = 13, Y0 = .27, DY = .03, own = v => !B[v * 4] || W[v * 4] < 60, soft = names.map(k => /^(Hair|Locks|Beard0|Brow|Leaf|Leaves)/.test(k)), cell = Array.from({ length: 9 * NY }, () => []), row = Array.from({ length: NY }, () => ({}));
    for (let t = 0; t < I.length; t += 3) {
      const a = I[t], b = I[t + 1], c = I[t + 2]; if (soft[Z[a]] || !own(a) || !own(b) || !own(c)) continue; const m = k => (X[a * 3 + k] + X[b * 3 + k] + X[c * 3 + k]) / 3, x = m(0), y = m(1), z = m(2), j = Math.round((y - Y0) / DY), h = Math.atan2(x, z); if (j < 0 || j >= NY || Math.abs(h) > 1) continue;
      const r = Math.hypot(x, z) || 1; if ((M[a * 3] * x + M[a * 3 + 2] * z) / r < 60) continue; const u = [0, 1, 2].map(k => X[b * 3 + k] - X[a * 3 + k]), v = [0, 1, 2].map(k => X[c * 3 + k] - X[a * 3 + k]), s = Math.hypot(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]); cell[j * 9 + Math.round((h + 1) * 4)].push(r); row[j][Z[a]] = (row[j][Z[a]] || 0) + s;
    }
    const P = [], N = [], K = [], Q = [];
    for (let j = 0; j < NY; j++) {
      const L = []; for (let i = 0; i < 9; i++) { const c = cell[j * 9 + i]; if (c.length) L.push(Math.max(...c)); } if (!L.length) return null; const r = L.sort((a, b) => a - b)[L.length >> 2] * .935, sum = {}; for (let q = Math.max(0, j - 3); q < Math.min(NY, j + 4); q++) for (const k in row[q]) sum[k] = (sum[k] || 0) + row[q][k]; const top = Object.keys(sum).reduce((a, k) => sum[k] > sum[a] ? k : a);
      for (const s of [1, -1]) for (let i = 0; i < NA; i++) { const h = s * (.8 + i / (NA - 1) * 1.35), n = K.length; P.push(Math.sin(h) * r, Y0 + j * DY, Math.cos(h) * r); N.push(Math.sin(h) * 120, 0, Math.cos(h) * 120); K.push(+top); if (j && i) { const d = n - NA * 2; Q.push(...(s > 0 ? [d - 1, d, n - 1, n - 1, d, n] : [d - 1, n - 1, d, d, n - 1, n])); } }
    }
    return { X: P, M: N, Z: K, I: Q };
  }
  return { NOISE, lining, grow, shade, shades, strip, skin, kind, bit, piece, rng, lerp };
})();
