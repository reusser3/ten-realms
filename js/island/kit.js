/* Building kit for the tabletop look: free models, simple shapes, and baking many pieces into one so phones stay fast.
   Used by the island pages. Shapes are added to Kit.at (the current group). */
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
  const time = { value: 0 };
  // Adds paint wear (or other code) to a material. `code` can read vW (world position), vL (position on the piece itself), tN (noise) and tM (time).
  function wear(m, code = 'diffuseColor.rgb*=.8+.4*texture2D(tN,vec2(vL.x+vL.z*.6,vL.z*.8+vL.y)*.33).g;') {
    m.onBeforeCompile = s => { s.uniforms.tN = { value: noise }; s.uniforms.tM = time; s.vertexShader = 'varying vec3 vW,vL;\n' + s.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vL=transformed;vW=(modelMatrix*vec4(transformed,1.)).xyz;'); s.fragmentShader = 'varying vec3 vW,vL;uniform sampler2D tN;uniform float tM;\n' + s.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n' + code); };
    m.customProgramCacheKey = () => code; return m;
  }
  const paint = wear(new T.MeshStandardMaterial({ vertexColors: true, roughness: .55, side: T.DoubleSide }));
  const model = wear(new T.MeshStandardMaterial({ roughness: .6 }));
  let info = null, bin = null; const cache = {};
  async function load() {
    const [j, b, t] = await Promise.all([fetch('assets/models.json').then(r => r.json()), fetch('assets/models.bin').then(r => r.arrayBuffer()), new Promise((ok, no) => new T.TextureLoader().load('assets/models.png', ok, 0, no))]);
    info = j; bin = b; t.encoding = T.sRGBEncoding; t.flipY = false; t.anisotropy = 4; model.map = t; model.needsUpdate = true;
  }
  function geo(name) {
    if (cache[name]) return cache[name]; const d = info[name], g = new T.BufferGeometry();
    g.setAttribute('position', new T.BufferAttribute(new Float32Array(bin, d.p, d.n * 3), 3)); g.setAttribute('normal', new T.BufferAttribute(new Float32Array(new Int8Array(bin, d.m, d.n * 3)).map(v => v / 127), 3)); g.setAttribute('uv', new T.BufferAttribute(new Float32Array(bin, d.u, d.n * 2), 2)); g.setIndex(new T.BufferAttribute(new Uint16Array(bin, d.x, d.i), 1)); return cache[name] = g;
  }
  const K = { T, col, noise, wear, paint, model, time, load, geo, info: n => info[n], at: null };
  // Pieces
  const add = K.add = (g, c, x = 0, y = 0, z = 0, f) => { const own = c && c.isMaterial, m = new T.Mesh(g, own ? c : paint); if (!own) m.userData.c = c; m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; f && f(m); K.at.add(m); return m; };
  K.put = (name, x, z, o = {}) => add(geo(name), model, x, o.y || 0, z, m => { m.rotation.y = o.r || 0; m.scale.setScalar(o.s || 1); });
  K.box = (w, h, d, c, x = 0, y = 0, z = 0, r = 0, rz = 0) => add(new T.BoxGeometry(w, h, d), c, x, y + h / 2, z, o => o.rotation.set(0, r, rz));
  K.cyl = (a, b, h, c, x = 0, y = 0, z = 0, n = 14) => add(new T.CylinderGeometry(a, b, h, n), c, x, y + h / 2, z);
  K.cone = (r, h, c, x, y, z, n = 14) => K.cyl(0, r, h, c, x, y, z, n);
  K.ball = (r, c, x = 0, y = 0, z = 0, sx = 1, sy = 1, sz = 1) => add(new T.SphereGeometry(r, 16, 12), c, x, y, z, o => o.scale.set(sx, sy, sz));
  K.rod = (a, b, r, c) => { const A = new T.Vector3(...a), d = new T.Vector3(...b).sub(A), o = add(new T.CylinderGeometry(r, r, d.length(), 7), c); o.position.copy(A).addScaledVector(d, .5); o.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), d.normalize()); return o; };
  K.tube = (p, r, c, n = 24) => add(new T.TubeGeometry(new T.CatmullRomCurve3(p.map(a => new T.Vector3(...a))), n, r, 8), c);
  K.group = (x, y, z, o, f) => { const p = K.at, g = new T.Group(); g.position.set(x, y, z); g.rotation.y = o.r || 0; g.scale.setScalar(o.s || 1); if (p) p.add(g); K.at = g; f(g); K.at = p; return g; };
  // Joins every painted piece and every model piece of a group into two meshes. Anything with its own material stays as it is.
  K.bake = root => {
    root.updateMatrixWorld(true); const inv = root.matrixWorld.clone().invert(), out = new T.Group(), sets = [[paint, []], [model, []]], m4 = new T.Matrix4(), v = new T.Vector3(), nm = new T.Matrix3();
    root.traverse(o => { if (!o.isMesh) return; const s = sets.find(q => q[0] === o.material); if (s) s[1].push(o); else { const c = o.clone(); m4.multiplyMatrices(inv, o.matrixWorld).decompose(c.position, c.quaternion, c.scale); out.add(c); } });
    for (const [mat, list] of sets) {
      if (!list.length) continue; let n = 0, k = 0; for (const o of list) { n += o.geometry.attributes.position.count; k += o.geometry.index ? o.geometry.index.count : o.geometry.attributes.position.count; }
      const P = new Float32Array(n * 3), M = new Float32Array(n * 3), X = new Float32Array(n * (mat === paint ? 3 : 2)), I = new Uint32Array(k); let a = 0, b = 0;
      for (const o of list) {
        const g = o.geometry, p = g.attributes.position, q = g.attributes.normal, u = g.attributes.uv, own = g.attributes.color; m4.multiplyMatrices(inv, o.matrixWorld); nm.getNormalMatrix(m4); const c = mat === paint && !own ? col(o.userData.c) : null;
        for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(m4).toArray(P, (a + i) * 3); v.fromBufferAttribute(q, i).applyMatrix3(nm).normalize().toArray(M, (a + i) * 3); if (mat === paint) own ? X.set([own.getX(i), own.getY(i), own.getZ(i)], (a + i) * 3) : c.toArray(X, (a + i) * 3); else X.set([u.getX(i), u.getY(i)], (a + i) * 2); }
        const ix = g.index, cnt = ix ? ix.count : p.count; for (let i = 0; i < cnt; i++) I[b + i] = a + (ix ? ix.getX(i) : i); a += p.count; b += cnt; if (mat === paint) g.dispose();
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(P, 3)); g.setAttribute('normal', new T.BufferAttribute(M, 3)); g.setAttribute(mat === paint ? 'color' : 'uv', new T.BufferAttribute(X, mat === paint ? 3 : 2)); g.setIndex(new T.BufferAttribute(I, 1));
      const r = new T.Mesh(g, mat); r.castShadow = r.receiveShadow = true; out.add(r);
    }
    return out;
  };
  K.make = f => { K.at = null; return K.bake(K.group(0, 0, 0, {}, f)); };
  K.free = g => g.traverse(o => { if (o.isMesh && !Object.values(cache).includes(o.geometry)) { o.geometry.dispose(); if (o.material !== paint && o.material !== model) { o.material.map && o.material.map.dispose(); o.material.dispose(); } } });
  K.canvas = (f, w = 256, h = 256) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.encoding = T.sRGBEncoding; t.anisotropy = 4; return t; };
  // Terrain noise that is the same on every device
  const vn = (x, y) => { const i = Math.floor(x), j = Math.floor(y), u = x - i, v = y - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return (hash(i, j, 0) * (1 - a) + hash(i + 1, j, 0) * a) * (1 - b) + (hash(i, j + 1, 0) * (1 - a) + hash(i + 1, j + 1, 0) * a) * b; };
  K.vn = vn; K.fbm = (x, y) => vn(x, y) * .55 + vn(x * 2.1, y * 2.1) * .28 + vn(x * 4.3, y * 4.3) * .17;
  K.ease = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
  return K;
})();
