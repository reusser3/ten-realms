/* Makes the light version of every heroic pet: about 8,000 triangles in place of 15,000 to 32,000, on the same points, bones and colors. Run it after pack_game.py:
     npm install meshoptimizer   (in a folder of its own)
     node tools/studio/pets/upgrade/pack_light.mjs <that folder>/node_modules/meshoptimizer
   Writes assets/pets/heroic/<pet>-<age>-light.bin: only a list of triangles (three numbers of 16 bits each), and `light` (how many) in index.json.
   The game uses it on phones, for the pets of other players and for golden statues (`light` in js/pets.js). */
import fs from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
const dir = path.resolve(process.argv[2]), entry = ['meshopt_simplifier.js', 'meshopt_simplifier.module.js', 'meshopt_simplifier.mjs'].map(f => path.join(dir, f)).find(f => fs.existsSync(f)), { MeshoptSimplifier: M } = await import(pathToFileURL(entry)); await M.ready;
const H = path.join(path.dirname(new URL(import.meta.url).pathname), '../../../../assets/pets/heroic'), J = JSON.parse(fs.readFileSync(H + '/index.json')), WANT = 8000;
for (const id in J.pets) for (const age in J.pets[id]) {
  const d = J.pets[id][age], f = fs.readFileSync(`${H}/${id}-${age}.bin`), b = f.buffer.slice(f.byteOffset, f.byteOffset + f.length), [at, n, t] = d.at, o1 = at + t * 6, o2 = o1 + n * 6, I = new Uint32Array(new Uint16Array(b, at, t * 3)), P = Float32Array.from(new Int16Array(b, o1, n * 3), v => v / 32767 * d.q), N = new Int8Array(b, o2, n * 3), C = new Uint8Array(b, o2 + n * 3, n), A = new Float32Array(n * 6), pal = d.pal.map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255));
  for (let i = 0; i < n; i++) for (let j = 0; j < 3; j++) { A[i * 6 + j] = N[i * 3 + j] / 127; A[i * 6 + 3 + j] = pal[C[i]][j]; }
  const [L, err] = M.simplifyWithAttributes(I, P, 3, A, 6, [.25, .25, .25, .6, .6, .6], null, WANT * 3, .05, []);
  fs.writeFileSync(`${H}/${id}-${age}-light.bin`, Buffer.from(new Uint16Array(L).buffer)); d.light = L.length / 3; console.log(id, age, t, '->', d.light, 'off by', err.toFixed(4));
}
fs.writeFileSync(H + '/index.json', JSON.stringify(J));
