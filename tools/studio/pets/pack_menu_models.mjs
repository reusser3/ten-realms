/* Makes the shapes that look_pictures/menus.js took out of the game small enough for the ideas page (page/showroom.js turns them in the menus).
     node pack_menu_models.mjs <folder with m3-0 ... m3-9> <folder of the npm package meshoptimizer>
   Writes page/data/m3-<realm>-<set>.json { name: base64 }. A shape: u32 corners, u32 indices, f32 size and height, then positions (3 x u16), normals (2 x i8, folded), colors (4 x u8: red, green, blue, glow) and indices (u16). */
import fs from 'fs'; import path from 'path'; import { fileURLToPath, pathToFileURL } from 'url';
const [, , from, lib] = process.argv, HERE = path.dirname(fileURLToPath(import.meta.url)), { MeshoptSimplifier: S } = await import(pathToFileURL(path.resolve(lib, 'meshopt_simplifier.js'))); await S.ready;
const KEYS = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'];
const SET = k => /^b-(hall|yard|market|pet|work|garden|decor)-\d$|^b-mon$/.test(k) ? 'houses' : /^c-|^s-[01]$|^p-|^m-/.test(k) ? 'cast' : /^w-|^x-(rod|mask|helmet|chest)/.test(k) ? 'gear' : /^t-/.test(k) ? 'things' : /^f-(?!rare)|^x-/.test(k) ? 'food' : null;
function pack(file, k) {
  const d = fs.readFileSync(file), b = d.buffer.slice(d.byteOffset, d.byteOffset + d.length), [V, n] = new Uint32Array(b, 0, 2), P = new Float32Array(b, 8, V * 3), N = new Int8Array(b, 8 + V * 12, V * 4), C = new Uint8Array(b, 8 + V * 16, V * 4); let I = new Uint32Array(b, 8 + V * 20, n);
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < n; i++) for (let j = 0; j < 3; j++) { const x = P[I[i] * 3 + j]; lo[j] = Math.min(lo[j], x); hi[j] = Math.max(hi[j], x); } const size = Math.max(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]);
  const most = 3 * (k[0] == 'c' || k[0] == 's' || k[0] == 'm' ? 11000 : k[0] == 'b' ? 9000 : k[0] == 'p' ? 7000 : 3800);
  /* corners at the same place with nearly the same color and direction become one */
  const seen = new Map(), to = new Uint32Array(V), q = x => Math.round(x / size * 4095); for (let i = 0; i < V; i++) { const key = [q(P[i * 3]), q(P[i * 3 + 1]), q(P[i * 3 + 2]), N[i * 4] >> 4, N[i * 4 + 1] >> 4, N[i * 4 + 2] >> 4, C[i * 4] >> 2, C[i * 4 + 1] >> 2, C[i * 4 + 2] >> 2].join(); if (!seen.has(key)) seen.set(key, i); to[i] = seen.get(key); } I = I.map(i => to[i]);
  if (I.length > most) { const A = new Float32Array(V * 6); for (let i = 0; i < V; i++) for (let j = 0; j < 3; j++) { A[i * 6 + j] = C[i * 4 + j] / 255; A[i * 6 + 3 + j] = N[i * 4 + j] / 127; } I = S.simplifyWithAttributes(I, P, 3, A, 6, [1.2, 1.2, 1.2, .25, .25, .25], null, most, .04, ['Permissive'])[0]; }
  const id = new Map(), out = []; for (const i of I) { if (!id.has(i)) id.set(i, id.size); out.push(id.get(i)); } if (id.size > 65535) throw Error(k + ' is too big');
  const v = id.size, r = new ArrayBuffer(16 + v * 12 + out.length * 2 + out.length % 2 * 2), p = new Uint16Array(r, 16, v * 3), m = new Int8Array(r, 16 + v * 6, v * 2), c = new Uint8Array(r, 16 + v * 8, v * 4), mid = [(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2];
  new Uint32Array(r, 0, 2).set([v, out.length]); new Float32Array(r, 8, 2).set([size, (hi[1] - lo[1]) / size]);
  for (const [i, j] of id) { p[j * 3] = ((P[i * 3] - mid[0]) / size + .5) * 65535; p[j * 3 + 1] = (P[i * 3 + 1] - mid[1]) / size * 65535; p[j * 3 + 2] = ((P[i * 3 + 2] - mid[2]) / size + .5) * 65535; let x = N[i * 4], y = N[i * 4 + 1], z = N[i * 4 + 2]; const s = Math.abs(x) + Math.abs(y) + Math.abs(z) || 1; x /= s; y /= s; z /= s; if (z < 0) [x, y] = [(1 - Math.abs(y)) * (x < 0 ? -1 : 1), (1 - Math.abs(x)) * (y < 0 ? -1 : 1)]; m[j * 2] = Math.round(x * 127); m[j * 2 + 1] = Math.round(y * 127); for (let t = 0; t < 4; t++) c[j * 4 + t] = C[i * 4 + t]; }
  new Uint16Array(r, 16 + v * 12, out.length).set(out); return Buffer.from(r).toString('base64');
}
for (const [i, key] of KEYS.entries()) {
  const dir = path.join(from, 'm3-' + i); if (!fs.existsSync(dir)) continue; const sets = {}; for (const f of fs.readdirSync(dir).sort()) { const k = f.slice(0, -4), s = SET(k); if (s) (sets[s] ||= {})[k] = pack(path.join(dir, f), k); }
  let t = ''; for (const s in sets) { const j = JSON.stringify(sets[s]); fs.writeFileSync(path.join(HERE, 'page/data', `m3-${key}-${s}.json`), j); t += ` ${s} ${j.length >> 10}`; } console.log(key + t + ' KB');
}
