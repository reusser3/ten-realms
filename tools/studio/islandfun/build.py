"""The workshop page for the home island fun: a copy of the game where nobody plays, with the scenes of page/ on the real islands.
python3 tools/studio/islandfun/build.py <new empty folder>
Files that no scene needs (music, mini games, henchmen) stay out. Publish the folder as it is."""
import os, re, subprocess, sys, shutil, json
here = os.path.dirname(os.path.abspath(__file__)); out = sys.argv[1]; page = here + '/page/'
base = out.rstrip('/') + '.base.html'  # kept beside the folder, so a second build into it only takes a moment
again = os.path.exists(base) and os.path.exists(out)
if not again:
    subprocess.run([sys.executable, here + '/../tryout/build.py', out], check=True); shutil.copy(out + '/index.html', base)
h = open(base).read()
i = h.index('/* Only in the test copy: the character screen'); j = h.index('</script>', i); h = h[:i] + h[j:]
# the scenes show today's version next to the new ones, with the shapes it has now
old = 'return { build, walk, air, soft,'; assert old in h
h = h.replace(old, 'return { now: { K, MAKE, HOLD, wings, rocket, umbrella, vine, carpet, bubble, slide, cloudlet, ROPE, HANG, LONG, rise }, build, walk, air, soft,')
old = 'return { build, frame, step, landed, on, read, closest:'; assert old in h
h = h.replace(old, old.replace('{ build,', '{ need: l => trees(l).length + ROOFS.length, build,'))
for old, new in [('return { frame, join, get fight()', 'return { get levi() { return L; }, frame, join, get fight()'), ('return { build, frame, strike, read,', 'return { now: { LOOK, pot, ringer, BODY, WING, FLY, many }, build, frame, strike, read,'), ('return { read, build, frame, near,', 'return { now: { pair }, read, build, frame, near,'), ('return { read, frame, tip, kind, stage,', 'return { old: { star, beam, find }, read, frame, tip, kind, stage,'), ('return { need:', 'return { model: gold, need:')]:
    assert h.count(old) == 1, old; h = h.replace(old, new)
# no grass in puddles and on stages, and no pale beam over the Arena behind the scenes
for old, new in [('Z=(v+hash(u,v,3)*.9)*CELL,e=', 'Z=(v+hash(u,v,3)*.9)*CELL;if((Grass.cut||[]).some(c=>Math.hypot(c[0]-X,c[1]-Z)<c[2]))continue;const e='), ('return{near,colors:', 'return{again(){at.x=1e9},near,colors:'), ('beam.position.set(0, Y + 47.9, 0);', 'beam.position.set(0, -900, 0);')]:
    assert h.count(old) == 1, old; h = h.replace(old, new)
h = re.sub(r'<title>.*?</title>\s*<meta name="claude:search"[^>]*>', '<title>Island fun workshop</title>\n<meta name="claude:search" content="A workshop for the home islands of a 3D island game. Twenty things to do on an island play in 3D on the real islands, now and in new versions: ways to move, high places, villagers, a race and daily surprises. Watch each one, slow it down, choose a look, a purpose and the controls, and copy the choices.">', h, count=1, flags=re.S)
parts = ['stage', 'moves-1', 'moves-2', 'moves-3', 'moves-4', 'life', 'words', 'ui']
body = ''.join('<script>\n' + open(page + p + '.js').read().replace('</script', '<\\/script') + '\n</script>\n' for p in parts if os.path.exists(page + p + '.js'))
h = h.replace('</head>', '<style>\n' + open(page + 'page.css').read() + '\n</style></head>', 1).replace('</body>', open(page + 'page.html').read() + body + '</body>')
open(out + '/index.html', 'w').write(h)
if again: sys.exit()
for d in ['js/henchmen', 'js/minigames', 'js/yard', 'assets/start', 'assets/rank', 'assets/previews']: shutil.rmtree(out + '/' + d, ignore_errors=True)
# packs without anything the scenes load
s = open(out + '/js/try.js').read(); idx = json.loads(re.search(r'TRY_INDEX = (\{.*?\});\n', s, re.S)[1])
drop = ('assets/audio', 'assets/henchmen', 'assets/crowd'); use = {v[0] for k, v in idx.items() if not k.startswith(drop)}
for f in os.listdir(out + '/packs'):
    if int(re.sub(r'\D', '', f)) not in use: os.remove(out + '/packs/' + f)
print(len(h) // 1000, 'kB page,', sum(len(f) for _, _, f in os.walk(out)), 'files,', round(sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(out) for f in fs) / 1e6), 'MB')
# pictures of menus nobody sees here
import shutil
for d in ('looks', 'training'): shutil.rmtree(out + '/assets/' + d, ignore_errors=True)
