/* Nothing pops up. Where the light shape of something changes into the sharp one, or a small thing comes into sight, it happens in half a second, point by point.
   The two shapes share the points of the screen: what one leaves out, the other draws. So there is never a hole and nothing has to be see-through.
     Soft.pair(lo, hi)     lo and hi: a thing, a list of things, or null. Gives set(on, now): on shows hi. now: without the fade, as on the big map
     Soft.band(o)          the material for plants in groups: every plant fades on its own, when it changes
     Soft.warm(materials)  gets the fading kind of a material ready, so the first fade does not make the game stop for a moment */
const Soft = (() => {
  const T = THREE, LONG = .5, pools = new Map(), live = new Set(), clock = { value: 0 }; let until = 0;
  /* Even noise, the same for the two shapes that change places */
  const NOISE = 'float n9=fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))));', AT = '#include <clipping_planes_fragment>';
  const cut = (s, v, head) => { s.fragmentShader = head + s.fragmentShader.replace(AT, AT + `\n {${NOISE}if(n9<${v}.x||n9>=${v}.y)discard;}`); };
  const fits = m => m && !Array.isArray(m) && (m.isMeshStandardMaterial || m.isMeshLambertMaterial || m.isMeshBasicMaterial || m.isMeshPhongMaterial);
  /* The same material with a fade of its own. They are used again and again */
  function twin(m) {
    let P = pools.get(m); if (!P) pools.set(m, P = []); const old = P.pop(); if (old) return old;
    const c = m.clone(), u = { value: new T.Vector2(0, 1) }, key = m.customProgramCacheKey(); c.userData.u = u; c.onBeforeCompile = (s, r) => { m.onBeforeCompile(s, r); s.uniforms.uS = u; cut(s, 'uS', 'uniform vec2 uS;\n'); }; c.customProgramCacheKey = () => key + '~soft'; return c;
  }
  /* Plants stand in groups, so each one carries its own fade: aB is [when it began, 1 coming or -1 going or 0 none] */
  function band(o = {}) {
    const m = Look.mat(o), was = m.onBeforeCompile, key = m.customProgramCacheKey();
    m.onBeforeCompile = (s, r) => { was(s, r); s.uniforms.uK = clock; s.vertexShader = 'attribute vec2 aB;varying vec2 vB;uniform float uK;\n' + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\n {float e9=smoothstep(0.,${LONG.toFixed(2)},uK-aB.x);vB=aB.y>.5?vec2(0.,e9):aB.y<-.5?vec2(e9,1.):vec2(0.,1.);}\n`); cut(s, 'vB', 'varying vec2 vB;\n'); };
    m.customProgramCacheKey = () => key + '~band'; return m;
  }
  const all = o => !o ? [] : Array.isArray(o) ? o : [o];
  function pair(lo, hi, after) {
    const A = all(lo), B = all(hi), p = { f: null, to: 0, L: [] };
    const show = () => { /* both are there while they change places */ const on = live.has(p); for (const o of A) o.visible = on || p.f < 1; for (const o of B) o.visible = on || p.f > 0; };
    const bare = () => { for (const [m, was, c] of p.L) { if (m.material === c) m.material = was; pools.get(was).push(c); } p.L = []; live.delete(p); };
    const dress = () => { for (const [L, k] of [[A, 0], [B, 1]]) for (const o of L) o.traverse(m => { if (!(m.isMesh && fits(m.material)) || m.material.userData.u) return; const c = twin(m.material); p.L.push([m, m.material, c, k]); m.material = c; }); };
    const paint = () => { const e = p.f * p.f * (3 - 2 * p.f); for (const [, , c, k] of p.L) k ? c.userData.u.value.set(0, e) : c.userData.u.value.set(e, 1); };
    p.step = dt => { p.f = p.to ? Math.min(1, p.f + dt / LONG) : Math.max(0, p.f - dt / LONG); if (p.f === p.to) { bare(); show(); after && after(); } else paint(); };
    const set = (on, now) => { const to = on ? 1 : 0; if (p.f == null || now) { if (p.f !== to) { bare(); p.f = p.to = to; after && after(); } p.to = to; } else if (to !== p.to) { p.to = to; if (!live.has(p)) { live.add(p); dress(); } paint(); if (p.f === to) bare(); } show(); };
    set.end = () => bare(); return set;
  }
  /* A group with a place in the world fades away, and is taken out after that */
  function gone(g, then) { const s = pair(g, null, () => { if (g.visible) return; scene.remove(g); then && then(); }); s(false); s(true); }
  function warm(L) { const g = new T.Group(), q = new T.BufferGeometry(); for (const k of ['position', 'normal', 'color']) q.setAttribute(k, new T.BufferAttribute(new Float32Array(9), 3)); for (const m of L) { const c = m.isBand ? m : twin(m), o = new T.Mesh(q, c); o.receiveShadow = true; g.add(o); } scene.add(g); R.compile(scene, cam); scene.remove(g); g.children.forEach((o, i) => { if (!L[i].isBand) pools.get(L[i]).push(o.material); }); }
  function frame(dt) { clock.value += Math.min(.1, dt); for (const p of [...live]) p.step(Math.min(.1, dt)); }
  /* A plant begins to fade now */ const begin = () => (until = clock.value + LONG, clock.value);
  return { pair, band, begin, LONG, get now() { return clock.value; }, gone, warm, frame, get busy() { return live.size > 0 || clock.value < until; } };
})();
