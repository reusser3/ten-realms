/* The way into the Arena and out again. You leap off your ship, the whirlpool pulls you to its middle and lifts you up through the rock.
   The tiles of the stage scatter, you float up between them, they go back to their places and you float down onto them. Leaving goes the other way around.
   Everyone else sees it too: `ry` says how high a rider is, only while the stage has to be open or the rider is in the water. */
const Lift = (() => {
  const DEEP_Y = -5.05, FLOOR = ARENA_Y + .35, TOP = ARENA_Y + 2, EDGE = WHIRL - 4, UP = [1.1, 3.1, .4, 3, 1.1, 1], DOWN = [1.2, 2.6, 2.3, 1.1];
  const mix = (a, b, u) => a + (b - a) * u, soft = u => u * u * (3 - 2 * u), part = (a, b, v) => soft(Math.min(1, Math.max(0, (v - a) / (b - a)))), funnel = r => -5.2 * Math.pow(Math.max(0, 1 - r / WHIRL), 1.7) + .12;
  let go = null; const cs = { p: 0, d: 0, yaw: 0 }, from = [];
  /* from: where you are now. to: a function that gives the spot on your ship, because it moves with the waves. */
  function start(up, o, bearing, to, done) { go = { up, x0: o.x, y0: o.y, z0: o.z, b: bearing, to, done, n: 0, t: 0, x: o.x, y: o.y, z: o.z, rot: o.a || 0, lean: 0, arms: 0, k: 0, open: false, wet: false, splash: null }; from.length = 0; from.push(...cam.position.toArray()); cs.yaw = up ? PIover(bearing) : eye.yaw; cs.p = .5; cs.d = up ? 7 : 2.2; frame(0); }
  const PIover = b => Math.PI / 2 - b; /* a direction on the map as a camera turn */
  const leap = (a, b, u, h) => [mix(a[0], b[0], u), mix(a[1], b[1], u) + Math.sin(u * Math.PI) * h, mix(a[2], b[2], u)];
  function frame(dt) {
    if (!go) return; const g = go, T0 = g.up ? UP : DOWN; g.t += dt; g.k += dt; while (g.n < T0.length && g.t >= T0[g.n]) { g.t -= T0[g.n]; g.n++; if (g.up && g.n == 1 || !g.up && g.n == 4) g.splash = 1; } if (g.n >= T0.length) return finish();
    const u = g.t / T0[g.n], ox = g.x, oz = g.z, way = [Math.cos(g.b) * EDGE, funnel(EDGE), Math.sin(g.b) * EDGE], set = p => { [g.x, g.y, g.z] = p; }; let face = null; g.wet = false;
    /* The water turns one way, so riders do too */
    const swirl = (r, a) => { set([Math.cos(a) * r, funnel(r), Math.sin(a) * r]); face = 1; g.lean = calm ? 0 : -1.15; g.arms = 1; g.wet = true; };
    if (g.up) {
      if (g.n == 0) { set(leap([g.x0, g.y0, g.z0], way, u, 1.8)); face = 1; g.lean = calm ? 0 : -.9 * u; g.arms = 1; }
      if (g.n == 1) swirl(EDGE * Math.pow(1 - Math.pow(u, 1.5), .9), g.b - u * .9 - u * u * TAU * 2.1);
      if (g.n == 2) { set([0, DEEP_Y, 0]); g.lean *= .85; g.rot -= dt * 9; g.wet = true; }
      if (g.n == 3) { set([0, mix(DEEP_Y, TOP, soft(u)), 0]); g.lean = 0; g.arms = .9; g.rot = Math.PI + (calm ? 0 : Math.pow(1 - u, 2) * TAU * 2.5); }
      if (g.n == 4) set([0, TOP + Math.sin(u * Math.PI * 2) * .05, 0]);
      if (g.n == 5) { set([0, mix(TOP, FLOOR, soft(u)), 0]); g.arms = .9 * (1 - u); }
      if (g.n > 3) g.rot = Math.PI; g.open = g.n == 3 && g.y > ARENA_Y - 4.6;
    } else {
      if (g.n == 0) { const e = soft(u); set([g.x0 * (1 - e), mix(g.y0, TOP, Math.min(1, e * 1.4)), g.z0 * (1 - e)]); g.arms = u; }
      if (g.n == 1) { set([0, mix(TOP, DEEP_Y, soft(u)), 0]); g.arms = 1; if (!calm) g.rot += dt * 5 * u; }
      if (g.n == 2) swirl(EDGE * Math.pow(u, .75), g.b + Math.pow(1 - u, 2) * TAU * 1.6);
      if (g.n == 3) { const p = g.to(); set(leap(way, [p.x, p.y, p.z], u, 2.2)); face = 1; g.lean = calm ? 0 : -.9 * (1 - u); g.arms = 1; }
      g.open = g.n == 0 && u > .3 || g.n == 1 && g.y > ARENA_Y - 4.6;
    }
    if (face && Math.hypot(g.x - ox, g.z - oz) > 1e-4) g.rot = Math.atan2(g.x - ox, g.z - oz);
  }
  function finish() { const g = go; go = null; g.done(); }
  /* The camera: beside the whirlpool first, then below you in the shaft, looking up at the tiles, then over your shoulder */
  function view(P, A, dt) {
    const g = go, r = Math.hypot(g.x, g.z), above = g.up ? g.n > 3 : g.n == 0, b = PIover(g.b), mid = 1 - part(2, 6, r), low = mid * part(-2.2, 2.2, g.y), high = mid * part(FLOOR + .1, TOP - .1, g.y);
    let p = mix(mix(.8, .5, Math.min(1, r / EDGE)), -.88, low), d = mix(3.1 + r * .27, 2.05, low); p = mix(p, .3, high); if (above) { p = .3; d = mix(1.7, 2.2, high); }
    const yaw = g.up ? mix(b, 0, g.n < 3 ? 0 : g.n > 3 ? 1 : soft(g.t / UP[3])) : g.n == 0 ? cs.yaw : mix(cs.yaw, b, 1), q = Math.min(1, dt * 5); cs.p += (p - cs.p) * q; cs.d += (d - cs.d) * q; cs.yaw += Math.atan2(Math.sin(yaw - cs.yaw), Math.cos(yaw - cs.yaw)) * Math.min(1, dt * 3.5);
    const c = Math.cos(cs.p), k = soft(Math.min(1, g.k / .8)), at = [g.x, g.y + .27, g.z], to = [at[0] + Math.sin(cs.yaw) * c * cs.d, at[1] + Math.sin(cs.p) * cs.d, at[2] + Math.cos(cs.yaw) * c * cs.d]; for (let i = 0; i < 3; i++) { A[i] = mix(A[i], at[i], k); P[i] = mix(from[i], to[i], k); }
  }
  return { start, frame, view, skip: finish, get on() { return !!go; }, get now() { return go; }, FLOOR,
    /* Puts a figure where the rider is */
    pose(f) { const g = go; f.position.set(g.x, g.y, g.z); f.rotation.order = 'YXZ'; f.rotation.set(-g.lean, g.rot, 0); f.userData.A[0].rotation.x = f.userData.A[1].rotation.x = -2.5 * g.arms; } };
})();
