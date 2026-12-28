"""The living pets of the menus: python3 pack_menu_pets.py <folder of the game>   (after pack_menu_models.mjs)
Takes the teen of every realm with its bones and its five colors out of assets/pets, into page/data/m3-<realm>-bag.json as "p-pet",
and the game's own code that bends the bones (js/critters.js) into page/pet-kit.js. The game itself only needs Critters.pose."""
import base64, json, sys
from pathlib import Path
GAME, HERE = Path(sys.argv[1]), Path(__file__).resolve().parent
KEYS = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea']
D = json.loads((GAME / 'assets/pets/index.json').read_text())
for f in D['files']:
    key = f['realm']; assert key in KEYS
    d, b = next(q for q in f['list'] if q['id'] == 'teen'), (GAME / f'assets/pets/{f["id"]}.bin').read_bytes()
    at, n, t = d['at']; end = at + t * 6 + n * 13; p = HERE / f'page/data/m3-{key}-bag.json'; bag = json.loads(p.read_text())
    bag['p-pet'] = {'d': {**d, 'at': [0, n, t]}, 'gait': f['gait'], 'tints': [{}] + [c[1] for c in D['colors'].get(f['id'], [])], 'b': base64.b64encode(b[at:end]).decode()}
    p.write_text(json.dumps(bag, separators=(',', ':'))); print(key, f['id'], f['gait'], len(bag['p-pet']['b']) >> 10, 'KB,', len(bag['p-pet']['tints']), 'colors')
s = (GAME / 'js/critters.js').read_text(); cut = lambda a, b: s[s.index(a):s.index(b, s.index(a))].rstrip()
(HERE / 'page/pet-kit.js').write_text('''/* Made by tools/studio/pets/pack_menu_pets.py from js/critters.js. Do not edit by hand. */
const PetKit = (() => {
  const T = THREE, S = Math.sin, PI = Math.PI, TAU = PI * 2, { Kit } = Shop;
  ''' + cut('const shapes = {};', '/* The same movements') + '\n  ' + cut('/* The same movements', '/* ---------- Where they live') + '''
  /* o is "p-pet" of data/m3-<realm>-bag.json, c its color */
  const make = (o, c) => { const b = Uint8Array.from(atob(o.b), q => q.charCodeAt(0)).buffer, t = o.tints[c] || {}, G = model(b, { ...o.d, id: o.d.id + o.d.q + o.gait + c, pal: o.d.pal.map((h, i) => t[o.d.slots[i]] || h) }); G.userData.d = o.d; G.userData.gait = o.gait; return G; };
  return { make, pose };
})();
''')
