/* Square designs for the little map in the top right corner. They use the real islands of the game: shapes from data/square-map.json (../look_pictures/map.js),
   photographs from data/square-map-<realm>.json (../look_pictures/above.js and pack_above.py).
   MiniMaps.draw(canvas, style, state): style 0 is how it is now, 1 From above, 2 Little houses, 3 Signs. MiniMaps.onphoto is called when a photograph has arrived.
   state: { r: realm, sea: on the ship, night, t: seconds, c: color of the realm, m: its metal } */
const MiniMaps = (() => {
  const TAU = Math.PI * 2, S = Math.sin, C = Math.cos, WILD = ['#4f8a45', '#9a9c98', '#e0c05a', '#9ad7ee', '#a88468'], WN = ['Timber', 'Quarry', 'Farm', 'Crystal', 'Iron'], RC = ['#8a4fc0', '#c9653f', '#b5302a', '#2f7d3b', '#d9a441', '#4f6f9f', '#3a3f5a', '#d8501f', '#4f9fe0', '#1f9a94'];
  const SIZE = [[132, 132], [164, 164], [164, 164], [164, 164]], SMALL = [[104, 104], [124, 124], [124, 124], [124, 124]];
  let D = null; const load = () => D ? Promise.resolve(D) : fetch('data/square-map.json').then(r => r.json()).then(d => D = d);
  const mix = (a, b, k) => { const p = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), A = p(a), B = p(b); return '#' + A.map((v, i) => Math.round(v + (B[i] - v) * k).toString(16).padStart(2, '0')).join(''); };
  /* A little walk or sail, so the map is seen at work */
  function you(st) {
    const h = D.lands[1 + st.r], w = (x, z) => [h.x + x * h.S, h.z + z * h.S]; if (!st.sea) { const u = (S(st.t * .16) + 1) / 2, P = [[.45, 10.4], [.2, 5.4], [-3.2, 6.6], [-6.6, 5.7]], q = u * 3, i = Math.min(2, q | 0), f = q - i, a = P[i], b = P[i + 1], d = C(st.t * .16) < 0 ? -1 : 1; const [x, z] = w(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); return { x, z, a: Math.atan2((b[0] - a[0]) * d, (b[1] - a[1]) * d), span: 21 }; }
    const k = Math.atan2(h.z, h.x) + .1 + st.t * .012, R = 92; return { x: C(k) * R, z: S(k) * R, a: Math.atan2(-S(k), C(k)), span: 74 };
  }
  const colorOf = l => l.k == 'home' ? D.ground[l.i] : l.k == 'wild' ? WILD[l.i] : l.k == 'arena' ? '#ecd9a8' : '#c98a4a', shut = (l, st) => l.k == 'wild' && l.need > (st.rich ? 99 : 6);
  const near = me => { let b = null, d = 1e9; for (const l of D.lands) { const q = Math.hypot(l.x - me.x, l.z - me.z) - l.R; if (q < d) { d = q; b = l; } } return d < 4 ? b : null; };
  const place = (me, st) => { const l = near(me); return !l ? 'Open sea' : l.k == 'home' ? l.i == st.r ? 'Home' : D.names[l.i] : l.k == 'wild' ? WN[l.i] + ' island' : l.k == 'arena' ? 'The Arena' : 'Lantern market'; };
  /* The things that move or call you, as [kind, x, z, extra] */
  function marks(me, st) {
    const h = D.lands[1 + st.r], w = (l, x, z) => [l.x + x * l.S, l.z + z * l.S], L = [], o = (st.r + 3) % 10, o2 = (st.r + 6) % 10;
    if (!st.sea) { L.push(['ship', ...w(h, 1.9, 15.4), RC[st.r]], ['goal', ...w(h, 4.2, 5.2)], ['friend', ...w(h, 2.4 + S(st.t * .3) * 1.4, 7.6), RC[o]]); }
    else { const g = D.lands.find(l => l.k == 'wild' && !shut(l, st) && Math.hypot(l.x - me.x, l.z - me.z) < 75); L.push(['home', h.x, h.z, RC[st.r]]); if (g) L.push(['goal', g.x, g.z]); const k = Math.atan2(me.z, me.x); L.push(['boat', C(k + .28) * 80, S(k + .28) * 80, RC[o], k + 2], ['boat', C(k - .3) * 100, S(k - .3) * 100, RC[o2], k], ['beast', C(k - .42 + S(st.t * .1) * .1) * 84, S(k - .42) * 84]); }
    return L;
  }
  const poly = (g, l, P) => { g.beginPath(); if (l.k == 'trade') { for (let i = 0; i < 20; i++) { const a = i / 20 * TAU, r = l.R * (i % 4 == 1 ? 1.25 : 1), q = P(l.x + C(a) * r, l.z + S(a) * r); g[i ? 'lineTo' : 'moveTo'](q[0], q[1]); } } else l.p.forEach((r, i) => { const a = i / 72 * TAU - Math.PI, q = P(l.x + C(a) * r * l.S, l.z + S(a) * r * l.S); g[i ? 'lineTo' : 'moveTo'](q[0], q[1]); }); g.closePath(); };
  const line = (g, l, pts, P) => { g.beginPath(); pts.forEach(([x, z], i) => { const q = P(l.x + x * l.S, l.z + z * l.S); g[i ? 'lineTo' : 'moveTo'](q[0], q[1]); }); };
  const dot = (g, x, y, r, c, e = '#fff', w = 1.5) => { g.beginPath(); g.arc(x, y, r, 0, TAU); g.fillStyle = c; g.fill(); if (e) { g.lineWidth = w; g.strokeStyle = e; g.stroke(); } };
  const text = (g, s, x, y, px, c, font = '"Lilita One"', edge) => { g.font = `400 ${px}px ${font},Nunito,sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; if (edge) { g.lineJoin = 'round'; g.lineWidth = px * .3; g.strokeStyle = edge; g.strokeText(s, x, y); } g.fillStyle = c; g.fillText(s, x, y); };
  function arrow(g, x, y, a, s, c = '#ff5a1f', e = '#fff') { g.save(); g.translate(x, y); g.rotate(Math.PI - a); g.beginPath(); g.moveTo(0, -9 * s); g.lineTo(6.6 * s, 7 * s); g.lineTo(0, 3.4 * s); g.lineTo(-6.6 * s, 7 * s); g.closePath(); g.lineJoin = 'round'; g.lineWidth = 3 * s; g.strokeStyle = e; g.stroke(); g.fillStyle = c; g.fill(); g.restore(); }
  function boat(g, x, y, a, r, c, e = '#fff') { g.save(); g.translate(x, y); g.rotate(-a); g.beginPath(); g.moveTo(r * 1.5, 0); g.quadraticCurveTo(0, r, -r, r * .7); g.lineTo(-r, -r * .7); g.quadraticCurveTo(0, -r, r * 1.5, 0); g.fillStyle = c; g.fill(); g.lineWidth = 1.5; g.strokeStyle = e; g.stroke(); g.restore(); }
  function house(g, x, y, s, c, e = '#fff') { g.beginPath(); g.moveTo(x, y - 7 * s); g.lineTo(x + 7 * s, y); g.lineTo(x + 4.6 * s, y); g.lineTo(x + 4.6 * s, y + 6 * s); g.lineTo(x - 4.6 * s, y + 6 * s); g.lineTo(x - 4.6 * s, y); g.lineTo(x - 7 * s, y); g.closePath(); g.fillStyle = c; g.strokeStyle = e; g.lineWidth = 1.5; g.lineJoin = 'round'; g.fill(); g.stroke(); }
  const BUILT = [0, 1, 2, 3, 4, 13];
  /* The flat map: sea, islands, roads and houses */
  function flat(g, P, me, st, k, pal) {
    for (const l of D.lands) { if (Math.hypot(l.x - me.x, l.z - me.z) > me.span * 1.6 + l.R) continue; const no = shut(l, st), c = no ? '#5a6b78' : colorOf(l); if (l.k == 'home') { line(g, l, [[D.dock.x, 11.5], [D.dock.x, 16.3]], P); g.lineWidth = 1.5 * k * l.S; g.lineCap = 'butt'; g.strokeStyle = pal.dock || '#8a6238'; g.stroke(); }
      poly(g, l, P); g.lineJoin = 'round'; g.lineWidth = 5; g.strokeStyle = pal.shore || '#8fe0d899'; g.stroke(); g.fillStyle = pal.land ? pal.land(c) : c; g.fill(); if (pal.ink) { g.lineWidth = 1.6; g.strokeStyle = pal.ink; g.stroke(); }
      if (l.k == 'home' && !st.sea) { for (const r of D.roads) { line(g, l, r, P); g.lineWidth = 1 * k * l.S; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = pal.road || '#fff3d0b0'; g.stroke(); } }
      if (no) text(g, '?', ...P(l.x, l.z), 14, pal.ink || '#dfe8ee'); else if (st.sea && l.k == 'arena') dot(g, ...P(l.x, l.z), 5, pal.ink || '#5a2a7a', null); }
    if (!st.sea) { const l = D.lands[1 + st.r]; for (const i of BUILT) { const [x, y] = P(l.x + D.plots[i][0] * l.S, l.z + D.plots[i][1] * l.S); pal.hut(x, y, i ? 1 : 1.5, i); } }
  }
  function things(g, P, me, st, rim, sk) {
    for (const [k, x0, z0, c, a] of marks(me, st)) { const [x, y, out] = rim(...P(x0, z0)); if (k == 'ship') boat(g, x, y, Math.PI / 2, out ? 4 : 5.5, sk.ship || '#8a5a34', sk.edge); if (k == 'goal') sk.goal(x, y); if (k == 'friend') dot(g, x, y, 4.6, c, sk.edge); if (k == 'boat') boat(g, x, y, a, 5, c, sk.edge); if (k == 'beast') sk.beast ? sk.beast(x, y) : dot(g, x, y, 6, '#d8202c'); if (k == 'home' && out) house(g, x, y, 1, c, sk.edge); }
  }
  /* ---------- The square maps ---------- */
  const KEY = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'], pics = {}, HERE = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 13], SIGN = ['hall', 'market', 'work', 'yard', 'fish', 'butcher', 'bakery', 'garden', 'decor', 'mon', , , 'pet', 'port'];
  /* A photograph, or null while it is on its way. Whoever draws gets told by MiniMaps.onphoto. If it fails, it is asked for again after 4 seconds. */
  function photo(n) { const k = n.split('-')[1]; let q = pics[k]; if (!q || q.bad && performance.now() > q.bad) { q = pics[k] = {}; fetch(`data/square-map-${k}.json`).then(r => { if (!r.ok) throw Error(r.status); return r.json(); }).then(d => Promise.all(Object.entries(d).map(([v, b]) => new Promise((ok, no) => { const I = new Image(); I.onload = () => { q[v + '-' + k] = I; ok(); }; I.onerror = no; I.src = 'data:image/webp;base64,' + b; })))).then(() => MiniMaps.onphoto && MiniMaps.onphoto()).catch(() => { q.bad = performance.now() + 4000; }); } return q[n] || null; }
  /* Signs, drawn in a field of 16 x 16 */
  const P2 = {
    hall: ['#e0a21a', 'M2 5l3.2 2.6L8 3l2.8 4.6L14 5l-1.4 8H3.4z'], market: ['#c2417c', 'M5.6 2.8L2 5l1.6 3 1.4-.7V13h6V7.3l1.4.7L14 5l-3.6-2.2C9.7 4.4 6.3 4.4 5.6 2.8z'], work: ['#6d5a4c', 'M3 3h8l2 2.6-2 1.2H9.3V14H6.7V6.8H3z'],
    yard: ['#c0392b', 'M3 2l6 6.2 1.4-1.4 1.2 1.2-1.3 1.3 2.7 2.8-1.4 1.4-2.8-2.7-1.3 1.3-1.2-1.2L7.7 9.5 2 3.5zM13 2l1 1-3 3.4-1.4-1.4zM5.2 9.6l1.4 1.4-2.6 2.5-1.5-1.5z'], fish: ['#1f7fb8', 'M1.8 4.5l3 2.3C7 3.8 11.5 3.8 14.3 8c-2.8 4.2-7.3 4.2-9.5 1.2l-3 2.3L3 8z'],
    butcher: ['#a83a2e', 'M9.8 2.2c3-.6 4.8 1.8 3.9 4.6-.8 2.6-3.5 3.7-6 3.2l-2 2c.4 1.4-1 2.5-2 1.5-.2-.3-.3-.6-.9-.7-1.3-.4-.7-2.3.9-2.1l2.1-2.1C5.2 5.7 7 2.8 9.8 2.2z'], bakery: ['#c77a1e', 'M4.5 4h7C15 4 15 7.6 12.8 8v4.5H3.2V8C1 7.6 1 4 4.5 4z'],
    garden: ['#3d8b3a', 'M7.2 14V9.5C3.5 9.5 2.3 7 2.5 4.2c3 0 4.9 1.1 5.5 3.3.6-2.9 2.6-4.5 5.7-4.7.2 3.7-1.5 6-4.9 6.3V14z'], decor: ['#7d4bb0', 'M4 2h2v5.5h6V14h-2v-3H6v3H4z'], mon: ['#7b8894', 'M8 1.5l1.9 4 4.4.5-3.3 3 .9 4.4L8 11.2l-3.9 2.2L5 9 1.7 6l4.4-.5z'],
    pet: ['#b5652b', 'M8 7.5c2.3 0 4.3 2.4 4 4.5-.3 1.9-2.5 1.3-4 1.3s-3.7.6-4-1.3c-.3-2.1 1.7-4.5 4-4.5zM3 5.3a1.4 1.8 0 1 0 .1 0zM6 2.4a1.4 1.9 0 1 0 .1 0zM10 2.4a1.4 1.9 0 1 0 .1 0zM13 5.3a1.4 1.8 0 1 0 .1 0z'], port: ['#27507f', 'M7 5.6V4.9a1.9 1.9 0 1 1 2 0v.7h2.5v1.7H9v4.6c1.7-.3 2.9-1.2 3.2-2.5l-1.2.3L12.8 7 14.5 9.6l-.9-.1C13.3 12.2 11 14 8 14S2.7 12.2 2.4 9.5l-.9.1L3.2 7 5 9.7l-1.2-.3C4.1 10.7 5.3 11.6 7 11.9V7.3H4.5V5.6z'],
    tree: ['#2f7a35', 'M8 1.5L12.5 7H10.8L13.5 11H9v3H7v-3H2.5L5.2 7H3.5z'], rock: ['#767b80', 'M2 12.5L4 7l3.5-3.5L11.5 5 14 9.5l-.5 3z'], wheat: ['#c79a1c', 'M7.2 14V11C4.5 11 3.5 9.5 3.5 7.5 5 7.5 6 7.9 6.6 8.5 5.5 7.5 5 6 5.5 4.5c1 .3 1.7.8 2.1 1.5C7.3 4.5 7.4 3 8 1.8c.6 1.2.7 2.7.4 4.2.4-.7 1.1-1.2 2.1-1.5.5 1.5 0 3-1.1 4 .6-.6 1.6-1 3.1-1 0 2-1 3.5-3.7 3.5v3z'], gem: ['#7a4fd0', 'M4.5 3h7L14.5 6.5 8 14 1.5 6.5z'], ore: ['#8a5236', 'M2 9l3-2 2.5 2v4H2zM8.5 9l3-2 2.5 2v4H8.5zM5.2 5.2L8 3l3 2.2L8.2 7z'],
    arena: ['#4a2470', 'M8 1.5c3.8 0 5.8 2.5 5.8 5.3 0 2-1 3.2-1.9 4l.3 3-1.9-1.2L8 14l-2.3-1.4L3.8 13.8l.3-3c-.9-.8-1.9-2-1.9-4C2.2 4 4.2 1.5 8 1.5zM4.6 6.5c.4 1.7 1.5 2.2 2.7 1.8C7 7 6 6.3 4.6 6.5zM11.4 6.5C10 6.3 9 7 8.7 8.3c1.2.4 2.3-.1 2.7-1.8z'], trade: ['#d06a1c', 'M6 1.5h4V3h1.5C13 5 13.5 6.2 13.5 7.8S13 11 11.5 12.5H10V14.5H6V12.5H4.5C3 11 2.5 9.4 2.5 7.8S3 5 4.5 3H6z']
  }, shape = {}, WS = ['tree', 'rock', 'wheat', 'gem', 'ore'];
  function sign(g, n, x, y, r, c) { const [c0, d] = P2[n], s = r / 8 * .74; shape[n] = shape[n] || new Path2D(d); g.fillStyle = '#0005'; g.fillRect(x - r, y - r + 1.5, 2 * r, 2 * r); g.fillStyle = c || c0; g.fillRect(x - r, y - r, 2 * r, 2 * r); g.lineWidth = 1; g.strokeStyle = '#fff'; g.strokeRect(x - r, y - r, 2 * r, 2 * r); g.save(); g.translate(x - 8 * s, y - 8 * s); g.scale(s, s); g.fillStyle = '#fff'; g.fill(shape[n], 'evenodd'); g.restore(); }
  /* What walks around: critters on foot, crates at sea */
  function extras(me, st) { const h = D.lands[1 + st.r]; if (st.sea) return Array.from({ length: 9 }, (_, i) => { const a = Math.atan2(h.z, h.x) + (i * .618 % 1 - .4) * 1.4, r = 72 + i * 37 % 34; return ['crate', C(a) * r, S(a) * r]; }); return [[-6.2, 7.6], [6.4, 6.9], [-1.9, 3.1], [2.6, .6], [-8.8, 2.4], [1.9, 10.9]].map(([x, z], i) => ['critter', h.x + (x + S(st.t * .25 + i * 2) * .5) * h.S, h.z + (z + C(st.t * .2 + i) * .4) * h.S]); }
  function drawing(g, P, me, st, k) {
    for (const l of D.lands) {
      if (Math.abs(l.x - me.x) > me.span + l.R * 1.4 || Math.abs(l.z - me.z) > me.span + l.R * 1.4) continue; const no = shut(l, st), c = no ? '#5a6b78' : colorOf(l), u = l.S * k, blob = (f, col) => { g.beginPath(); (l.p || Array(72).fill(1)).forEach((r, i) => { const a = i / 72 * TAU - Math.PI, q = P(l.x + C(a) * (r + f) * l.S, l.z + S(a) * (r + f) * l.S); g[i ? 'lineTo' : 'moveTo'](q[0], q[1]); }); g.closePath(); g.fillStyle = col; g.fill(); };
      if (l.k == 'trade') { for (let i = 0; i < 5; i++) { const a = TAU / 4 + i * TAU / 5, [x, y] = P(l.x, l.z), [X, Y] = P(l.x + C(a) * l.R * 1.25, l.z + S(a) * l.R * 1.25); g.beginPath(); g.moveTo(x, y); g.lineTo(X, Y); g.lineWidth = Math.max(2, k * .5); g.strokeStyle = '#8a6238'; g.stroke(); } dot(g, ...P(l.x, l.z), l.R * k, '#c98a4a', '#8a6238', 1); if (st.sea) sign(g, 'trade', ...P(l.x, l.z), 6.5); continue; }
      if (l.k == 'home') { line(g, l, [[D.dock.x, 11.5], [D.dock.x, 16.3]], P); g.lineWidth = 1.1 * u; g.lineCap = 'butt'; g.strokeStyle = '#8a6238'; g.stroke(); if (!st.sea) { g.strokeStyle = '#c89a60'; g.lineWidth = .8 * u; g.setLineDash([.22 * u, .12 * u]); g.stroke(); g.setLineDash([]); } }
      blob(1.9, '#ffffff14'); blob(1.1, '#8fe8de40'); if (l.k == 'arena') { blob(2.5, '#d8f6f655'); blob(-1.5, '#2b3050'); dot(g, ...P(l.x, l.z), 7.5 * k, '#6b5a8a', '#e0b84a', 1.5); if (st.sea) sign(g, 'arena', ...P(l.x, l.z), 8); continue; }
      blob(.25, '#fdfaf0'); blob(0, no ? '#4b5a66' : l.k == 'home' && l.i == 7 ? '#6d625c' : '#ecd9a6'); blob(-1.3, c); blob(-3, mix(c, '#ffffff', .1));
      if (no) { for (const [x, z, r] of [[-2.2, .6, 2.2], [1.9, 1, 2.4], [0, -1.3, 2.7], [3.4, -.6, 1.6], [-3.6, -.8, 1.5]]) dot(g, ...P(l.x + x * l.S, l.z + z * l.S), r * u, '#8593a0', null); text(g, '?', ...P(l.x, l.z), 14, '#fff'); continue; }
      if (l.k == 'wild') { for (const [x, z] of D.tiles) if (Math.hypot(x - l.x, z - l.z) < l.R) dot(g, ...P(x, z), st.sea ? 1.9 : 5, mix(WILD[l.i], '#12301a', .45), null); if (st.sea) sign(g, WS[l.i], ...P(l.x, l.z), 6.5); continue; }
      /* the hill of the Realm House, the roads, and everything that grows */
      dot(g, ...P(l.x, l.z - 4 * l.S), 3 * u, mix(c, '#3a2a18', .22), null); dot(g, ...P(l.x, l.z - 4.2 * l.S), 2.6 * u, mix(c, '#ffffff', .18), null); for (const [q, col] of [[1.15, mix(c, '#5a3a18', .3)], [.8, mix(l.i == 5 || l.i == 4 ? '#dcb884' : '#f0dcae', c, .12)]]) for (const r of D.roads) { line(g, l, r, P); g.lineWidth = q * u; g.lineCap = g.lineJoin = 'round'; g.strokeStyle = col; g.stroke(); }
      if (l.i == 7) { const a = P(l.x - 7.1 * l.S, l.z - 7.1 * l.S); dot(g, ...a, 3.6 * u, '#4a352c', null); dot(g, ...a, 2.2 * u, '#6b4636', null); dot(g, ...a, 1.1 * u, '#ff7a1f', '#ffc04a', 1); }
      for (const [x, z, r, col] of D.flora[l.i]) { if (st.sea && r < .25) continue; const [X, Y] = P(l.x + x * l.S, l.z + z * l.S), q = Math.max(st.sea ? .9 : 1.3, r * u * 1.15); if (X < -9 || Y < -9 || X > 190 || Y > 190) continue; if (!st.sea) dot(g, X + q * .3, Y + q * .4, q, '#0003', null); dot(g, X, Y, q, mix(col, '#0a2a18', .28), null); if (!st.sea) dot(g, X - q * .2, Y - q * .25, q * .62, mix(col, '#ffffff', .1), null); }
      if (st.sea) { for (const i of HERE) if (i) { const [X, Y] = P(l.x + D.plots[i][0] * l.S, l.z + D.plots[i][1] * l.S); g.fillStyle = '#fff'; g.fillRect(X - 1.5, Y - 1.5, 3, 3); g.fillStyle = P2[SIGN[i]][0]; g.fillRect(X - 1, Y - 1, 2, 2); } house(g, ...P(l.x, l.z - 4 * l.S), .8, RC[l.i]); }
      else for (const i of HERE) sign(g, SIGN[i], ...P(l.x + D.plots[i][0] * l.S, l.z + D.plots[i][1] * l.S), (i ? 7.5 : 10) * (st.small ? .85 : 1), i ? 0 : RC[l.i]);
    }
  }
  function square(g, w, h, me0, st, kind) {
    /* the drawing stands in until the photograph is there, so the map is never empty */ if (kind && !photo(kind + '-' + (st.sea ? 'world' : KEY[st.r]))) kind = '';
    const me = { ...me0, span: st.sea ? 52 : 16 }, R = w / 2, k = R / me.span, lift = kind == 'lean' ? st.sea ? .4 : .75 : 0, P = (x, z) => [R + (x - me.x) * k, R + (z - me.z) * k], P1 = (x, z) => P(x, z - lift), m = 9, q = st.small ? .85 : 1, l = D.lands[1 + st.r], rim = (x, y) => { const X = Math.max(m, Math.min(w - m, x)), Y = Math.max(m, Math.min(h - m, y)); return [X, Y, X != x || Y != y]; };
    g.save(); g.beginPath(); g.rect(1.5, 1.5, w - 3, h - 3); g.clip(); g.fillStyle = '#0190b4'; g.fillRect(0, 0, w, h); g.imageSmoothingQuality = 'high';
    const waves = () => { if (!st.sea) return; g.lineWidth = 1.2; g.lineCap = 'round'; g.strokeStyle = '#c8f2f266'; const n = 13, x0 = Math.floor((me.x - me.span) / n), z0 = Math.floor((me.z - me.span) / n); for (let i = x0; i < x0 + 10; i++) for (let j = z0; j < z0 + 10; j++) { const u = S(i * 12.9 + j * 78.2) * 43758.5, f = u - Math.floor(u), x = (i + f) * n, z = (j + f * 7 % 1) * n; if (D.lands.some(o => Math.hypot(o.x - x, o.z - z) < o.R + 7)) continue; const [X, Y] = P(x, z), b = st.still ? 0 : S(st.t * .8 + f * 9) * 1.2; g.beginPath(); g.moveTo(X - 6, Y + b); g.quadraticCurveTo(X - 3, Y - 3 + b, X, Y + b); g.quadraticCurveTo(X + 3, Y - 3 + b, X + 6, Y + b); g.stroke(); } };
    if (!kind) { waves(); drawing(g, P, me, st, k); } else {
      const put = (n, x, z, half) => { const I = photo(n); const f = I.width / (2 * half), a = P(x - half, z - half); let sx = (me.x - me.span - x + half) * f, sy = (me.z - me.span - z + half) * f, s = 2 * me.span * f; g.drawImage(I, sx, sy, s, s, 0, 0, w, h); };
      if (st.sea) { put(`${kind}-world`, 0, 0, 220); waves(); for (const o of D.lands) if (shut(o, st) && Math.abs(o.x - me.x) < me.span + 14 && Math.abs(o.z - me.z) < me.span + 14) { const [x, y] = P(o.x, o.z), n = o.R * k; for (let i = 0; i < 14; i++) { const a = i * 2.4, r = n * .27 * Math.sqrt(i); dot(g, x + C(a) * r, y + S(a) * r, n * .42, ['#4a4560', '#5d5674', '#6d6786'][i % 3], null); } text(g, '?', x, y + 1, 15, '#fff'); } } else put(`${kind}-${KEY[st.r]}`, l.x, l.z, 32);
    }
    if (st.night) { g.globalCompositeOperation = 'multiply'; g.fillStyle = '#8791dc'; g.fillRect(0, 0, w, h); g.globalCompositeOperation = 'lighter'; const L = st.sea ? D.lands.filter(o => o.k == 'home' || o.k == 'trade').map(o => [o.x, o.z, 9]) : HERE.map(i => [l.x + D.plots[i][0] * l.S, l.z + D.plots[i][1] * l.S + 1, i ? 2.6 : 4]); for (const [x, z, r] of L) { const [X, Y] = P(x, z), G = g.createRadialGradient(X, Y, 0, X, Y, r * k); G.addColorStop(0, '#ffb84a8c'); G.addColorStop(1, '#ffb84a00'); g.fillStyle = G; g.fillRect(X - r * k, Y - r * k, 2 * r * k, 2 * r * k); } g.globalCompositeOperation = 'source-over'; }
    for (const [n, x, z] of extras(me, st)) { const [X, Y] = P1(x, z); if (n == 'critter') dot(g, X, Y, 2.8 * q, '#e5342a', '#fff', 1.2); else { g.fillStyle = '#5a3a18'; g.fillRect(X - 2.3, Y - 2.3, 4.6, 4.6); g.fillStyle = '#e0a552'; g.fillRect(X - 1.4, Y - 1.4, 2.8, 2.8); } }
    for (const [n, x0, z0, c, a] of marks(me, st)) { const [x, y, out] = rim(...P1(x0, z0)); if (n == 'ship') boat(g, x, y, Math.PI / 2, (out ? 4.5 : 6.5) * q, c); else if (n == 'boat') boat(g, x, y, a, 5 * q, c); else if (n == 'friend') { dot(g, x, y, 4.8 * q, c); } else if (n == 'beast') { g.strokeStyle = '#fff'; for (const [col, t] of [['#fff', 6], ['#120c18', 3.5]]) { g.strokeStyle = col; g.lineWidth = t; g.lineCap = 'round'; g.beginPath(); for (let i = 0; i <= 12; i++) g[i ? 'lineTo' : 'moveTo'](x - 10 + i * 1.7, y + S(i * .9 + (st.still ? 0 : st.t * 2)) * 3); g.stroke(); } dot(g, x + 11, y + S(10.8 + (st.still ? 0 : st.t * 2)) * 3, 2.2, '#ff3b2a', null); } else if (n == 'home' && out) house(g, x, y, q, c); }
    { const M = marks(me, st).find(o => o[0] == 'goal'); if (M) { const [x, y] = rim(...P1(M[1], M[2])).map((v, i) => i < 2 ? Math.max(13, Math.min(w - 13, v)) : v); dot(g, x, y, (12 + (st.still ? 1 : S(st.t * 4) + 1) * 1.5) * q, '#ffd23a40', null); /* a ring, so what is inside stays visible */ for (const [c, t] of [['#5a3600', 5], ['#ffd23a', 2.8]]) { g.beginPath(); g.arc(x, y, (10) * q, 0, TAU); g.lineWidth = t; g.strokeStyle = c; g.stroke(); } } }
    arrow(g, ...P1(me.x, me.z), me.a, q); g.restore();
    /* the frame: one plain line, and an N, because north is up */
    g.lineWidth = 3; g.strokeStyle = '#fff3d6'; g.strokeRect(1.5, 1.5, w - 3, h - 3); text(g, 'N', w - 11, 11.5, 12, '#fff', 'Nunito', '#12303bcc');
  }
  const DRAW = [
    /* 0: as it is now */
    (g, w, h, me, st) => { const R = w / 2, k = R / me.span, P = (x, z) => [R + (x - me.x) * k, R + (z - me.z) * k], rim = (x, y) => { const d = Math.hypot(x - R, y - R), m = R - 9, f = d > m ? m / d : 1; return [R + (x - R) * f, R + (y - R) * f, f < 1]; };
      g.save(); g.beginPath(); g.arc(R, R, R - 1.5, 0, TAU); g.clip(); g.fillStyle = st.night ? '#0d3a52' : '#1f87a8'; g.fillRect(0, 0, w, h); flat(g, P, me, st, k, { hut: (x, y, s) => { const r = s > 1 ? 5.4 : 3.6; g.fillStyle = '#c8402c'; g.strokeStyle = '#fff'; g.lineWidth = 1.2; g.beginPath(); g.rect(x - r, y - r, 2 * r, 2 * r); g.fill(); g.stroke(); } }); things(g, P, me, st, rim, { goal: (x, y) => dot(g, x, y, 4.5, '#ffd23a', '#7a4a00') }); arrow(g, R, R, me.a, 1); g.restore();
      g.beginPath(); g.arc(R, R, R - 1.5, 0, TAU); g.lineWidth = 3; g.strokeStyle = '#fff3d6'; g.stroke(); dot(g, R, 8, 7, '#fff3d6', null); text(g, 'N', R, 8.5, 10, '#12303b', 'Nunito'); },
    /* 1: photographed in the game from straight above */
    (g, w, h, me, st) => square(g, w, h, me, st, 'above'),
    /* 2: photographed in the game, leaning, so you see the fronts of the houses */
    (g, w, h, me, st) => square(g, w, h, me, st, 'lean'),
    /* 3: a clean drawing with a sign for every building */
    (g, w, h, me, st) => square(g, w, h, me, st, '')
  ];
  function draw(cv, style, st, small) {
    if (!D) return false; const [w, h] = (small ? SMALL : SIZE)[style], k = Math.min(3, (st.dpr || devicePixelRatio || 1) * (st.zoom || 1)); if (cv.width != Math.round(w * k)) { cv.width = Math.round(w * k); cv.height = Math.round(h * k); } cv.style.width = w + 'px'; cv.style.height = h + 'px';
    const g = cv.getContext('2d'), z = style ? 1 : w / SIZE[0][0]; g.setTransform(k * z, 0, 0, k * z, 0, 0); g.clearRect(0, 0, w / z, h / z); DRAW[style](g, w / z, h / z, you(st), { ...st, small }); return true;
  }
  return { load, draw, SIZE, SMALL, names: ['Now', 'From above', 'Little houses', 'Signs'] };
})();
