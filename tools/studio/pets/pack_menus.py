"""Puts what look_pictures/menus.js and menu_scenes.js took out of the game into page/data.
   python3 pack_menus.py <folder with menu-0.json ... and scene-0.json ...>
   menu-<realm>.json   the menus and small pictures      place-<realm>.json   photos of the places behind them
   menu-all.json       the fish and the people of all realms, and the Lantern market"""
import json, os, sys
KEYS = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea']
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page', 'data')
os.makedirs(out, exist_ok=True)
if sys.argv[1] == '--shots':  # the pictures of menu_shots.js, small, for the overview
    import base64, io
    from PIL import Image
    d = {}
    for f in sorted(os.listdir(sys.argv[2])):
        if f.endswith('.jpg'):
            b = io.BytesIO()
            Image.open(os.path.join(sys.argv[2], f)).resize((480, 270), Image.LANCZOS).save(b, 'WEBP', quality=74)
            d[f[:-4]] = base64.b64encode(b.getvalue()).decode()
    json.dump(d, open(os.path.join(out, 'menu-shots.json'), 'w'), separators=(',', ':'))
    sys.exit()
get = lambda n: json.load(open(os.path.join(sys.argv[1], n)))
def put(n, d):
    p = os.path.join(out, n)
    json.dump(d, open(p, 'w'), separators=(',', ':'))
    print(n, os.path.getsize(p) // 1024, 'KB')
FISH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../assets/fish/index.json')))
every = {'fish': {}, 'people': {}, 'place': get('scene-all.json')}
for i, k in enumerate(KEYS):
    m = get(f'menu-{i}.json')
    f = next(f for f in FISH['files'] if f['id'] == k)['list']
    every['fish'][k] = [[q['name'], m['pics']['f-' + q['id']]] for q in f]
    every['people'][k] = m['pics'].pop('B-c')
    m['pics'].pop('B-s', None)
    put(f'menu-{k}.json', m)
    put(f'place-{k}.json', get(f'scene-{i}.json'))
put('menu-all.json', every)
