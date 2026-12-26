/* The five abandoned resource islands: colors, texts, and where everything stands.
   Everything is in the island units of the game (js/map.js): x to the right, z toward the front, land about 6 units wide from the middle.
   The shore, the hills and the eight gathering spots are the same as in the game. */
const ISLANDS = {
  timber: { name: 'Timber island', short: 'Timber', k: 35, page: ['#27402f', '#1c3023', '#cfe08a'],
    pal: ['#4a6645', '#5b7750', '#b3aa8e', '#665a4c'], fog: '#8fa39b', mist: '#dbe6dd', dusk: '#22393f',
    line: 'A dark old forest that has swallowed its sawmill.',
    cards: [['The place', 'Giant twisted trees with hanging moss, crooked old firs, ferns and fallen trunks. It feels like the deep part of a forest.'], ['What was left behind', 'One open sawmill with half its roof gone. The rusty blade still sits on the bench, and the logs were never collected.'], ['The spooky touch', 'Bare grey trees between the green ones, mist on the forest floor, and small pale mushrooms that shine a little at night.'], ['What you gather', 'Timber, from the thick groups of firs at the eight gathering spots.']] },
  quarry: { name: 'Quarry island', short: 'Quarry', k: 38, page: ['#4a4a44', '#363631', '#ffd98a'],
    pal: ['#94958a', '#a5a395', '#c0b69f', '#817d72'], fog: '#a3aaa8', mist: '#e6e8e4', dusk: '#2b3644',
    line: 'Stone cut in steps around a pit that filled with dark water.',
    cards: [['The place', 'Cut stone ledges, tall weathered stone pillars, and stacks of blocks that were never shipped. The old pit is now a still, dark pool.'], ['What was left behind', 'The stone cutter’s house with half a roof, and a wooden crane whose last block still hangs over the water.'], ['The spooky touch', 'The leaning pillars look a bit like people standing in the mist. Hardly anything grows except moss, vines and bare trees.'], ['What you gather', 'Stone, from the piles of cut blocks at the eight gathering spots.']] },
  farm: { name: 'Farm island', short: 'Farm', k: 41, page: ['#5c4321', '#443117', '#ffdf85'],
    pal: ['#8b8748', '#9c944d', '#c4b48e', '#77664e'], fog: '#b3a990', mist: '#efe6d0', dusk: '#342f42',
    line: 'Only wheat, grown wild and taller than you.',
    cards: [['The place', 'Wheat is the only crop. Some rows still stand, some have fallen over, and some have spread past the fences.'], ['What was left behind', 'A windmill with torn sails that still turns slowly, and a leaning red barn with one door hanging open.'], ['The spooky touch', 'Bare trees at the edges of the fields, low mist between the rows, and bundles of wheat that nobody ever brought inside.'], ['What you gather', 'Wheat, from the tall golden patches at the eight gathering spots.']] },
  crystal: { name: 'Crystal island', short: 'Crystal', k: 44, page: ['#3a2f63', '#2a214b', '#d9b3ff'],
    pal: ['#6a6488', '#7a739a', '#b0a5bc', '#4f4867'], fog: '#8d8aa8', mist: '#ddd8f0', dusk: '#2b2550',
    line: 'Crystals have grown over everything, even the trees.',
    cards: [['The place', 'One giant group of crystals in the middle, with purple, blue and pink ones breaking out of dark slate all over the island.'], ['What was left behind', 'A crystal cutter’s hut. The crystals grew up through the floor and pushed the roof open.'], ['The spooky touch', 'Trees that turned to stone with crystals growing out of them, and cracks in the ground that glow, most of all at night.'], ['What you gather', 'Crystal, from the large bright groups at the eight gathering spots.']] },
  iron: { name: 'Iron island', short: 'Iron', k: 47, page: ['#57291d', '#3f1c13', '#ffb27a'],
    pal: ['#745c55', '#85695e', '#a99380', '#554240'], fog: '#a08f86', mist: '#e8dcd2', dusk: '#38292f',
    line: 'A rusty red mountain with a mine that was boarded shut.',
    cards: [['The place', 'A jagged mountain with orange veins of ore, sharp iron rocks, and ground stained with rust.'], ['What was left behind', 'The boarded-up mine entrance, and a cold brick furnace with a broken chimney.'], ['The spooky touch', 'It is pitch black behind the boards, but a lamp still burns beside them. The old rails end in the grass.'], ['What you gather', 'Iron, from the rust-colored ore rocks at the eight gathering spots.']] }
};
const TAU7 = Math.PI * 2;
/* The eight gathering spots, as in js/map.js */
const SPOTS = [...Array(8)].map((_, j) => { const a = .5 + j * TAU7 / 8, d = j % 2 ? 4.15 : 2.35; return [Math.cos(a) * d, Math.sin(a) * d]; });
/* Height added to the land of an island. s is the distance from the shore, below 0 is on land */
const SHAPE = {
  timber: () => 0,
  quarry(x, z, s, e) { const w = .22 * Math.sin(x * 1.7) + .12 * Math.sin(x * 4.1), in1 = 1 - e(-1.35, -1.0, s), d = Math.hypot(x, z * 1.08) + .10 * Math.sin(Math.atan2(z, x) * 5) + .07 * Math.sin(Math.atan2(z, x) * 9 + 1); return in1 * (.46 * e(-2.95, -3.07, z + w) + .46 * e(-4.42, -4.54, z + w * .8 - .12 * x)) - .30 * (1 - e(1.52, 1.62, d)) - .55 * (1 - e(1.08, 1.19, d)); },
  farm: () => 0,
  crystal: (x, z, s, e) => .34 * (1 - e(.8, 2.6, Math.hypot(x, z))),
  iron: (x, z, s, e) => .55 * (1 - e(1.2, 3.6, Math.hypot(x, z + .7))) * (1 - e(-1.8, -.8, s))
};
/* The old path, from the landing place to the door */
const PATHS = { timber: [[-.25, 5.6], [-.05, 4.3], [-.55, 3.1], [.05, 1.9], [.0, .95]], quarry: [[-.2, 5.6], [-.05, 4.2], [-.5, 3.2], [-1.8, 3.1], [-2.7, 3.55]], farm: [[-.2, 5.6], [.05, 4.3], [-.45, 3.1], [.1, 2.0], [0, .85]], crystal: [[-.2, 5.6], [-.05, 4.3], [-.5, 3.2], [-1.7, 2.95], [-2.8, 3.55]], iron: [[-.2, 5.6], [-.05, 4.4], [-.35, 3.2], [-.05, 2.2], [0, 1.35]] };
/* put(piece, x, z, size, turn, block) sets one thing down; scatter(count, pieces, from, to, small, large, gap, where) spreads things over free ground.
   block is how wide a thing stands in the way, compared with its size (0 = walk through it). */
const PLAN = {
  timber(q) {
    q.keep(0, 0, 1.55); q.put('mill', 0, -.15, 1.32, 0, 0); for (const [x, z, r] of [[-.45, -.6, .3], [0, -.65, .3], [.5, -.6, .3], [-.8, -.3, .25], [-.8, .15, .25], [.8, -.4, .25], [0, 0, .3], [.45, 0, .22], [1.2, -.2, .28]]) q.solid(x, z, r);
    for (const [k, x, z, s, r] of [['gnarl1', -3.3, -2.9, .92, .4], ['gnarl2', .3, -4.6, .95, 2.1], ['gnarl1', 3.1, -3.2, .85, 3.6], ['gnarl2', 4.75, .75, .80, 5], ['gnarl2', -4.9, -.7, .82, 1.1], ['gnarl1', -3.1, 3.2, .74, 2.6]]) q.put(k, x, z, s, r, .17);
    SPOTS.forEach(([x, z], j) => { for (let i = 0; i < 5; i++) { const a = i * 1.257 + j, r = i ? .37 : 0; q.put('fir' + (1 + (i + j) % 3), x + Math.cos(a) * r, z + Math.sin(a) * r, .80 + .10 * ((i + j) % 3), a * 2, 0); } q.solid(x, z, .42); });
    for (const [k, x, z, s, r] of [['dead1', 1.75, 2.75, 1.05, 0], ['dead2', -1.95, .75, 1.15, 2], ['dead1', 2.35, -1.05, 1.1, 4], ['dead2', -1.5, 4.55, 1.0, 1], ['dead1', -1.9, -2.6, 1.1, 5.2], ['dead2', 3.1, 2.6, 1.1, 3]]) q.put(k, x, z, s, r, .10);
    q.put('log', 1.35, 1.55, .95, -.5, .35); q.put('log', -2.4, -4.0, 1.0, 1.2, .3); q.put('stumpax', -1.35, 1.35, .9, .5, .18); q.put('log', 3.0, 4.0, .9, .6, .3);
    q.fences(.62, 4, 9); q.scatter(26, ['fir1', 'fir2', 'fir3'], 1.8, 5.4, .55, 1.0, .30, null, .10); q.scatter(8, ['stump'], 1.3, 5.2, .7, 1.0, .1, null, .14); q.scatter(44, ['fern'], 1.2, 5.3, .65, 1.15, .02); q.scatter(22, ['pale'], 1.4, 5.1, .8, 1.3, .02); q.scatter(70, ['tuft'], 1.1, 5.5, .7, 1.15, 0);
  },
  quarry(q) {
    q.keep(0, 0, 1.6); q.pool = [0, 0, 1.12]; q.put('hut', -3.15, 3.05, 1.25, .35, 0); for (const [x, z, r] of [[-3.65, 2.95, .3], [-3.35, 2.65, .3], [-2.9, 2.6, .3], [-2.6, 3.0, .28], [-3.45, 3.4, .25], [-2.8, 3.45, .18]]) q.solid(x, z, r); q.keep(-3.15, 3.05, .95);
    q.put('crane', 1.5, .30, 1.2, 3.45, .16); q.keep(1.5, .3, .4);
    for (const [k, x, z, s, r] of [['spire1', -3.35, -3.5, .98, 0], ['spire2', 2.75, -3.85, 1.05, 1.2], ['spire1', .35, -5.0, .82, 2.5], ['spire2', -4.75, -.75, .78, 4], ['spire1', 4.8, .55, .72, 3.3], ['spire2', 3.55, -2.75, .62, .4], ['spire2', -2.5, -4.3, .62, 5.2]]) q.put(k, x, z, s, r, .24);
    SPOTS.forEach(([x, z], j) => { q.put('blocks' + j % 3, x, z, .92, j * 1.7, .38); });
    for (const [k, x, z, s, r] of [['dead1', 2.7, 2.7, 1.1, 1], ['dead2', -1.75, 4.5, 1.05, 2.4], ['dead1', -2.6, -2.4, 1.05, 4], ['dead2', 3.3, 3.6, .95, .3]]) q.put(k, x, z, s, r, .1);
    q.fences(.62, 3, 5); q.ring(1.88, ['fence0', 'fence2', 'fence1'], [2.35, 3.05, 5.35, .95]);
    q.scatter(9, ['blocks0', 'blocks1', 'blocks2'], 2.0, 5.2, .45, .72, .15, null, .36); q.scatter(34, ['rubble0', 'rubble1'], 1.8, 5.4, .6, 1.35, .05, null, .16); q.scatter(60, ['tuft'], 1.75, 5.5, .6, 1.05, 0);
  },
  farm(q) {
    q.keep(0, 0, 1.0); q.put('mill', 0, -.05, 1.5, 0, .30); q.sails = [0, -.05, 1.5, 1.05, .43]; q.put('barn', 3.3, -2.75, 1.5, -.55, 0); q.solid(3.3, -2.75, .72); q.keep(3.3, -2.75, 1.1); q.keep(2.75, -1.95, .4);
    SPOTS.forEach(([x, z], j) => { for (let i = 0; i < 9; i++) { const a = i * 2.4, r = .16 * Math.sqrt(i); q.put(i % 3 ? 'wheat3' : 'wheat1', x + Math.cos(a) * r, z + Math.sin(a) * r, 1.05 + .1 * (i % 2), a, 0); } q.solid(x, z, .30); });
    /* the old fields: rows, with holes where the wheat died or fell over */
    for (const [cx, cz, w, d, r] of q.fields) { const c = Math.cos(r), s = Math.sin(r); for (let v = -d; v <= d; v += .26) for (let u = -w; u <= w; u += .235) { const x = cx + (u + .05 * q.rnd()) * c + v * s, z = cz - (u + .05 * q.rnd()) * s + v * c, n = Kit.fbm(x * 1.1 + 7, z * 1.1 + 3); if (!q.free(x, z, .10) || n < .33) continue; const k = n < .40 ? 'flat' : n > .62 ? 'wheat3' : q.rnd() < .30 ? 'wheat2' : 'wheat1'; q.put(k, x, z, .82 + .28 * q.rnd(), k == 'flat' ? q.rnd() : q.rnd() * 6.3, 0); } }
    for (const [k, x, z, s, r] of [['dead1', -4.75, -.35, 1.2, 0], ['dead2', 1.35, -4.75, 1.15, 2], ['dead1', 4.75, .85, 1.15, 3.4], ['dead2', -2.1, 4.65, 1.05, 1.2], ['dead1', -3.35, -3.3, 1.1, 5]]) q.put(k, x, z, s, r, .1);
    q.fences(.62, 5, 6); q.around([[-4.6, .55], [-4.35, 3.0], [-2.6, 4.25]], .95); q.around([[4.6, 1.5], [3.7, 3.35], [2.0, 4.55]], .95); q.around([[-4.4, -1.25], [-3.6, -3.0], [-2.2, -4.25], [-.5, -4.95]], 1.0);
    for (const [x, z] of [[.95, 1.35], [1.15, 1.6], [2.15, -2.15], [-1.35, .35], [-1.55, .1], [2.35, -1.5]]) q.put('sheaf', x, z, .85, x * 3, .14);
    q.scatter(34, ['wheat2', 'wheat1'], 1.2, 5.45, .6, .95, 0); q.scatter(10, ['flat'], 1.2, 5.2, .8, 1.1, 0);
  },
  crystal(q) {
    q.keep(0, 0, 1.35); q.put('heart', 0, 0, .92, .4, .58); q.put('hut', -3.15, 3.05, 1.25, .35, 0); q.solid(-3.2, 2.95, .58); q.keep(-3.15, 3.05, 1.0);
    SPOTS.forEach(([x, z], j) => { q.put('gem' + j % 3, x, z, 1.12, j * 2, .24); q.put('gem' + (j + 1) % 3, x + .28 * Math.cos(j), z + .28 * Math.sin(j), .72, j, 0); });
    for (const [k, x, z, s, r] of [['stree1', 2.75, 2.8, 1.25, 0], ['stree2', -3.0, -2.7, 1.45, 2], ['stree1', .2, -4.6, 1.35, 4], ['stree2', 4.65, .85, 1.25, 1], ['stree1', -4.7, -.6, 1.15, 3], ['stree2', 3.05, -3.1, 1.3, 5], ['stree2', -1.55, 4.5, 1.1, .6]]) q.put(k, x, z, s, r, .11);
    q.fences(.62, 4, 3); q.scatter(24, ['gem0', 'gem1', 'gem2'], 1.6, 5.3, .32, .72, .12, null, .20); q.scatter(24, ['slate0', 'slate1'], 1.5, 5.4, .6, 1.3, .08, null, .17); q.scatter(50, ['tuft'], 1.4, 5.5, .6, 1.0, 0);
  },
  iron(q) {
    q.keep(0, -.1, 1.45); q.put('mine', 0, -.40, 1.12, 0, .0); for (const [x, z, r] of [[0, -.6, .95], [-.75, -.35, .55], [.75, -.4, .55], [0, .5, .38], [-.55, .25, .42], [.6, .3, .40]]) q.solid(x, z, r);
    q.put('smelter', 3.95, 1.15, 1.3, -.45, .40); q.keep(3.95, 1.15, .85); q.keep(3.6, 1.9, .4);
    SPOTS.forEach(([x, z], j) => { q.put('ore' + j % 2, x, z, 1.15, j * 2, .30); q.put('ore' + (j + 1) % 2, x + .33 * Math.cos(j * 2), z + .33 * Math.sin(j * 2), .72, j, 0); });
    for (const [k, x, z, s, r] of [['dead1', -2.95, 2.75, 1.25, 0], ['dead2', 2.95, -3.1, 1.2, 2], ['dead1', -3.35, -2.75, 1.2, 4], ['dead2', 1.75, 2.55, 1.05, 1], ['dead1', .55, -4.75, 1.1, 5], ['dead2', -4.85, -.7, 1.0, 3]]) q.put(k, x, z, s, r, .1);
    q.rails(); q.fences(.70, 3, 8); for (const [x, z, s] of [[-2.3, -3.4, 1.3], [-2.9, -2.0, 1.15], [2.2, -3.6, 1.35], [3.6, -2.3, 1.1], [-1.7, -4.6, 1.2], [4.8, -.1, 1.0], [-4.6, .4, 1.05]]) q.put('spikes' + (x > 0 ? 1 : 0), x, z, s * 1.2, x * 5, .20);
    q.scatter(20, ['spikes0', 'spikes1'], 1.7, 5.4, .45, 1.0, .12, null, .20); q.scatter(12, ['ore0', 'ore1'], 1.7, 5.3, .4, .7, .1, null, .25); q.scatter(60, ['tuft'], 1.5, 5.5, .6, 1.05, 0);
  }
};
const FIELDS = [[-2.95, 1.95, 1.35, 1.35, .25], [2.45, 3.0, 1.25, 1.0, .55], [-2.1, -2.45, 1.75, 1.35, -.45], [3.0, .55, 1.2, .60, 0], [.9, -3.65, .9, .75, .1]];
