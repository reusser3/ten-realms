/* Sine, cosine, angles and distances that give exactly the same answer on every device.
   Browsers round Math.sin and Math.hypot a little differently. When a game is played together, every device works out the whole game by itself,
   and one tiny difference would slowly grow into two different games. So the rules of the games use these, built from plain sums only. */
const Exact = (() => {
  const PI2 = Math.PI / 2, A = 1.57079632673412561417, B = 6.07710050650619224932e-11; /* half a turn's half, in two pieces */
  const ks = (x, y) => { const z = x * x, v = z * x, r = 8.33333333332248946124e-3 + z * (-1.98412698298579493134e-4 + z * (2.75573137070700676789e-6 + z * (-2.50507602534068634195e-8 + z * 1.58969099521155010221e-10))); return x - (z * (.5 * y - v * r) - y - v * -1.66666666666666324348e-1); };
  const kc = (x, y) => { const z = x * x, r = z * (4.16666666666666019037e-2 + z * (-1.38888888888741095749e-3 + z * (2.48015872894767294178e-5 + z * (-2.75573143513906633035e-7 + z * (2.08757232129817482790e-9 + z * -1.13596475577881948265e-11))))), h = .5 * z, w = 1 - h; return w + (1 - w - h + (z * r - x * y)); };
  const turn = (x, s) => { const n = Math.round(x / PI2), r = x - n * A, w = n * B, a = r - w, b = r - a - w, q = ((n + s) % 4 + 4) % 4; return q == 0 ? ks(a, b) : q == 1 ? kc(a, b) : q == 2 ? -ks(a, b) : -kc(a, b); };
  const sin = x => turn(x, 0), cos = x => turn(x, 1);
  const T = [3.33333333333329318027e-1, -1.99999999998764832476e-1, 1.42857142725034663711e-1, -1.11111104054623557880e-1, 9.09088713343650656196e-2, -7.69187620504482999495e-2, 6.66107313738753120669e-2, -5.83357013379057348645e-2, 4.97687799461593236017e-2, -3.65315727442169155270e-2, 1.62858201153657823623e-2];
  /* For 0 to 1 */
  const at = x => { let base = 0; if (x > .4142135623730950488) { base = Math.PI / 4; x = (x - 1) / (x + 1); } const z = x * x; let s = 0; for (let i = 10; i >= 0; i--) s = z * (T[i] + s); return base + (x - x * s); };
  const atan2 = (y, x) => { const a = Math.abs(y), b = Math.abs(x); if (a != a || b != b) return NaN; if (!a && !b) return x < 0 || Object.is(x, -0) ? Object.is(y, -0) || y < 0 ? -Math.PI : Math.PI : y; let r = a > b ? PI2 - at(b / a) : at(a / b); if (x < 0) r = Math.PI - r; return y < 0 || Object.is(y, -0) ? -r : r; };
  const hypot = (x, y, z = 0) => Math.sqrt(x * x + y * y + z * z);
  return { sin, cos, atan2, hypot };
})();
if (typeof module != 'undefined') module.exports = Exact;
