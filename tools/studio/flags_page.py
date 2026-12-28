"""Puts the page together where the flags of the realms are chosen, with the real crowd of the Arena: python3 tools/studio/flags_page.py <folder>
It copies the real game files. The choices are kept in the database of the page, collection `choices`; put them in PICK in js/island/flags.js."""
import shutil, sys
from pathlib import Path
root, out = Path(__file__).resolve().parents[2], Path(sys.argv[1])
for f in ['vendor/three.min.js', 'js/data.js', 'js/map.js', 'js/world.js', 'assets/models.json', 'assets/models.bin', 'assets/models.png', 'assets/beans/index.json', 'assets/beans/shared-s.bin', 'assets/crowd/index.json', 'assets/crowd/crowd.bin'] + [f'js/island/{n}.js' for n in ('kit', 'people', 'realms', 'setting', 'flags', 'crowd', 'arena')]:
    (out / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy(root / f, out / f)
shutil.copy(root / 'tools/studio/flags.html', out / 'index.html'); shutil.copy(root / 'tools/studio/flags-page.js', out / 'page.js')
