/* Puts Ian's 85 mini games in the real game: the 50 against henchmen (versus/) and the 35 with weapons (clash/).
   Their files only hold rules and drawing. This file has what they share here: loading, the card before and after a game, the buttons, the pay and the best scores.
   The files are loaded when a player first comes to the stage, so the start of the game stays fast. While a game runs, nothing else of the world is drawn (see `loop` in js/player.js).
   For now computer players take the other places. Best stars are in my.mg: 'v' and the henchman, or 'c' and the number in letters. */
const BigGames = (() => {
  const V_FILES = ['engine', 'mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea', 'stage'], C_FILES = ['engine', 'all', 'duel', 'team', 'one', 'solo', 'stage'], STEP = 1 / 60, NAMES = ['Easy', 'Normal', 'Hard'];
  /* Games where you tap or cut on the stage itself, and which buttons a game has (from Ian's test page) */
  const TAP = { 13: 1, 20: 1, 45: 1, 50: 1 }, HASB = { 2: 1, 4: 1, 8: 1, 28: 1, 33: 1, 34: 1, 37: 1, 50: 1 }, NOA = { 13: 1, 18: 1, 19: 1, 15: 1 }, WORD = { 17: { A: 'Let go' }, 26: { A: 'Throw' }, 32: { A: 'Fire' }, 47: { A: 'Pull' } }, TH = ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th'], RANGE = { close: 'close up weapon', far: 'far away weapon', both: 'both weapons' };
  let loading = null, X = null, V = null, G = null, game = null, foe = true, level = 1, role = 'one', curses = {}, acc = 0, hudT = 0, sayT = 0, wait = 0, near = null, moved = false, built = {}, hudKey = '';
  const key = g => g.kind0 ? 'c' + String.fromCharCode(97 + ('PS'.indexOf(g.no[0]))) + String(g.no).slice(1).split('').map(c => String.fromCharCode(97 + +c)).join('') : 'v' + g.id;
  const stars = (g, l) => num(my.mg?.[key(g)]?.[l]), people = g => g.kind == 'solo' ? 'alone' : g.kind == 'duel' ? '1 against 1' : g.kind == 'team' ? g.size + ' against ' + g.size : g.kind == 'one' ? '1 against ' + g.size : g.size + ' players';
  const script = src => new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.async = false; s.onload = ok; s.onerror = () => { s.remove(); no(Error(src)); }; document.head.append(s); });
  /* Loads the rules of all games and puts them on the list */
  function load() {
    return loading = loading || (async () => {
      await Promise.all([...V_FILES.map(f => script('js/minigames/versus/' + f + '.js')), ...C_FILES.map(f => script('js/minigames/clash/' + f + '.js'))]);
      for (const g of Versus.games) Games.add({ id: key(g), n: g.n, kind: 'npc', d: g.how, stage: 'temple', best: () => mark(g), open: () => { curses = {}; card(g); } });
      for (const g of Clash.games) { g.kind0 = g.kind; Games.add({ id: key(g), n: g.n, kind: g.kind, d: g.how, stage: 'temple', arm: true, best: () => mark(g), open: () => card(g) }); }
    })().catch(e => { loading = null; throw e; });
  }
  const mark = g => { const s = Math.max(...[0, 1, 2].map(l => stars(g, l))); return s ? g.kind0 && g.kind0 != 'solo' ? 'Won before' : '★'.repeat(s) + '☆'.repeat(3 - s) : ''; };
  /* What a game pays. Playing with the family pays more, so this stays below it. */
  const pay = (won, s, time = 0) => won ? Math.round((6 + 2 * s) * [.8, 1.1, 1.5][level] * (1 + .2 * (foe ? Object.keys(curses).length : 0))) + lvl('yard') * 3 : Math.min(4, Math.floor(time / 6)); /* losing at once pays nothing */

  /* ---------- Before the game ---------- */
  function card(g) {
    game = g; foe = !g.kind0; Games.choosing = true;
    panel(g.n, p => {
      p.append(el('p', foe ? g.vs[0] == 1 ? 'You against ' + (g.vs[1] == 1 ? 'one henchman' : g.vs[1] + ' henchmen') : 'You and ' + (g.vs[0] - 1) + ' others against ' + (g.vs[1] == 1 ? 'one henchman' : g.vs[1]) : people(g)[0].toUpperCase() + people(g).slice(1) + ', with your ' + RANGE[g.range] + '.'), el('p', g.how)); if (!foe) p.append(el('p', 'How to win: ' + g.win + '.'));
      const [a, b] = words(g); item(p, 'Controls', keysText(g, a, b)); if (foe || g.halfway) item(p, 'Halfway', foe ? g.twist : g.halfway); if (foe && level == 2) item(p, 'Only on hard', g.hard);
      if (foe || g.kind != 'solo') chips(p, foe ? 'How hard' : 'How good the others are', NAMES, i => i == level, i => { level = i; card(g); }); if (g.kind == 'one' && g.sides) chips(p, 'You play', g.sides, i => (role == 'one' ? 0 : 1) == i, i => { role = i ? 'many' : 'one'; card(g); });
      if (foe) { const K = Object.keys(Versus.CURSES); chips(p, 'Extra danger, for more credits', K.map(k => Versus.CURSES[k][0]), i => !!curses[K[i]], i => { curses[K[i]] ? delete curses[K[i]] : curses[K[i]] = 1; card(g); }); }
      const others0 = foe ? g.vs[0] > 1 : g.kind != 'solo'; item(p, 'Up to ' + pay(true, 3) + ' credits', (others0 ? 'Computer players take the other places for now.' : '') + (mark(g) ? ' Your best: ' + mark(g).toLowerCase() + '.' : ''), 'Play', () => start(), false, 1);
    }, [['Other games', () => Games.open()]]);
  }
  const words = (g, p) => { if (!g.kind0) { const t = g.keys || '', q = l => WORD[g.no]?.[l] || (t.match(new RegExp(l + ': ([a-z]+)')) || [])[1] || ''; const cap = s => s ? s[0].toUpperCase() + s.slice(1) : ''; return [TAP[g.no] || NOA[g.no] ? '' : cap(q('A')) || 'Go', HASB[g.no] ? cap(q('B')) : '']; } if (g.keys) return g.keys; if (p?.only) return [p.only == 'far' ? 'Shoot' : 'Strike', p.special ? 'Stomp' : (p.b ?? g.b) == 'dodge' ? 'Dodge' : '']; if (g.range == 'both') return ['Strike', 'Shoot']; return [g.range == 'far' ? 'Shoot' : 'Strike', { dodge: 'Dodge', block: 'Block' }[g.b] || '']; };
  const keysText = (g, a, b) => { if (!g.kind0) return thumbs ? g.keys.replace(/\bA: /, a ? 'First button: ' : 'A: ').replace(/\bB: /, 'Second button: ') + '.' : g.keys.replace(/\bA: /, 'Space: ').replace(/\bB: /, 'Shift: ') + '.' + (TAP[g.no] ? '' : ' Move with W A S D or the arrows.'); return thumbs ? 'Left thumb to ' + (g.stand || g.free ? 'aim or move' : 'walk') + ', buttons for ' + [a, b].filter(Boolean).join(' and ').toLowerCase() + '.' : 'Move with W A S D and point with the mouse. ' + a + ' with the left button or space' + (b ? ', ' + b.toLowerCase() + ' with the right button or shift' : '') + '.'; };

  /* ---------- The game ---------- */
  let busy = false; async function start() {
    if (busy || G) return; busy = true; const b = $('panel').querySelector('.item .go'); if (b) { b.disabled = true; b.textContent = 'Loading…'; }
    const g = game; X = foe ? VersusStage : ClashStage; V = foe ? Versus : Clash;
    try { if (foe) await VersusStage.load(g); } catch (e) { busy = false; toast('This game did not load. Check the connection and try again.'); if (b) { b.disabled = false; b.textContent = 'Play'; } return; } busy = false;
    if (view != 'panel' || game !== g || !Games.choosing) return; /* closed in the meantime */
    if (!built[foe]) { built[foe] = true; X.build(); }
    const seed = Math.random() * 1e9 | 0; G = foe ? V.create(g, { level, seed, curses }) : V.create(g, { level, seed, role, realm: me }); foe ? X.set(G) : X.set(G, [my.wn, my.wf]); clear(); acc = 0; wait = 0; hudKey = ''; sayT = 0; moved = false;
    $('panel').hidden = true; inLobby = false; lobbyKey = ''; Games.choosing = false; view = 'game'; target.on = false; hop.on = hop.up = false; pos.x = 0; pos.z = 3; tell(); say({ lobby: null, big: g.n });
    for (const e of ['goal', 'side', 'acts', 'brun', 'bjump', 'beat', 'hearts', 'boss', 'mgcue', 'mgsay']) $(e).hidden = true; $('mg').hidden = $('bgp').hidden = false; document.body.classList.add('foe', 'bigg'); $('toast').textContent = '';
    for (const id in figs) figs[id].g.visible = figs[id].s.visible = false; for (const id in labels) { labels[id].e.remove(); delete labels[id]; } marker.visible = false;
    const free = foe ? g.free || TAP[g.no] : g.free || g.stand; $('bgcam').hidden = !!free; X.behind = foe ? false : near ?? (innerWidth < innerHeight * .8 && !g.whole); $('bgcam').textContent = X.behind ? 'Far' : 'Near'; buttons(); cam.fov = 46; cam.updateProjectionMatrix(); X.cut();
    sky0.color.copy(Kit.col('#c4ad98')); sky0.groundColor.copy(Kit.col('#6b4a30')); sky0.intensity = .9; $('dread').style.opacity = 0;
  }
  function buttons() { const [a, b] = words(game, foe ? null : G.human); if ($('bga').textContent != a) $('bga').textContent = a; if ($('bgb').textContent != b) $('bgb').textContent = b; $('bga').hidden = !thumbs || !a; $('bgb').hidden = !thumbs || !b; }
  function frame(dt, t) {
    if (view != 'game') return stop(); const fast = !foe && G.human.out && !G.over && ['all', 'one'].includes(game.kind) ? 3 : 1; acc += Math.min(dt, .1) * fast; while (acc >= STEP) { acc -= STEP; input(); G.step(STEP); tap = null; jumped = false; } if (fast > 1 && G.cueT <= 0) G.cue('You are out. Fast forward', false, .5);
    const b = G.banner, on = b && G.t - b.t < 1.9 && !G.over; $('bgban').hidden = !on; if (on) { $('bgban').firstChild.textContent = b.a; $('bgban').lastChild.textContent = b.b || ''; $('bgban').className = b.bad || b.a[0] == 'L' ? 'bad' : ''; } const c = !G.over && G.cueT > 0 && !on ? G.cueText : ''; $('mgcue').hidden = !c; if (c) { $('mgcue').textContent = c; $('mgcue').className = G.good ? 'safe' : ''; }
    if ((hudT -= dt) < 0) { hudT = .1; hud(); if (!foe) buttons(); $('bgbar').firstChild.style.width = Math.max(0, Math.min(100, G.t / G.len * 100)) + '%'; }
    X.draw(dt, t); if (foe) talk(dt); shadows(0, 0, 14); Colosseum.frame(t, dt, []); Setting.frame(0, t, false); R.render(scene, cam); if (G.over && (wait += dt) > (foe ? 1.5 : 1.8)) finish();
  }
  function hud() {
    const p = G.human, L = [[G.t < 0 ? 'Get ready' : Math.max(0, Math.ceil(G.len - Math.max(0, G.t))) + ' s', '']]; const h = p.hearts, heart = foe ? h > 0 && G.hearts < 9 && game.no != 30 : p.max > 1 && (game.hit == 'hearts' || game.hearts) && p !== G.one && !p.frozen; if (p.out) L.push(['You are out', '']); else if (heart) L.push(['♥'.repeat(Math.max(0, h)), 'heart']);
    if (!foe) { if (game.kind == 'solo') { if (!game.low) L.push([p.score + ' points', 'me']); } else if (game.kind == 'duel' && !game.lasting) L.push(['You ' + p.score, 'me'], ['Them ' + G.players[1].score, '']); else if (game.kind == 'all' && !game.lasting && game.no != 'P03') L.push(['You ' + p.score, 'me'], ['Best ' + Math.max(...G.players.filter(q => q !== p).map(q => q.score)), '']); }
    for (const t of game.hud ? game.hud(G) : []) L.push([t, '']); if (foe && G.streak > 2 && !G.over) L.push(['Streak ' + G.streak, 'me']); const k = JSON.stringify(L); if (k == hudKey) return; hudKey = k; const b = $('mgtop'); b.textContent = ''; for (const [t, c] of L) if (t) b.append(el('span', t, c));
  }
  /* What the henchman says, in the bar at the top */
  function talk(dt) { sayT -= dt; const f = G.foes[0]; if (f && f.line && f.line.n != f.line0) { f.line0 = f.line.n; if (!game.quiet) { const s = f.h?.say(f.line.k); if (s) { $('mgsay').textContent = s; sayT = 2.2; } } } $('mgsay').hidden = !(sayT > 0); }
  function finish() {
    const g = game, h = G.human, k = g.kind, won = G.won, s = foe ? G.stars() : k == 'solo' ? G.stars : won ? 2 : 0, ok = foe ? won : k == 'solo' ? s > 0 : won, got = moved ? pay(ok, s, G.human.outT ?? G.t) : 0, rows = []; let title, text = '';
    if (foe) { title = won ? s > 2 ? 'Flawless!' : 'You win!' : G.foes[0].h.cast.n + ' wins'; text = G.text; }
    else if (k == 'solo') { title = g.low && !s && !h.score ? 'Out of time' : h.score + (g.unit || ' points'); const nx = g.marks[s]; text = s > 2 ? 'Three stars!' : (s + 1) + (s ? ' stars' : ' star') + ' at ' + nx + (g.unit ? g.unit + ' or faster' : ' points') + '.'; }
    else if (k == 'all') { title = G.place == 1 ? G.tie ? 'A tie for first!' : 'You win!' : 'You are ' + TH[G.place - 1]; G.rank().forEach(({ p }, i) => rows.push([(i + 1) + '. ' + (p === h ? 'You' : REALMS[p.realm].n), g.lasting ? p.out ? 'Out' : p.hearts + (p.hearts == 1 ? ' heart' : ' hearts') : g.no == 'P03' ? p.out ? 'Out' : p.hearts + ' left' : p.score + (p.score == 1 ? ' point' : ' points')])); }
    else { title = G.tie ? 'A tie!' : won ? 'You win!' : k == 'duel' ? 'They win' : k == 'team' ? 'The other team wins' : 'You lose this one'; text = k == 'duel' && !g.lasting ? h.score + ' to ' + G.players[1].score : k == 'team' ? G.pts[0] + ' to ' + G.pts[1] : ''; }
    const l = level, id = key(g), was = stars(g, l), best = ok && s > was; if (best) my.mg = { ...my.mg, [id]: [0, 1, 2].map(i => i == l ? s : stars(g, i)) }; my.games++; my.credits += got; const xp = moved && got ? ok ? 50 : 25 : 0; stop(); save(); Ranks.add('game', xp); if (ok && xp && l == 2) Monument.trophy(1);
    panel(title, p => { if (foe || k == 'solo') p.append(el('p', '★'.repeat(s) + '☆'.repeat(3 - s), 'bgstars')); if (text) p.append(el('p', text)); for (const [a, b] of rows) item(p, a, b); item(p, got ? '+' + got + ' credits' : 'No credits this time', (moved ? '' : 'You have to play along to earn some. ') + 'You now have ' + my.credits.toLocaleString('en-US') + '.' + (best ? ' A new best' + (k == 'solo' ? '' : ' on ' + NAMES[l].toLowerCase()) + '!' : '')); }, [['Play again', () => card(g), 'go'], ['Other games', () => Games.open()]]); Games.choosing = true;
  }
  /* Puts the Arena back the way it was */
  function stop() { if (!G) return; G = null; X.set(null); X.draw(0, last); clear(); if (!foe) Arms.frame(9, last); $('mg').hidden = $('bgp').hidden = $('mgsay').hidden = $('mgcue').hidden = $('bgban').hidden = true; document.body.classList.remove('foe', 'bigg'); sun.intensity = DAY.light; cam.near = .1; cam.updateProjectionMatrix(); view = 'play'; $('side').hidden = $('acts').hidden = false; hop.on = hop.up = false; Colosseum.stage('temple'); jump(0, 3); pos.a = Math.PI; eyeBehind(); say({ big: null }); shade(); acts(); }
  $('mgquit').addEventListener('click', () => { if (G) stop(); });

  /* ---------- Thumbs, mouse and keys ---------- */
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
  addEventListener('keydown', e => { if (!G) return; const k = e.key.toLowerCase(); if (/^arrow/.test(k) || k == ' ') e.preventDefault(); if (e.repeat) return; down[k] = 1; if (k == ' ' || k == 'enter' || k == 'e' && !foe) held.a1 = true; if (k == 'shift' || k == 'q' || k == 'e' && foe) held.b1 = true; if (k == 'escape') stop(); }); addEventListener('keyup', e => delete down[e.key.toLowerCase()]); addEventListener('blur', () => { for (const k in down) delete down[k]; });
  $('bgcam').onclick = () => { X.behind = !X.behind; if (!foe) near = X.behind; $('bgcam').textContent = X.behind ? 'Far' : 'Near'; };
  /* a1 and b1 remember a quick tap until the next step, so it is never missed on a slow phone */
  function input() {
    const x = (down.d || down.arrowright ? 1 : 0) - (down.a || down.arrowleft ? 1 : 0) + st.x, z = (down.s || down.arrowdown ? 1 : 0) - (down.w || down.arrowup ? 1 : 0) + st.y, c = Math.cos(X.yaw), s = Math.sin(X.yaw), I = G.input; I.x = x * c + z * s; I.z = z * c - x * s; I.a = !!(down[' '] || down.enter || held.a || held.a1 || !foe && (down.e || mouse.a)); I.b = !!(down.shift || held.b || held.b1 || foe && down.e || !foe && (down.q || mouse.b)); held.a1 = held.b1 = false; moved = moved || !!(I.x || I.z || I.a || I.b || tap || cut);
    if (foe) { I.tap = tap; I.drag = cut ? { x: cut.x, y: cut.y } : null; I.jumped = jumped; } else { I.aim = null; const p = G.human; if (mouse.on) { const q = X.point(mouse.x, mouse.y); if (q && Math.hypot(q.x - p.x, q.z - p.z) > .2) I.aim = Math.atan2(q.x - p.x, q.z - p.z); } }
  }
  return { load, card, get on() { return !!G; }, get G() { return G; }, get game() { return game; }, frame, jump() {}, look() {}, playing: () => false, /* for testing */ start, stop, set(o) { if ('level' in o) level = o.level; if ('role' in o) role = o.role; } };
})();
