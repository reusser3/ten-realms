/* The sixty training games: ten for close range and ten for far range at every level of the training yard. They work with every weapon, and what you learn goes to the skill of the weapon you hold.
   The games are in js/yard/close.js and js/yard/far.js, the scene they play in is js/yard/yard.js. This file has the menu, what is written over a game, stars and rewards, and the master trial.
   Every game is the same for everybody. Saved as my.tg: the best stars of all sixty, one digit each, in the order of LIST: level 1 close up, level 1 far away, level 2 close up and so on. */
const Ways = (() => {
  const LIST = [1, 2, 3].flatMap(lv => ['C', 'F'].flatMap(s => Yard.LIST.filter(g => g.lv == lv && g.side == s))), N = LIST.length, cl = (v, a, b) => Math.max(a, Math.min(b, v)), pad = $('yg'), SIDE = { C: 'Close up', F: 'Far away' };
  const POINTS = [20, 30, 45], XP = [8, 15, 22], TWO = .65, starsOf = q => q >= .88 ? 3 : q >= TWO ? 2 : q >= .35 ? 1 : 0, star = i => +(my.tg[i] || 0), tried = () => [...my.tg].filter(c => +c).length;
  const read = o => ({ tg: String(typeof o?.tg == 'string' ? o.tg : '').replace(/[^0-3]/g, '0').slice(0, N).padEnd(N, '0') });
  let tab = 0, G = null, mode = '', busy = false, acc = 0, tags = [], stick = null; const HIDE = ['side', 'acts', 'goal', 'hud', 'hearts', 'call', 'brun', 'bjump', 'beat', 'boss', 'arms'];

  /* ---------- Starting and stopping ---------- */
  const HOW = { move: [['W A S D: Walk', 'Space: Strike'], ['Drag: Walk', 'Round button: Strike']], swipe: [['Arrow keys: Pick the way', 'Drag: The same with the mouse'], ['Swipe: Pick the way']], sides: [['◀ ▶: Left and right'], ['Tap: The left or the right half of the screen']], hold: [['Space: Hold and let go', 'Mouse: The same'], ['Hold: Anywhere on the screen, then let go']], tap: [['Click: Pick the spot'], ['Tap: Pick the spot']], drag: [['Drag: Pull, then let go'], ['Drag: Pull, then let go']], track: [['Mouse: Move', 'Arrow keys: Move'], ['Drag: Move']], orbit: [['Drag: Walk around', 'Click: Shoot'], ['Drag: Walk around', 'Tap: Shoot']] };
  /* Start number i of the list. trial: { n, L } when it belongs to the master trial. now: without the card that explains it */
  async function go(i, trial, now) {
    const q = LIST[i], w = Arms.now(q.side == 'F'), k = Training.kindOf(w); if (busy || G || !Armory.inYard() || Training.yardLevel() < q.lv) return; if (view == 'panel') close(); busy = true; const room = roomNow, r = baseOf(pos.x);
    try { await Yard.use(r, Math.min(3, Training.yardLevel()), me, Folk.pack(my.look), w); } catch (e) { busy = false; return toast('The training game did not load. Check the connection and try again.'); }
    busy = false; if (roomNow !== room || view != 'play') return; Armory.pick(q.side == 'F'); G = { i, q, k, trial }; view = 'yard'; target.on = false; hide(); pad.hidden = false; $('yghit').textContent = q.side == 'F' ? 'Shoot' : 'Strike'; Arms.stage = Yard.scene(); Yard.size(innerWidth, innerHeight); Yard.start(q); intro(); if (now) play();
  }
  function hide() { for (const e of HIDE) $(e).hidden = true; $('labels').style.visibility = 'hidden'; }
  function intro() {
    const { q, trial } = G; mode = 'intro'; Yard.live = false; const c = $('ygcard'); c.replaceChildren(el('small', trial ? 'Master trial, game ' + (trial.n + 1) + ' of 3. You need two stars' : 'Level ' + q.lv + ', ' + SIDE[q.side].toLowerCase()), el('h2', q.n), el('p', q.d)); const b = el('button', 'Play', 'go'); b.id = 'ygplay'; b.onclick = play; c.append(b); c.hidden = false; $('ygquit').hidden = false;
  }
  Help.set('yard', () => ({ t: G.q.n, k: (HOW[G.q.ctl]?.[+thumbs] || []).map(r => r.split(': ')), p: [G.q.d, ['How', G.q.how + '.'], G.trial && 'You need two stars in each of the three games.'] }));
  function play() { if (!G || mode != 'intro') return; mode = 'play'; $('ygcard').hidden = true; Yard.clear(); Yard.live = true; acc = 0; }
  function stop() { if (!G) return; G = null; mode = ''; stick = null; Yard.live = false; Yard.stop(); Arms.stage = null; pad.hidden = true; $('labels').style.visibility = ''; $('hud').hidden = $('side').hidden = $('acts').hidden = false; if (view == 'yard') view = 'play'; shade(); acts(); Armory.bar(true); }
  function done() {
    const { i, q, k, trial } = G, part = Yard.F.result; stop(); if (trial) return judge(trial, part);
    const s = starsOf(part), was = star(i), line = el('p', '', 'stars'); if (s > was) my.tg = my.tg.slice(0, i) + s + my.tg.slice(i + 1); line.append(el('b', '★'.repeat(s)), '★'.repeat(3 - s)); line.setAttribute('aria-label', s + ' of 3 stars');
    Training.reward(k, Math.round(POINTS[q.lv - 1] * part) + Math.max(0, s - was) * 5, part >= .35 ? XP[q.lv - 1] : 4, s > 2 ? 'Perfect training!' : s ? 'Well done!' : 'Good try!', () => go(i, null, true), line, s); if (s) Daily.did('drill'); acts();
  }

  /* ---------- The master trial: one game of every level, others for every skill ---------- */
  const trialOf = k => { const far = +/[TSBM]/.test(k), j = Training.IDS.indexOf(k); return [0, 1, 2].map(l => l * 20 + far * 10 + (j * 3 + l * 4) % 10); };
  const trial = k => go(trialOf(k)[0], { n: 0, k });
  function judge(t, part) {
    if (part < TWO) { const name = LIST[trialOf(t.k)[t.n]].n; panel('Not yet', p => { p.append(el('p', name + ': ' + Math.round(part * 100) + ' of 100 points. You need 65 for two stars.'));  }, [['Again', () => { close(); trial(t.k); }, 'go']]); return acts(); }
    if (t.n > 1) return Training.master(t.k); go(trialOf(t.k)[t.n + 1], { n: t.n + 1, k: t.k });
  }

  /* ---------- What is written over a game ---------- */
  function text(e, t) { if (e.textContent != t) e.textContent = t; }
  function overlay() {
    const F = Yard.F, W = innerWidth, H = innerHeight, on = mode == 'play', L = on ? [...F.tags.map(t => ({ ...t, up: 0, o: 1 })), ...F.pops.map(p => ({ ...p, up: calm ? 0 : p.t * 34, o: Math.min(1, 2.4 - p.t * 2.4) }))] : [], q = G.q;
    while (tags.length < L.length) { const e = el('span', '', 'gtag'); $('ygtags').append(e); tags.push(e); }
    tags.forEach((e, i) => { const t = L[i]; if (!t) { if (!e.hidden) e.hidden = true; return; } const [x, y, z] = Yard.see(t.x, t.y, t.z); e.hidden = z > 1 || !t.text; text(e, String(t.text)); const c = 'gtag ' + t.k; if (e.className != c) e.className = c; const w = e.offsetWidth / 2 + 6, px = cl((x + 1) / 2 * W, w, W - w), py = cl((1 - y) / 2 * H - t.up, 74, H - 14); e.style.transform = `translate(${px}px,${py}px) translate(-50%,-50%)`; e.style.opacity = t.o; });
    $('ygtop').hidden = !on; $('yghit').hidden = !on || q.ctl != 'move' || !!q.quiet; $('ygscope').hidden = !on || !F.scope; $('ygstick').hidden = !(on && stick && q.ctl == 'move'); if (!on) return;
    text($('ygsay'), F.say == q.how ? '' : String(F.say)); const hp = q.hearts ? F.hearts + '/' + F.max : ''; if ($('yghp').dataset.v != hp) { $('yghp').dataset.v = hp; if (hp) $('yghp').replaceChildren('♥'.repeat(Math.max(0, F.hearts)), el('s', '♥'.repeat(Math.max(0, F.max - Math.max(0, F.hearts))))); else $('yghp').textContent = ''; $('yghp').setAttribute('aria-label', hp && F.hearts + ' of ' + F.max + ' hearts'); } text($('ygtime'), q.len ? Math.max(0, Math.ceil(q.len - F.t)) + ' s' : '');
    if (F.scope) { /* the spyglass, and the small circle that shows who to look for */ const at = (x, y) => [(x + 1) / 2 * W, (1 - y) / 2 * H], R0 = W < 560 ? 84 : 114, [ax, ay] = at(...F.scope), [hx, hy, hz, hr] = F.hole, [bx, by] = at(...Yard.see(hx, hy, hz)), r = Math.abs(at(...Yard.see(hx, hy + hr, hz))[1] - by), hole = (x, y, r) => `radial-gradient(circle at ${x}px ${y}px,#0000 ${r}px,#000 ${r + 1}px)`, [bg, ...C] = $('ygscope').children; bg.style.webkitMaskImage = bg.style.maskImage = hole(ax, ay, R0) + ',' + hole(bx, by, r); [[ax, ay, R0], [bx, by, r]].forEach(([x, y, r], i) => { const c = C[i].style; c.width = c.height = 2 * r + 'px'; c.transform = `translate(${x - r}px,${y - r}px)`; }); }
    if (stick) { const s = $('ygstick'), I = Yard.I; s.style.left = stick.x + 'px'; s.style.top = stick.y + 'px'; s.firstChild.style.transform = `translate(${I.mx * 30}px,${I.mz * 30}px)`; }
  }
  function frame(dt) {
    if (!roomNow || pos.x < 500) return stop(); if (view == 'play') { /* a message of the game was closed */ view = 'yard'; hide(); } Yard.size(innerWidth, innerHeight); const run = mode == 'play' && view == 'yard' && !Help.on; Yard.live = run;
    if (run) { acc += Math.min(.1, dt); while (acc >= 1 / 60 && !Yard.F.over) { acc -= 1 / 60; Yard.step(); } } Yard.draw(dt); overlay(); if (run && Yard.F.over) done();
  }

  /* ---------- Fingers and keys. The games read theirs in js/yard/yard.js ---------- */
  const SOUND = { tap: ['tap'], hit: ['pick', .8], good: ['xp', .55], bad: ['hurt', .6] };
  Yard.sound = k => k == 'shot' ? Sound.weapon(Arms.now(true)) : SOUND[k] && Sound.play(...SOUND[k]); Yard.hit = () => Daily.did('aims'); Yard.listen(pad);
  pad.addEventListener('pointerdown', e => { if (!e.target.closest('button')) stick = { x: e.clientX, y: e.clientY }; }); for (const n of ['pointerup', 'pointercancel']) pad.addEventListener(n, () => stick = null);
  $('yghit').addEventListener('pointerdown', e => { e.preventDefault(); if (Yard.live) Yard.press(); }); for (const n of ['pointerup', 'pointercancel', 'pointerleave']) $('yghit').addEventListener(n, () => Yard.release()); $('ygquit').onclick = stop;
  addEventListener('keydown', e => { if (mode == 'intro' && view == 'yard' && !e.repeat && [' ', 'e', 'E', 'Enter'].includes(e.key)) { e.preventDefault(); play(); } });

  /* ---------- Choosing ---------- */
  function open(at0) {
    const far = Armory.far, w = Arms.now(far), k = Training.kindOf(w), y = Training.yardLevel(), s = Training.skill(k), SK = Training.SK, trick = Training.TRICKS[me]; tab = cl(at0 ?? tab, 0, 2);
    panel('Training: ' + SK[k][0].toLowerCase(), p => {
      Training.meter(p, k); p.append(el('p', Training.gives(k))); chips(p, 'Games', [0, 1, 2].map(i => 'Level ' + (i + 1) + (y > i ? '' : ' (closed)')), i => i == tab, i => open(i)); chips(p, 'Weapon', [0, 1].map(f => SIDE['CF'[f]] + ': ' + Arms.now(!!f).name), i => i == +far, i => { Armory.pick(!!i); open(); });
      if (y <= tab) p.append(el('p', 'These games open with a training yard of level ' + (tab + 1) + '.'));
      for (let j = 0; j < 10; j++) { const i = tab * 20 + (far ? 10 : 0) + j, q = LIST[i], ok = y > tab; item(p, q.n, q.d, ok ? 'Start' : '', () => go(i), false, 1); tag(p, i, { id: q.id, ok, stars: star(i) }); }
      p.append(el('h3', 'The master trial')); const ready = y > 2 && (s[0] >= 5 || s[2]); item(p, 'Master trial', s[2] ? 'You passed it. ' + trick[0] + ': ' + trick[1] + '.' : 'Three games in a row, two stars in each. It unlocks ' + trick[0] + ': ' + trick[1] + '.', ready ? 'Start' : '', () => trial(k), false, 1); tag(p, 'trial', { trial: true, need: y < 3 ? 'Training yard level 3' : 'Skill level 5' });
      p.append(el('h3', 'All your skills')); Training.IDS.forEach((q, i) => { item(p, SK[q][0], 'Level ' + my.sk[i][0] + (my.sk[i][2] ? ', mastered' : '') + '.'); tag(p, 'sk' + q, { skill: true }); }); p.append(el('p', 'You have stars in ' + tried() + ' of ' + N + ' games. Every kind of weapon has its own skill. Skills help against critters. At the Arena and against other players everyone is equal.'));
    }, [], ['training', { k, tab, tried: tried(), all: N }]);
  }
  return { read, open, go, frame, stop, play, tried, trialOf, LIST, get on() { return !!G; }, get mode() { return mode; } };
})();
