/* The question mark. Ethan's rule: nothing on the screen explains how to play. No keys on buttons, no words next to the ×, no lines about what to do. All of that is behind the ? (key H), and it shows only what belongs to what you are doing right now.
     Help.set(view, () => ({ t, k, p }))   what a view shows: t the title, k rows of [key or finger, what it does], p lines of text. The views are those of `view`, and 'menu' for a menu (js/menus.js sets it by itself)
     Help.cut(id, 'Hold full¦Sail home to unload.')   gives the short part for the screen and keeps the rest for the ?. Goals, hints and messages go through it by themselves, so a text only needs the ¦
     Help.on                               true while it is open. Games that you play alone stand still then */
const Help = (() => {
  const btn = $('ask'), box = $('help'), about = {}, more = {}, TOP = ['game', 'yard', 'fish', 'dive', 'pet', 'rush'];
  function cut(id, s) { const [a, ...b] = String(s ?? '').split('¦'); more[id] = { a: a.trim(), b: b.join(' ').trim(), t: performance.now() }; return more[id].a; }
  /* The long version of what is on the screen now */
  const long = id => { const q = more[id]; if (!q || !q.a && !q.b) return ''; return (q.a ? q.a.replace(/[.:]$/, '') + (/[!?]$/.test(q.a) ? ' ' : '. ') : '') + q.b; };
  const row = (key, finger, text) => (thumbs ? finger : key) ? [thumbs ? finger : key, text] : null, up = id => !$(id).hidden && $(id).getClientRects().length > 0;
  function play() {
    if (far) return { t: 'The map', k: [row('Drag', 'Drag', 'Turn the map'), row('Scroll', 'Two fingers', 'Zoom'), aboard && row('Click', 'Tap', 'Sail to that spot'), row('M', 'Back', 'Close the map')], p: [] };
    const ride = Pet.riding, wild = ride && Pet.wild, k = [
      wild ? row('A D', 'Left thumb', 'Lean against its kicks, and steer') : row('W A S D', 'Left thumb', aboard ? 'Steer your ship' : ride ? 'Ride' : 'Walk'), !aboard && !ride && row('Shift', 'Run', 'Run'), !aboard && row('Space', 'Jump', 'Jump'), row('Drag', 'Right thumb', 'Look around'), !wild && row('Click', 'Tap', aboard ? 'Sail to that spot' : 'Go to that spot'), row('Scroll', 'Two fingers', 'Zoom'),
      up('act1') && row('E', '', $('act1').textContent), up('bfish') && row('F', $('bfish').textContent, 'Next weapon. By the water also your fishing rod'), aboard && Fishing.out && row('Space', '', 'Cast'), up('beat') && row('G', 'Eat', 'Eat something'), up('bpow') && row('R', 'Attack', 'Special attack: ' + Power.NAME[me]), Armory.armed() && row('Q', 'Weapon', 'Change weapon'), up('bmap') && row('M', 'Map', 'Open the map'), up('bchat') && row('T', 'Chat', 'Talk to the others') ];
    return { t: aboard ? 'On your ship' : ride ? 'On your pet' : 'On foot', k, p: [Race.tip(), !Race.on && Moves.on && Moves.tip(), !Race.on && Surprise.tip(), !Race.on && !Moves.on && Spring.tip(), up('goal') && ['Your goal', long('goal')], more.hint?.b && ['Right here', long('hint')], more.toast?.b && performance.now() - more.toast.t < 60000 && ['Just now', long('toast')]] };
  }
  about.play = play; about.ride = () => ({ t: 'On the way', k: [row('E', 'Skip', 'Skip the ride')], p: [] }); about.rush = () => ({ t: 'Hex Rush', k: [row('Click', 'Tap', 'Take a gem. Faster is worth more')], p: ['Leave the spiked mines alone. They cost 10 points.'] });
  const KEYS = () => thumbs ? [['Tap', 'Choose']] : [['W A S D', 'Move'], ['E', 'Choose'], ['Esc', 'Close']];
  const show = () => view == 'panel' && $('panel').classList.contains('show');
  function now() {
    if (Menus.on) { const q = about.menu?.() || {}; return { t: q.t || 'Menu', k: KEYS(), p: q.p || [] }; }
    if (show()) return { t: $('panel').querySelector('h2')?.textContent || 'For sale', k: [row('◀ ▶', '‹ ›', 'See the next one'), shipOnShow() && row('Drag', 'Drag', 'Turn it around'), row('Esc', '×', 'Close')], p: [] };
    const q = (about[view] || play)(); return { ...q, k: [...q.k, TOP.includes(view) && row('Esc', '×', 'Leave')] };
  }
  let on = false;
  function open() {
    const q = now(); box.textContent = ''; const c = el('div', '', 'hcard'), x = el('button', '×', 'round'); x.setAttribute('aria-label', 'Close'); x.onclick = close0; c.append(el('h2', q.t), x); c.setAttribute('role', 'dialog'); c.setAttribute('aria-label', 'Help: ' + q.t);
    const ul = el('ul'); for (const r of q.k) if (r) { const li = el('li'), b = el('span'); for (const w of r[0].length > 1 && r[0].split(' ').every(w => w.length == 1) ? r[0].split(' ') : [r[0]]) b.append(el('kbd', w)); li.append(b, el('span', r[1])); ul.append(li); } if (ul.children.length) c.append(ul);
    for (const p of q.p) if (p && p !== '') { const [h, t] = Array.isArray(p) ? p : ['', p]; if (!t) continue; const e = el('p'); if (h) e.append(el('b', h)); e.append(t); c.append(e); }
    box.append(c); box.hidden = false; on = true; ls.set('tr-help', '1'); for (const k in keys) delete keys[k]; x.focus({ preventScroll: true });
  }
  function close0() { on = false; box.hidden = true; box.textContent = ''; for (const k in keys) delete keys[k]; }
  btn.onclick = () => on ? close0() : open(); box.addEventListener('pointerdown', e => { e.stopPropagation(); if (e.target === box) { e.preventDefault(); close0(); } });
  /* While it is open no key reaches the game. This file comes before js/menus.js, so it hears the keys first */
  addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key.toLowerCase(), h = k == 'h' || k == '?';
    if (on) { if (k == 'tab') { e.preventDefault(); } e.stopImmediatePropagation(); if (!e.repeat && (h || ['escape', 'e', 'enter', ' '].includes(k))) { e.preventDefault(); close0(); } return; }
    if (h && !e.repeat && my && view != 'start' && !/^(INPUT|TEXTAREA)$/.test(e.target.tagName)) { e.preventDefault(); e.stopImmediatePropagation(); open(); }
  }, true);
  /* Where the button is: beside the × when there is one, else beside the little map. A menu has its own */
  function place() {
    const top = TOP.includes(view) || show(), hide = !my || view == 'start' || !!Menus.on || !top && !['play', 'ride'].includes(view) || $('side').classList.contains('open'); if (btn.hidden !== hide) btn.hidden = hide;
    const c = 'round' + (top ? ' top' : far ? ' far' : '') + (my && my.q < 4 && !ls.get('tr-help') ? ' glow' : ''); if (btn.className !== c) btn.className = c; if (on && hide && !Menus.on) close0();
  }
  addEventListener('load', () => setInterval(place, 150));
  return { set(v, f) { about[v] = f; }, cut, open, close: close0, now, get on() { return on; } };
})();
