"""Puts the henchmen studio together in one folder, ready to open or publish: python3 tools/studio/henchmen_page.py <folder>
It copies the real game files, so the studio always shows the henchmen as they are in the game."""
import base64, json, shutil, sys
from pathlib import Path
root, out = Path(__file__).resolve().parents[2], Path(sys.argv[1])
bins = ['assets/models'] + ['assets/beans/' + n for n in ['shared-s', 'head', 'hands', 'face-smirk', 'hair-quiff', 'mushroom-starter', 'mushroom-starter-s']] + ['assets/ships/mushroom-starter', 'assets/ships/mushroom-starter-s']
files = ['vendor/three.min.js', 'js/data.js', 'assets/models.json', 'assets/models.png', 'assets/beans/index.json', 'assets/ships/index.json'] + ['js/island/' + n + '.js' for n in ('kit', 'ship', 'people', 'beasts')]
for f in files:
    (out / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(root / f, out / f)
for b in bins:
    (out / (b + '.bin.json')).write_text(json.dumps({'b': base64.b64encode((root / (b + '.bin')).read_bytes()).decode()}))
shutil.copy(root / 'tools/studio/henchmen.html', out / 'index.html')
