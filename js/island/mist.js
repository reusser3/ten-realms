/* Real cloud instead of white balls (Ethan's wish): many soft pieces of mist that always face you, white on top and blue-gray below, drifting slowly.
     Mist.make(geometry, slots, names, z, deck, most)  covers the parts with these names. z: how big, deck: above this height the pieces are smaller, so there is room to stand. The shape needs userData.k */
const Mist = (() => {
  const T = THREE, V = () => new T.Vector3(), shapes = new Map();
  const mat = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uT: Look.time, uN: Look.night }, vertexShader: `attribute vec3 aP,aN,aR;varying vec2 u;varying vec3 vN;varying float vH,vS,vL;uniform float uT;
void main(){float a=aR.x*6.283+uT*.05*(aR.x-.5),c=cos(a),s=sin(a);u=position.xy;vS=aR.x*40.;vN=normalize(mat3(modelMatrix)*aN);vH=aR.z;vec3 p=aP+aN*.012*sin(uT*.6+aR.x*30.);vL=s*position.x+c*position.y;vec4 m=modelViewMatrix*vec4(p,1.);float k=length(modelViewMatrix[0].xyz);m.xy+=mat2(c,s,-s,c)*position.xy*aR.y*k*vec2(1.2,.9);gl_Position=projectionMatrix*m;}`, fragmentShader: Coat.NOISE.split('float brick')[0] + `varying vec2 u;varying vec3 vN;varying float vH,vS,vL;uniform float uT,uN;
void main(){float r=length(u);if(r>1.35)discard;vec3 q=vec3(u*1.7+vS,vS+uT*.05);float n=nn(q)*.65+nn(q*2.6)*.35;float a=(1.-smoothstep(.15,1.,r+(.5-n)*1.15));a=min(1.,a*a*1.5);if(a<.004)discard;
float l=.5+.5*dot(normalize(vN),normalize(vec3(-.35,.85,.4)));l=clamp(l*.42+vH*.34+vL*.24+(n-.5)*.55+.06,0.,1.);vec3 c=mix(vec3(.42,.58,.90),vec3(1.32,1.30,1.27),smoothstep(.26,.92,l));c*=mix(vec3(1.),vec3(.30,.37,.60),uN);gl_FragColor=vec4(c,a);
#include <tonemapping_fragment>
#include <encodings_fragment>
}` });
  function spread(geo, slots, names, z, deck, most) {
    const P = geo.attributes.position.array, N = geo.attributes.normal.array, K = geo.userData.k, I = geo.index.array, on = slots.map(n => names.test(n)), tri = [], a = V(), b = V(), c = V(), rnd = Coat.rng(21); let area = 0, y0 = 1e9, y1 = -1e9, len = geo.userData.tris ?? I.length;
    for (let t = 0; t < len; t += 3) if (on[K[I[t]]]) { a.fromArray(P, I[t] * 3); b.fromArray(P, I[t + 1] * 3); c.fromArray(P, I[t + 2] * 3); y0 = Math.min(y0, a.y); y1 = Math.max(y1, a.y); area += b.sub(a).cross(c.sub(a)).length() / 2; tri.push([t, area]); } if (!tri.length) return null;
    const n = Math.min(most, Math.ceil(area / (.0030 * z * z))), big1 = Math.max(1, Math.sqrt(area / (.0030 * z * z) / n) * .8), pos = [], nor = [], ran = [];
    for (let j = 0; j < n; j++) { const w = rnd() * area; let lo = 0, hi = tri.length - 1; while (lo < hi) { const m = (lo + hi) >> 1; if (tri[m][1] < w) lo = m + 1; else hi = m; } const t = tri[lo][0]; let u = rnd(), v = rnd(); if (u + v > 1) { u = 1 - u; v = 1 - v; } const at = (A, o) => A[I[t] * 3 + o] * (1 - u - v) + A[I[t + 1] * 3 + o] * u + A[I[t + 2] * 3 + o] * v, big = (.075 + .085 * rnd() ** 2) * z * big1, h = (at(P, 1) - y0) / (y1 - y0 || 1); a.set(at(N, 0), at(N, 1), at(N, 2)).normalize(); let y = at(P, 1) + a.y * .01 * z; const s = big * (y > deck - .02 ? .52 : 1); if (y < deck + .02) y = Math.min(y, deck - s * .42); pos.push(at(P, 0) + a.x * .03 * z, y, at(P, 2) + a.z * .03 * z); nor.push(a.x, a.y, a.z); ran.push(rnd(), s, h); }
    return { pos, nor, ran };
  }
  function make(geo, slots, names, z = 1, deck = 1e3, most = 700) {
    const key = geo; let q = shapes.get(key); if (q === undefined) shapes.set(key, q = spread(geo, slots, names, z, deck, most)); if (!q) return new T.Object3D(); const { pos, nor, ran } = q, num = pos.length / 3;
    const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0], 3)); g.setIndex([0, 1, 2, 0, 2, 3]); for (const [k, A] of [['aP', pos], ['aN', nor], ['aR', ran]]) g.setAttribute(k, new T.InstancedBufferAttribute(new Float32Array(A), 3)); g.instanceCount = num; const m = new T.Mesh(g, mat); m.frustumCulled = false; m.renderOrder = 3; m.castShadow = false;
    /* the far pieces are drawn first */ const A = [['aP', pos], ['aN', nor], ['aR', ran]].map(([k, src]) => [g.attributes[k], src]), ord = Array.from({ length: num }, (_, i) => i), far = new Float32Array(num), M = new T.Matrix4(); let lx = 9, lz = 9;
    const sort = (x, y, w) => { if (Math.abs(x - lx) + Math.abs(w - lz) < .06) return; lx = x; lz = w; for (let i = 0; i < num; i++) far[i] = pos[i * 3] * x + pos[i * 3 + 1] * y + pos[i * 3 + 2] * w; ord.sort((e, f) => far[e] - far[f]); for (const [at, src] of A) { for (let i = 0; i < num; i++) for (let o = 0; o < 3; o++) at.array[i * 3 + o] = src[ord[i] * 3 + o]; at.needsUpdate = true; } };
    sort(.5, .3, .8); m.onBeforeRender = (R, S, cam) => { M.multiplyMatrices(cam.matrixWorldInverse, m.matrixWorld); const e = M.elements, l = Math.hypot(e[2], e[6], e[10]) || 1; sort(e[2] / l, e[6] / l, e[10] / l); }; return m;
  }
  return { make };
})();
