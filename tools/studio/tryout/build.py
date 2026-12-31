"""Makes a copy of the game to try something before it goes live: practice mode, no shared world, and enough credits and rank to buy things.
python3 tools/studio/tryout/build.py <new empty folder>
The models go in packs, because an artifact holds a limited number of files. js/try.js in the copy hands them out as if they were loose files."""
import json, os, re, shutil, sys, gzip
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')); out = sys.argv[1]; os.makedirs(out)
MAX = 7_000_000; packs = []; index = {}; cur = []; size = 0; group = None
def flush():
    global cur, size
    if cur:
        name = 'packs/p%d.bin' % len(packs); os.makedirs(out + '/packs', exist_ok=True); at = 0
        with open(os.path.join(out, name), 'wb') as f:
            for p, b in cur: f.write(b); index[p] = [len(packs), at, len(b)]; at += len(b)
        packs.append(name)
    cur = []; size = 0
def copy(p): os.makedirs(os.path.dirname(os.path.join(out, p)) or out, exist_ok=True); shutil.copy(os.path.join(root, p), os.path.join(out, p))
files = sorted(os.path.relpath(os.path.join(d, f), root) for t in ['assets', 'js', 'css', 'vendor'] for d, _, fs in os.walk(os.path.join(root, t)) for f in fs)
for p in files:
    if p.startswith('vendor/firebase') or p.endswith('.md') or p == 'js/config.js': continue
    if p.startswith('assets/') and p.endswith(('.bin', '.json', '.mp3', '.br')):
        g = '/'.join(p.split('/')[:2]) + '/' + os.path.basename(p).split('-')[0] if p.startswith(('assets/homes', 'assets/beans', 'assets/ships', 'assets/weapons')) else '/'.join(p.split('/')[:2])
        b = gzip.compress(open(os.path.join(root, p), 'rb').read(), 6, mtime=0)
        if g != group and size > 1_500_000 or size + len(b) > MAX: flush()
        group = g; cur.append((p, b)); size += len(b)
    else: copy(p)
flush()
open(out + '/js/config.js', 'w').write('const CONFIG = { databaseURL: "" };\n')
here = os.path.dirname(os.path.abspath(__file__))
open(out + '/js/try.js', 'w').write('const TRY_PACKS = ' + json.dumps(packs) + ', TRY_INDEX = ' + json.dumps(index, separators=(',', ':')) + ';\n' + open(here + '/try.js').read())
shutil.copy(here + '/start.js', out + '/js/start.js')
h = open(root + '/index.html').read(); h = re.sub(r'<script src="vendor/firebase[^\n]*\n', '', h)
h = h.replace('<title>Ten Realms</title>', '<title>Ten Realms test game</title>\n<meta name="claude:search" content="A playable test copy of a 3D island game. Pick a realm, walk around, visit the market and the workshop, and buy and wear extras for a character. Nothing here is shared with the real game.">')
h = h.replace('<script src="vendor/three.min.js"></script>', '<script src="js/try.js"></script>\n<script src="vendor/three.min.js"></script>').replace('\nmain\n`', '\nmain\nstart\n`'); assert 'start\n`' in h and 'js/try.js' in h
# The scripts of the list go into the page itself, each in its own tag, so there are fewer files
m = re.search(r"for \(const f of `\n(.*?)`\.trim\(\)\.split\('\\n'\)\) document\.write\([^\n]*\n</script>", h, re.S); inline = ''
for f in m[1].split():
    q = out + '/js/' + f + '.js'; inline += '<script>\n' + open(q).read().replace('</script', '<\\/script') + '\n</script>\n'; os.remove(q)
h = h[:m.start()] + '</script>\n' + inline + h[m.end():]
open(out + '/index.html', 'w').write(h)
n = sum(len(f) for _, _, f in os.walk(out)); print(n, 'files', len(packs), 'packs', round(sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(out) for f in fs) / 1e6), 'MB')
