/* The heroic look for the game's own models: bold light, carved wood and stone, shining gold, soft shade in the folds,
   and real leaves, tiles, fur and scales on top. It works on every model of the game without changing its file, so all ten realms can get it with the same code.
   Hero.dress(geometry, slots, options) gives a group. Everything small is drawn as copies of one shape, so it stays light. */
const Hero = (() => {
  const T = THREE, S = Math.sin, C = Math.cos, PI = Math.PI, time = { value: 0 }, night = { value: 0 }, wind = { value: 1 }, col = h => new T.Color(h).convertSRGBToLinear();
  const rng = s => () => (s = s * 16807 % 2147483647) / 2147483647, V = (x, y, z) => new T.Vector3(x, y, z);
  /* What a part is made of, by its name: 1 wood, 2 stone blocks, 3 metal, 4 cloth, 5 rock, 6 soft skin, 7 plaster, 8 the smooth skin of a mushroom cap */
  const KIND = [[/^Cap(\d|[A-Z]\d?)?$/, 8], [/^(Gold|Brass|Iron2?|Bronze|Rail)$/, 3], [/^(Wood|Trim|Plank|Hull|Deck|Mast|Twig|Bark|Mast|Birch|Stump|Cut|Trunk)/, 1], [/^(Stone2?|Marble2?|Brick2?)$/, 2], [/^(Rock2?|Coal|Sand|Clay2?|Crys)$/, 5], [/^(Cloth2?|Sail2?|Flag|Rug\d?|Emblem|Rope|Canvas)$/, 4], [/^(Wall2?|Bone|White)$/, 7]];
  const kind = n => (KIND.find(k => k[0].test(n)) || [0, 6])[1];
  const SHINE = { Glow: 1, Lamp: 1, Fire: 1, Core: 1, Lava: 1, Bolt: .6, Jelly: .5, Crys: .4, Teal: .9, Violet: .9 }, BRIGHT = { Glow: 1.5, Lamp: 1.3, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.2, Teal: 1.15, Violet: 1.15 };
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
  /* One material for bodies. `soft` leaves out the carving (option: only new light). */
  function material(o = {}) {
    const m = new T.MeshStandardMaterial({ vertexColors: true, roughness: .72, side: o.two ? T.DoubleSide : T.FrontSide, skinning: !!o.skin }); m.envMapIntensity = o.env ?? .55;
    m.onBeforeCompile = s => { Object.assign(s.uniforms, { uT: time, uN: night, uW: wind, uC: { value: o.carve ?? 1 } });
      s.vertexShader = 'attribute float aG,aK,aS;varying float vG,vK,vS;varying vec3 vP,vO;uniform float uT,uW;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n vG=aG;vK=aK;vS=aS;vP=position;vO=normal;${o.vert || ''}`);
      s.fragmentShader = 'uniform float uN,uC,uT;varying float vG,vK,vS;varying vec3 vP,vO;\n' + NOISE + s.fragmentShader
        .replace('#include <color_fragment>', `#include <color_fragment>\n float tint,K=floor(vK+.5);float H=carve(vP,normalize(vO),K,tint);diffuseColor.rgb*=mix(1.,tint,uC);diffuseColor.rgb*=mix(vec3(.50,.42,.50),vec3(1.),vS);${o.frag || ''}`)
        .replace('#include <roughnessmap_fragment>', `float roughnessFactor=K==3.?.34:K==8.?.42:roughness;`).replace('#include <metalnessmap_fragment>', `float metalnessFactor=K==3.?.55:0.;`)
        .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>\n {vec3 dx=dFdx(-vViewPosition),dy=dFdy(-vViewPosition);float fade=1.-smoothstep(.004,.02,length(fwidth(vP)));vec2 dH=vec2(dFdx(H),dFdy(H))*.0052*uC*fade;vec3 qa=cross(dy,normal),qb=cross(normal,dx);float det=dot(dx,qa);vec3 g=sign(det)*(dH.x*qa+dH.y*qb);normal=normalize(abs(det)*normal-g);}`)
        .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*vG*(.35+1.15*uN);`)
        .replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );', `{float rim=pow(1.-max(0.,dot(normal,normalize(vViewPosition))),3.2);outgoingLight+=diffuseColor.rgb*rim*vec3(.55,.62,.75)*(1.-.75*uN)*${(o.rim ?? .8).toFixed(2)};}\ngl_FragColor = vec4( outgoingLight, diffuseColor.a );`); };
    const code = JSON.stringify(o); m.customProgramCacheKey = () => code; return m;
  }
  const bodyMat = {}, mat = (o = {}) => { const k = JSON.stringify(o); return bodyMat[k] = bodyMat[k] || material(o); };

  /* ---------- Soft shade in the folds: the model as small cubes, blurred ---------- */
  function shade(P, N, I) {
    const n = P.length / 3, lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < n * 3; i++) { lo[i % 3] = Math.min(lo[i % 3], P[i]); hi[i % 3] = Math.max(hi[i % 3], P[i]); }
    const L = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]), h = L / 46, D = [0, 1, 2].map(a => Math.ceil((hi[a] - lo[a]) / h) + 9), o = lo.map(v => v - 4 * h), G = new Float32Array(D[0] * D[1] * D[2]), at = (x, y, z) => x + D[0] * (y + D[1] * z), g = (v, a) => (v - o[a]) / h;
    for (let t = 0; t < I.length; t += 3) { const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3, l = Math.max(Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]), Math.hypot(P[a] - P[c], P[a + 1] - P[c + 1], P[a + 2] - P[c + 2])), k = Math.min(40, Math.ceil(l / h) + 1); for (let i = 0; i <= k; i++) for (let j = 0; j <= k - i; j++) { const u = i / k, v = j / k, w = 1 - u - v; G[at(g(P[a] * w + P[b] * u + P[c] * v, 0) | 0, g(P[a + 1] * w + P[b + 1] * u + P[c + 1] * v, 1) | 0, g(P[a + 2] * w + P[b + 2] * u + P[c + 2] * v, 2) | 0)] = 1; } }
    const blur = (A, st, len) => { const B = new Float32Array(A.length); for (let i = 0; i < A.length; i++) { const q = Math.floor(i / st) % len; B[i] = (A[i] * 2 + (q ? A[i - st] : 0) + (q < len - 1 ? A[i + st] : 0)) / 4; } return B; }; let B = G; for (let r = 0; r < 4; r++) { B = blur(B, 1, D[0]); B = blur(B, D[0], D[1]); B = blur(B, D[0] * D[1], D[2]); }
    const out = new Uint8Array(n), get = (x, y, z) => { x = Math.max(0, Math.min(D[0] - 1.01, g(x, 0) - .5)); y = Math.max(0, Math.min(D[1] - 1.01, g(y, 1) - .5)); z = Math.max(0, Math.min(D[2] - 1.01, g(z, 2) - .5)); const i = x | 0, j = y | 0, k = z | 0, a = x - i, b = y - j, c = z - k, q = at(i, j, k), X = 1, Y = D[0], Z = D[0] * D[1], m = (u, v, w) => u + (v - u) * w; return m(m(m(B[q], B[q + X], a), m(B[q + Y], B[q + X + Y], a), b), m(m(B[q + Z], B[q + X + Z], a), m(B[q + Y + Z], B[q + X + Y + Z], a), b), c); };
    for (let i = 0; i < n; i++) { const x = P[i * 3], y = P[i * 3 + 1], z = P[i * 3 + 2], a = N[i * 3], b = N[i * 3 + 1], c = N[i * 3 + 2], r = 2.1 * h, r2 = 4.6 * h; const f = get(x + a * r, y + b * r, z + c * r) * 1.5 + get(x + a * r2, y + b * r2, z + c * r2) * 1.7; out[i] = 255 * Math.max(.04, Math.min(1, 1.16 - f * 1.25 - .22 * Math.max(0, 1 - (y - lo[1]) / (L * .10)) - .10 * Math.max(0, -b))); }
    return { out, at: (x, y, z, a, b, c) => Math.max(.1, Math.min(1, 1.12 - get(x + a * 2.6 * h, y + b * 2.6 * h, z + c * 2.6 * h) * 2.2)) };
  }

  /* ---------- Small shapes that are copied many times. Root at 0, along +z, top is +y. Second number: how much it moves in the wind ---------- */
  const bits = {};
  function strip(T0, w, y, thick = .10, round) { /* a leaf: w(t) is half the width, y(t) the bend. A ridge in the middle */
    const v = [], c = [], sw = [], ix = [], n = T0.length; T0.forEach((t, i) => { const q = w(t), h = y(t); v.push(-q, h - q * thick * 2, t, 0, h + q * thick * (round ? 2.6 : 1), t, q, h - q * thick * 2, t); const k = .58 + .46 * Math.min(1, t * 1.5); c.push(k * .96, k * 1.05, k * .96); sw.push(t * t, t * t, t * t); if (i < n - 1) { const a = i * 3; ix.push(a, a + 3, a + 1, a + 1, a + 3, a + 4, a + 1, a + 4, a + 2, a + 2, a + 4, a + 5); } });
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); g.setAttribute('aShade', new T.Float32BufferAttribute(c, 1)); g.setAttribute('aSway', new T.Float32BufferAttribute(sw, 1)); return g; }
  function solid(g, f = () => 1, sway = () => 0) { g = g.index ? g : g; const p = g.attributes.position, c = [], s = []; for (let i = 0; i < p.count; i++) { c.push(f(p.getX(i), p.getY(i), p.getZ(i))); s.push(sway(p.getX(i), p.getY(i), p.getZ(i))); } g.setAttribute('aShade', new T.Float32BufferAttribute(c, 1)); g.setAttribute('aSway', new T.Float32BufferAttribute(s, 1)); return g; }
  const lerp = (x, X, Y) => { for (let i = 1; i < X.length; i++) if (x <= X[i]) return Y[i - 1] + (Y[i] - Y[i - 1]) * (x - X[i - 1]) / (X[i] - X[i - 1]); return Y[Y.length - 1]; };
  const BIT = {
    leaf: () => strip([0, .22, .5, .78, 1], t => .27 * lerp(t, [0, .22, .5, .78, 1], [.25, .86, 1, .6, .02]), t => .10 * S(t * 2.6) - .10 * t * t, .22),
    round: () => strip([0, .3, .65, .9, 1], t => .36 * lerp(t, [0, .3, .65, .9, 1], [.3, .9, 1, .62, .1]), t => .10 * S(t * 2.8), .16),
    needle: () => strip([0, .4, 1], t => .10 * lerp(t, [0, .4, 1], [.7, 1, .02]), t => .12 * t - .16 * t * t, .5),
    fur: () => strip([0, .3, .7, 1], t => .19 * lerp(t, [0, .3, .7, 1], [.8, 1, .6, .01]), t => .16 * S(t * 2.4) - .05 * t, .45),
    /* A roof tile with a round end, thick enough to throw a shadow */
    tile: () => { const v = [], ix = [], c = [], Z = [-.12, .55, .80, .94, 1], W = [.48, .48, .44, .30, .10]; Z.forEach((z, i) => { for (const [x, y] of [[-1, -.05], [-.92, .06], [0, .115], [.92, .06], [1, -.05]]) { v.push(x * W[i], y + (i == 4 ? -.05 : 0), z); c.push(.60 + .44 * Math.max(0, z)); } if (i < 4) for (let j = 0; j < 4; j++) { const a = i * 5 + j; ix.push(a, a + 5, a + 1, a + 1, a + 5, a + 6); } }); const b = v.length / 3; for (let j = 0; j < 5; j++) { v.push(v[(20 + j) * 3], v[(20 + j) * 3 + 1] - .09, v[(20 + j) * 3 + 2] - .02); c.push(.5); if (j < 4) ix.push(20 + j, b + j, 21 + j, 21 + j, b + j, b + j + 1); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); g.setAttribute('aShade', new T.Float32BufferAttribute(c, 1)); g.setAttribute('aSway', new T.Float32BufferAttribute(c.map(() => 0), 1)); return g; },
    stone: () => { const g = new T.IcosahedronGeometry(.5, 1), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), k = 1 + .16 * S(x * 9 + z * 7) * C(y * 8 + x * 3); p.setXYZ(i, x * k * 1.1, Math.max(-.12, y * k * .62), z * k); } g.computeVertexNormals(); return solid(g, (x, y) => .72 + .5 * Math.max(0, y)); },
    stud: () => solid(new T.SphereGeometry(.5, 8, 4, 0, PI * 2, 0, PI / 2).scale(1, .72, 1), (x, y) => .8 + .4 * y),
    spike: () => { const g = new T.ConeGeometry(.17, 1, 6, 2).rotateX(PI / 2).translate(0, 0, .5), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, p.getY(i) - .16 * p.getZ(i) ** 2); g.computeVertexNormals(); return solid(g, (x, y, z) => .6 + .5 * z); },
    puff: () => solid(new T.IcosahedronGeometry(.5, 2), (x, y) => .86 + .25 * y),
    /* A bunch of grass: five blades */
    grass: () => { const G = [], r = rng(7); for (let i = 0; i < 6; i++) { const g = strip([0, .35, .7, 1], t => .062 * lerp(t, [0, .35, 1], [1, .9, .02]), t => 0, .4); const l = .7 + .5 * r(), a = i / 6 * 6.28 + r(), b = .18 + .34 * r(); g.rotateX(-PI / 2); const p = g.attributes.position; for (let j = 0; j < p.count; j++) { const y = p.getY(j); p.setXYZ(j, p.getX(j), y * l, p.getZ(j) + y * y * b * 1.1); } g.rotateY(a); g.translate(C(a) * .05, 0, S(a) * .05); G.push(g); } return merge(G); },
    flower: () => { const G = []; for (let i = 0; i < 6; i++) { const g = strip([0, .5, .85, 1], t => .22 * lerp(t, [0, .5, .85, 1], [.25, 1, .8, .1]), t => .25 * t - .1 * t * t, .15); g.rotateY(i * PI / 3); G.push(g); } const c = solid(new T.SphereGeometry(.17, 8, 5).scale(1, .6, 1).translate(0, .09, 0), () => 1.25); G.push(c); return merge(G); }
  };
  function merge(G) { const out = new T.BufferGeometry(), A = ['position', 'normal', 'aShade', 'aSway'], ix = []; let n = 0; for (const g of G) { const k = g.index ? [...g.index.array] : [...Array(g.attributes.position.count).keys()]; for (const i of k) ix.push(i + n); n += g.attributes.position.count; } for (const a of A) { const s = G[0].attributes[a].itemSize, q = new Float32Array(n * s); let o = 0; for (const g of G) { q.set(g.attributes[a].array, o); o += g.attributes[a].array.length; } out.setAttribute(a, new T.BufferAttribute(q, s)); } out.setIndex(ix); return out; }
  const bit = n => bits[n] = bits[n] || BIT[n]();
  /* The material of the copies: a color each, a shade each, and the wind */
  const bitMat = {}; function scatterMat(o = {}) {
    const code = JSON.stringify(o); if (bitMat[code]) return bitMat[code]; const m = new T.MeshStandardMaterial({ roughness: o.rough ?? .7, metalness: o.metal || 0, side: T.DoubleSide }); m.envMapIntensity = .5;
    const V0 = 'attribute float aShade,aSway;attribute vec3 aC;varying vec3 vC;varying float vSh;uniform float uT,uW;\n', move = `vSh=aShade;vC=aC;{vec3 w0=vec3(instanceMatrix[3]);float q=sin(uT*1.9+w0.x*2.1+w0.z*1.7+w0.y)+.5*sin(uT*3.7+w0.x*5.+w0.z*4.);transformed.y+=aSway*q*uW*${(o.sway ?? .05).toFixed(3)};transformed.x+=aSway*q*uW*${((o.sway ?? .05) * .6).toFixed(3)};}`;
    m.onBeforeCompile = s => { Object.assign(s.uniforms, { uT: time, uN: night, uW: wind }); s.vertexShader = V0 + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n' + move); s.fragmentShader = 'varying vec3 vC;varying float vSh;uniform float uN;\n' + s.fragmentShader.replace('#include <color_fragment>', `diffuseColor.rgb=vC*vSh;`).replace('#include <emissivemap_fragment>', `totalEmissiveRadiance+=vC*${(o.glow || 0).toFixed(2)}*(.4+1.*uN);`).replace('gl_FragColor = vec4( outgoingLight, diffuseColor.a );', `{float rim=pow(1.-abs(dot(normal,normalize(vViewPosition))),3.);outgoingLight+=diffuseColor.rgb*rim*vec3(.4,.45,.55)*(1.-.8*uN);}\ngl_FragColor = vec4( outgoingLight, diffuseColor.a );`); };
    m.customProgramCacheKey = () => 'bit' + code; return bitMat[code] = m;
  }
  /* list: [position, along, up, size, width, color, shade] */
  function copies(name, list, o = {}) {
    const g = new T.BufferGeometry(), b = bit(name), n = list.length; for (const a in b.attributes) g.setAttribute(a, b.attributes[a]); g.setIndex(b.index); const c = new Float32Array(n * 3), m = new T.InstancedMesh(g, scatterMat(o), n), M = new T.Matrix4(), x = V(), y = V(), z = V();
    list.forEach(([p, d, u, s, w, k, sh], i) => { z.copy(d).normalize(); x.crossVectors(u, z).normalize(); y.crossVectors(z, x); const sy = o.flat ? s : w; M.makeBasis(x.multiplyScalar(w), y.multiplyScalar(sy), z.multiplyScalar(s)); M.setPosition(p); m.setMatrixAt(i, M); c[i * 3] = k.r * sh; c[i * 3 + 1] = k.g * sh; c[i * 3 + 2] = k.b * sh; });
    g.setAttribute('aC', new T.InstancedBufferAttribute(c, 3)); m.frustumCulled = false; m.castShadow = o.cast !== false; m.receiveShadow = true; return m;
  }

  /* ---------- Which parts get what. d: distance between two, l: length, w: width, lift: how far it stands off, fill: colors next to its own ---------- */
  const COAT = [
    [/^(Roof2?|Shingle2?|Dome|Red2?Roof)$/, { bit: 'tile', d: .088, l: .125, w: .094, lift: .12, rows: 1 }],
    [/^Pink$/, { bit: 'round', d: .066, l: .125, w: .13, lift: .30, tip: 1 }],
    [/^(Moss)$/, { bit: 'grass', d: .06, l: .07, w: .11, up: 1 }],
    [/^(Pine2?|Fern2?|Heath)$/, { bit: 'needle', d: .038, l: .16, w: .16, lift: .42 }],
    [/^(Leaf\w*|Tree2?|Olive|BLeaf|Ember2?|Pink2|LeafP2?|Dry2?|Weed2?|Cactus2?)$/, { bit: 'leaf', d: .050, l: .135, w: .135, lift: .42 }],
    [/^(Shell2?|Fan2?)$/, { bit: 'round', d: .066, l: .10, w: .125, lift: .07 }],
    [/^(Coral\d?|Brain|Anem2?|Tube2?)$/, { bit: 'stud', d: .058, l: .036, w: .036, out: 1 }],
    [/^(Snow|Cloud2?)$/, { bit: 'puff', d: .12, l: .10, w: .12, out: 1 }],
    [/^(Lav)$/, { bit: 'round', d: .03, l: .07, w: .07, lift: .6 }],
    [/^(Thatch|Straw)/, { bit: 'fur', d: .05, l: .18, w: .10, lift: .12 }]];
  const HSL = { h: 0, s: 0, l: 0 }, vary = (c, r, a = 1) => { const k = c.clone(); k.getHSL(HSL); return k.setHSL((HSL.h + (r() - .5) * .035 * a + 1) % 1, Math.min(1, HSL.s * (1.02 + .16 * r())), Math.min(.95, HSL.l * (1 + (r() - .42) * .42 * a))); };
  /* Puts a coat on the parts of a shape. P, N, I and the slot of every corner */
  function coat(P, N, I, K, slots, pal, ao, o = {}) {
    const G = new T.Group(), rule = n => { const own = o.coat && o.coat[n]; if (own === 0) return null; if (own) return own; const r = COAT.find(c => c[0].test(n)); /* yellow and red feathers are named like a tree in one realm */ if (r && r[1].bit == 'needle' && o.colors) { col(o.colors[n] || '#4a7a34').getHSL(HSL); if (HSL.h < .16 || HSL.h > .5) return null; } return r && r[1]; }, r = rng(o.seed || 11), by = {}, z = o.scale || 1;
    slots.forEach((n, k) => { const q = rule(n); if (q) by[k] = { q, n, tri: [], area: 0 }; }); const e1 = V(), e2 = V(), e3 = V();
    for (let t = 0; t < I.length; t += 3) { const b = by[K[I[t]]]; if (!b) continue; const i = I[t] * 3, j = I[t + 1] * 3, k = I[t + 2] * 3; e1.set(P[j] - P[i], P[j + 1] - P[i + 1], P[j + 2] - P[i + 2]); e2.set(P[k] - P[i], P[k + 1] - P[i + 1], P[k + 2] - P[i + 2]); b.area += e3.crossVectors(e1, e2).length() / 2; b.tri.push([t, b.area]); }
    for (const k in by) {
      const { q, n, tri, area } = by[k], /* big surfaces get bigger pieces */ gr = Math.max(1, Math.sqrt(area * (q.out || q.up ? .5 : .62) / (o.most || 2300)) / (q.d * z)) * Math.max(.5, Math.min(1, Math.sqrt(area / 150) / (q.d * z))), d = q.d * z * gr * (o.sparse || 1), l = q.l * z * gr * (o.big || 1), w = q.w * z * gr * (o.big || 1), max = Math.min(o.max || 3200, Math.ceil(area / (d * d) * 1.5)); if (!tri.length || area < d * d * 2) continue;
      const cell = new Map(), key = (x, y, zz) => (Math.floor(x / d) * 73856093) ^ (Math.floor(y / d) * 19349663) ^ (Math.floor(zz / d) * 83492791), near = (p, m) => { for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) for (let c = -1; c < 2; c++) { const L = cell.get(key(p.x + a * d, p.y + b * d, p.z + c * d)); if (L) for (const s of L) if (s[0].distanceToSquared(p) < m * m && s[1].dot(nm) > .2) return true; } return false; }, nm = V(), p = V(), list = [], down = V(), side = V(), UP = V(0, 1, 0), c0 = pal[k], tip = [];
      for (let a = 0; a < max * 14 && list.length < max; a++) {
        const u0 = r() * area; let lo = 0, hi = tri.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (tri[m][1] < u0) lo = m + 1; else hi = m; } const t = tri[lo][0]; let u = r(), v = r(); if (u + v > 1) { u = 1 - u; v = 1 - v; } const s = 1 - u - v, i = I[t] * 3, j = I[t + 1] * 3, h = I[t + 2] * 3;
        p.set(P[i] * s + P[j] * u + P[h] * v, P[i + 1] * s + P[j + 1] * u + P[h + 1] * v, P[i + 2] * s + P[j + 2] * u + P[h + 2] * v); nm.set(N[i] * s + N[j] * u + N[h] * v, N[i + 1] * s + N[j + 1] * u + N[h + 1] * v, N[i + 2] * s + N[j + 2] * u + N[h + 2] * v).normalize(); if (q.rows && nm.y < (q.min || .40) || q.up && nm.y < .35 || !q.out && !q.rows && !q.under && nm.y < -.45 || o.skip && o.skip(p, nm)) continue;
        down.set(0, -1, 0).addScaledVector(nm, nm.y); if (down.length() < .12) down.set(p.x, 0, p.z).addScaledVector(nm, -nm.dot(e1.set(p.x, 0, p.z))); if (down.lengthSq() < 1e-6) down.set(0, 0, 1); down.normalize(); side.crossVectors(nm, down).normalize();
        if (q.rows) { /* straight rows: move to the nearest place of the pattern on this slope */ const ds = d * .80, sl = p.dot(down), ro = Math.round(sl / ds), sc = p.dot(side) / (d * 1.0), cj = Math.round(sc - .5 * (ro & 1)) + .5 * (ro & 1); e1.copy(p); p.addScaledVector(down, ro * ds - sl).addScaledVector(side, (cj - sc) * d * 1.0); if (p.distanceTo(e1) > d * .34) continue; }
        if (near(p, q.rows ? d * .62 : d)) continue; const pp = p.clone(), nn = nm.clone(), kk = key(p.x, p.y, p.z); cell.has(kk) ? cell.get(kk).push([pp, nn]) : cell.set(kk, [[pp, nn]]);
        const f = 1 + (r() - .5) * (q.rows ? .08 : .5), sh = (ao ? .42 + .62 * ao(p.x, p.y, p.z, nm.x, nm.y, nm.z) : 1) * (.86 + .28 * r()); let dir, up = nn; const at = pp.clone().addScaledVector(nn, -.012 * z);
        if (q.up) { dir = V(r() - .5, 0, r() - .5); up = UP; } else if (q.out) { dir = side.clone(); up = nn; } else dir = down.clone().addScaledVector(nn, (q.lift || .2) * (q.rows ? 1 : .5 + r())).addScaledVector(side, q.rows ? 0 : (r() - .5) * .7);
        const c = vary(c0, r, q.rows ? .75 : 1); list.push([at, dir, up, l * f, w * f, c, sh]);
      }
      if (list.length) G.add(copies(q.bit, list, { sway: q.rows || q.out ? 0 : q.sway ?? .055, rough: q.rows ? .55 : .7, flat: q.up ? 1 : 0, glow: q.glow || 0 }));
    }
    return G;
  }
  /* Mushroom caps are made of flat pieces: turn them into one round surface, but keep the edge at the rim */
  function round(P, N, I, K, slots) {
    const cap = slots.map(s => kind(s) == 8); if (!cap.includes(true)) return; const at = new Map(), k = i => K[i] + '|' + Math.round(P[i * 3] * 500) + '|' + Math.round(P[i * 3 + 1] * 500) + '|' + Math.round(P[i * 3 + 2] * 500), a = V(), b = V(), c = V();
    for (let t = 0; t < I.length; t += 3) { if (!cap[K[I[t]]]) continue; const [i, j, h] = [I[t], I[t + 1], I[t + 2]]; a.fromArray(P, i * 3); b.fromArray(P, j * 3).sub(a); c.fromArray(P, h * 3).sub(a); const f = b.clone().cross(c); for (const q of [i, j, h]) { const e = k(q); at.has(e) ? at.get(e).push(f) : at.set(e, [f]); } }
    for (let i = 0; i < K.length; i++) { const L = cap[K[i]] && at.get(k(i)); if (!L) continue; a.fromArray(N, i * 3).normalize(); b.set(0, 0, 0); for (const f of L) if (f.dot(a) > .35 * f.length()) b.add(f); if (b.lengthSq() > 1e-12) b.normalize().toArray(N, i * 3); }
  }
  /* The whole look on one shape. o.level: 1 only light and shade, 2 carving and coats. o.warp(p) bends it first */
  function dress(geo, slots, colors, o = {}) {
    const p0 = geo.attributes.position.array, P = Float32Array.from(p0), nA = geo.attributes.normal, n = P.length / 3, K = geo.userData.k, I = geo.index.array; let N = new Float32Array(n * 3); for (let i = 0; i < n; i++) { N[i * 3] = nA.getX(i); N[i * 3 + 1] = nA.getY(i); N[i * 3 + 2] = nA.getZ(i); }
    if (o.warp) { const v = V(), a = V(), b = V(), c = V(), e = .004; for (let i = 0; i < n; i++) { const q = i * 3, x = p0[q], y = p0[q + 1], z = p0[q + 2]; o.warp(v.set(x, y, z)); P[q] = v.x; P[q + 1] = v.y; P[q + 2] = v.z; const m = V(N[q], N[q + 1], N[q + 2]), s = Math.abs(m.x) < .8 ? V(1, 0, 0).cross(m).normalize() : V(0, 1, 0).cross(m).normalize(), t = m.clone().cross(s); o.warp(a.set(x + s.x * e, y + s.y * e, z + s.z * e)); o.warp(b.set(x + t.x * e, y + t.y * e, z + t.z * e)); c.crossVectors(a.sub(v), b.sub(v)).normalize(); if (c.dot(m) < 0) c.negate(); N[q] = c.x; N[q + 1] = c.y; N[q + 2] = c.z; } }
    round(P, N, I, K, slots);
    const boost = o.vivid ?? 1.12, pal = slots.map(s => { const c = col(colors[s] || '#888888'); if (!SHINE[s]) { c.getHSL(HSL); c.setHSL(HSL.h, Math.min(1, HSL.s * boost), HSL.l * (o.deep ?? .94)); } else c.multiplyScalar(BRIGHT[s] || 1); return c; }), Cc = new Float32Array(n * 3), aG = new Uint8Array(n), aK = new Float32Array(n), ao = o.noShade ? null : shade(P, N, I);
    for (let i = 0; i < n; i++) { const c = pal[K[i]]; Cc[i * 3] = c.r; Cc[i * 3 + 1] = c.g; Cc[i * 3 + 2] = c.b; aG[i] = 255 * (SHINE[slots[K[i]]] || 0); aK[i] = kind(slots[K[i]]); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3)); g.setAttribute('color', new T.BufferAttribute(Cc, 3)); g.setAttribute('aG', new T.BufferAttribute(aG, 1, true)); g.setAttribute('aK', new T.BufferAttribute(aK, 1)); g.setAttribute('aS', new T.BufferAttribute(ao ? ao.out : new Uint8Array(n).fill(255), 1, true)); g.setIndex(geo.index);
    const G = new T.Group(), m = new T.Mesh(g, mat({ carve: o.level > 1 ? 1 : .0, ...(o.mat || {}) })); m.castShadow = m.receiveShadow = true; G.add(m); if (o.level > 1) G.add(coat(P, N, I, K, slots, pal, ao && ao.at, { ...o, colors })); G.userData = { P, N, I, K, slots, pal }; return G;
  }
  /* Light from all around, so gold and glass have something to shine with */
  function surroundings(R, top = '#9fcdf5', mid = '#fff3dd', low = '#8d7a62') {
    const s = new T.Scene(), g = new T.SphereGeometry(10, 24, 16), p = g.attributes.position, c = [], a = col(top), b = col(mid), d = col(low), q = new T.Color(); for (let i = 0; i < p.count; i++) { const y = p.getY(i) / 10; if (y > 0) q.copy(b).lerp(a, Math.min(1, y * 1.7)); else q.copy(b).lerp(d, Math.min(1, -y * 3)); c.push(q.r, q.g, q.b); } g.setAttribute('color', new T.Float32BufferAttribute(c, 3)); s.add(new T.Mesh(g, new T.MeshBasicMaterial({ vertexColors: true, side: T.BackSide }))); const sun = new T.Mesh(new T.SphereGeometry(1.6, 12, 8), new T.MeshBasicMaterial({ color: new T.Color(9, 8, 6) })); sun.position.set(-4, 7, 4); s.add(sun); const pm = new T.PMREMGenerator(R), t = pm.fromScene(s, .02).texture; pm.dispose(); return t;
  }
  return { T, V, rng, col, time, night, wind, kind, mat, material, scatterMat, shade, copies, coat, dress, surroundings, bit, merge, solid, strip, lerp, vary, SHINE, BRIGHT, NOISE };
})();
