"""Puts the arena studio together in one folder, ready to open or publish: python3 tools/studio/arena_page.py <folder>
It copies the real game files, so the studio always shows the arena as it is in the game."""
import base64, json, shutil, sys
from pathlib import Path
root, out = Path(__file__).resolve().parents[2], Path(sys.argv[1])
realms = [r['id'] for r in json.loads((root / 'assets/beans/index.json').read_text())['realms']]
bins = ['assets/models', 'assets/crowd/crowd'] + ['assets/beans/' + n for n in ['shared-s', 'head', 'hands', 'face-smirk', 'hair-quiff', 'mushroom-starter'] + [r + '-starter-s' for r in realms]] + ['assets/ships/mushroom-starter', 'assets/ships/mushroom-starter-s']
files = ['vendor/three.min.js', 'js/data.js', 'js/map.js', 'js/world.js', 'js/lift.js', 'assets/ships/index.json', 'assets/models.json', 'assets/models.png', 'assets/beans/index.json', 'assets/crowd/index.json'] + ['js/island/' + n + '.js' for n in ('kit', 'people', 'realms', 'ship', 'setting', 'flags', 'crowd', 'arena')]
for f in files:
    (out / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(root / f, out / f)
for b in bins:
    (out / (b + '.bin.json')).write_text(json.dumps({'b': base64.b64encode((root / (b + '.bin')).read_bytes()).decode()}))
shutil.copy(root / 'tools/studio/arena.html', out / 'index.html')
