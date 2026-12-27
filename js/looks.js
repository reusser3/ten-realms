/* The top bar and the menu, in the looks Ethan picked. A computer has the Realm ribbon and the Realm banner, a phone has Floating treasures and One bag.
   The pictures (assets/looks) are made from the game's own models by tools/studio/pets/look_pictures. The buttons themselves are in index.html and work the same in both looks. */
const Looks = (() => {
  const KEYS = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'];
  /* The cloth and the metal of every realm */
  const CLOTH = ['#7a3fb0', '#b5402a', '#a8261f', '#2f6d33', '#2a5fa8', '#8a2b2a', '#262a3a', '#8f2415', '#2f7fc4', '#127f7c'], METAL = ['#e8b53a', '#e0b040', '#e8b53a', '#e0a63a', '#f0b83a', '#d9b25a', '#e0b040', '#d8823a', '#f7bf45', '#f3c65a'];
  /* The same rule as in css/style.css. A tablet that lies flat gets the bag too, because the banner would hang over Jump. */
  const phone = matchMedia('(max-width:700px),(max-height:620px),(pointer:coarse) and (max-height:900px)');
  const url = n => 'assets/looks/' + n + '.webp', pic = n => { const i = el('img'); i.alt = ''; i.src = url(n); return i; }, big = n => n.toLocaleString('en-US');

  /* ---------- The top bar ---------- */
  let made = '', C = null;
  function cell(n, title, cls) { const s = el('span', '', cls), b = el('b', '', 'n'); s.title = title; s.setAttribute('role', 'img'); s.append(pic(n), b); return { s, b, title }; }
  const put = (c, t, none) => { if (c.b.textContent !== t) { c.b.textContent = t; c.s.setAttribute('aria-label', c.title + ': ' + t); } c.s.classList.toggle('z', !!none); };
  function make() {
    const key = me + (phone.matches ? 'p' : 'c'), h = $('hud'); if (key === made) return; made = key; document.documentElement.style.setProperty('--rc', CLOTH[me]); document.documentElement.style.setProperty('--rm', METAL[me]);
    const cr = cell('credits', 'Credits', 'cr'), res = ['timber', 'stone', 'good-' + KEYS[me], 'crystal', 'iron'].map((n, i) => cell(n, RES[i], 'res')), hold0 = cell('ship-' + KEYS[me], 'In the hold', 'hold'), rk = el('button', '', 'rk'), rb = el('b', '', 'n'), xp = el('u'), xb = el('i', '', 'xp'), ri = pic('rank-wood');
    xb.append(xp); rk.append(ri, rb, xb); rk.onclick = () => $('panel').hidden && view == 'play' && Ranks.open(); h.textContent = ''; let l = null, r = null;
    if (phone.matches) { h.className = 't3'; h.append(rk, cr.s, ...res.map(c => c.s), hold0.s); }
    else { h.className = 't2'; l = el('div', '', 'wg l'); r = el('div', '', 'wg r'); l.append(cr.s, res[0].s, res[1].s); r.append(...res.slice(2).map(c => c.s)); h.append(l, rk, r, hold0.s); }
    C = { cr, res, hold: hold0, rk, rb, xp, ri, l, r }; for (const [i, n] of [['bmap', 'map'], ['bship', 'ship-' + KEYS[me]], ['bfood', 'food'], ['bfam', 'family-' + KEYS[me]], ['bchat', 'chat'], ['bemo', 'emote-' + KEYS[me]], ['bweap', 'weapon-' + KEYS[me]], ['breset', 'reset'], ['bbag', 'bag']]) $(i).firstChild.src = url(n);
  }
  function hud() {
    if (!my || me < 0) return; make(); const all = my.q > 5 || !Quest.on, n = held(), xp = my.xp / Ranks.need(my.rk) * 100;
    /* The bar comes up with the first thing a new player gets */
    $('hud').classList.toggle('empty', !all && !n && !my.res.some(v => v > 0)); put(C.cr, big(my.credits)); C.res.forEach((c, i) => put(c, big(my.res[i] || 0), !my.res[i])); C.hold.s.hidden = !n; if (n) put(C.hold, n + (phone.matches ? '/' : ' of ') + hold());
    const p = 'rank-' + Ranks.badge(my.rk)[1]; if (!C.ri.src.endsWith(url(p))) C.ri.src = url(p); C.rb.textContent = (phone.matches ? '' : 'Rank ') + my.rk; C.rk.setAttribute('aria-label', 'Rank ' + my.rk + ', ' + Math.round(xp) + ' percent of the way to the next one'); C.xp.style.width = xp + '%'; if (C.l) { C.l.style.setProperty('--q', Math.min(100, xp * 2) + '%'); C.r.style.setProperty('--q', Math.max(0, xp * 2 - 100) + '%'); }
  }

  /* ---------- One bag: tap it and the buttons fan out ---------- */
  const side = $('side'), bag = $('bbag'), menu = $('menu'), name = (id, t) => { const b = $(id).lastChild; if (b.textContent !== t) b.textContent = t; }; let open = false, n0 = 0, told = false;
  const shown = () => [...menu.children].filter(b => b.offsetWidth > 0);
  /* The first three close to the bag, the rest around them. On a low screen they stand in rows instead. */
  function spread() {
    const L = shown(), low = innerHeight < 480; n0 = L.length; L.forEach((b, i) => { let x, y; if (low) { x = -78 * (1 + i % 4); y = 78 * Math.floor(i / 4); } else { const inner = i < 3, k = inner ? i : i - 3, n = inner ? Math.min(3, n0) : n0 - 3, a = Math.PI * (.5 + .5 * (n > 1 ? k / (n - 1) : .5)), r = inner ? 100 : 198; x = Math.cos(a) * r; y = Math.sin(a) * r; } b.style.setProperty('--x', Math.round(x) + 'px'); b.style.setProperty('--y', Math.round(y) + 'px'); });
  }
  function set(v) { open = v; if (v) { spread(); ls.set('tr-bag', '1'); } side.classList.toggle('open', v); bag.setAttribute('aria-expanded', v); frame(); }
  bag.onclick = () => far ? $('bmap').click() : set(!open);
  menu.addEventListener('click', () => { if (open) set(false); });
  addEventListener('pointerdown', e => { if (open && !side.contains(e.target)) set(false); }, true); addEventListener('keydown', e => { if (open && e.key == 'Escape') set(false); });
  phone.addEventListener('change', () => { set(false); hud(); });
  function frame() {
    if (!my) return; name('bbag', far ? 'Back' : open ? 'Close' : 'Menu'); const n = open ? '' : $('bchat').dataset.n || ''; if (bag.dataset.n !== n) bag.dataset.n = n; if (open && (side.hidden || far)) set(false); else if (open && shown().length !== n0) spread();
    if (!told && phone.matches && view == 'play' && !far && !$('bmap').classList.contains('off') && !ls.get('tr-bag')) { told = true; toast('Tap the bag under the little map. Your map, ship, food, chat and more are in it.'); }
  }
  return { hud, frame, name, phone, pic, KEYS, CLOTH, METAL };
})();
