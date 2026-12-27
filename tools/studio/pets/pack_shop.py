"""Files for the "Menus and shop" tab of the ideas page (page/looks.js and page/displays.js).

    python3 pack_shop.py

It uses the real game: the code of js/island and the packed models in assets. Nothing here is a new design of a costume or a ship.
  page/shop-kit.js          the game's own code for rooms, characters and ships, wrapped so its names stay apart (window.Shop)
  page/data/shop-<realm>.json   the market and the port, five costumes and five ships of one realm (light versions, as in the market)
  page/data/shop-shared.json    heads, hair, faces and the lists that describe all of them
"""
import base64, json, pathlib, re

HERE = pathlib.Path(__file__).resolve().parent
GAME = HERE.parents[2]
OUT = HERE / 'page'
b64 = lambda p: base64.b64encode((GAME / 'assets' / p).read_bytes()).decode()
load = lambda p: json.loads((GAME / 'assets' / p).read_text())

beans, ships, homes = load('beans/index.json'), load('ships/index.json'), load('homes/index.json')
KEYS = [r['id'] for r in beans['realms']]
(OUT / 'data').mkdir(exist_ok=True)
for i, k in enumerate(KEYS):
    f = {f'homes/{k}-in-{t}3': b64(f'homes/{k}-in-{t}3.bin') for t in ('market', 'port')}
    for c in beans['realms'][i]['fits']: f[f"beans/{k}-{c['id']}-s"] = b64(f"beans/{k}-{c['id']}-s.bin")
    for s in ships['realms'][i]: f[f"ships/{k}-{s['id']}-s"] = b64(f"ships/{k}-{s['id']}-s.bin")
    (OUT / 'data' / f'shop-{k}.json').write_text(json.dumps(f))

# Only the market and port rooms are needed here
slim = {'v': homes['v'], 'shared': {}, 'realms': [{'key': r['key'], 'build': {}, 'plants': [], 'rooms': {t: r['rooms'][t] for t in ('market', 'port')}} for r in homes['realms']]}
(OUT / 'data' / 'shop-shared.json').write_text(json.dumps({'beans/shared-s': b64('beans/shared-s.bin'), 'index': {'beans': beans, 'ships': ships, 'homes': slim}}))

js = lambda n: (GAME / 'js' / 'island' / n).read_text()
ship = js('ship.js').split('/* The strengths of the ship you sail now')[0]
data = (GAME / 'js' / 'data.js').read_text()
realms = re.search(r'const REALMS=\[.*?\];', data, re.S).group(0)
rng = re.search(r'const rng=.*?\n', data).group(0)
code = f'''/* Made by tools/studio/pets/pack_shop.py from the game's own files in js/. Do not edit by hand. */
window.Shop = (() => {{
const T = window.THREE, TAU = Math.PI * 2, BIG = 1.25, num = (v, d = 0) => typeof v === 'number' && isFinite(v) ? v : d, flat = g => {{ g.traverse(o => o.castShadow = false); return g; }}, shade = () => {{}}, Emote = {{ drop() {{}} }}, Shops = {{ has: () => false }}, BUILD = {{}};
/* Files come out of the page's data files instead of assets/ */
const store = {{}}, bytes = s => Uint8Array.from(atob(s), c => c.charCodeAt(0)).buffer;
const fetch = async u => {{ const n = u.replace(/^assets\\//, '').replace(/\\?.*$/, '').replace(/\\.bin$/, ''); if (n.endsWith('/index.json')) return {{ ok: true, json: async () => store.index[n.split('/')[0]] }}; return {{ ok: !!store[n], arrayBuffer: async () => typeof store[n] == 'string' ? store[n] = bytes(store[n]) : store[n] }}; }};
{rng}{realms}
{js('kit.js')}
{js('realms.js')}
{js('people.js')}
{ship}
{js('homes.js')}
{js('shells.js')}
return {{ store, REALMS, Kit, Realms, Folk, Ships, Homes, Shells, KEYS: {json.dumps(KEYS)}, start: () => Promise.all([Folk.load(), Ships.load(), Homes.load()]) }};
}})();
'''
(OUT / 'shop-kit.js').write_text(code)
