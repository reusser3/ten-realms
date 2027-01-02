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
  const K = { T, col, noise, wear, paint, model, paintN, modelN, time, night, load, nature: false, /* fewer corners, for something you only see from far away */ lite: false, geo, info: n => info[n], at: null };
  // Pieces
  const add = K.add = (g, c, x = 0, y = 0, z = 0, f) => { const own = c && c.isMaterial, m = new T.Mesh(g, own ? c : K.nature ? paintN : paint); if (!own) m.userData.c = c; m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; f && f(m); K.at.add(m); return m; };
  K.put = (name, x, z, o = {}) => add(geo(name), K.nature || o.nature ? modelN : model, x, o.y || 0, z, m => { m.rotation.y = o.r || 0; m.scale.setScalar(o.s || 1); });
  K.box = (w, h, d, c, x = 0, y = 0, z = 0, r = 0, rz = 0) => add(new T.BoxGeometry(w, h, d), c, x, y + h / 2, z, o => o.rotation.set(0, r, rz));
  K.cyl = (a, b, h, c, x = 0, y = 0, z = 0, n = 14) => add(new T.CylinderGeometry(a, b, h, K.lite ? 5 : n), c, x, y + h / 2, z);
  K.cone = (r, h, c, x, y, z, n = 14) => K.cyl(0, r, h, c, x, y, z, n);
  K.ball = (r, c, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1) => add(K.lite ? new T.SphereGeometry(r, 7, 5) : new T.SphereGeometry(r, 16, 12), c, x, y, z, o => o.scale.set(sx, sy, sz));
  K.rod = (a, b, r, c) => { const A = new T.Vector3(...a), d = new T.Vector3(...b).sub(A), o = add(new T.CylinderGeometry(r, r, d.length(), 7), c); o.position.copy(A).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); return o; };
  K.tube = (p, r, c, n = 24) => add(new T.TubeGeometry(new T.CatmullRomCurve3(p.map(a => new T.Vector3(...a))), K.lite ? Math.ceil(n / 2.5) : n, r, K.lite ? 5 : 8), c);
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
