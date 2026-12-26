"""Puts the test page of the 50 mini games together in one folder, ready to open or publish: python3 tools/studio/versus_page.py <folder>
It copies the real game files. Until the new Arena is merged, its files come from the branch leviathan-temple."""
import base64, json, subprocess, sys
from pathlib import Path
root, out = Path(__file__).resolve().parents[2], Path(sys.argv[1]); ARENA = 'origin/leviathan-temple'
merged = 'stage' in (root / 'js/island/arena.js').read_text() and (root / 'js/lift.js').exists()
def arena(f): return (root / f).read_bytes() if merged else subprocess.run(['git', 'show', f'{ARENA}:{f}'], cwd=root, check=True, capture_output=True).stdout
def put(f, b): p = out / f; p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b)
realms = [r['id'] for r in json.loads(arena('assets/beans/index.json'))['realms']]
for f in ['vendor/three.min.js', 'js/data.js', 'js/map.js', 'js/world.js', 'assets/models.json', 'assets/models.png', 'assets/beans/index.json'] + ['js/island/' + n + '.js' for n in ('kit', 'people', 'realms', 'setting', 'arena')]: put(f, arena(f))
for b in ['assets/models', 'assets/beans/shared-s'] + ['assets/beans/' + r + '-starter-s' for r in realms]: put(b + '.bin.json', json.dumps({'b': base64.b64encode(arena(b + '.bin')).decode()}).encode())
for d in ('js/henchmen', 'js/minigames/versus'):
    for p in sorted((root / d).glob('*.js')): put(f'{d}/{p.name}', p.read_bytes())
if (root / 'assets/henchmen').exists():  # the sculpted bodies
    for p in sorted((root / 'assets/henchmen').iterdir()): put(f'assets/henchmen/{p.name}' + ('.json' if p.suffix == '.bin' else ''), json.dumps({'b': base64.b64encode(p.read_bytes()).decode()}).encode() if p.suffix == '.bin' else p.read_bytes())
put('index.html', (root / 'tools/studio/versus.html').read_bytes()); put('versus-page.js', (root / 'tools/studio/versus-page.js').read_bytes())
