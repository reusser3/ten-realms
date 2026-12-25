"""Packs the free KayKit models we use into one small file for the game.
Usage: python3 tools/pack-models.py <folder with .gltf and .bin files> [name ...]
Without names it packs the models already listed in assets/models.json."""
import json, struct, sys, os
src = sys.argv[1]; here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
names = sys.argv[2:] or [n for n in json.load(open(here + '/models.json')) if '#' not in n]
out, blob = {}, bytearray()
def read(d, b, i):
    a = d['accessors'][i]; v = d['bufferViews'][a['bufferView']]
    n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3}[a['type']]; f = {5126: 'f', 5123: 'H', 5125: 'I'}[a['componentType']]
    size = struct.calcsize(f) * n; step = v.get('byteStride', size); at = v.get('byteOffset', 0) + a.get('byteOffset', 0)
    return [struct.unpack_from('<%d%s' % (n, f), b, at + k * step) for k in range(a['count'])]
def put(fmt, vals):
    while len(blob) % 4: blob.append(0)
    at = len(blob); blob.extend(struct.pack('<%d%s' % (len(vals), fmt), *vals)); return at
for name in names:
    d = json.load(open(f'{src}/{name}.gltf')); b = open(f"{src}/{d['buffers'][0]['uri']}", 'rb').read()
    parent = {c: i for i, n in enumerate(d['nodes']) for c in n.get('children', [])}
    parts = {name: ([], [], [], []), name + '#fan': ([], [], [], [])}; pivot = None
    for i, node in enumerate(d['nodes']):
        assert not node.get('rotation') and not node.get('scale'), name
        t = [0, 0, 0]; k = i
        while k is not None: t = [x + y for x, y in zip(t, d['nodes'][k].get('translation', [0, 0, 0]))]; k = parent.get(k)
        fan = 'fan' in node['name']
        if fan: pivot, t = t, [0, 0, 0]
        P, N, U, I = parts[name + '#fan' if fan else name]
        for p in d['meshes'][node['mesh']]['primitives']:
            base = len(P); at = p['attributes']
            P += [tuple(a + c for a, c in zip(v, t)) for v in read(d, b, at['POSITION'])]
            N += read(d, b, at['NORMAL']); U += read(d, b, at['TEXCOORD_0']); I += [base + v[0] for v in read(d, b, p['indices'])]
    for key, (P, N, U, I) in parts.items():
        if not P: continue
        out[key] = {'n': len(P), 'i': len(I), 'p': put('f', [x for v in P for x in v]), 'm': put('b', [max(-127, min(127, round(x * 127))) for v in N for x in v]), 'u': put('f', [x for v in U for x in v]), 'x': put('H', I)}
        if '#' in key: out[key]['at'] = pivot
json.dump(out, open(here + '/models.json', 'w'), separators=(',', ':')); open(here + '/models.bin', 'wb').write(blob)
print(len(out), 'models', len(blob) // 1024, 'KB')
