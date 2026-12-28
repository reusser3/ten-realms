"""Puts the test page of the weapon games together in one folder, ready to open or publish: python3 tools/studio/clash_page.py <folder>
It copies the real game files. Packed models travel as text (name.bin.json, and <realm>-all.json for the sharp weapons), and the page turns them back."""
import base64, json, sys
from pathlib import Path
root, out = Path(__file__).resolve().parents[2], Path(sys.argv[1])
def put(f, b): p = out / f; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b)
def copy(f): put(f, (root / f).read_bytes())
def pack(f): put(f + '.json', json.dumps({'b': base64.b64encode((root / f).read_bytes()).decode()}).encode())
realms = [r['id'] for r in json.loads((root / 'assets/beans/index.json').read_text())['realms']]
for f in ['vendor/three.min.js', 'js/data.js', 'js/map.js', 'js/world.js', 'assets/models.json', 'assets/models.png', 'assets/beans/index.json', 'assets/crowd/index.json', 'assets/weapons/index.json'] + [f'js/island/{n}.js' for n in ('kit', 'people', 'realms', 'setting', 'flags', 'crowd', 'arena', 'arms')]: copy(f)
for p in sorted((root / 'js/minigames/clash').glob('*.js')): copy(f'js/minigames/clash/{p.name}')
for f in ['assets/models.bin', 'assets/crowd/crowd.bin', 'assets/beans/shared-s.bin'] + [f'assets/beans/{r}-starter-s.bin' for r in realms] + [f'assets/weapons/{r}-s.bin' for r in realms]: pack(f)
# The sharp weapons of a realm travel together in one file
for r in realms: put(f'assets/weapons/{r}-all.json', json.dumps({p.stem: base64.b64encode(p.read_bytes()).decode() for p in sorted((root / 'assets/weapons').glob(r + '-*.bin')) if p.stem != r + '-s'}, separators=(',\n', ':')).encode())
put('index.html', (root / 'tools/studio/clash.html').read_bytes()); put('clash-page.js', (root / 'tools/studio/clash-page.js').read_bytes())
