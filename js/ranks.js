/* Ranks. One number that XP raises: from rank r to the next takes 100 + 40r XP. Saved as my.rk (the rank) and my.xp (XP in this rank).
     Ranks.add('gather', 2)     gives XP. The same thing over and over gives less; doing something else brings it back
     Ranks.lose(.1, 'why')      takes part of the XP that this rank needs. A player never drops a rank
   Every rank opens something (ROAD, approved by Ethan). Costumes, ships and weapons are "you may buy it now": they still cost credits.
   What has a * is not made yet: it shows as coming soon, and gives credits until then. When you make one, take its * away. */
const Ranks = (() => {
  const T = THREE, need = r => 100 + 40 * r, BADGE = [[50, 'levi', 'Leviathan'], [40, 'gold', 'Gold'], [30, 'silver', 'Silver'], [20, 'bronze', 'Bronze'], [10, 'stone', 'Stone'], [0, 'wood', 'Wood']], badge = r => BADGE.find(b => r >= b[0]), COSTUME = [0, 10, 20, 30, 40], SHIP = [0, 12, 25, 35, 50], WEAPON = [5, 8, 15, 18, 28, 33, 39, 45], EMOTE = { cheer: 2, laugh: 4, bow: 6, dance: 11, spin: 16, flex: 21, cry: 26, faint: 31 }, OWN = 5;
  const ROAD = { 7: ['A rug for your Realm House'], 9: ['Colors for your chat bubble*'], 10: ['Stone badge and stone statue'], 13: ['Wall lamps'], 15: ['Fishing rod: Strong rod'], 19: ['A bed for your pet'], 20: ['Bronze badge and bronze statue'], 22: ['New colors for your sails*'], 24: ['A big table and chairs'], 25: ['Fireworks to light at your monument*'], 27: ['A fish tank'], 29: ['Colors for your name*'], 30: ['Silver badge and silver statue'], 32: ['A music box that plays the tune of every realm'], 35: ['Fishing rod: Master rod'], 37: ['Hats for your pet*'], 38: ['A fountain for your island'], 40: ['Gold badge and gold statue'], 42: ['A trail of light behind your ship*'], 43: ['Garden lamps'], 44: ['A fancy saddle for your pet*'], 45: ['Golden furniture'], 46: ['Glowing footprints*'], 47: ['Confetti cannons on your ship*'], 48: ['A beacon with two colors*'], 49: ['A crown to wear with any costume*'], 50: ['Leviathan badge and crystal statue', 'Your name in gold*'], ...Object.fromEntries([14, 23, 36, 41].map((r, i) => [r, ['Statue pose: ' + ['Cheer', 'Flex', 'Bow', 'Cloud seat'][i]]])) };
  const PAY = [['Beat the Leviathan together', 150], ['Put up or upgrade a building', 60], ['Win a mini game', 50], ['Set foot on an island for the first time', 50], ['Play a mini game', 25], ['Beat a tough critter', 25], ['Beat a henchman', 20], ['Beat a medium critter', 12], ['Catch an easy, medium or tough fish', '6, 15, 35'], ['Pass a master trial', 60], ['Beat three waves in the training yard', 15], ['Finish a training drill', 8], ['Open a treasure chest', 10], ['Look after an egg or a wild baby', 10], ['Beat an easy critter', 5], ['Fill an order at a shop', 20], ['Cook or bake something', 3], ['Gather a resource', 2]];
  /* What a rank opens for the realm r: [text, not made yet] */
  function opens(k, r = me) {
    const L = [], w = WEAPON.indexOf(k); for (const e in EMOTE) if (EMOTE[e] == k) L.push(['Emote: ' + Emote.ALL[e]]); if (k == OWN) L.push(['Emote of your realm: ' + Emote.OWN[r][1]]); if (w >= 0) { const a = Arms.list(r).find(a => order(a) == w); if (a) L.push(['Weapon: ' + a.name]); }
    let i = COSTUME.indexOf(k); if (i > 0) L.push(['Costume: ' + Folk.fits(r)[i].name]); i = SHIP.indexOf(k); if (i > 0) L.push(['Ship: ' + Ships.list(r)[i].name]); { const s = Things.seedsAt(k, r); if (s.length && k > 1) L.push(['Seeds: ' + s.join(', ')]); } for (const t of ROAD[k] || []) L.push(t.endsWith('*') ? [t.slice(0, -1), true] : [t]); return L;
  }
  const order = a => a.tier ? (a.tier - 1) * 2 + (a.far ? 1 : 0) : -1, gift = k => 10 * k;
  /* The rank that something needs. 1 means that everybody may have it. */
  const forCostume = i => COSTUME[i] || 1, forShip = i => SHIP[i] || 1, forWeapon = a => WEAPON[order(a)] || 1, forEmote = id => EMOTE[id] || (Emote.OWN.some(o => o[0] == id) ? OWN : 1), of = p => read(p).rk;

  /* ---------- Earning ---------- */
  const tired = {}; let restAt = 0, queue = [], drop = null;
  function add(kind, n) {
    if (!my || !(n > 0)) return; const t = Date.now(); if (restAt) for (const k in tired) tired[k] = Math.max(0, tired[k] - (t - restAt) / 6000); restAt = t; for (const k in tired) if (k != kind) tired[k] = Math.max(0, tired[k] - n / 2);
    Monument.first(kind.startsWith('gift') ? 'gift' : kind); if (kind == 'game' && n >= 50) { Monument.first('win'); Daily.did('win'); } if (Monument.blessed('wise')) n *= 1.5; const f = tired[kind] || 0, k = f < 100 ? 1 : Math.max(.25, 1 - (f - 100) / 260), got = Math.max(1, Math.round(n * k)); tired[kind] = f + n; my.xp += got; if (view != 'start' && pos.x === pos.x) drop = { t: '+' + got + ' XP' };
    while (my.xp >= need(my.rk)) { my.xp -= need(my.rk); my.rk++; let c = 0; for (const [, soon] of opens(my.rk)) if (soon) c += gift(my.rk); my.credits += c; queue.push([my.rk, c]); } save(); hud();
  }
  function lose(k, why) { const n = Math.min(my.xp, Math.round(need(my.rk) * k)); if (n < 1) return ''; my.xp -= n; hud(); return ' You lost ' + n + ' XP.'; }
  /* Building levels only count once, so taking a house down and putting it up again gives nothing */
  function built() { const l = levels(my); if (l > my.bl) { const n = l - my.bl; my.bl = l; add('build', 60 * n); } }
  function landed(l) { const i = LANDS.indexOf(l); if (i < 0 || l.kind == 'home' && l.i === me || my.isl & 1 << i) return; my.isl |= 1 << i; add('land', 50); }
  /* What a save from before ranks is worth */
  const old = p => { let xp = 60 * levels(p) + 25 * Math.min(40, num(p?.games)) + 5 * Math.min(100, num(p?.beat)), rk = 1; while (xp >= need(rk)) xp -= need(rk++); return [rk, Math.round(xp)]; };
  /* The three numbers of a save, checked. For a save from before ranks they are worked out. */
  const read = o => { const [r, x] = num(o?.rk) ? [num(o.rk) | 0, num(o.xp)] : old(o || {}), rk = Math.max(1, Math.min(999, r)); return { rk, xp: Math.max(0, Math.min(need(rk) - 1, Math.round(x))), bl: num(o?.bl) || levels(o || {}), isl: num(o?.isl) | 0 }; };

  /* ---------- The pillar of light ---------- */
  const shows = {}; let mats = null, glow = null;
  function pillar() {
    if (!mats) { const tx = Kit.canvas((x, n) => { const g = x.createLinearGradient(0, n, 0, 0); for (const [p, o] of [[0, 0], [.03, .95], [.35, .6], [1, 0]]) g.addColorStop(p, `rgba(255,255,255,${o})`); x.fillStyle = g; x.fillRect(0, 0, n, n); }, 128, 128); mats = [[1, .5], [.5, .75]].map(([k, o]) => [k, new T.MeshBasicMaterial({ map: tx, color: Kit.col('#ffd970'), transparent: true, opacity: o, depthWrite: false, toneMapped: false, side: T.DoubleSide })]); glow = [new T.CylinderGeometry(.13, .24, 1, 28, 1, true).translate(0, .5, 0), new T.SphereGeometry(1, 8, 6), new T.MeshBasicMaterial({ color: Kit.col('#ffe9a0'), toneMapped: false })]; }
    const g = new T.Group(); for (const [k, m] of mats) { const q = new T.Mesh(glow[0], m); q.scale.set(k, 1, k); q.renderOrder = 4; g.add(q); } for (let i = 0; i < 22; i++) g.add(new T.Mesh(glow[1], glow[2])); scene.add(g); return g;
  }
  /* The light stands around the character `id` at x, y, z. s is how big people are there. */
  function shine(id, when, x, y, z, s) {
    const q = (Net.now() - when) / 1000; let g = shows[id]; if (!(q >= 0 && q < 3.4)) { if (g) { scene.remove(g); delete shows[id]; } return false; } if (!g) g = shows[id] = pillar(); const u = Math.min(1, q / .5) * Math.min(1, (3.4 - q) / .6); g.position.set(x, y, z); g.seen = frame; g.scale.setScalar(s);
    g.children.forEach((m, i) => { if (i < 2) { const w = [1, .5][i] * 2.1 * u + .01; m.scale.set(w, 6, w); return; } i -= 2; const v = (q * .7 + i / 22) % 1, a = i * 2.4 + q * 2; m.position.set(Math.sin(a) * .42, v * 1.9, Math.cos(a) * .42); m.scale.setScalar(Math.max(.001, .028 * u * Math.sin(Math.PI * v))); }); return true;
  }
  let mine = 0;
  function frame0() {
    if (!my) return; for (const id in shows) if (shows[id].seen < frame - 1) { scene.remove(shows[id]); delete shows[id]; } if (drop && view == 'play' && !far) { Armory.pop(new T.Vector3(pos.x, (figs.me?.y || 0) + .95 * sizeAt(pos.x), pos.z), drop.t, 'gold'); drop = null; }
    if (queue.length && view == 'play' && !Lift.on && !rest && !hop.on && !far && Net.now() - mine > 3600) { const [r, c] = queue.shift(), L = opens(r); mine = Net.now(); say({ ru: mine }); if (!aboard) Emote.play('spin', true); Sound.play('level'); toast('Rank ' + r + '! ' + L.map(([t, soon]) => t + (soon ? ' (coming soon)' : '')).join('. ') + '.' + (c ? ' Until it is ready you get ' + c + ' credits.' : '')); hud(); }
  }
  function drawMe(x, y, z, s) { if (mine) shine('me', mine, x, y, z, s); }
  function drawOther(p, x, y, z, s) { const v = p.presence.ru; if (typeof v == 'number') shine(p.peer, v, x, y, z, s); }

  /* ---------- The panel ---------- */
  const pic = r => { const i = el('img', '', 'badge'); i.src = 'assets/rank/' + badge(r)[1] + '.png'; i.alt = badge(r)[2] + ' badge'; return i; };
  function chip() { const s = el('span', '', 'rk'); s.append(el('b', 'Rank'), String(my.rk)); const i = el('i'); i.style.width = Math.round(my.xp / need(my.rk) * 100) + '%'; s.append(i); s.onclick = () => $('panel').hidden && open(); return s; }
  function row(p, k) { const L = opens(k), got = k <= my.rk, d = el('div', '', 'road' + (got ? ' got' : k == my.rk + 1 ? ' next' : '')); d.append(el('b', String(k))); const t = el('div'); for (const [s, soon] of L) { const q = el('p', s); if (soon) q.append(el('small', 'Coming soon. You get ' + gift(k) + ' credits until then')); t.append(q); } d.append(t); p.append(d); return d; }
  let whole = false;
  function open() {
    if (!(my.met & 8388608)) { my.met |= 8388608; save(); }
    panel('Your rank', p => {
      const h = el('div', '', 'rankhead'), t = el('div'), bar = el('div', '', 'xpbar'), i = el('i'); i.style.width = my.xp / need(my.rk) * 100 + '%'; bar.append(i); t.append(el('b', 'Rank ' + my.rk), bar, el('p', (need(my.rk) - my.xp) + ' XP to rank ' + (my.rk + 1))); h.append(pic(my.rk), t); p.append(h);
      p.append(el('h3', whole ? 'What every rank opens' : 'What comes next')); let first = null; for (let k = whole ? 2 : my.rk + 1; k <= (whole ? 50 : Math.min(50, my.rk + 5)); k++) { const d = row(p, k); if (k == my.rk + 1) first = d; } if (!whole) { p.append(el('h3', 'What gives XP')); const x = el('div', '', 'xplist'); for (const [s, n] of PAY) x.append(el('span', s), el('b', String(n))); p.append(x, el('p', 'The same thing over and over gives less, so mix it up. You lose some XP when your ship sinks or you run out of health, but you never drop a rank.')); } else if (first) setTimeout(() => first.scrollIntoView({ block: 'center' }), 0);
    }, [[whole ? 'Show less' : 'See all ranks', () => { whole = !whole; open(); }]]);
  }
  return { need, badge, opens, forCostume, forShip, forWeapon, forEmote, of, add, lose, built, landed, read, frame: frame0, drawMe, drawOther, pic, chip, open, get waiting() { return queue.length; } };
})();
