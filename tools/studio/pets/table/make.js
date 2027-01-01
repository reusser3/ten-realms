/* Puts the table of all pets together from the real game: node tools/studio/pets/table/make.js <folder>
   Names, tricks, colors, attacks and prices are read out of js/pets.js, js/petpower.js and js/data.js, and the movements are the game's own code. So run it again after one of those changed.
   Only the sentences about the attacks are written by hand, in page.js (ATTACK). */
const fs = require('fs'), path = require('path'), root = path.resolve(__dirname, '../../../..'), out = path.resolve(process.argv[2]), read = f => fs.readFileSync(path.join(root, f), 'utf8');
const copy = (f, t = f) => { const p = path.join(out, t); fs.mkdirSync(path.dirname(p), { recursive: true }); fs.copyFileSync(path.join(root, f), p); };
const cut = (s, a, b) => { const i = s.indexOf(a), j = s.indexOf(b, i); if (i < 0 || j < 0) throw Error('not found: ' + a); return s.slice(i, j); };
const pets = read('js/pets.js'), first = read('tools/studio/pets/table/first-moves.js'), power = read('js/petpower.js'), crit = read('js/critters.js'), data = read('js/data.js'), homes = read('js/island/homes.js'), get = (s, re) => { const m = s.match(re); if (!m) throw Error('not found: ' + re); return Function('return ' + m[1])(); };
const K = get(pets, /const K = (\[[\s\S]*?\]\]);/), P = JSON.parse(read('assets/pets/index.json')), H = JSON.parse(read('assets/homes/index.json')), names = Function(cut(data, 'const REALMS', ';') + ';return REALMS')();
const DATA = { realms: names.map(r => r.n), K, trick2: get(pets, /const TRICK2 = (\[.*?\]);/), attack: get(power, /const NAME = (\[.*?\])/), life: get(power, /LIFE = (\[.*?\])/), goods: get(data, /GOODS=(\[.*?\])/), cost: get(data, /pet:\{n:'Pet house',c:(\[\[.*?\]\])/), speed: get(pets, /SPEED = (\{.*?\})/), long: get(first, /LONG = (\{.*?\})/), pets: P,
  houses: H.realms.map(r => { const b = r.build.pet; return { key: r.key, name: b.name, colors: b.colors, size: b.size, m: b.m.map(({ s, b, h }) => ({ s, b, h })) }; }) };
fs.mkdirSync(out, { recursive: true });
fs.writeFileSync(path.join(out, 'game.js'), `/* Made by make.js from the code of the game. Do not edit. */
const DATA = ${JSON.stringify(DATA)};
const Kit = { col: h => new THREE.Color(h).convertSRGBToLinear() };
const Moves = (() => { const T = THREE, S = Math.sin, C = Math.cos, PI = Math.PI, TAU = PI * 2, cl = (v, a, b) => Math.max(a, Math.min(b, v));
${cut(crit, '  const shapes = {};', '  /* The same movements')}
${cut(crit, '  function pose(G, gait, t, go) {', '\n  }\n')}
  }
${cut(first, '  const ball = new T.SphereGeometry', '  /* The end */')}
  return { model, pose, trick, trick2, sparks, FX2, ring }; })();
const BRIGHT = ${JSON.stringify(get(homes, /BRIGHT = (\{.*?\})/))};
`);
for (const f of P.files) copy(`assets/pets/${f.id}.bin`); for (const h of DATA.houses) for (const l of [1, 2, 3]) copy(`assets/homes/${h.key}-pet${l}.bin`);
copy('vendor/three.min.js'); for (const f of ['index.html', 'page.js']) copy('tools/studio/pets/table/' + f, f);
