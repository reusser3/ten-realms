"""Puts the mini game preview together in one folder, ready to open or publish: python3 tools/studio/mini_preview_page.py <folder>
It copies the real game files, so the preview always shows the Arena and the henchmen as they are in the game."""
import base64, json, shutil, sys
from pathlib import Path
root, out = Path(__file__).resolve().parents[2], Path(sys.argv[1])
bins = ['assets/models', 'assets/crowd/crowd'] + ['assets/beans/' + n for n in ('shared-s', 'head', 'hands', 'face-smirk', 'hair-quiff', 'mushroom-starter', 'mushroom-starter-s', 'greek-starter-s', 'china-starter-s', 'jungle-starter-s')] + ['assets/henchmen/' + n for n in ('puffbell', 'snapbud', 'tunneler')]
files = ['vendor/three.min.js', 'js/data.js', 'js/map.js', 'js/world.js', 'assets/models.json', 'assets/models.png', 'assets/beans/index.json', 'assets/crowd/index.json'] + ['js/island/' + n + '.js' for n in ('kit', 'people', 'realms', 'setting', 'flags', 'crowd', 'arena')] + ['js/henchmen/' + n + '.js' for n in ('henchmen', 'mushroom')] + ['assets/henchmen/index.json']
for f in files:
    (out / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(root / f, out / f)
for b in bins:
    (out / (b + '.bin.json')).write_text(json.dumps({'b': base64.b64encode((root / (b + '.bin')).read_bytes()).decode()}))
shutil.copy(root / 'tools/studio/mini-preview.html', out / 'index.html'); shutil.copy(root / 'tools/studio/mini-preview.js', out / 'mini-preview.js')
