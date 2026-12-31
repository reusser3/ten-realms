/* Puts Ian's 85 mini games in the real game: the 50 against henchmen (versus/) and the 35 with weapons (clash/).
   Their files only hold rules and drawing. This file has what they share here: loading, the card before and after a game, the buttons, the pay and the best scores.
   The files are loaded when a player first comes to the stage, so the start of the game stays fast. While a game runs, nothing else of the world is drawn (see `loop` in js/player.js).
   Best stars are in my.mg: 'v' and the henchman, or 'c' and the number in letters.
   Together: everyone who waits at the same game (`lobby`) starts at the same moment on the shared clock. The one who starts sends
   `match` = {g: game, id, seed, l: level, at: when it begins, p: players, r: their realms, o: role, c: extra dangers}.
   Games with room for more players are played in the same game (rewind.js): each device sends its buttons as `gi` = {i: match, f: from step, d: buttons, a: what it has of others, x: who left}.
   Computer players take the empty places, and the place of somebody who leaves. With too many players for one game there are more of the same.
   Games for one player are a race: everybody plays the same challenge at the same time, and `rs` = {i: match, v: how good, t: in words, d: done} says how it goes.
   In a race against a henchman you see the others too: `pl` = {i: match, t: seconds since the start, p: [x, y, z, turn, one number more, duck], a: 1 arms up, 2 swing, h: just hit, o: lost}. */
const BigGames = (() => {
  const V_FILES = ['engine', 'mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea', 'stage'], C_FILES = ['engine', 'all', 'duel', 'team', 'one', 'solo', 'stage'], STEP = 1 / 60, NAMES = ['Easy', 'Normal', 'Hard'];
  /* Games where you tap or cut on the stage itself, and which buttons a game has (from Ian's test page) */
  const TAP = { 20: 1, 45: 1, 50: 1 }, HASB = { 2: 1, 4: 1, 8: 1, 28: 1, 33: 1, 34: 1, 37: 1, 50: 1 }, NOA = { 18: 1, 19: 1, 15: 1 }, WORD = { 17: { A: 'Let go' }, 26: { A: 'Throw' }, 32: { A: 'Fire' }, 47: { A: 'Pull' } }, TH = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th'], RANGE = { close: 'close up weapon', far: 'far away weapon', both: 'both weapons' };
  let loading = null, X = null, V = null, G = null, game = null, foe = true, level = 1, role = 'one', curses = {}, acc = 0, hudT = 0, sayT = 0, wait = 0, near = null, moved = false, built = {}, hudKey = '', M = null, T = null, seat = 0;
  const key = g => g.kind0 ? 'c' + String.fromCharCode(97 + ('PS'.indexOf(g.no[0]))) + String(g.no).slice(1).split('').map(c => String.fromCharCode(97 + +c)).join('') : 'v' + g.id;
  const stars = (g, l) => num(my.mg?.[key(g)]?.[l]), people = g => g.kind == 'solo' ? 'alone' : g.kind == 'duel' ? '1 against 1' : g.kind == 'team' ? g.size + ' against ' + g.size : g.kind == 'one' ? '1 against ' + g.size : g.size + ' players';
  const script = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src + VER; s.async = false; s.onload = ok; s.onerror = () => { s.remove(); no(Error(src)); }; document.head.append(s); });
  /* Loads the rules of all games and puts them on the list */
  function load() {
    return loading = loading || (async () => {
      await Promise.all([script('js/minigames/exact.js'), script('js/minigames/rewind.js'), ...V_FILES.map(f => script('js/minigames/versus/' + f + '.js')), ...C_FILES.map(f => script('js/minigames/clash/' + f + '.js'))]);
      for (const g of Versus.games) Games.add({ id: key(g), n: g.n, kind: 'npc', d: g.how, stage: 'realm' + ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'].indexOf(g.realm), big: true, best: () => mark(g), open: () => { curses = {}; card(g); } });
      for (const g of Clash.games) { g.kind0 = g.kind; Games.add({ id: key(g), n: g.n, kind: g.kind, d: g.how, stage: Grounds.PALS[g.pal] == null ? 'temple' : 'realm' + Grounds.PALS[g.pal], big: true, arm: true, best: () => mark(g), open: () => card(g) }); }
    })().catch(e => { loading = null; throw e; });
  }
  const mark = g => { const s = Math.max(...[0, 1, 2].map(l => stars(g, l))); return s ? g.kind0 && g.kind0 != 'solo' ? 'Won before' : '★'.repeat(s) + '☆'.repeat(3 - s) : ''; };
  /* What a game pays. Playing with the family pays more, so this stays below it. */
  const pay = (won, s, time = 0) => won ? Math.round((6 + 2 * s) * [.8, 1.1, 1.5][level] * (1 + .2 * (foe ? Object.keys(curses).length : 0))) + lvl('yard') * 3 : Math.min(4, Math.floor(time / 6)); /* losing at once pays nothing */

  /* ---------- Before the game ---------- */
  const places = g => !g.kind0 ? g.vs[0] : g.kind == 'solo' ? 1 : g.kind == 'duel' ? 2 : g.kind == 'team' ? g.size * 2 : g.kind == 'one' ? g.size + 1 : g.size, byKey = k => [...Versus.games, ...Clash.games].find(g => key(g) == k);
  const has = k => typeof k == 'string' && /^[cv][a-z]+$/.test(k) && Games.list.some(g => g.id == k && g.big);
  function card(g) {
    game = g; foe = !g.kind0; Games.choosing = true; const w = waiting(key(g)), fresh = inLobby != key(g); inLobby = key(g); lobbyKey = w.map(p => p.peer).join(); if (fresh) { say({ lobby: inLobby }); if (foe) VersusStage.load(g).catch(() => {}); }
    panel(g.n, p => {
      p.append(el('p', foe ? g.vs[0] == 1 ? 'You against ' + (g.vs[1] == 1 ? 'one henchman' : g.vs[1] + ' henchmen') : 'You and ' + (g.vs[0] - 1) + ' others against ' + (g.vs[1] == 1 ? 'one henchman' : g.vs[1]) : people(g)[0].toUpperCase() + people(g).slice(1) + ', with your ' + RANGE[g.range] + '.'), el('p', g.how)); if (!foe) p.append(el('p', 'How to win: ' + g.win + '.'));
      const [a, b] = words(g); item(p, 'Controls', keysText(g, a, b)); if (foe || g.halfway) item(p, 'Halfway', foe ? g.twist : g.halfway); if (foe && level == 2) item(p, 'Only on hard', g.hard);
      if (foe || g.kind != 'solo') chips(p, foe ? 'How hard' : 'How good the others are', NAMES, i => i == level, i => { level = i; card(g); }); if (g.kind == 'one' && g.sides) chips(p, 'You play', g.sides, i => (role == 'one' ? 0 : 1) == i, i => { role = i ? 'many' : 'one'; card(g); });
      if (foe) { const K = Object.keys(Versus.CURSES); chips(p, 'Extra danger, for more credits', K.map(k => Versus.CURSES[k][0]), i => !!curses[K[i]], i => { curses[K[i]] ? delete curses[K[i]] : curses[K[i]] = 1; card(g); }); }
      const n = places(g), top = w.length + 1;
      item(p, w.length ? 'Here now: ' + w.map(x => nameOf(x.presence.r)).join(', ') : 'Waiting for others to come to this game', (n == 1 ? 'A race: everybody gets the same challenge at the same time. ' + TOGETHER + ' credits more than alone, and ' + FIRST + ' for the best.' : (n > top ? 'Computer players take the empty places. ' : top > n ? 'You play in groups of up to ' + n + '. ' : '') + TOGETHER + ' credits more than alone.') + (room ? '' : ' The link to the others is off right now.'), 'Play together', () => launch(g, w), !w.length || !myPeer, 1);
      item(p, 'Play alone', 'Up to ' + pay(true, 3) + ' credits.' + (n > 1 ? ' Computer players take the other places.' : '') + (mark(g) ? ' Your best: ' + mark(g).toLowerCase() + '.' : ''), 'Play alone', () => start(), false, 1);
    }, [['Other games', () => { leaveLobby(); Games.open(); }]], ['game', key(g)]);
  }
  const TOGETHER = 10, FIRST = 8, leaveLobby = () => { inLobby = false; lobbyKey = ''; say({ lobby: null }); };
  let latest = ''; function launch(g, w) { const all = w.slice(0, 9); join({ g: key(g), id: Math.random().toString(36).slice(2, 10), seed: Math.random() * 1e9 | 0, l: level, at: Net.now() + 4000, p: [myPeer, ...all.map(x => x.peer)], r: [me, ...all.map(x => x.presence.r)], o: role, c: foe ? Object.keys(curses).join() : '' }, true); }
  /* Everybody who was waiting ends up here, with the same match. Nothing in it is trusted. */
  function join(m, host) {
    const g = byKey(m.g); if (!g || G || busy) return; seen.add(m.id); if (!host && num(m.at) < Net.now() - 5000) return; latest = String(m.id); const p = m.p.filter(x => typeof x == 'string').slice(0, 10), i = p.indexOf(myPeer), r = p.map((_, k) => REALMS[m.r?.[k]] ? m.r[k] | 0 : 0), t = Net.now(); if (i < 0 || p.length < 2) return;
    game = g; foe = !g.kind0; level = Math.max(0, Math.min(2, num(m.l) | 0)); if (host) { say({ match: m }); setTimeout(() => { if (latest == m.id) say({ match: null }); }, 10000); } curses = {}; if (foe) for (const c of String(m.c || '').split(',')) if (Object.hasOwn(Versus.CURSES, c)) curses[c] = 1;
    /* Who plays with whom, and at which place. In every group the first players come first. */
    const n = places(g), k = n == 1 ? 1 : Math.ceil(p.length / n), mine = p.map((peer, j) => ({ peer, r: r[j], j })).filter(q => n == 1 || q.j % k == i % k), order = Array.from({ length: n }, (_, j) => g.kind == 'team' ? (j % 2) * g.size + (j >> 1) : j); if (g.kind == 'one' && m.o == 'many' && mine.length > 1) [order[0], order[1]] = [order[1], order[0]];
    if (n > 1) mine.forEach((q, j) => q.seat = order[j]); start({ id: String(m.id), seed: num(m.seed, 1) | 0, at: num(m.at) > t - 3000 && num(m.at) < t + 9000 ? num(m.at) : t + 4000, race: n == 1, all: mine });
  }
  const words = (g, p) => { if (!g.kind0) { const t = g.keys || '', q = l => WORD[g.no]?.[l] || (t.match(new RegExp(l + ': ([a-z]+)')) || [])[1] || ''; const cap = s => s ? s[0].toUpperCase() + s.slice(1) : ''; return [TAP[g.no] || NOA[g.no] ? '' : cap(q('A')) || 'Go', HASB[g.no] ? cap(q('B')) : '']; } if (g.keys) return g.keys; if (p?.only) return [p.only == 'far' ? 'Shoot' : 'Strike', p.special ? 'Stomp' : (p.b ?? g.b) == 'dodge' ? 'Dodge' : '']; if (g.range == 'both') return ['Strike', 'Shoot']; return [g.range == 'far' ? 'Shoot' : 'Strike', { dodge: 'Dodge', block: 'Block' }[g.b] || '']; };
  const keysText = (g, a, b) => { if (!g.kind0) return thumbs ? g.keys.replace(/\bA: /, a ? 'First button: ' : 'A: ').replace(/\bB: /, 'Second button: ') + '.' : g.keys.replace(/\bA: /, 'Space: ').replace(/\bB: /, 'Shift: ') + '.' + (TAP[g.no] ? '' : ' Move with W A S D or the arrows.'); return thumbs ? 'Left thumb to ' + (g.stand || g.free ? 'aim or move' : 'walk') + ', buttons for ' + [a, b].filter(Boolean).join(' and ').toLowerCase() + '.' : g.range == 'both' && !g.keys ? 'Move with W A S D and point with the mouse. Shoot with space or the right button, strike with Q or the left button.' : 'Move with W A S D and point with the mouse. ' + a + ' with the left button or space' + (b ? ', ' + b.toLowerCase() + ' with the right button or shift' : '') + '.'; };

  /* ---------- The game ---------- */
  let busy = false; async function start(m) {
    if (busy || G) return; busy = true; const b = $('panel').querySelector('.item .go'); if (b) { b.disabled = true; b.textContent = 'Loading…'; }
    const g = game; X = foe ? VersusStage : ClashStage; V = foe ? Versus : Clash;
    try { if (foe) await VersusStage.load(g); } catch (e) { busy = false; toast('This game did not load. Check the connection and try again.'); if (b) { b.disabled = false; b.textContent = 'Play'; } return; } busy = false;
    if (view != 'panel' && !m || game !== g || !Games.choosing) return; /* closed in the meantime */
    if (!built[foe]) { built[foe] = true; X.build(); }
    const seed = m ? m.seed : Math.random() * 1e9 | 0; M = m || null; T = null; seat = m && !m.race ? m.all.find(q => q.peer == myPeer).seat : 0;
    if (m && !m.race) { const n = places(g), realms = Array(n).fill(null), seats = m.all.map(q => q.seat); for (const q of m.all) realms[q.seat] = q.r; let k = 0; for (let j = 0; j < n; j++) if (realms[j] == null) { while (k < 10 && realms.includes(k)) k++; realms[j] = k < 10 ? k : (k++ + j) % 10; } G = V.create(g, { level, seed, curses, role: 'one', realms, seats, me: seat }); }
    else G = foe ? V.create(g, { level, seed, curses }) : V.create(g, { level, seed, role, realm: me });
    G.folk = G.players.map(() => null); G.folk[seat] = { r: me, lk: Folk.pack(my.look), arms: [my.wn, my.wf] }; if (m && !m.race) for (const q of m.all) if (q.seat != seat) { const a = peers.find(x => x.peer == q.peer)?.presence; G.folk[q.seat] = { r: q.r, lk: String(a?.lk || ''), arms: [a?.wn, a?.wf], n: nameOf(q.r) }; } if (m?.race && foe) G.guests = m.all.filter(q => q.peer != myPeer).map((q, i) => ({ peer: q.peer, r: q.r, lk: String(peers.find(x => x.peer == q.peer)?.presence.lk || ''), n: nameOf(q.r), at: [], on: false, x: 0, y: 0, z: 0, i, k: (i % 2 ? -1 : 1) * (1 + (i >> 1)) })); X.set(G); clear(); Help.set('game', explain);
    if (m && !m.race) { Rewind.hide(G, 'folk'); for (const t of G.tiles) Rewind.hide(t, 'vh', 'vc', 'vg', 'paint', 'lift'); for (const p of G.players) Rewind.hide(p, 'show', 'ox', 'oz', 'sp', 'vy2', 'tool', 'arm'); if (foe) for (const f of G.foes) Rewind.hide(f, 'h', 'seen', 'line0', 'big', 'way'); T = Rewind.together(G, { seats: m.all.map(q => q.seat).sort((a, b) => a - b), me: seat }); }
    link = { last: {}, sent: 0, key: '', x: {}, over: 0, ease: [] }; acc = 0; wait = 0; hudKey = ''; sayT = 0; moved = false;
    $('panel').hidden = true; inLobby = false; lobbyKey = ''; Games.choosing = false; view = 'game'; target.on = false; hop.on = hop.up = false; pos.x = 0; pos.z = 3; tell(); say({ lobby: null, big: g.n, gi: null, rs: null, pl: null, wn: my.wn, wf: my.wf });
    for (const e of ['goal', 'side', 'acts', 'brun', 'bjump', 'beat', 'hearts', 'boss', 'mgcue', 'mgsay']) $(e).hidden = true; $('mg').hidden = $('bgp').hidden = false; document.body.classList.add('foe', 'bigg'); $('toast').textContent = '';
    for (const id in figs) figs[id].g.visible = figs[id].s.visible = false; for (const id in labels) { labels[id].e.remove(); delete labels[id]; } marker.visible = false;
    const free = foe ? g.free || TAP[g.no] : g.free || g.stand; $('bgcam').hidden = !!free; X.behind = foe ? false : near ?? (innerWidth < innerHeight * .8 && !g.whole); $('bgcam').textContent = X.behind ? 'Far' : 'Near'; buttons(); cam.fov = 46; cam.updateProjectionMatrix(); X.cut();
    sky0.color.copy(Kit.col('#c4ad98')); sky0.groundColor.copy(Kit.col('#6b4a30')); sky0.intensity = .9; $('dread').style.opacity = 0;
  }
  function buttons() { const [a, b] = words(game, foe ? null : G.me); if ($('bga').textContent != a) $('bga').textContent = a; if ($('bgb').textContent != b) $('bgb').textContent = b; $('bga').hidden = !thumbs || !a; $('bgb').hidden = !thumbs || !b; }
  function frame(dt, t) {
    if (view != 'game') return stop(); if (Help.on && !T && !M) return; /* alone, the game waits while you read */ if (T) { if (!together(dt)) return; } else if (M && Net.now() < M.at) acc = 0; const fast = !T && !foe && G.human.out && !G.over && ['all', 'one'].includes(game.kind) ? 3 : 1; if (!T && !(M && Net.now() < M.at)) acc += Math.min(dt, .1) * fast; while (acc >= STEP) { acc -= STEP; input(); G.step(STEP); tap = null; jumped = false; } if (fast > 1 && G.cueT <= 0) G.cue('You are out. Fast forward', false, .5);
    const b = G.banner, on = b && G.t - b.t < 1.9 && !G.over; $('bgban').hidden = !on; if (on) { $('bgban').firstChild.textContent = b.a; $('bgban').lastChild.textContent = b.b || ''; $('bgban').className = b.bad || b.a[0] == 'L' ? 'bad' : ''; } const c = !G.over && G.cueT > 0 && !on ? G.cueText : ''; $('mgcue').hidden = !c; if (c) { $('mgcue').textContent = c; $('mgcue').className = G.good ? 'safe' : ''; }
    if ((hudT -= dt) < 0) { hudT = .1; hud(); crowd(); if (!foe) buttons(); $('bgbar').firstChild.style.width = Math.max(0, Math.min(100, G.t / G.len * 100)) + '%'; }
    if (M?.race) race(); if (G.guests) guests(); const back = T ? ease(dt) : null; X.draw(dt, t); if (back) back(); if (foe) talk(dt); shadows(0, 0, 14); Colosseum.frame(t, dt, []); Setting.frame(0, t, false); R.render(scene, cam); if (!G.over) wait = 0; else if ((wait += dt) > (foe ? 1.5 : 1.8) && (!T || T.steady > link.over || wait > 5)) finish();
  }

  /* ---------- Together in one game ---------- */
  let link = {}; const peerAt = s => peers.find(p => p.peer == M.all.find(q => q.seat == s)?.peer);
  function together(dt) {
    const now = performance.now(), live = T.seats.filter(s => T.gone[s] == Infinity), quiet = {}, was = [...G.players, ...(foe ? G.foes : [])].map(p => [p.x, p.z]);
    for (const s of live) if (s != seat) {
      const p = peerAt(s), i = p?.presence.gi, here = i && typeof i == 'object' && i.i === M.id, L = link.last[s] = link.last[s] || { t: 0, k: '' };
      if (here) { const k = i.f + '/' + i.d; if (k != L.k) { L.k = k; L.t = now; T.hear(s, num(i.f, -1), typeof i.d == 'string' ? i.d : ''); } T.heard(s, num(i.a?.[seat])); for (const q of T.seats) if (i.x && num(i.x[q], -1) >= 0 && i.x[q] != null) { if (q == seat) { stop(); toast('The connection was away for too long. The others play on.'); return false; } link.x[q] = Math.min(link.x[q] ?? 1e9, num(i.x[q])); T.leave(q, num(i.x[q])); } }
      if (L.t) quiet[s] = now - L.t > (here && p ? 3500 : 900); else quiet[s] = Net.now() > M.at + (p ? 10000 : 3000);
    }
    /* The first one who is still here says who left, so it happens at the same step for everyone */
    if (live.find(s => !quiet[s]) == seat) for (const s of live) if (quiet[s]) { link.x[s] = T.known[s]; T.leave(s, T.known[s]); toast(nameOf(M.all.find(q => q.seat == s).r) + ' left. A computer player takes over.'); }
    link.mend = (link.mend || 0) + dt; if (link.mend > .05) { link.mend = 0; T.mend(); if (T.lost) { stop(); toast('The connection was away for too long. The others play on.'); return false; } }
    const to = Math.floor((Net.now() - M.at) * .06); let k = 0; if (to - T.n > 1200) { stop(); toast('The connection was away for too long. The others play on.'); return false; }
    [...G.players, ...(foe ? G.foes : [])].forEach((p, i) => { if (!was[i]) return; const e = link.ease[i] = link.ease[i] || [0, 0]; if (p === G.me && foe) return; e[0] += was[i][0] - p.x; e[1] += was[i][1] - p.z; if (Math.hypot(e[0], e[1]) > 1.6) e[0] = e[1] = 0; });
    while (T.n < to && k++ < 40) { const I = G.input, o = { ...I }; input(); /* the stick changes at most 20 times a second, so there is less to send */ if (T.n % 3 && I.a == o.a && I.b == o.b && !tap) { I.x = o.x; I.z = o.z; I.aim = o.aim; } T.play(I); tap = null; jumped = false; }
    if (!G.over) link.over = 0; else link.over = link.over || T.n;
    if (T.known[seat]) { const m = T.tell(), a = {}; for (const s of T.seats) a[s] = T.known[s]; const last = m.d.split('.').pop().split('*')[0], news = last != link.key; if (now - link.sent > (news ? 60 : 150)) { link.sent = now; link.key = last; say({ gi: { i: M.id, f: m.f, d: m.d, a, x: link.x } }, true); } }
    return true;
  }
  /* When somebody turns out to be a little elsewhere, they glide there instead of jumping */
  function ease(dt) { const L = [...G.players, ...(foe ? G.foes : [])], k = Math.exp(-dt * 11), old = L.map(p => [p.x, p.z]); L.forEach((p, i) => { const e = link.ease[i]; if (!e) return; e[0] *= k; e[1] *= k; p.x += e[0]; p.z += e[1]; }); return () => L.forEach((p, i) => { [p.x, p.z] = old[i]; }); }

  /* ---------- A race: everybody alone on the same challenge ---------- */
  const worth = () => { const p = G.me, t = p.outT ?? G.endT ?? G.t; if (foe) return (G.over && G.won ? 1e6 + G.stars() * 1e5 : 0) + Math.max(0, p.score) * 1000 + Math.round(Math.max(0, t) * 10); return game.low ? G.over && p.score > 0 ? 1e6 - p.score * 100 : 0 : p.score * 100; };
  const inWords = () => { const p = G.me; if (foe) return G.over ? G.won ? 'won ' + '★'.repeat(G.stars()) : 'lost' + (p.score > 0 ? ' with ' + p.score : '') : p.score > 0 ? p.score + (p.score == 1 ? ' point' : ' points') : 'playing'; return game.low ? G.over && p.score > 0 ? p.score + (game.unit || '') : G.over ? 'out of time' : 'playing' : p.score + (game.unit || ' points'); };
  function race() { const v = { i: M.id, v: worth(), t: inWords(), d: G.over }, k = JSON.stringify([v.t, v.d]); if (k != link.key || link.done != v.d) { link.key = k; link.done = v.d; say({ rs: v }); } }
  /* Where everybody is in the race. Others are shown a quarter of a second late, so they glide although their places arrive only ten times a second. */
  const LATE = .25; function guests() {
    const now = (Net.now() - M.at) / 1000, p = G.me; if (now - (link.spot ?? -9) > .1 && !(G.over && link.last0)) { link.spot = now; link.last0 = G.over; const s = { x: p.x, y: p.y, z: p.z, f: p.f, e: 0, ...game.spot?.(G) }, r = v => Math.round(num(v) * 100) / 100; say({ pl: { i: M.id, t: r(now), p: [r(s.x), r(s.y), r(s.z), r(s.f), r(s.e), r(p.duck)], a: p.act > 0 ? p.pose == 'swing' ? 2 : 1 : 0, h: p.inv > 0 ? 1 : 0, o: G.over && !G.won ? 1 : 0 } }, true); }
    for (const q of G.guests) {
      const v = peers.find(a => a.peer == q.peer)?.presence.pl, L = q.at, end = L[L.length - 1]; if (!v || typeof v != 'object' || v.i !== M.id || !Array.isArray(v.p)) { q.on = false; continue; }
      const t = num(v.t); if (!end || t > end.t && t < now + 5) { L.push({ t, p: [0, 1, 2, 3, 4, 5].map(i => Math.max(-999, Math.min(999, num(v.p[i])))), a: num(v.a), h: !!v.h, o: !!v.o }); if (L.length > 20) L.shift(); }
      /* In between two places, unless somebody jumped to the other side */
      const T0 = now - LATE; let i = L.length - 1; while (i > 0 && L[i].t > T0) i--; const a = L[i], b = L[i + 1], far = b && [0, 1, 2].some(j => Math.abs(b.p[j] - a.p[j]) > 3), k = b && !far ? Math.max(0, Math.min(1, (T0 - a.t) / (b.t - a.t))) : 0, at = j => b ? a.p[j] + (b.p[j] - a.p[j]) * k : a.p[j];
      [q.x, q.y, q.z] = [q.X, q.Y, q.Z] = [at(0), at(1), at(2)]; q.f = q.F = a.p[3]; q.e = a.p[4]; q.duck = Math.max(0, Math.min(1, a.p[5])); q.act = a.a; q.hurt = a.h; q.on = !a.o; q.wide = innerWidth > innerHeight * .8; game.guest?.(G, q);
      /* Everybody starts at the same spot, so at first the others are shown next to you */
      if (!game.lane) q.x += q.k * .8 * (1 - Math.max(0, Math.min(1, G.t / 1.5)));
      /* Somebody at the very same place is moved aside a little, so you see both */
      if (!game.lane) { const d = Math.hypot(q.x - p.x, q.y - p.y, q.z - p.z); if (d < .55) q.x += q.k * (.55 - d); }
    }
  }
  const rivals = m => m.all.filter(q => q.peer != myPeer).map(q => { const a = peers.find(p => p.peer == q.peer)?.presence, s = a?.rs, ok = s && typeof s == 'object' && s.i === m.id; return { r: q.r, here: !!a && (ok || Net.now() < m.at + 12000), v: ok ? num(s.v) : 0, t: ok ? String(s.t || '').slice(0, 24) : a ? 'getting ready' : 'left', d: ok ? !!s.d : !a }; });
  function hud() {
    const p = G.me, L = [[G.t < 0 ? 'Get ready' : Math.max(0, Math.ceil(G.len - Math.max(0, G.t))) + ' s', '']]; const h = p.hearts, heart = foe ? h > 0 && G.hearts < 9 && game.no != 30 : p.max > 1 && (game.hit == 'hearts' || game.hearts) && p !== G.one && !p.frozen; if (p.out) L.push(['You are out', '']); else if (heart) L.push(['♥'.repeat(Math.max(0, h)), 'heart']);
    if (game.lives) { const q = G.players[1 - seat], n = p => p.lives + (p.lives == 1 ? ' life' : ' lives'); L.push(['You ' + n(p), 'me'], [(G.folk[1 - seat]?.n || 'Them') + ' ' + n(q), '']); }
    if (!foe) { if (game.kind == 'solo') { if (!game.low) L.push([p.score + ' points', 'me']); } else if (game.kind == 'duel' && !game.lasting) L.push(['You ' + p.score, 'me'], [(G.folk[1 - seat]?.n || 'Them') + ' ' + G.players[1 - seat].score, '']); else if (game.kind == 'all' && !game.lasting && game.no != 'P03') L.push(['You ' + p.score, 'me'], ['Best ' + Math.max(...G.players.filter(q => q !== p).map(q => q.score)), '']); }
    for (const t of game.hud ? game.hud(G) : []) L.push([t, '']); if (M?.race) for (const q of rivals(M).slice(0, innerWidth < 600 ? 2 : 5)) L.push([nameOf(q.r) + ': ' + q.t, '']); if (foe && G.streak > 2 && !G.over) L.push(['Streak ' + G.streak, 'me']); const k = JSON.stringify(L); if (k == hudKey) return; hudKey = k; const b = $('mgtop'); b.textContent = ''; for (const [t, c] of L) if (t) b.append(el('span', t, c));
  }
  /* The people in the stands cheer for points and for who wins. Kept here and not in G, because G must be the same on every device. */
  let heard = {}; function crowd() {
    const n = G.players.reduce((a, p) => a + Math.max(0, num(p.score)), 0); if (heard.g !== G) heard = { g: G, n, over: G.over }; if (n > heard.n && !G.over && G.t > 0) Crowd.cheer(.3); heard.n = n; if (!G.over || heard.over) return; heard.over = true;
    const k = game.kind, first = foe ? G.won ? me : -2 : k == 'solo' ? G.stars > 0 ? me : -2 : k == 'all' ? num(G.rank()[0]?.p.realm, -1) : G.tie ? -1 : G.won ? G.me.realm : num(G.players.find(p => p !== G.me && p.team !== G.me.team)?.realm, -1); if (first > -2) Crowd.win(first); }
  /* What the henchman says, in the bar at the top */
  function talk(dt) { sayT -= dt; const f = G.foes[0]; if (f && f.line && f.line.n != f.line0) { f.line0 = f.line.n; if (!game.quiet) { const s = f.h?.say(f.line.k); if (s) { $('mgsay').textContent = s; sayT = 2.2; } } } $('mgsay').hidden = !(sayT > 0); }
  function finish() {
    const g = game, h = G.me, m = M, k = g.kind, won = G.won, s = foe ? G.stars() : k == 'solo' ? G.stars : won ? 2 : 0, ok = foe ? won : k == 'solo' ? s > 0 : won, time = h.outT ?? G.t, with0 = m && moved && time > 10 ? TOGETHER : 0, got = moved ? pay(ok, s, time) + with0 : 0, rows = [], who = p => p === h ? 'You' : G.folk[p.i]?.n && T ? G.folk[p.i].n + (p.bot ? ' (left)' : '') : foe ? 'Computer' : REALMS[p.realm].n + (m ? ' (computer)' : ''); let title, text = '';
    if (foe) { title = won ? s > 2 ? 'Flawless!' : 'You win!' : G.foes[0].h.cast.n + ' wins'; text = G.text; }
    else if (k == 'solo') { title = g.low && !s && !h.score ? 'Out of time' : h.score + (g.unit || ' points'); const nx = g.marks[s]; text = s > 2 ? 'Three stars!' : (s + 1) + (s ? ' stars' : ' star') + ' at ' + nx + (g.unit ? g.unit + ' or faster' : ' points') + '.'; }
    else if (k == 'all') { title = G.place == 1 ? G.tie ? 'A tie for first!' : 'You win!' : 'You are ' + TH[G.place - 1]; G.rank().forEach(({ p }, i) => rows.push([(i + 1) + '. ' + who(p), g.lasting ? p.out ? 'Out' : p.hearts + (p.hearts == 1 ? ' heart' : ' hearts') : g.no == 'P03' ? p.out ? 'Out' : p.hearts + ' left' : p.score + (p.score == 1 ? ' point' : ' points')])); }
    else { title = G.tie ? 'A tie!' : won ? 'You win!' : k == 'duel' ? 'They win' : k == 'team' ? 'The other team wins' : 'You lose this one'; text = g.lives ? h.lives + ' to ' + G.players[1 - seat].lives : k == 'duel' && !g.lasting ? h.score + ' to ' + G.players[1 - seat].score : k == 'team' ? G.pts[h.team] + ' to ' + G.pts[1 - h.team] : ''; }
    if (T && (foe || k == 'team' || k == 'one')) for (const q of m.all) { const p = G.players[q.seat]; rows.push([who(p) + (k == 'team' ? p.team == h.team ? ', your team' : ', the other team' : ''), p.score + (p.score == 1 ? ' point' : ' points') + (p.out ? ', out at the end' : '')]); }
    if (m?.race) race(); const v0 = m?.race ? worth() : 0, t0 = m?.race ? inWords() : '';
    const l = level, id = key(g), was = stars(g, l), best = ok && s > was; if (best) my.mg = { ...my.mg, [id]: [0, 1, 2].map(i => i == l ? s : stars(g, i)) }; my.games++; my.credits += got; const xp = moved && got ? ok ? 50 : 25 : 0; stop(true); if (m && moved && m.all.length > 2) Daily.did('three'); save(); Ranks.add('game', xp); if (ok && xp && l == 2) Monument.trophy(1);
    const end = extra => panel(title, p => { if (foe || k == 'solo') p.append(el('p', '★'.repeat(s) + '☆'.repeat(3 - s), 'bgstars')); if (text) p.append(el('p', text)); for (const [a, b] of rows) item(p, a, b); if (extra) for (const [a, b] of extra) item(p, a, b); item(p, got ? '+' + got + ' credits' : 'No credits this time', (moved ? '' : 'You have to play along to earn some. ') + 'You now have ' + my.credits.toLocaleString('en-US') + '.' + (best ? ' A new best' + (k == 'solo' ? '' : ' on ' + NAMES[l].toLowerCase()) + '!' : '')); }, [['Play again', () => card(g), 'go'], ['Other games', () => Games.open()]], ['result', key(g)]); if (!m?.race) end(); else settle(m, with0, v0, t0, title, end); Games.choosing = true;
  }
  /* After a race: the list of everybody, until all are done. The best one gets a bit more. */
  function settle(m, pays, v, t, title, end) {
    const until = m.at + (num(game.len, 60) + 45) * 1000, open = () => view == 'panel' && $('panel').dataset.t == title && $('panel').dataset.race == m.id; let shown = '', timer = 0;
    const look = first0 => {
      const R = rivals(m), done = !R.some(q => q.here && !q.d) || Net.now() > until, best = done && v > 0 && !R.some(q => q.v > v), rows = [{ me: 1, v, t, d: true }, ...R].sort((a, b) => b.v - a.v).map((q, i) => [(i + 1) + '. ' + (q.me ? 'You' : nameOf(q.r)), q.t + (q.d ? '' : ', still playing')]);
      if (done) { clearInterval(timer); if (best && pays) { my.credits += FIRST; save(); rows.push(['Best of all', '+' + FIRST + ' credits more']); } }
      const k = JSON.stringify(rows), on = first0 || open(); if (on && k != shown) { shown = k; end(rows); $('panel').dataset.race = m.id; } else if (!on && done && best && pays) toast('You were the best in the race. +' + FIRST + ' credits.');
    }; timer = setInterval(look, 700); look(true);
  }
  /* Puts the Arena back the way it was */
  function stop(done) { if (!G) return; const id = M?.id; G = T = M = null; if (id) setTimeout(() => { if (latest == id) say({ gi: null, rs: null }); }, done ? 60000 : 0); X.set(null); X.draw(0, last); clear(); if (!foe) Arms.frame(9, last); $('mg').hidden = $('bgp').hidden = $('mgsay').hidden = $('mgcue').hidden = $('bgban').hidden = true; document.body.classList.remove('foe', 'bigg'); sun.intensity = DAY.light; cam.near = .1; cam.updateProjectionMatrix(); view = 'play'; $('side').hidden = $('acts').hidden = false; hop.on = hop.up = false; Colosseum.stage('temple'); jump(0, 3); pos.a = Math.PI; eyeBehind(); say({ big: null, pl: null, wn: null, wf: null }); shade(); acts(); }
  $('mgquit').addEventListener('click', () => { if (G) stop(); });
  /* Ian writes the controls as 'Move. Hold A: dig in. B: throw'. Every part with a button becomes a row, the rest stays a line of text */
  function foeKeys(g, a, b) {
    const k = [], p = []; for (const s of g.keys.split('. ')) { const m = s.match(/^(Hold )?([AB]): (.*)$/), up = t => t[0].toUpperCase() + t.slice(1); if (m) k.push([thumbs ? (m[2] == 'A' ? a : b) || 'Button' : m[2] == 'A' ? 'Space' : 'Shift', (m[1] || '') + (m[1] ? m[3] : up(m[3]))]); else if (s == 'Move') k.unshift([thumbs ? 'Left thumb' : 'W A S D', 'Move']); else p.push(thumbs && /^Keys: /.test(s) ? '' : s); }
    if (!TAP[g.no] && !k.some(q => /thumb|W A S D/.test(q[0]))) k.unshift([thumbs ? 'Left thumb' : 'W A S D', 'Move or steer']); return { k, p: p.filter(Boolean).map(s => s + '.').join(' ') };
  }
  function explain() { const g = game, [a, b] = words(g, foe ? null : G.me); return { t: g.n, k: foe ? foeKeys(g, a, b).k : thumbs ? [['Left thumb', g.stand || g.free ? 'Aim or move' : 'Walk'], a && ['Button', a], b && ['Second button', b]] : pairs() == 'two' ? [['W A S D', 'Move'], ['Mouse', 'Point'], ['Space', b], ['Q', a], ['Click', a + '. The right button shoots']] : [['W A S D', 'Move'], ['Mouse', 'Point'], a && [pairs() == 'close' ? 'Q' : 'Space', a], a && ['Click', a], b && ['Shift', b]], p: [foe && ['Controls', foeKeys(g, a, b).p], g.how, !foe && ['How to win', g.win + '.'], foe ? ['Halfway', g.twist] : g.halfway && ['Halfway', g.halfway], foe && level == 2 && ['On hard', g.hard]] }; }

  /* ---------- Thumbs, mouse and keys ---------- */
  /* Where you have a sword and a shot, space shoots and Q is the sword (Ethan's rule). With only a sword in such a game both keys strike. a is the first button of the game, b the second */
  const pairs = () => foe || game.range != 'both' || game.keys ? '' : G?.me.only || 'two', keyOf = k => { const w = pairs(); if (k == ' ' || k == 'enter') return w == 'two' ? 'b' : 'a'; if (k == 'q') return w == 'two' || w == 'close' ? 'a' : 'b'; if (k == 'e') return foe ? 'b' : 'a'; return k == 'shift' ? 'b' : ''; };
  const down = {}, pad = $('bgp'), st = { id: null, x: 0, y: 0 }, drag = {}, mouse = { x: 0, y: 0, on: false, a: false, b: false }, held = {}; let tap = null, cut = null, jumped = false;
  function clear() { for (const k in down) delete down[k]; for (const k in held) delete held[k]; mouse.a = mouse.b = mouse.on = false; tap = cut = null; st.id = null; st.x = st.y = 0; $('stick').hidden = true; }
  const nx = e => e.clientX / innerWidth * 2 - 1, ny = e => 1 - e.clientY / innerHeight * 2;
  pad.addEventListener('pointerdown', e => {
    if (!G) return; e.preventDefault(); pad.setPointerCapture(e.pointerId); if (foe && TAP[game.no]) { drag[e.pointerId] = { p: X.point(nx(e), ny(e)), t: e.timeStamp, tap: 1 }; return; } if (foe && game.no == 15) { cut = X.point(nx(e), ny(e), true); jumped = true; drag[e.pointerId] = { cut: 1 }; return; }
    if (e.pointerType == 'mouse') { if (foe) drag[e.pointerId] = { x: e.clientX, y: e.clientY }; else { mouse.on = true; mouse.x = nx(e); mouse.y = ny(e); if (e.button == 2) mouse.b = held.b1 = true; else mouse.a = held.a1 = true; } return; }
    mouse.on = false; if (st.id == null) { st.id = e.pointerId; st.sx = e.clientX; st.sy = e.clientY; $('stick').style.left = e.clientX + 'px'; $('stick').style.top = e.clientY + 'px'; $('stick').firstChild.style.transform = ''; $('stick').hidden = false; }
  });
  pad.addEventListener('pointermove', e => {
    if (!G) return; if (e.pointerType == 'mouse' && !foe) { mouse.on = true; mouse.x = nx(e); mouse.y = ny(e); return; } if (st.id === e.pointerId) { let x = e.clientX - st.sx, y = e.clientY - st.sy; const n = Math.hypot(x, y), k = n > 46 ? 46 / n : 1; x *= k; y *= k; st.x = x / 46; st.y = y / 46; $('stick').firstChild.style.transform = `translate(${x}px,${y}px)`; return; }
    const q = drag[e.pointerId]; if (!q) return; if (q.cut) cut = X.point(nx(e), ny(e), true); else if (!q.tap) { X.look.yaw -= (e.clientX - q.x) * .006; X.look.tilt = Math.max(-.7, Math.min(.7, X.look.tilt + (e.clientY - q.y) * .004)); q.x = e.clientX; q.y = e.clientY; }
  });
  const up = e => { if (e.pointerType == 'mouse') { if (e.button == 2) mouse.b = false; else mouse.a = false; } if (st.id === e.pointerId) { st.id = null; st.x = st.y = 0; $('stick').hidden = true; } const q = drag[e.pointerId]; if (q?.tap && q.p && e.type == 'pointerup') tap = { x: q.p.x, z: q.p.z, hold: e.timeStamp - q.t > 330 }; if (q?.cut) cut = null; delete drag[e.pointerId]; };
  pad.addEventListener('pointerup', up); pad.addEventListener('pointercancel', up); pad.addEventListener('contextmenu', e => e.preventDefault()); pad.addEventListener('wheel', e => { e.preventDefault(); if (G) X.look.zoom = Math.max(.4, Math.min(2.2, X.look.zoom * Math.exp(Math.max(-60, Math.min(60, e.deltaY)) * .002))); }, { passive: false });
  for (const [id, k] of [['bga', 'a'], ['bgb', 'b']]) { const b = $(id); b.addEventListener('pointerdown', e => { e.preventDefault(); e.stopPropagation(); try { b.setPointerCapture(e.pointerId); } catch (x) {} held[k] = held[k + 1] = true; b.classList.add('on'); }); for (const n of ['pointerup', 'pointercancel']) b.addEventListener(n, () => { held[k] = false; b.classList.remove('on'); }); }
  addEventListener('keydown', e => { if (!G) return; const k = e.key.toLowerCase(); if (/^arrow/.test(k) || k == ' ' || k == 'enter') e.preventDefault(); if (e.repeat) return; down[k] = 1; const w = keyOf(k); if (w) held[w + '1'] = true; }); addEventListener('keyup', e => delete down[e.key.toLowerCase()]); addEventListener('blur', () => { for (const k in down) delete down[k]; });
  $('bgcam').onclick = () => { X.behind = !X.behind; if (!foe) near = X.behind; $('bgcam').textContent = X.behind ? 'Far' : 'Near'; };
  /* a1 and b1 remember a quick tap until the next step, so it is never missed on a slow phone */
  function input() {
    const x = (down.d || down.arrowright ? 1 : 0) - (down.a || down.arrowleft ? 1 : 0) + st.x, z = (down.s || down.arrowdown ? 1 : 0) - (down.w || down.arrowup ? 1 : 0) + st.y, c = Math.cos(X.yaw), s = Math.sin(X.yaw), I = G.input; I.x = x * c + z * s; I.z = z * c - x * s; const key = w => [' ', 'enter', 'q', 'e', 'shift'].some(k => down[k] && keyOf(k) == w); I.a = !!(key('a') || held.a || held.a1 || !foe && mouse.a); I.b = !!(key('b') || held.b || held.b1 || !foe && mouse.b); held.a1 = held.b1 = false; moved = moved || !!(I.x || I.z || I.a || I.b || tap || cut);
    if (foe) { I.tap = tap; I.drag = cut ? { x: cut.x, y: cut.y } : null; I.jumped = jumped; } else { I.aim = null; const p = G.me; if (mouse.on) { const q = X.point(mouse.x, mouse.y); if (q && Math.hypot(q.x - p.x, q.z - p.z) > .2) I.aim = Math.atan2(q.x - p.x, q.z - p.z); } }
  }
  return { load, card, has, join, lobby: () => { if (!busy) card(game); }, get T() { return T; }, get M() { return M; }, get on() { return !!G; }, get G() { return G; }, get game() { return game; }, frame, jump() {}, look() {}, playing: () => false, /* for testing */ start, stop, set(o) { if ('level' in o) level = o.level; if ('role' in o) role = o.role; } };
})();
