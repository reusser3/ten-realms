/* The list of mini games, and the panel to choose one at the stage of the Arena. Made for a long list: you can search it and pick a kind.
   Every mini game has its own file in this folder and puts itself on the list:
     Games.add({ id: 'hexrush', n: 'Hex Rush', kind: 'all', d: 'One short line about it.', stage: 'comb', open: () => lobby() });
   `kind` is one of KINDS. `stage` is the shape the stage takes: a name from SHAPES in js/island/arena.js, or a function of its own. */
const Games = (() => {
  const KINDS = { all: 'Everyone', npc: 'Against henchmen', team: 'Teams', duel: 'Duels', one: 'One against all', solo: 'Alone' }, list = [];
  let kind = '', text = '';
  function add(g) { if (!KINDS[g.kind] || list.some(q => q.id == g.id)) throw Error('Mini game: ' + g.id); list.push(g); }
  const start = g => { Games.choosing = true; Colosseum.stage(g.stage || 'temple'); g.open(); };
  /* With one game there is nothing to choose */
  function open() { BigGames.load().then(() => { if (Games.choosing && !inLobby && $('panel').dataset.t == 'Choose a mini game') choose(); }).catch(() => toast('Some mini games did not load. Open the list again to retry.')); if (list.length == 1) return start(list[0]); text = ''; choose(); }
  function choose() {
    Games.choosing = true;
    panel('Choose a mini game', p => {
      const box = el('div', '', 'row'), find = el('input'), kinds = Object.keys(KINDS).filter(k => list.some(g => g.kind == k)), rows = el('div');
      find.placeholder = 'Search ' + list.length + ' mini games'; find.setAttribute('aria-label', 'Search mini games'); find.autocomplete = 'off'; find.value = text; box.append(find); p.append(box);
      if (kinds.length > 1) chips(p, 'Kind', ['All ' + list.length, ...kinds.map(k => KINDS[k])], i => (kinds[i - 1] || '') == kind, i => { kind = kinds[i - 1] || ''; choose(); });
      const fill = () => { const w = text.trim().toLowerCase(), hit = list.filter(g => (!kind || g.kind == kind) && (g.n + ' ' + g.d).toLowerCase().includes(w)).sort((a, b) => waiting(b.id).length - waiting(a.id).length || a.n.localeCompare(b.n)); rows.textContent = ''; for (const g of hit) item(rows, g.n, KINDS[g.kind] + '. ' + g.d + (g.best?.() ? ' ' + g.best() + '.' : '') + (waiting(g.id).length ? ' Waiting there now: ' + waiting(g.id).map(p => nameOf(p.presence.r)).join(', ') + '.' : ''), 'Play', () => start(g), false, 1); if (!hit.length) rows.append(el('p', 'No mini game matches that.')); };
      find.oninput = () => { text = find.value; fill(); }; fill(); p.append(rows);
    }, [], 'games');
  }
  /* Esc is the way out of every mini game and every training: it presses the button to leave that is on the screen. No other key may do that */
  const OUT = ['mgquit', 'rquit', 'dstop', 'pstop', 'fstop', 'fcstop']; if (!thumbs) for (const id of OUT.slice(0, 2)) $(id).textContent = 'Leave (Esc)';
  addEventListener('keydown', e => { if (e.key != 'Escape' || e.repeat || !my) return; const b = OUT.map($).find(b => b.getClientRects().length); if (b) { e.preventDefault(); b.click(); } else if (view == 'panel' && (Games.choosing || inLobby)) { e.preventDefault(); close(); } else if (view == 'play' && Training.on) Training.open(); /* asks if you want to stop */ });
  /* Somebody waits at a game: a small message for everyone else, once every three minutes for each player */
  const told = {}; function hear(p) { const id = p.presence.lobby, r = p.presence.r, g = typeof id == 'string' && list.find(g => g.id == id), t = Date.now(); if (!g) { if (id && BigGames.load && !told.load) { told.load = 1; BigGames.load().catch(() => { told.load = 0; }); } return; } if (view != 'play' || inLobby || t - (told[r] || 0) < 180000) return; told[r] = t; toast(nameOf(r) + ' waits at the Arena to play ' + g.n + '.'); }
  return { add, play: start, open, hear, list, KINDS, choosing: false, /* the game that is being played on the stage right now */ live: () => BigGames.on ? BigGames : FoeGames.on ? FoeGames : Beacon.on ? Beacon : null, button: () => list.length == 1 ? 'Play ' + list[0].n : 'Choose a mini game' };
})();
