/* Made by tools/studio/pets/pack_shop.py from the game's own files in js/. Do not edit by hand. */
window.Shop = (() => {
const T = window.THREE, TAU = Math.PI * 2, BIG = 1.25, num = (v, d = 0) => typeof v === 'number' && isFinite(v) ? v : d, flat = g => { g.traverse(o => o.castShadow = false); return g; }, shade = () => {}, Emote = { drop() {} }, Shops = { has: () => false }, BUILD = {};
/* Files come out of the page's data files instead of assets/ */
const store = {}, bytes = s => Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer;
const fetch = async u => { const n = u.replace(/^assets\//, '').replace(/\?.*$/, '').replace(/\.bin$/, ''); if (n.endsWith('/index.json')) return { ok: true, json: async () => store.index[n.split('/')[0]] }; return { ok: !!store[n], arrayBuffer: async () => typeof store[n] == 'string' ? store[n] = bytes(store[n]) : store[n] }; };
const rng=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const REALMS=[
 {n:'Mushroom forest',wall:0xf0e2c8,roof:0xc8372f,ground:0x4f8a4a,c:'#8a4fc0'},
 {n:'Greek and Roman',wall:0xf4efe4,roof:0xc9653f,ground:0xc9c08d,c:'#c9653f'},
 {n:'Chinese temple',wall:0xb5302a,roof:0x2f6d5a,ground:0xa9b77a,c:'#b5302a'},
 {n:'Jungle',wall:0x8a6238,roof:0x3f8f3a,ground:0x4f8f43,c:'#3f8f3a'},
 {n:'Desert',wall:0xe0b36b,roof:0xc78a3a,ground:0xecd08e,c:'#d59a3c'},
 {n:'Viking',wall:0x7a5134,roof:0x4a3528,ground:0xe4edf0,c:'#6d8fa8'},
 {n:'Pirate cove',wall:0x9a7047,roof:0x2b2b35,ground:0xe6cf98,c:'#33333f'},
 {n:'Volcano forge',wall:0x35303a,roof:0xff5a1f,ground:0x59484a,c:'#ff5a1f'},
 {n:'Sky islands',wall:0xf7f7ff,roof:0x5aa9f0,ground:0xb7e08c,c:'#5aa9f0'},
 {n:'Undersea',wall:0xf39aa9,roof:0x19a7a0,ground:0x3f9fb0,c:'#19a7a0'}];
/* Building kit for the tabletop look: free models, simple shapes, and baking many pieces into one so phones stay fast.
   Shapes are added to Kit.at (the current group). */
const Kit = (() => {
  const T = THREE, PI = Math.PI, col = h => new T.Color(h).convertSRGBToLinear();
  // Repeating soft noise, used for paint wear, wood grain and water.
  const N = 128, hash = (x, y, s) => { const v = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453; return v - Math.floor(v); };
  const px = new Uint8Array(N * N * 4);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) for (let c = 0; c < 3; c++) {
    let v = 0, amp = .5, f = 4 << c;
    for (let o = 0; o < 4; o++) { const u = x / N * f, w = y / N * f, i = Math.floor(u), j = Math.floor(w), a = u - i, b = w - j, p = a * a * (3 - 2 * a), q = b * b * (3 - 2 * b), h = (m, n) => hash(m % f, n % f, c * 9 + o); v += amp * ((h(i, j) * (1 - p) + h(i + 1, j) * p) * (1 - q) + (h(i, j + 1) * (1 - p) + h(i + 1, j + 1) * p) * q); amp /= 2; f *= 2; }
    px[(y * N + x) * 4 + c] = v / .9375 * 255; px[(y * N + x) * 4 + 3] = 255;
  }
  const noise = new T.DataTexture(px, N, N, T.RGBAFormat); noise.wrapS = noise.wrapT = T.RepeatWrapping; noise.magFilter = T.LinearFilter; noise.minFilter = T.LinearMipmapLinearFilter; noise.generateMipmaps = true; noise.needsUpdate = true;
  const time = { value: 0 }, night = { value: 0 };
  // Colors brighter than 1 are lamps and fires. They shine at night.
  const SHINE = '\n vec3 shine=vColor.rgb*step(1.05,max(vColor.r,max(vColor.g,vColor.b)))*tK*.55;';
  // Adds paint wear (or other code) to a material. `code` can read vW (world position), vL (position on the piece itself), tN (noise) and tM (time).
  function wear(m, code = 'diffuseColor.rgb*=.8+.4*texture2D(tN,vec2(vL.x+vL.z*.6,vL.z*.8+vL.y)*.33).g;') {
    m.onBeforeCompile = s => { s.uniforms.tN = { value: noise }; s.uniforms.tM = time; s.uniforms.tK = night; s.vertexShader = 'varying vec3 vW,vL;\n' + s.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vL=transformed;vW=(modelMatrix*vec4(transformed,1.)).xyz;'); s.fragmentShader = 'varying vec3 vW,vL;uniform sampler2D tN;uniform float tM,tK;\n' + s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n' + code + (m.vertexColors && m.isMeshStandardMaterial ? SHINE : '')).replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n' + (m.vertexColors && m.isMeshStandardMaterial ? ' totalEmissiveRadiance+=shine;' : '')); };
    m.customProgramCacheKey = () => code; return m;
  }
  const WEAR = 'diffuseColor.rgb*=.8+.4*texture2D(tN,vec2(vL.x+vL.z*.6,vL.z*.8+vL.y)*.33).g;';
  const paint = wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .55, side: T.DoubleSide }));
  const model = wear(new T.MeshStandardMaterial({ roughness: .6 }));
  const paintN = wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .75, side: T.DoubleSide }), WEAR), modelN = wear(new T.MeshStandardMaterial({ roughness: .7 }), WEAR);
  let info = null, bin = null; const cache = {};
  async function load() {
    const [j, b, t] = await Promise.all([fetch('assets/models.json').then(r => r.json()), fetch('assets/models.bin').then(r => r.arrayBuffer()), new Promise((ok, no) => new T.TextureLoader().load('assets/models.png', ok, 0, no))]);
    info = j; bin = b; t.encoding = T.sRGBEncoding; t.flipY = false; t.anisotropy = 4; for (const m of [model, modelN]) { m.map = t; m.needsUpdate = true; }
  }
  function geo(name) {
    if (cache[name]) return cache[name]; const d = info[name], g = new T.BufferGeometry();
    g.setAttribute('position', new T.BufferAttribute(new Float32Array(bin, d.p, d.n * 3), 3)); g.setAttribute('normal', new T.BufferAttribute(new Float32Array(new Int8Array(bin, d.m, d.n * 3)).map(v => v / 127), 3)); g.setAttribute('uv', new T.BufferAttribute(new Float32Array(bin, d.u, d.n * 2), 2)); g.setIndex(new T.BufferAttribute(new Uint16Array(bin, d.x, d.i), 1)); return cache[name] = g;
  }
  const K = { T, col, noise, wear, paint, model, time, night, load, nature: false, geo, info: n => info[n], at: null };
  // Pieces
  const add = K.add = (g, c, x = 0, y = 0, z = 0, f) => { const own = c && c.isMaterial, m = new T.Mesh(g, own ? c : K.nature ? paintN : paint); if (!own) m.userData.c = c; m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; f && f(m); K.at.add(m); return m; };
  K.put = (name, x, z, o = {}) => add(geo(name), K.nature || o.nature ? modelN : model, x, o.y || 0, z, m => { m.rotation.y = o.r || 0; m.scale.setScalar(o.s || 1); });
  K.box = (w, h, d, c, x = 0, y = 0, z = 0, r = 0, rz = 0) => add(new T.BoxGeometry(w, h, d), c, x, y + h / 2, z, o => o.rotation.set(0, r, rz));
  K.cyl = (a, b, h, c, x = 0, y = 0, z = 0, n = 14) => add(new T.CylinderGeometry(a, b, h, n), c, x, y + h / 2, z);
  K.cone = (r, h, c, x, y, z, n = 14) => K.cyl(0, r, h, c, x, y, z, n);
  K.ball = (r, c, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1) => add(new T.SphereGeometry(r, 16, 12), c, x, y, z, o => o.scale.set(sx, sy, sz));
  K.rod = (a, b, r, c) => { const A = new T.Vector3(...a), d = new T.Vector3(...b).sub(A), o = add(new T.CylinderGeometry(r, r, d.length(), 7), c); o.position.copy(A).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); return o; };
  K.tube = (p, r, c, n = 24) => add(new T.TubeGeometry(new T.CatmullRomCurve3(p.map(a => new T.Vector3(...a))), n, r, 8), c);
  K.group = (x, y, z, o, f) => { const p = K.at, g = new T.Group(); g.position.set(x, y, z); g.rotation.y = o.r || 0; g.scale.setScalar(o.s || 1); if (p) p.add(g); K.at = g; f(g); K.at = p; return g; };
  K.dome = (r, c, x = 0, y = 0, z = 0, sy = 1) => add(new T.SphereGeometry(r, 20, 9, 0, PI * 2, 0, PI / 2), c, x, y, z, o => o.scale.y = sy);
  K.lathe = (pts, c, x = 0, y = 0, z = 0, n = 18) => add(new T.LatheGeometry(pts.map(p => new T.Vector2(...p)), n), c, x, y, z);
  K.gable = (w, h, d, c, x = 0, y = 0, z = 0, r = 0) => { const s = new T.Shape(); s.moveTo(-d / 2, 0); s.lineTo(0, h); s.lineTo(d / 2, 0); s.closePath(); const g = new T.ExtrudeGeometry(s, { depth: w, bevelEnabled: false }); g.translate(0, 0, -w / 2); g.rotateY(PI / 2); return add(g, c, x, y, z, o => o.rotation.y = r); };
  // Sweeping roof with raised corners
  K.sweep = (w, d, h, c, x = 0, y = 0, z = 0, top = .12, up = .28) => { const n = 9, g = new T.PlaneGeometry(2, 2, n * 2, n * 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const a = p.getX(i), b = p.getY(i), m = Math.max(Math.abs(a), Math.abs(b)), k = Math.min(Math.abs(a), Math.abs(b)), q = Math.max(0, (m - top) / (1 - top)); p.setXYZ(i, a * w / 2, h * Math.pow(1 - q, 1.7) + up * Math.pow(m, 4) * Math.pow(k, 5), -b * d / 2); } g.computeVertexNormals(); add(g, c, x, y, z); add(g.clone(), '#5a3322', x, y - .04, z); };
  K.shell = (r, c, x, y, z) => { const g = new T.SphereGeometry(r, 42, 10, 0, PI * 2, 0, PI / 2), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const k = 1 + .09 * Math.cos(Math.atan2(p.getZ(i), p.getX(i)) * 14); p.setXYZ(i, p.getX(i) * k, p.getY(i) * 1.05, p.getZ(i) * k); } g.computeVertexNormals(); return add(g, c, x, y, z); };
  K.rock = (x, y, z, r, c) => add(new T.DodecahedronGeometry(r, 1), c, x, y + r * .3, z, o => { const g = o.geometry, p = g.attributes.position; for (let i = 0; i < p.count; i++) { const k = .8 + .4 * vn(p.getX(i) * 9 + 5 + x, p.getY(i) * 9 + p.getZ(i) * 7); p.setXYZ(i, p.getX(i) * k, p.getY(i) * k * .8, p.getZ(i) * k); } g.computeVertexNormals(); });
  K.palm = (x, y, z, s, turn) => K.group(x, y, z, { s, r: turn }, () => { K.tube([[0, 0, 0], [.08, .5, 0], [.22, 1, .05], [.45, 1.45, .08]], .055, '#94683f', 9); for (let i = 0; i < 8; i++) { const a = i * PI / 4 + .2, g = new T.PlaneGeometry(.95, .26, 6, 2), p = g.attributes.position; for (let j = 0; j < p.count; j++) { const u = (p.getX(j) + .475) / .95; p.setXYZ(j, u * .95, .24 * Math.sin(u * 2.2) - .62 * u * u - Math.abs(p.getY(j)) * .5, p.getY(j) * Math.sin(Math.min(1, u * 1.1 + .12) * PI) * 1.25); } g.computeVertexNormals(); add(g, i % 2 ? '#4f8f3a' : '#62a545', .45, 1.45, .08, o => o.rotation.y = a); } for (let i = 0; i < 3; i++) K.ball(.075, '#6b4423', .45 + Math.cos(i * 2) * .1, 1.38, .08 + Math.sin(i * 2) * .1); });
  // Striped cloth roof on four posts
  K.stall = (w, d, a, b, x, z, r = 0, h = .55) => K.group(x, 0, z, { r }, () => { for (const p of [-1, 1]) for (const q of [-1, 1]) K.cyl(.02, .02, h + (q < 0 ? .1 : -.04), '#6b4424', p * w * .45, 0, q * d * .42, 6); const n = 6; for (let i = 0; i < n; i++) add(new T.BoxGeometry(w / n, .025, d), i % 2 ? a : b, (i - n / 2 + .5) * w / n, h + .03, 0, o => o.rotation.x = .22); K.box(w * .85, .22, d * .4, '#8a5a34', 0, 0, .05); for (let i = 0; i < 4; i++) K.ball(.05, ['#c23f2e', '#e6b13c', '#5f8a3a', '#d8743a'][i], (i - 1.5) * w * .2, .25, .05); });
  // Simple boat hull, for buildings and props
  K.hull = o => { const n = 26, m = 10, v = [], ix = [], wd = u => o.W * Math.pow(Math.sin(PI * Math.min(1, Math.max(0, u * (1 - o.aft) + o.aft * .5))) + 1e-4, .6) * (u > .6 ? Math.pow(Math.max(0, 1 - (u - .6) / .4), .55) : 1), sheer = u => o.H + o.bow * Math.pow(Math.max(0, u - .5) * 2, 2.4) + o.stern * Math.pow(Math.max(0, .5 - u) * 2, 2.4), keel = u => -.25 + o.bow * .9 * Math.pow(Math.max(0, u - .62) / .38, 2.6) + o.stern * .6 * Math.pow(Math.max(0, .3 - u) / .3, 2.6);
    for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const u = i / n, a = PI * j / m, s = sheer(u), k = Math.min(keel(u), s - .03); v.push((u - .5) * o.L, s - (s - k) * Math.pow(Math.max(0, Math.sin(a)), .75), -Math.cos(a) * Math.max(.02, wd(u)) / 2); } for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * (m + 1) + j, b = a + m + 1; ix.push(a, b, a + 1, b, b + 1, a + 1); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); add(g, o.c);
    const dv = [], di = []; for (let i = 0; i <= n; i++) { const u = i / n, w = Math.max(.02, wd(u)) * .46; dv.push((u - .5) * o.L, sheer(u) - .1, -w, (u - .5) * o.L, sheer(u) - .1, w); } for (let i = 0; i < n; i++) di.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); const d = new T.BufferGeometry(); d.setAttribute('position', new T.Float32BufferAttribute(dv, 3)); d.setIndex(di); d.computeVertexNormals(); add(d, '#b98a55'); for (const s of [-1, 1]) K.tube([...Array(9)].map((_, i) => [(i / 8 - .5) * o.L, sheer(i / 8), s * Math.max(.02, wd(i / 8)) / 2]), .03, o.rail || '#5a3b25', 24); };
  // Joins every painted piece and every model piece of a group into two meshes. Anything with its own material stays as it is.
  // A color is '#rrggbb', or ['#rrggbb', 2] for something that glows
  const shade = c => Array.isArray(c) ? col(c[0]).multiplyScalar(c[1]) : col(c);
  K.bake = root => {
    root.updateMatrixWorld(true); const inv = root.matrixWorld.clone().invert(), out = new T.Group(), sets = [paint, model, paintN, modelN].map(m => [m, []]), m4 = new T.Matrix4(), v = new T.Vector3(), nm = new T.Matrix3();
    root.traverse(o => { if (!o.isMesh) return; const s = sets.find(q => q[0] === o.material); if (s) s[1].push(o); else { const c = o.clone(); m4.multiplyMatrices(inv, o.matrixWorld).decompose(c.position, c.quaternion, c.scale); out.add(c); } });
    for (const [mat, list] of sets) {
      if (!list.length) continue; const isP = mat === paint || mat === paintN; let n = 0, k = 0; for (const o of list) { n += o.geometry.attributes.position.count; k += o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count; }
      const P = new Float32Array(n * 3), M = new Float32Array(n * 3), X = new Float32Array(n * (isP ? 3 : 2)), I = new Uint32Array(k); let a = 0, b = 0;
      for (const o of list) {
        const g = o.geometry, p = g.attributes.position, q = g.attributes.normal, u = g.attributes.uv, own = g.attributes.color; m4.multiplyMatrices(inv, o.matrixWorld); nm.getNormalMatrix(m4); const c = isP && !own ? shade(o.userData.c) : null;
        for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(m4).toArray(P, (a + i) * 3); v.fromBufferAttribute(q, i).applyMatrix3(nm).normalize().toArray(M, (a + i) * 3); if (isP) own ? X.set([own.getX(i), own.getY(i), own.getZ(i)], (a + i) * 3) : c.toArray(X, (a + i) * 3); else X.set([u.getX(i), u.getY(i)], (a + i) * 2); }
        const ix = g.index, cnt = ix ? ix.count : p.count; for (let i = 0; i < cnt; i++) I[b + i] = a + (ix ? ix.getX(i) : i); a += p.count; b += cnt; if (isP) g.dispose();
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('normal', new T.BufferAttribute(M, 3)); g.setAttribute(isP ? 'color' : 'uv', new T.BufferAttribute(X, isP ? 3 : 2)); g.setIndex(new T.BufferAttribute(I, 1));
      const r = new T.Mesh(g, mat); r.castShadow = r.receiveShadow = true; out.add(r);
    }
    return out;
  };
  K.make = f => { K.at = null; return K.bake(K.group(0, 0, 0, {}, f)); };
  K.free = g => g.traverse(o => { if (o.isMesh && !Object.values(cache).includes(o.geometry)) { o.geometry.dispose(); if (![paint, model, paintN, modelN].includes(o.material)) { o.material.map && o.material.map.dispose(); o.material.dispose(); } } });
  K.canvas = (f, w = 256, h = 256) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; t.anisotropy = 4; return t; };
  // Terrain noise that is the same on every device
  const vn = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return (hash(i, j, 0) * (1 - a) + hash(i + 1, j, 0) * a) * (1 - b) + (hash(i, j + 1, 0) * (1 - a) + hash(i + 1, j + 1, 0) * a) * b; };
  K.vn = vn; K.fbm = (x, y) => vn(x, y) * .55 + vn(x * 2.1, y * 2.1) * .28 + vn(x * 4.3, y * 4.3) * .17;
  K.ease = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
  return K;
})();

/* Colors and names of the realms. Their buildings, plants and rooms are sculpted, see js/island/homes.js.
   Order: Mushroom forest, Greek and Roman, Chinese temple, Jungle, Desert, Viking, Pirate cove, Volcano forge, Sky islands, Undersea. */
const Realms = (() => {
  const gold = '#e0b040';
  // Ground: two grass colors, beach, rock and road
  const LAND = [['#3f7d4c', '#56945a', '#c9b98e', '#5e4d44', '#a58c6a'], ['#a9ad62', '#bdb873', '#ecdcb4', '#cbb794', '#d8c79e'], ['#86a95a', '#9bbd68', '#dcc99c', '#7d7468', '#c9b78a'], ['#4c8038', '#5f9640', '#d9c186', '#6b5a40', '#b59a62'], ['#dfb06a', '#e8bf7c', '#efd39b', '#c08a4e', '#c99a58'], ['#c3d3df', '#aebfcd', '#8f959a', '#6c7076', '#9a9890'], ['#93a653', '#a9b662', '#e6cd95', '#7b6a58', '#d3b57c'], ['#4a4142', '#5b4c4a', '#342f33', '#3a3134', '#7a6460'], ['#8cc266', '#a5d47a', '#cdb88f', '#9c8a78', '#e2d3a4'], ['#5b9a94', '#478088', '#c9b88a', '#6f8f8a', '#d8c79a']];
  // Wall, roof, trim and cloth, for small things such as the signs on empty spots
  const STYLE = [{ wall: '#efe0c4', wall2: '#b9a3d6', roof: '#c8372f', wood: '#6b4a36', trim: '#e6b84a', floor: '#8f6f50', cloth: ['#7a3fb0', '#f3e6cf'] }, { wall: '#f3ecdf', wall2: '#ddd2bd', roof: '#c4613a', wood: '#c9a878', trim: gold, floor: '#d9cbb0', cloth: ['#b5402a', '#f7f1e3'] }, { wall: '#efe2cc', wall2: '#a8261f', roof: '#2c5f55', wood: '#8c2a20', trim: gold, floor: '#8a5a3a', cloth: ['#c8412c', '#f0d9a0'] }, { wall: '#a97b48', wall2: '#8f927a', roof: '#c7a653', wood: '#8a6238', trim: '#6f8f4a', floor: '#7d6a4a', cloth: ['#5fae4a', '#e8d48a'] }, { wall: '#ecca92', wall2: '#cf9c5a', roof: '#2f9c9a', wood: '#a9743c', trim: '#e6b13c', floor: '#d7a665', cloth: ['#c23f2e', '#f4e8cf'] }, { wall: '#7a5134', wall2: '#8f959a', roof: '#54402f', wood: '#5d3c25', trim: '#c9a063', floor: '#6b4a30', cloth: ['#b8392e', '#f1e9d8'] }, { wall: '#94693f', wall2: '#5a3b25', roof: '#c5a557', wood: '#5a3b25', trim: gold, floor: '#8a6440', cloth: ['#22222a', '#c0392b'] }, { wall: '#4b4650', wall2: '#2f2b33', roof: '#6b3226', wood: '#5c4636', trim: '#c9803c', floor: '#3f383c', cloth: ['#b5381f', '#2f2b33'] }, { wall: '#f4f2ee', wall2: '#cfe2f2', roof: '#4d97d8', wood: '#c9a878', trim: '#e6b84a', floor: '#dfe6ec', cloth: ['#4d97d8', '#f7f3ea'] }, { wall: '#f7efe6', wall2: '#f3d5cf', roof: '#f0a4b4', wood: '#2fb0a6', trim: '#e8c56a', floor: '#8fc7bd', cloth: ['#2fb0a6', '#f7d5dc'] }];
  /* The main house has the same name in every realm */
  const HALL = Array(10).fill('Realm House');
  const DOCKS = [['#6b4a36', '#8f6a4c'], ['#b8a47c', '#d8c79e'], ['#8c2a20', '#a8543c'], ['#8a6238', '#b48a52'], ['#a9743c', '#d0a062'], ['#5d3c25', '#7a5134'], ['#5a3b25', '#7d5636'], ['#2f2b33', '#4b4650'], ['#c9a878', '#e8d8a8'], ['#2fb0a6', '#e8c56a']];
  return { LAND, STYLE, HALL, DOCKS };
})();
const buildName = (r, t) => t == 'hall' ? Realms.HALL[r] : BUILD[t].n;

/* Player characters. The shapes come from tools/studio and are packed in assets/beans.
   A look is { sk, hc, h, f, o, c }: skin color, hair color, hair, face, costume, and changed colors for each costume.
   Everyone else gets it as one line of text (`lk`), made by pack() and checked by read(). Nothing from another player is used unchecked. */
const Folk = (() => {
  const T = THREE, SIZE = .6, DIR = 'assets/beans/', hexOk = h => /^[0-9a-f]{6}$/.test(h), idOk = i => /^[a-z]{2,14}$/.test(i), files = {};
  /* Only add hair and faces at the end of these lists, because saves keep the number */
  const HAIR = ['Quiff', 'Short', 'Side sweep', 'Long', 'Ponytail', 'Curly', 'Buns', 'Mohawk', 'Braids', 'Bald'], FACES = ['Smirk', 'Big smile', 'Lashes', 'Freckles', 'Happy', 'Moustache', 'Big beard'];
  const SKINS = ['fbdcc2', 'f0b58c', 'd99a6c', 'a96b42', '7a4a2e', '4f2f1e', 'b9d48a', 'c9b4ea'], HAIRC = ['1f1712', '5a2f1a', '8a5230', 'c8722e', 'e8c56a', 'c9c9cc', 'c8372f', 'd86a9a', '8a5ac0', '3f7ac0', '3f8a4a'], CLOTH = ['f1e2c2', 'ffffff', 'd63a2c', 'e2933a', 'f2c84a', '5f8a45', '2f9c94', '3f6fb0', '6a3fb0', 'd86a9a', '7a5a3a', '2c2a30'];
  const COST = [0, 100, 250, 600, 1500], TIER = ['Starter', 'Common', 'Rare', 'Epic', 'Legendary'];
  const FACE = { Eyes: '17120f', Shine: 'ffffff', Shine2: '8f7a70', Mouth: '7a2f28', Teeth: 'ffffff', Freckles: 'b0704a', Cheeks: 'f0917e' }, BRIGHT = { Glow: 1.5, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.25, Spark: 1.5 };
  /* What moves in a face during an emote: 1 the eyes, 2 the brows, 3 the mouth (js/emotes.js) */
  const FMOVE = { Eyes: 1, Shine: 1, Shine2: 1, Hair: 2, Mouth: 3 };
  let data = null;
  async function load() { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('characters'); return r.json(); }); get('shared-s').catch(() => {}); }
  /* Files are fetched once. A failed one is tried again a few times. */
  function get(n) { const f = files[n]; if (f) return f.p; const o = files[n] = { b: null }; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).then(b => o.b = b).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return o.p = go(1); }
  const fits = r => data.realms[r].fits, fit = (r, id) => fits(r).find(f => f.id === id) || fits(r)[0];
  const fresh = () => ({ sk: SKINS[1], hc: HAIRC[1], h: 0, f: 0, o: 'starter', c: {} }), int = (v, n) => Number.isInteger(v) && v >= 0 && v < n ? v : 0;
  /* Checks a saved look. Older saves had a text here; those start with a new look. */
  function clean(l) { const o = fresh(); if (!l || typeof l != 'object') return o; if (hexOk(l.sk)) o.sk = l.sk; if (hexOk(l.hc)) o.hc = l.hc; o.h = int(l.h, HAIR.length); o.f = int(l.f, FACES.length); if (idOk(l.o)) o.o = l.o; for (const [k, m] of Object.entries(l.c && typeof l.c == 'object' ? l.c : {}).slice(0, 30)) if (idOk(k) && m && typeof m == 'object') { const q = Object.entries(m).filter(([s, h]) => /^\w{2,12}$/.test(s) && hexOk(h)).slice(0, 20); if (q.length) o.c[k] = Object.fromEntries(q); } return o; }
  const owned = a => ['starter', ...new Set((Array.isArray(a) ? a : []).filter(i => typeof i == 'string' && idOk(i) && i != 'starter').slice(0, 40))];
  const pack = l => [l.sk, l.hc, l.h, l.f, l.o, Object.entries(l.c[l.o] || {}).map(q => q.join(':')).join()].join('|');
  const read = s => { const a = typeof s == 'string' && s.length < 700 ? s.split('|') : []; if (a.length != 6) return fresh(); const l = clean({ sk: a[0], hc: a[1], h: +a[2], f: +a[3], o: a[4], c: { [a[4]]: Object.fromEntries(a[5].split(',').map(q => q.split(':'))) } }); if (a[3] == '-1') l.f = -1; return l; };
  const stand = id => [ 'c9a77c', '1f1712', HAIR.indexOf('Bald'), -1, id, ''].join('|');
  /* What a character is made of: [slots, place in the file, points, triangles, file] */
  function parts(r, l, fine) {
    const f = fit(r, l.o), S = data.shared, L = [S.head]; if (l.f >= 0) L.push(S.face[FACES[l.f]]); if (f.hands) L.push(S.hands); if (HAIR[l.h] != 'Bald' && f.hat < 2) L.push((f.hat ? S.under : S.hair)[HAIR[l.h]]);
    const n = data.realms[r].id + '-' + f.id; return [...L.map(d => fine ? [d.s, 0, ...d.b, d.f] : [d.s, ...d.l, 'shared-s']), fine ? [f.s, 0, ...f.b, n] : [f.s, 0, ...f.l, n + '-s']];
  }
  /* One mesh for the whole character, so it is drawn in one go. Arms and legs bend with bones. */
  function shape(r, l, P) {
    const face0 = l.f >= 0 ? data.shared.face[FACES[l.f]].s : 0, f = fit(r, l.o), C = { ...FACE, Skin: l.sk, Hair: l.hc }; for (const k in f.colors) C[k] = f.colors[k].slice(1); Object.assign(C, Object.fromEntries(Object.entries(l.c[f.id] || {}).filter(([k]) => k in f.colors)));
    let n = 0, t = 0; for (const p of P) { n += p[2]; t += p[3]; } const X = new Float32Array(n * 3), M = new Int8Array(n * 3), K = new Float32Array(n * 3), B = new Uint8Array(n * 4), F = new Uint8Array(n), W = new Uint8Array(n * 4), I = new Uint32Array(t * 3); let a = 0, b = 0;
    for (const [slots, at, v, tri, file] of P) {
      const buf = files[file].b, o1 = at + tri * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, ix = new Uint16Array(buf, at, tri * 3), x = new Int16Array(buf, o1, v * 3), s = new Uint8Array(buf, o3, v), w = new Uint8Array(buf, o3 + v, v), bn = new Uint8Array(buf, o3 + v * 2, v), pal = slots.map(k => { const c = Kit.col('#' + (C[k] || '888888')).multiplyScalar(BRIGHT[k] || 1); return [c.r, c.g, c.b]; });
      for (let i = 0; i < v * 3; i++) X[a * 3 + i] = x[i] / 32767 * 1.6; M.set(new Int8Array(buf, o2, v * 3), a * 3); for (let i = 0; i < v; i++) { const q = (a + i) * 4; K.set(pal[s[i]], (a + i) * 3); B[q] = bn[i]; if (slots === face0) F[a + i] = FMOVE[slots[s[i]]] || 0; W[q] = w[i]; W[q + 1] = 255 - w[i]; } for (let i = 0; i < tri * 3; i++) I[b + i] = a + ix[i]; a += v; b += tri * 3;
    }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(X, 3)); g.setAttribute('normal', new T.BufferAttribute(M, 3, true)); g.setAttribute('color', new T.BufferAttribute(K, 3)); g.setAttribute('skinIndex', new T.BufferAttribute(B, 4)); g.setAttribute('skinWeight', new T.BufferAttribute(W, 4, true)); g.setIndex(new T.BufferAttribute(I, 1)); g.userData = { face: F, hands: !!f.hands, skin: C.Skin }; return g;
  }
  /* Makes a character. It appears as soon as its files are there: first the light version, then the sharp one if `fine`. */
  function person(r, key, fine, then) {
    const g = new T.Group(), body = new T.Group(), l = read(key), bone = (x, y) => { const b = new T.Bone(); b.position.set(x, y, 0); return b; }, b = [new T.Bone(), bone(-.19, .465), bone(.19, .465), bone(-.092, .25), bone(.092, .25)]; for (let i = 1; i < 5; i++) b[0].add(b[i]); b[0].updateMatrixWorld(true); const sk = new T.Skeleton(b), mat = new T.MeshStandardMaterial({ vertexColors: true, roughness: .62, skinning: true }), u = g.userData = { A: [b[1], b[2]], L: [b[3], b[4]], mesh: null, dead: false, sk, mat, level: 0 };
    body.add(b[0]); body.scale.setScalar(SIZE); g.add(body);
    const show = lv => { if (u.dead || u.level >= lv) return; u.level = lv; const m = new T.SkinnedMesh(shape(r, l, parts(r, l, lv > 1)), mat); m.castShadow = !!then; m.receiveShadow = true; m.bind(sk, new T.Matrix4()); if (u.mesh) { body.remove(u.mesh); u.mesh.geometry.dispose(); } body.add(u.mesh = m); then && then(); };
    const want = lv => { const N = [...new Set(parts(r, l, lv > 1).map(p => p[4]))]; if (N.every(n => files[n]?.b)) show(lv); else Promise.all(N.map(get)).then(() => show(lv)).catch(() => {}); };
    if (fine) want(2); want(1); return g;
  }
  const free = g => { const u = g.userData; u.dead = true; if (u.em) Emote.drop(u); u.mesh?.geometry.dispose(); u.mat?.dispose(); u.sk?.dispose(); };
  /* Parts of a costume that can change color: [slot, name, original color] */
  const slots = (r, id) => Object.entries(fit(r, id).colors).filter(([k]) => data.parts[k]).map(([k, h]) => [k, data.parts[k], h.slice(1)]);
  return { load, HAIR, FACES, SKINS, HAIRC, CLOTH, COST, TIER, fits, fit, fresh, clean, owned, pack, read, stand, person, free, slots };
})();

/* Ships. Every realm has five: a free starter and four to buy at the market. The shapes come from tools/studio and are packed in assets/ships.
   A ship is saved by its id (my.ship). Owned ships are in my.ships, and damage is kept for each ship apart (my.dmg). The bow points toward +x. */
const Ships = (() => {
  const T = THREE, DIR = 'assets/ships/', files = {}, shapes = {}, COST = [0, 300, 800, 2000, 5000], TIER = ['Starter', 'Common', 'Rare', 'Epic', 'Legendary'], STATS = ['Toughness', 'Speed', 'Cargo', 'Weapons'];
  const BRIGHT = { Glow: 1.5, Lava: 1.35, Core: 1.4, Fire: 1.3, Flame: 1.3, Bolt: 1.25 }, idOk = i => typeof i == 'string' && /^[a-z]{2,14}$/.test(i);
  let data = null, mat = null;
  async function load() { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('ships'); return r.json(); }); }
  /* Files are fetched once. A failed one is tried again a few times. */
  function get(n) { if (files[n]) return files[n]; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return files[n] = go(1); }
  const list = r => data.realms[r], one = (r, id) => list(r).find(s => s.id === id) || list(r)[0], tier = (r, id) => Math.max(0, list(r).findIndex(s => s.id === id));
  const clean = id => idOk(id) ? id : 'starter', owned = a => ['starter', ...new Set((Array.isArray(a) ? a : []).filter(i => idOk(i) && i != 'starter').slice(0, 40))];
  const cleanDmg = d => Object.fromEntries(Object.entries(d && typeof d == 'object' ? d : {}).filter(([k, v]) => idOk(k) && num(v) > 0).slice(0, 40).map(([k, v]) => [k, Math.min(8, v)]));
  function shape(s, d, b) {
    const [v, t] = d, o1 = t * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, x = new Int16Array(b, o1, v * 3), k = new Uint8Array(b, o3, v), X = new Float32Array(v * 3), C = new Float32Array(v * 3), pal = s.s.map(n => { const c = Kit.col(s.colors[n] || '#888888').multiplyScalar(BRIGHT[n] || 1); return [c.r, c.g, c.b]; });
    for (let i = 0; i < v * 3; i++) X[i] = x[i] / 32767 * 1.6 * s.size; for (let i = 0; i < v; i++) C.set(pal[k[i]], i * 3);
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(X, 3)); g.setAttribute('normal', new T.BufferAttribute(new Int8Array(b, o2, v * 3), 3, true)); g.setAttribute('color', new T.BufferAttribute(C, 3)); g.setIndex(new T.BufferAttribute(new Uint16Array(b, 0, t * 3), 1)); return g;
  }
  /* Makes a ship. It appears as soon as its file is there: first the light version, then the sharp one if `fine`. Shapes are shared, so nothing has to be thrown away. */
  function make(r, id, fine, then) {
    mat = mat || new T.MeshStandardMaterial({ vertexColors: true, roughness: .62 }); const s = one(r, id), g = new T.Group(), n = data.realms[r].key + '-' + s.id; let level = 0, mesh = null;
    const want = (lv, name, d) => (shapes[name] ? Promise.resolve(shapes[name]) : get(name).then(b => shapes[name] = shapes[name] || shape(s, d, b))).then(q => { if (level >= lv) return; level = lv; if (mesh) g.remove(mesh); mesh = new T.Mesh(q, mat); mesh.castShadow = !!then; mesh.receiveShadow = true; g.add(mesh); then && then(); }).catch(() => {});
    want(1, n + '-s', s.l); if (fine) want(2, n, s.b); const [x0, x1, w, wide, h] = s.box; g.userData.size = { L: x1 - x0, mid: (x0 + x1) / 2, W: w * 2, wide, h, helm: s.helm.slice(0, 3).map(q => q * s.size), crew: s.helm[3] * s.size }; return g;
  }
  return { async load() { await load(); ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'].forEach((k, i) => data.realms[i].key = k); }, COST, TIER, STATS, half: n => { const q = ['', '¼', '½', '¾'][Math.round(n % 1 * 4) % 4]; return (Math.floor(n) || (q ? '' : '0')) + q; }, list, one, tier, clean, owned, cleanDmg, make, size: (r, id) => one(r, id).box, stats: (r, id) => one(r, id).stats };
})();

/* Buildings, plants and rooms of the ten realms. The shapes come from tools/studio and are packed in assets/homes by pack_homes.py.
   Everything appears in a light version first. The sharp one is loaded and shown only for what is close, so phones stay fast. */
const Homes = (() => {
  const T = THREE, DIR = 'assets/homes/', files = {}, shapes = {}, BRIGHT = { Glow: 1.5, Lamp: 1.3, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.2, Teal: 1.15, Violet: 1.15 };
  /* What shines at night */
  const SHINE = { Glow: 1, Lamp: 1, Fire: 1, Core: 1, Lava: 1, Bolt: .6, Jelly: .5, Crys: .4 }, MUSH = { Teal: .9, Violet: .9 };
  const night = { value: 0 }; let data = null;
  const mat = new T.MeshStandardMaterial({ vertexColors: true, roughness: .66 });
  mat.onBeforeCompile = s => { s.uniforms.uN = night; s.vertexShader = 'attribute float aG;varying float vG;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n vG=aG;'); s.fragmentShader = 'uniform float uN;varying float vG;\n' + s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=vColor*vG*(.15+1.25*uN);'); };
  async function load() { data = await fetch(DIR + 'index.json', { cache: 'no-cache' }).then(r => { if (!r.ok) throw Error('homes'); return r.json(); }); }
  /* Files are fetched once. A failed one is tried again a few times. */
  function get(n) { if (files[n]) return files[n]; const go = k => fetch(DIR + n + '.bin?v=' + data.v).then(r => { if (!r.ok) throw Error(n); return r.arrayBuffer(); }).catch(e => { if (k > 3) { delete files[n]; throw e; } return new Promise(r => setTimeout(r, 1500 * k)).then(() => go(k + 1)); }); return files[n] = go(1); }
  /* The shops are packed smaller: zipped, with differences instead of numbers (squeeze in tools/studio/pack_gameshops.py). This turns one back into an ordinary piece. */
  const wide = {}, unzip = (n, [, v, t]) => wide[n] = wide[n] || get(n).then(async b => {
    const q = new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()), out = new ArrayBuffer(t * 6 + v * 10), I = new Uint16Array(out, 0, t * 3), X = new Int16Array(out, t * 6, v * 3), N = new Int8Array(out, t * 6 + v * 6, v * 3), tz = t * 3, vz = t * 6, vw = v * 3, nz = vz + v * 6; let a = 0;
    for (let i = 0; i < t; i++) { a = a + (q[i] | q[tz + i] << 8) & 0xffff; I[i * 3] = a; for (const k of [1, 2]) I[i * 3 + k] = a + (q[t * k + i] | q[tz + t * k + i] << 8); }
    for (let k = 0; k < 3; k++) for (let i = 0, x = 0, m = 0; i < v; i++) { X[i * 3 + k] = x = x + (q[vz + v * k + i] | q[vz + vw + v * k + i] << 8) << 16 >> 16; N[i * 3 + k] = m = m + q[nz + v * k + i] << 24 >> 24; }
    new Uint8Array(out, t * 6 + v * 9).set(q.subarray(nz + v * 3, nz + v * 4)); return out;
  }).catch(e => { delete wide[n]; throw e; });
  function shape(r, b, [at, v, t], slots, colors, size) {
    const o1 = at + t * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, x = new Int16Array(b, o1, v * 3), k = new Uint8Array(b, o3, v), X = new Float32Array(v * 3), C = new Float32Array(v * 3), G = new Uint8Array(v), pal = slots.map(n => { const c = Kit.col(colors[n] || '#888888').multiplyScalar(BRIGHT[n] || 1); return [c.r, c.g, c.b]; }), sh = slots.map(n => 255 * (SHINE[n] || r === 0 && MUSH[n] || 0)), q = 1.6 * size / 32767;
    for (let i = 0; i < v * 3; i++) X[i] = x[i] * q; for (let i = 0; i < v; i++) { C.set(pal[k[i]], i * 3); G[i] = sh[k[i]]; }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(X, 3)); g.setAttribute('normal', new T.BufferAttribute(new Int8Array(b, o2, v * 3), 3, true)); g.setAttribute('color', new T.BufferAttribute(C, 3)); g.setAttribute('aG', new T.BufferAttribute(G, 1, true)); g.setIndex(new T.BufferAttribute(new Uint16Array(b, at, t * 3), 1)); return g;
  }
  /* One shape from a file. Shapes are shared and kept. */
  const want = (r, file, id, d, slots, colors, size, z) => shapes[id] ? Promise.resolve(shapes[id]) : (z ? unzip(file, d) : get(file)).then(b => shapes[id] = shapes[id] || shape(r, b, d, slots, colors, size));
  const mesh = g => { const m = new T.Mesh(g, mat); m.castShadow = m.receiveShadow = true; return m; };
  /* A building. near(true) shows the sharp version as soon as it is there. */
  function building(r, t, l, then) {
    const R = data.realms[r], b = R.build[t], d = b.m[l - 1], g = new T.Group(), id = R.key + '-' + t + l; let low = null, hi = null, on = false, dead = false; const show = () => { if (low) low.visible = !(on && hi); if (hi) hi.visible = on; };
    want(r, d.file || R.key + '-s', id + '-s', d.l, d.s, b.colors, b.size * BIG).then(q => { if (dead) return; g.add(low = mesh(q)); show(); then && then(); }).catch(() => {});
    g.userData = { h: d.h * BIG, near(v) { if (v == on || dead) return; on = v; if (v && !hi) want(r, id, id, d.b, d.s, b.colors, b.size * BIG, d.z).then(q => { if (dead || hi) return; g.add(hi = mesh(q)); show(); then && then(); }).catch(() => {}); show(); then && then(); }, free() { dead = true; } }; return g;
  }
  /* The inside of a building, at full size. Furniture you cannot walk through comes as a small map (free()). */
  function room(r, t, l, then) {
    const R = data.realms[r], q = R.rooms[t], d = q.m[l - 1], g = new T.Group(), id = R.key + '-in-' + t + l, bits = Uint8Array.from(atob(d.g), c => c.charCodeAt(0)); let dead = false;
    want(r, id, id, d.b, d.s, q.colors, 2, d.z).then(s => { if (dead) return; g.add(mesh(s)); then && then(); }).catch(() => {});
    const P = []; for (let i = 0; i < q.o.length; i += 2) P.push([q.o[i] * 2, q.o[i + 1] * 2]); let front = 0; for (const p of P) front = Math.max(front, p[1]);
    const taken = (x, z) => { const i = Math.floor(x * 10 + 32), j = Math.floor(z * 10 + 32); return i < 0 || j < 0 || i > 63 || j > 63 || bits[j * 8 + (i >> 3)] >> (i & 7) & 1; };
    const inside = (x, z) => { let c = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const [a, b] = P[i], [e, f] = P[j]; if (b > z != f > z && x < (e - a) * (z - b) / (f - b) + a) c = !c; } return c; };
    const free = (x, z) => { for (let i = 0; i < 8; i++) { const a = i * .785, u = x + Math.cos(a) * .07, w = z + Math.sin(a) * .07; if (!inside(u, w) || taken(u, w)) return false; } return !taken(x, z); };
    const two = (a, ...more) => a && [a[0] * 2, a[1] * 2, ...more];
    return { g, front, free, taken, inside, yard: t == 'yard', outline: P, gable: q.gable || 0, throne: q.throne && { x: 0, z: q.throne[1] * 2, y: (.036 * l + .14) * 2 }, bed: q.bed && { x: q.bed[0] * 2, z: q.bed[1] * 2, a: q.bed[2] }, closet: q.closet && { x: q.closet[0] * 2, z: q.closet[1] * 2, a: q.closet[2] },
      stands: t == 'market' ? q.stands.map(([x, z]) => [x * 2, .166, z * 2]) : t == 'port' ? [0, 1, 2, 3].map(k => [(k - 1.5) * .84, .41, -.95, 1]) : [], keeper: Shops.has(t), stop() { dead = true; } };
  }
  /* Everything that grows on a home island, plus the lamps along its roads. Drawn in groups of the same kind. */
  function flora(l, list) {
    const R = data.realms[l.i], g = new T.Group(), kinds = R.plants.map((p, k) => ({ p, k, at: list.filter(q => q.k == k), low: null, hi: null })).filter(q => q.at.length), m4 = new T.Matrix4(), e = new T.Euler(), Q = new T.Quaternion(), v = new T.Vector3(), S = new T.Vector3(); let lx = 1e9, lz = 0, how = '';
    const cloud = (geo, n) => { const m = new T.InstancedMesh(geo, mat, n); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; m.count = 0; g.add(m); return m; };
    const put = (m, i, q) => { m4.compose(v.set(q.x, q.y, q.z), Q.setFromEuler(e.set(0, q.r, 0)), S.setScalar(q.s * l.S)); m.setMatrixAt(i, m4); };
    for (const q of kinds) want(l.i, R.key + '-plants-s', R.key + q.p.id + '-s', q.p.l, q.p.s, q.p.colors, q.p.size).then(s => { q.low = cloud(s, q.at.length); lx = 1e9; shade(); }).catch(() => {});
    let asked = false; const sharp = () => { if (asked) return; asked = true; for (const q of kinds) want(l.i, R.key + '-plants', R.key + q.p.id, q.p.b, q.p.s, q.p.colors, q.p.size).then(s => { q.hi = cloud(s, Math.min(28, q.at.length)); lx = 1e9; shade(); }).catch(() => {}); };
    /* mode: 'walk' (sharp ones around x, z), 'sail' (all light) or 'map' (light, and fewer) */
    function update(mode, x, z) {
      if (mode == 'walk') sharp(); if (mode == how && (mode != 'walk' || Math.hypot(x - lx, z - lz) < 1.5) && lx < 1e8) return; how = mode; lx = x; lz = z;
      for (const q of kinds) { let a = 0, b = 0; const n = mode == 'map' ? Math.ceil(q.at.length * (q.p.size > 1.8 ? 1 : .4)) : q.at.length, far2 = q.p.size > 1.8 ? 13 : 6.5; for (let i = 0; i < n; i++) { const o = q.at[i]; if (mode == 'walk' && q.hi && a < 28 && Math.hypot(o.x - x, o.z - z) < far2) put(q.hi, a++, o); else if (q.low) put(q.low, b++, o); } for (const [m, c] of [[q.hi, a], [q.low, b]]) if (m) { m.count = c; m.visible = c > 0; m.instanceMatrix.needsUpdate = true; } }
    }
    return { g, update, kinds };
  }
  /* A small thing that is the same in every realm */
  const shared = () => data.shared;
  function thing(n) { const g = new T.Group(), q = data.shared[n]; want(-1, q.f || n, n, q.b, q.s, q.colors, q.size).then(s => g.add(mesh(s))).catch(() => {}); return flat(g); }
  /* Where a pet stands in its house, in island units from the middle of the house */
  const petSpot = (r, l) => { const s = data.realms[r].build.pet.spots[l - 1]; return [s[0] * BIG, s[1] * BIG, s[2] * BIG]; };
  return { load, petSpot, shared, thing, night, mat, building, room, flora, plants: r => data.realms[r].plants, name: (r, t) => data.realms[r].build[t].name, has: r => !!data.realms[r] };
})();

/* What closes a room: full walls behind the sculpted ones, a ceiling with beams, and a door in front. Training yards are outdoors, so they get grass, plants and the sky instead.
   Walls are only painted on the inside. When a camera stands outside (trying on a costume), you look right through them. */
const Shells = (() => {
  const K = Kit, T = THREE, PI = Math.PI, made = {}; let inner = null;
  const mix = (a, b, k) => '#' + new T.Color(a).lerp(new T.Color(b), k).getHexString();
  /* A strip of wall between two lines of points, seen from the inside */
  function strip(A, B, c) { const v = [], ix = []; for (let i = 0; i < A.length; i++) v.push(...A[i], ...B[i]); for (let i = 0; i + 1 < A.length; i++) { const a = i * 2; ix.push(a, a + 2, a + 1, a + 1, a + 2, a + 3); } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); g.computeVertexNormals(); return K.add(g, c); }
  function build(r, q) {
    const s = Realms.STYLE[r], n = q.outline.length, H = 2.75, W = Math.max(...q.outline.map(p => p[0])), G = q.gable ? q.gable * 1.7 : 0, top = x => H + (G ? G * Math.max(0, 1 - Math.abs(x) / (W + .15)) : 0), apex = H + (G || 1);
    /* The outline a little farther out, closed, and turned so that the inside is in front */
    let P = q.outline.map((p, i) => { const a = q.outline[(i + n - 1) % n], b = q.outline[(i + 1) % n], u = b[0] - a[0], w = b[1] - a[1], d = Math.hypot(u, w) || 1; let nx = w / d, nz = -u / d; if (nx * p[0] + nz * p[1] < 0) { nx = -nx; nz = -nz; } return [p[0] + nx * .17, p[1] + nz * .17]; });
    let area = 0; P.forEach((p, i) => { const b = P[(i + 1) % n]; area += p[0] * b[1] - b[0] * p[1]; }); if (area < 0) P.reverse(); P = [...P, P[0]]; const len = [0]; for (let i = 1; i < P.length; i++) len.push(len[i - 1] + Math.hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1]));
    const L = len[n], at = d => { d = (d % L + L) % L; let i = 1; while (len[i] < d) i++; const k = (d - len[i - 1]) / (len[i] - len[i - 1] || 1), a = P[i - 1], b = P[i]; return [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, Math.atan2(-(b[1] - a[1]), b[0] - a[0])]; };
    /* the middle of the front, where the door is */
    let mid = 0, best = 1e9; for (let d = 0; d < L; d += .02) { const [x, z] = at(d), e = Math.abs(x) + (z < 0 ? 9 : 0); if (e < best) { best = e; mid = d; } }
    const low = mix(s.wall2, s.wood, .35), wall = mix(s.wall, s.wall2, .3), roof = mix(s.roof, s.wall, .35), y = (h, o = 0) => P.map(p => [p[0] * (1 - o), typeof h == 'function' ? h(p[0]) : h, p[1] * (1 - o)]);
    const skin = K.make(() => { strip(y(-.1), y(.62), low); strip(y(.62), y(x => top(x)), wall); strip(y(.6, .012), y(.7, .012), s.trim); strip(y(x => top(x) - .2, .012), y(x => top(x), .012), s.wood);
      const v = [0, apex, 0], ix = []; for (const p of P) v.push(p[0], top(p[0]), p[1]); for (let i = 1; i < P.length; i++) ix.push(0, i, i + 1); const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); const f = g.toNonIndexed(); f.computeVertexNormals(); K.add(f, roof); });
    const m = Math.round(L / 1.25), wood = K.make(() => { for (let i = 0; i < m; i++) { const [x, z, a] = at(mid + (i + .5) * L / m), h = top(x); K.group(x, 0, z, { r: a }, () => K.box(.13, h, .12, s.wood)); K.rod([x * .985, h - .06, z * .985], [0, apex - .06, 0], .045, s.wood); }
      K.ball(.13, s.trim, 0, apex - .1, 0); K.cyl(.012, .012, apex - 2.35, s.trim, 0, 2.3, 0, 6); K.add(new T.TorusGeometry(.5, .025, 6, 28), s.trim, 0, 2.3, 0, o => o.rotation.x = PI / 2); for (let i = 0; i < 6; i++) { const a = i * PI / 3, x = Math.cos(a) * .5, z = Math.sin(a) * .5; K.rod([x, 2.3, z], [0, 2.62, 0], .008, s.trim); K.cyl(.035, .025, .06, s.trim, x, 2.3, z, 8); K.ball(.055, ['#ffcf6a', 1.7], x, 2.41, z, 1, 1.25, 1); }
      const [dx, dz, da] = at(mid); K.group(dx, 0, dz, { r: da }, () => { K.box(1.02, 1.62, .1, s.wood, 0, 0, .05); K.cyl(.51, .51, .1, s.wood, 0, 1.57, .05, 24).rotation.x = PI / 2; K.box(.84, 1.58, .06, mix(s.wood, '#c98a4a', .45), 0, 0, .1); K.cyl(.42, .42, .06, mix(s.wood, '#c98a4a', .45), 0, 1.55, .1, 24).rotation.x = PI / 2; for (const h of [.35, 1.2]) K.box(.84, .07, .03, s.trim, 0, h, .14); K.ball(.045, s.trim, .3, .8, .16); K.box(1.0, .03, .5, s.cloth[0], 0, .01, .42); });
      for (const d of [-1.5, 1.5]) { const [x, z, a] = at(mid + d); K.group(x, 0, z, { r: a }, () => { K.box(.6, .84, .06, s.wood, 0, 1.0, .02); K.box(.48, .72, .04, ['#cfe6f0', 1.12], 0, 1.06, .05); K.box(.48, .04, .03, s.wood, 0, 1.4, .08); K.box(.04, .72, .03, s.wood, 0, 1.06, .08); }); } });
    inner = inner || K.wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .75 })); skin.children.forEach(o => { o.material = inner; }); /* a doorstep, so there is always floor in the picture */const step = K.make(() => K.add(new T.CircleGeometry(9, 40).rotateX(-PI / 2), mix(s.floor, '#000000', .25), 0, -.17, 0)); const g = new T.Group(); for (const o of [skin, wood, step]) { flat(o); g.add(o); } g.userData.wood = wood; return g;
  }
  /* Around a training yard: grass, the plants of the realm, and the sea far away */
  function outside(r) {
    const g = new T.Group(), c = Realms.LAND[r], disc = K.make(() => { K.add(new T.CircleGeometry(34, 60).rotateX(-PI / 2), c[0], 0, -.09, 0); K.add(new T.RingGeometry(34, 38, 60).rotateX(-PI / 2), c[2], 0, -.1, 0); K.add(new T.RingGeometry(38, 900, 60).rotateX(-PI / 2), '#0b5f7a', 0, -.12, 0); }), q = rng(r * 31 + 3), list = [], P = Homes.plants(r).map((p, k) => [p, k]).filter(([p]) => p.id != 'lamp'); flat(disc); g.add(disc);
    for (let i = 0; i < 90; i++) { const a = q() * TAU, d = 4.6 + 27 * Math.sqrt(q()), [p, k] = P[Math.floor(q() * P.length)], big = p.size > 1.8; if (big && d < 14) continue; list.push({ k, x: Math.cos(a) * d, y: -.09, z: Math.sin(a) * d, s: (big ? 2.6 : 2.1) * (.8 + q() * .5), r: q() * TAU }); }
    const f = Homes.flora({ i: r, S: 1 }, list); g.add(f.g); f.update('sail', 0, 0); g.userData.flora = f; return g;
  }
  return { get(r, t, q) { const k = r + t; return made[k] = made[k] || (t == 'yard' ? outside(r) : build(r, q)); } };
})();

return { store, fetch, rng, TAU, REALMS, Kit, Realms, Folk, Ships, Homes, Shells, KEYS: ["mushroom", "greek", "china", "jungle", "desert", "viking", "pirate", "volcano", "sky", "sea"], start: () => Promise.all([Folk.load(), Ships.load(), Homes.load()]) };
})();
