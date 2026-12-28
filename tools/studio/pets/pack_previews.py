"""Makes the previews of the mini games from the films of look_pictures/game_films.js and own_films.js:
  python3 pack_previews.py <folder with the films and games.json> [folder of the game, to put them in assets/previews too]
page/data/previews.json   the 90 games: { kinds, per, list: [{ id, n, k (number of its kind), d, i (number of its picture) }] }
page/data/previews.webp   one picture of every game, ten in a row, 400 x 250 each
page/data/films-<k>.json  { id: moving WebP in base64 }, `per` games in a file
assets/previews           the same for the game: index.json, previews.webp and <id>.webp (moving). Needs ffmpeg."""
import base64, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image
FROM, HERE = Path(sys.argv[1]), Path(__file__).resolve().parent; OUT = HERE / 'page/data'; SHIP = Path(sys.argv[2]) / 'assets/previews' if len(sys.argv) > 2 else None
PER, W, H, N = 15, 640, 400, 24; ORDER = ['Everyone', 'Against henchmen', 'Teams', 'Duels', 'One against all', 'Alone']
# Which of the 24 pictures is the still one, and which part of the picture to show (left, top, width; 1 is all of it). The rest is worked out from where the players are.
STILL = {'versus-9': 8, 'clash-S11': 0}
PART = {k: (0, 0, 1) for k in ['versus-%d' % n for n in (4, 6, 7, 9, 10, 16, 17, 18, 26, 31, 32, 33, 49)] + ['clash-' + n for n in ('P19', 'P23', 'S04', 'S06', 'S11', 'S14', 'S15', 'S16', 'S19', 'S20', 'S24')]}


def part(key, box):
    """The piece of the picture with you and the henchman, or you and the closest others, never less than 56% wide."""
    if key in PART: return PART[key]
    if not box: return 0, 0, 1
    pts = []
    for b in box:
        pts += [b['me'], *b['foe']]
        if not b['foe']: pts += sorted(b['all'], key=lambda q: (q[0] - b['me'][0]) ** 2 + (q[1] - b['me'][1]) ** 2)[:2 if len(b['all']) < 5 else 3]
    xs, ys = [q[i] for q in pts for i in (0, 2)], [q[i] for q in pts for i in (1, 3)]; x0, x1, y0, y1 = max(0, min(xs) - .1), min(1, max(xs) + .1), max(0, min(ys) - .1), min(1, max(ys) + .12)
    w = min(1, max(.56, x1 - x0, y1 - y0)); return min(max(0, (x0 + x1 - w) / 2), 1 - w), min(max(0, (y0 + y1 - w) / 2), 1 - w), w


def one(g):
    f = FROM / (g['film'] + '.jpg'); m = Image.open(f).convert('RGB'); j = f.with_suffix('.json'); x, y, w = part(g['film'], json.loads(j.read_text()) if j.exists() else None); L = []
    for i in range(N): L.append(m.crop((round(x * W), round((i + y) * H), round((x + w) * W), round((i + y + w) * H))))
    raw = b''.join(q.resize((320, 200), Image.LANCZOS).tobytes() for q in L)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '320x200', '-r', '10', '-i', '-', '-c:v', 'libwebp_anim', '-loop', '0', '-quality', '50', '-compression_level', '5', '-f', 'webp', '-'], input=raw, capture_output=True, check=True)
    return L[STILL.get(g['film'], 8)].resize((400, 250), Image.LANCZOS), r.stdout


G = sorted(json.loads((FROM / 'games.json').read_text()), key=lambda g: g['n'].lower()); G = [g for g in G if (FROM / (g['film'] + '.jpg')).exists() or print('no film:', g['film'], g['n'])]
with ThreadPoolExecutor(4) as ex: R = list(ex.map(one, G))
S = Image.new('RGB', (4000, 2250))
for i, (still, _) in enumerate(R): S.paste(still, (i % 10 * 400, i // 10 * 250))
S.save(OUT / 'previews.webp', quality=78, method=5); info = {'kinds': ORDER, 'per': PER, 'list': [{'id': g['id'], 'n': g['n'], 'k': ORDER.index(g['kind']), 'd': g['d'], 'i': i} for i, g in enumerate(G)]}
(OUT / 'previews.json').write_text(json.dumps(info, separators=(',', ':')))
for k in range(0, len(G), PER): (OUT / f'films-{k // PER}.json').write_text(json.dumps({G[i]['id']: base64.b64encode(R[i][1]).decode() for i in range(k, min(k + PER, len(G)))}))
if SHIP:
    SHIP.mkdir(parents=True, exist_ok=True); (SHIP / 'previews.webp').write_bytes((OUT / 'previews.webp').read_bytes()); (SHIP / 'index.json').write_text(json.dumps([g['id'] for g in G]))
    for g, (_, b) in zip(G, R): (SHIP / (g['id'] + '.webp')).write_bytes(b)
print(len(G), 'games, films', sum(len(b) for _, b in R) >> 10, 'KB, pictures', (OUT / 'previews.webp').stat().st_size >> 10, 'KB')
