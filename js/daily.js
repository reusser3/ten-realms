/* The daily quests. They come from the quest board at your own dock: one easy, one medium and one big, new ones every real day.
   A silver chest waits for you when all three are done. You can swap one a day, and skipping a day costs nothing. Nothing is left to luck: the day and your realm decide.
     Daily.did('wood', 3)   somebody gathered 3 timber. Every other part of the game only calls this
     Daily.set('isles', 2)  the same, for something that is counted from the start every time
   Saved as my.dq: { d: day, q: the three quests, n: how far, k: which are done (bits), s: 1 swapped, c: 1 chest opened }. */
const Daily = (() => {
  const LV = [['Easy', 10, 20], ['Medium', 20, 40], ['Big', 40, 80]], CHEST = 50, SPOT = [1.55, 11.55];
  const active = () => Object.entries(players).filter(([, p]) => p?.name && Net.now() - num(p.t) < 7 * 864e5).length, has = t => Object.values(my.plots).some(b => b.t == t);
  /* id: [level, text, how many, can it be done now]. To add one: a line here, and Daily.did() where it happens. */
  const Q = {
    fish: [0, 'Catch 2 fish', 2], drill: [0, 'Get a star in a training game', 1, () => has('yard')], pet: [0, 'Take care of your pet', 1, () => !!my.pet],
    wood: [0, 'Gather 10 timber', 10], chest: [0, 'Open 2 small treasure chests', 2], critter: [0, 'Beat 3 critters', 3], wheat: [0, 'Bring 5 wheat home', 5], round: [0, 'Sail around the Arena', 1], sleep: [0, 'Sleep through a night', 1, () => !!my.plots[0]],
    win: [1, 'Win a mini game', 1], clean: [1, 'Beat a medium critter without getting hit', 1], sea: [1, 'Beat 2 henchmen at sea', 2, () => levels(my) >= 2], aims: [1, 'Hit 10 targets in the training yard', 10, () => has('yard')], trade: [1, 'Trade a special good', 1, () => active() >= 2],
    order: [1, 'Fill an order at one of your shops', 1, () => ['fish', 'butcher', 'bakery'].some(has)],
    three: [2, 'Play a mini game with 3 or more people', 1, () => active() >= 3], night: [2, 'Beat a tough critter at night', 1], levi: [2, 'Hit the Leviathan 10 times', 10], isles: [2, 'Visit 3 islands in one trip', 3], wreck: [2, 'Bring 5 things up from a wreck', 5]
  };
  const ids = Object.keys(Q), read = o => { const q = o?.dq, ok = q && Array.isArray(q.q) && q.q.length == 3 && q.q.every((id, i) => Q[id]?.[0] === i); return { dq: ok ? { d: num(q.d), q: [...q.q], n: [0, 1, 2].map(i => Math.max(0, num(q.n?.[i]))), k: num(q.k) & 7, s: q.s ? 1 : 0, c: q.c ? 1 : 0 } : null }; };
  const today = () => Math.floor((Net.now() - new Date().getTimezoneOffset() * 6e4) / 864e5), pool = l => ids.filter(id => Q[id][0] == l && (!Q[id][3] || Q[id][3]()));
  function roll() { const d = today(); my.dq = { d, q: [0, 1, 2].map(l => { const P = pool(l); return P[(d * (l + 2) + me * 3 + l) % P.length]; }), n: [0, 0, 0], k: 0, s: 0, c: 0 }; save(); }
  function count(id, v) {
    const q = my?.dq; if (!q) return; const i = q.q.indexOf(id); if (i < 0 || q.k & 1 << i) return; const n = Math.min(Q[id][2], v(q.n[i])); if (n === q.n[i]) return; q.n[i] = n; if (n < Q[id][2]) return save();
    const [name, c, xp] = LV[i]; q.k |= 1 << i; my.credits += c; save(); Ranks.add('quest' + q.d + i, xp); Sound.play('xp'); toast('Quest done: ' + Q[id][1] + '. +' + c + ' credits.' + (q.k == 7 ? ' That was the third one! A silver chest waits at your quest board.' : ''));
  }
  const did = (id, n = 1) => count(id, v => v + n), set = (id, n) => count(id, v => Math.max(v, n));
  function swap(i) { const q = my.dq; if (!q || q.s || q.k & 1 << i) return; const P = pool(i), k = P.indexOf(q.q[i]), id = P[(k + 1) % P.length]; if (id === q.q[i]) return; q.q[i] = id; q.n[i] = 0; q.s = 1; save(); open(); }

  /* ---------- Things that need a memory ---------- */
  let hurtAt = -9, ang = null, turned = 0, trip = new Set(); const hurt = () => hurtAt = last;
  function landed(l) { if (l.kind == 'home' && l.i === me) { trip = new Set(); return; } trip.add(l.id); set('isles', trip.size); }
  function round() { if (!aboard) { ang = null; turned = 0; return; } const d = Math.hypot(boat.x, boat.z), a = Math.atan2(boat.z, boat.x); if (d > 90) { ang = null; turned = 0; return; } if (ang != null) turned += wrap(a - ang); ang = a; if (Math.abs(turned) > TAU * .97) { turned = 0; did('round'); } }

  /* ---------- The board ---------- */
  const at = () => toWorld(homeOf(me), ...SPOT), near = () => { if (aboard || pos.x > 500) return false; const [x, z] = at(); return Math.hypot(x - pos.x, z - pos.z) < 1.9; };
  let box = null, opened = -9, tick = 0;
  function build() { for (const l of LANDS) if (l.kind == 'home') Pieces.mesh('adventure', 'q_board').then(m => { const [x, z] = toWorld(l, ...SPOT); m.position.set(x, landHeight(l, x, z) - .01, z); m.scale.setScalar(.62); m.rotation.y = -.25; scene.add(m); l.board = m; shade(); }).catch(() => {}); Pieces.chest('c2').then(g => { box = g; g.visible = false; g.scale.setScalar(.5); scene.add(g); }).catch(() => {}); }
  const left = () => { const m = Math.ceil(864e5 - (Net.now() - new Date().getTimezoneOffset() * 6e4) % 864e5) / 6e4; return m > 90 ? Math.round(m / 60) + ' hours' : Math.ceil(m) + ' minutes'; };
  function claim() { const q = my.dq; if (q.k != 7 || q.c) return; q.c = 1; my.credits += CHEST; save(); close(); opened = last; Sound.play('caught'); toast('You opened the silver chest. +' + CHEST + ' credits.'); }
  function open() {
    if (!my.dq || my.dq.d !== today()) roll(); if (!(my.met & 2097152)) { my.met |= 2097152; save(); } const q = my.dq, here = near();
    panel('Quests of today', p => {
      q.q.forEach((id, i) => { const [, t, n] = Q[id], ok = q.k & 1 << i, can = !q.s && !ok && pool(i).length > 1; item(p, t, LV[i][0] + ': ' + LV[i][1] + ' credits and ' + LV[i][2] + ' XP. ' + (ok ? 'Done!' : n > 1 ? q.n[i] + ' of ' + n + ' so far.' : ''), ok ? '✓' : can ? 'Swap' : '', () => swap(i), ok); tag(p, id, { ok, of: n, n: q.n[i], lv: LV[i] }); const b = el('div', '', 'xpbar'), f = el('i'); f.style.width = (ok ? 100 : q.n[i] / n * 100) + '%'; b.append(f); p.append(b); });
      item(p, 'Silver chest', q.c ? 'Opened today.' : q.k == 7 ? here ? 'All three done! It holds ' + CHEST + ' credits.' : 'All three done! It stands next to your quest board.' : 'Do all three quests to open it. It holds ' + CHEST + ' credits.', q.k == 7 && !q.c && here ? 'Open it' : '', claim, false, 1); tag(p, 'chest', { n: [0, 1, 2].filter(i => q.k & 1 << i).length, done: q.k == 7, got: q.c, left: left(), c: CHEST }); p.append(el('p', (q.s ? '' : 'You can swap one quest a day. ') + 'New quests in ' + left() + '. Skipping a day costs nothing.'));
    }, [], 'quests');
  }
  function frame() {
    if (!my || view == 'start') return; if ((tick -= 1) < 0) { tick = 30; if (!my.dq || my.dq.d !== today()) roll(); } round(); const q = my.dq; if (!q) return; const [x, z] = at(), show = q.k == 7 && (!q.c || last - opened < 4), y = landHeight(homeOf(me), x, z);
    if (box) { box.visible = show; if (show) { box.position.set(x + .95, y, z + .1); box.rotation.y = -.2; Pieces.lid(box, last - opened < 4 ? (last - opened) / .7 : 0); if (last - opened < .5 && !box.userData.lit) { box.userData.lit = 1; Arms.burst(x + .95, y + .3, z + .1, ['#ffd23a', '#ffffff'], 26, 1.6, .1); } if (last - opened > 1) box.userData.lit = 0; } }
    if (!far && !aboard && pos.x < 500 && Math.hypot(x - pos.x, z - pos.z) < 12 && view == 'play') label('board', show && !q.c ? 'Your chest!' : 'Quests ' + [0, 1, 2].filter(i => q.k & 1 << i).length + ' of 3', x, y + 1.02, z, show && !q.c ? 'gold' : '');
  }
  return { read, did, set, hurt, landed, build, frame, open, near, swap, claim, roll, today, SPOT, Q, get hurtAt() { return hurtAt; } };
})();
