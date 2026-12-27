/* Three new looks for every white menu of the game. The menus are the real ones: ../look_pictures/menus.js opens each of them in the game and saves
   what it says, with a picture for every row (../pack_menus.py puts them in data/). `dress` turns such a menu into one of the looks; white-menus.css does the rest.
   In the game all these menus are made by panel() and item() in js/ui.js, so one look there changes them all. */
const Whites = (() => {
  const $ = i => document.getElementById(i), KEYS = Shop.KEYS, R10 = Shop.REALMS, TH = Displays.TH;
  const GROUPS = [
    ['Buildings', [['building', 'Training yard'], ['build', 'Build'], ['hall', 'Realm House'], ['upgrade', 'Upgrade'], ['pethouse', 'Pet house']]],
    ['Your character', [['character', 'Looks'], ['closet', 'Closet'], ['weapons', 'Weapons'], ['food', 'Food'], ['things', 'Your things'], ['rank', 'Rank'], ['monument', 'Monument']]],
    ['Ship and fishing', [['ship', 'Ship'], ['port', 'Port'], ['rods', 'Rods'], ['fishwall', 'Fish wall'], ['caught', 'Caught a fish']]],
    ['Shops', [['fish', 'Fish market'], ['butcher', 'Butcher'], ['bakery', 'Bakery'], ['garden', 'Garden'], ['decor', 'Decor shop']]],
    ['Training', [['training', 'Ways to train'], ['stop', 'Stop?']]],
    ['Pet', [['pet', 'Your pet'], ['feed', 'Food bowl']]],
    ['Mini games', [['games', 'All games'], ['game', 'Before a game'], ['result', 'After a game']]],
    ['Family and trading', [['family', 'Family'], ['quests', 'Quests'], ['trade', 'Lantern market'], ['offer', 'New offer'], ['chat', 'Chat']]],
    ['Settings', [['sound', 'Sound'], ['controls', 'Controls'], ['elsewhere', 'Open somewhere else']]]
  ];
  const LOOK = [['Realm banner', 'Cloth in the color of your realm on a golden rod. It matches the menu and the ribbon you already picked.'], ['Storybook', 'An open book with a big picture on the left page and the choices on the right. On a phone it is one page.'], ['Showroom', 'No box. The game goes dark and everything floats as big picture tiles. It matches the price card you picked.']];
  /* a picture for the menus where no row has one */
  const ART = { building: 'b-yard', upgrade: 'b-market', rank: 'rank', monument: 'B-c', sound: 'i-emote', controls: 'B-c', elsewhere: 'i-family', stop: 'w', chat: 'i-chat', offer: 'i-credits', character: 'B-c', closet: 'B-c', ship: 'B-s', hall: 'b-hall', pet: 'p-pet', result: 'i-credits', training: 'b-yard', weapons: 'w' };
  const GOOD = ['spore dust', 'marble', 'silk', 'amber', 'spices', 'furs', 'sea glass', 'obsidian', 'cloud wool', 'pearls'], NUMS = new RegExp('([\\d,]+) (timber|stone|iron|crystal|scales?|credits?|wheat|food|' + GOOD.join('|') + ')\\b', 'gi');
  let A = { g: 0, m: 'building', s: 1, dev: innerWidth < 700 ? 'phone' : 'computer', realm: 'china', keep: {} };
  try { const o = JSON.parse(localStorage.getItem('white-menus') || '{}'); if (GROUPS[o.g]?.[1].some(q => q[0] == o.m)) { A.g = o.g; A.m = o.m; } if ([0, 1, 2, 3].includes(o.s)) A.s = o.s; if (KEYS.includes(o.realm)) A.realm = o.realm; if (o.keep && typeof o.keep == 'object') for (const i in GROUPS) if ([1, 2, 3].includes(o.keep[i])) A.keep[i] = o.keep[i]; } catch (e) { }
  const save = () => { try { localStorage.setItem('white-menus', JSON.stringify(A)); } catch (e) { } };
  let I = null, D = {}, inited = false, live = false, wrong = false; const ri = () => KEYS.indexOf(A.realm), el = (t, c, x) => { const e = document.createElement(t); if (c) e.className = c; if (x != null) e.textContent = x; return e; };
  const get = u => fetch(u).then(r => { if (!r.ok) throw Error(u); return r.json(); }), colors = Looks.colors;

  /* ---------- Pictures ---------- */
  const icon = n => { n = n.toLowerCase(); const g = GOOD.indexOf(n); return I[g >= 0 ? 'good-' + KEYS[g] : { scale: 'scales', credit: 'credits', wheat: 'food' }[n] || n]; };
  function data(k) {
    const P = D[A.realm].pics; if (P[k]) return P[k]; if (k == 'rank') return I['rank-stone']; if (k == 'w') return I['weapon-' + A.realm]; if (I[k]) return I[k];
    if (k[0] == 'r') return I['family-' + k.slice(2)]; if (k[0] == 'i') return I[k.slice(2)] || I[k.slice(2) + '-' + A.realm]; if (k[0] == 'g') return icon(k.slice(2)) || P['x-bread']; if (k == 'b-mon') return I['rank-gold']; return null;
  }
  const img = (b, c) => { const e = new Image(); e.alt = ''; if (c) e.className = c; if (b) e.src = 'data:image/webp;base64,' + b; return e; };

  /* ---------- From the menu of the game to the new look ---------- */
  function chips(t) { const c = el('div', 'cost'); for (const m of t.matchAll(NUMS)) { const s = el('span'); s.title = m[2]; s.append(img(icon(m[2])), m[1]); c.append(s); } return c; }
  const PRICE = /^(.*?) for ([\d,]+)$/, price = (b, m) => b.replaceChildren(m[1] + ' ', img(I.credits), m[2]);
  function row(it) {
    const d = it.querySelector(':scope>div'), p = d?.querySelector('p'), bt = el('div', 'bt'), k = it.dataset.pic, r = el('div', it.className); let lock = '';
    if (p) { let t = p.textContent; t = t.replace(/(?:For sale|Can be welded|Opens) from (rank \d+|level \d+ of the \w+)\.( You are rank \d+\.)?/i, (_, a) => { lock = a[0].toUpperCase() + a.slice(1); return ''; }); const m = t.match(/(Costs|Repairs cost) ([^.]*)\./); if (m && chips(m[2]).children.length) { p.textContent = t.replace(m[0], '').trim(); p.after(chips(m[2])); } else p.textContent = t.trim(); if (!p.textContent) p.remove(); }
    if (k && data(k)) { const s = el('span', 'pc'); s.append(img(data(k))); const b = it.querySelector('.badge'); if (b) s.append(img(I['rank-' + b.src.match(/(\w+)\.png/)[1]], 'rb')); r.append(s); } else r.classList.add('np');
    if (d) { d.className = 'tx'; r.append(d); } for (const b of [...it.children]) if (b.matches('button,.stepper')) bt.append(b);
    for (const b of bt.querySelectorAll('button')) { const m = b.textContent.match(PRICE); if (lock && b.disabled) { b.className = 'lk'; b.replaceChildren(img(I.lock), lock); lock = ''; } else if (m) price(b, m); }
    if (lock) { const s = el('span', 'lk'); s.append(img(I.lock), lock); bt.append(s); } if (bt.children.length) { if (bt.children.length > 1) bt.classList.add('two'); r.append(bt); } return r;
  }
  function dress(id, s) {
    const [title, html, side] = D[A.realm].menus[id], old = new DOMParser().parseFromString(html, 'text/html').body; /* our own words out of the game, nothing a player typed */ for (const b of old.querySelectorAll('.rankhead .badge')) b.replaceWith(img(I['rank-stone'], 'badge'));
    for (const e of old.querySelectorAll('[id]')) e.removeAttribute('id');
    const W = el('div', `wm w${s}${side ? ' side' : ''} m-${id}`); if (!s) { const b = el('div', 'box'); for (const e of old.querySelectorAll('.item .badge')) e.replaceWith(img(I['rank-' + e.src.match(/(\w+)\.png/)[1]], 'badge')); b.append(...old.childNodes); if (side) W.append(hero(id)); W.append(b); return W; }
    old.querySelector('h2')?.remove(); const F = old.querySelector('.foot'), ft = el('footer'), x = el('button', 'x', '×'); x.setAttribute('aria-label', 'Close'); x.dataset.x = 1;
    if (F) { for (const b of [...F.children]) if (b.textContent != 'Close') { const m = b.textContent.match(PRICE); if (m) price(b, m); ft.append(b); } F.remove(); }
    const rows = [...old.querySelectorAll('.item')]; for (const it of rows) { const bar = it.nextElementSibling, r = row(it); it.replaceWith(r); if (bar?.classList.contains('xpbar')) { r.querySelector('.tx').append(bar); bar.firstChild.style.width = Math.min(100, parseFloat(bar.firstChild.style.width)) + '%'; } }
    for (const h of old.querySelectorAll('div:not([class])')) if (h.querySelector(':scope>.item')) h.replaceWith(...h.childNodes);
    const sc = el('div', 'sc'), H = el('h2', '', title), B = el('div', 'bd'), all = [...old.childNodes].filter(n => n.nodeType == 1); let list = null; const out = []; for (const n of all) { if (n.classList.contains('item') && !n.classList.contains('wide')) { if (!list) out.push(list = el('div', 'rows')); list.append(n); } else { list = null; out.push(n); } }
    for (const l of out) if (l.className == 'rows') l.classList.add(l.children.length == 1 ? 'one' : l.children.length % 2 ? 'odd' : 'even');
    if (s == 2) { /* left page: the title, a big picture and what comes before the first row. Right page: the rest */
      const L = el('div', 'pg l'), R = el('div', 'pg r'), a = hero(id); let i = 0; const early = n => !n.classList.contains('rows') && !n.classList.contains('pick') && n.tagName != 'H3' && !n.classList.contains('xplist') && !n.classList.contains('opts'); while (i < out.length && early(out[i])) i++; if (i == out.length) i = Math.min(1, i); L.append(H, a, ...out.slice(0, i)); R.append(...out.slice(i)); if (!R.children.length || ft.children.length) R.append(ft); sc.append(L, R); B.append(sc, x);
    } else { sc.append(...out); B.append(H, sc, ft, x); if (side || ['stop', 'elsewhere', 'chat', 'rank', 'monument', 'result'].includes(id) && s == 3) W.append(hero(id)); if (!ft.children.length) ft.remove(); }
    W.append(B); return W;
  }
  function hero(id) { const h = el('div', 'hro'), first = D[A.realm].menus[id][1].match(/data-pic="([^"]+)"/); h.append(img(data(ART[id] || first?.[1] || 'i-map') || I.map)); return h; }

  /* ---------- The page ---------- */
  const SIZE = { computer: [1280, 720], phone: [390, 760] }, scene = (dev, s) => { const m = el('div', `mk ${dev == 'phone' ? 'ph' : 'pc'} wmk`), [w, h] = SIZE[dev]; m.style.cssText = `width:${w}px;height:${h}px;background-image:url("data/look-${A.realm}-day${dev == 'phone' ? '-phone' : ''}.webp");${colors(ri())}`; if (I && D[A.realm]) m.append(dress(A.m, s)); else m.append(el('div', 'lwait', wrong ? 'The menus did not load. Reload the page to try again.' : 'Opening the menus')); return m; };
  function size() { const w = $('wstage').clientWidth - 2 * parseFloat(getComputedStyle($('wstage')).paddingLeft), [W, H] = SIZE[A.dev], h = Math.max(A.dev == 'phone' ? 520 : 200, innerHeight * (A.dev == 'phone' ? .82 : .7)), k = Math.min(w / W, h / H, 1.05); $('wbox').style.cssText = `width:${W * k}px;height:${H * k}px`; if ($('wbox').firstChild) $('wbox').firstChild.style.transform = `scale(${k})`; for (const b of document.querySelectorAll('#wlist .wp')) { const k2 = b.clientWidth / 390; b.style.height = 760 * k2 + 'px'; if (b.firstChild) b.firstChild.style.transform = `scale(${k2})`; } }
  const seg = (k, L, l) => `<div class="seg" role="group" aria-label="${l}">${L.map(([v, n]) => `<button data-set="${k}" data-v="${v}" aria-pressed="${A[k] == v}">${n}</button>`).join('')}</div>`;
  function tools() {
    const G = GROUPS[A.g], k = A.keep[A.g]; $('wgroups').innerHTML = GROUPS.map(([n, L], i) => `<button data-g="${i}" aria-pressed="${i == A.g}" class="${A.keep[i] ? 'ok' : ''}">${i + 1}. ${n}${A.keep[i] ? '<small>' + LOOK[A.keep[i] - 1][0] + '</small>' : `<small>${L.length} menus</small>`}</button>`).join('');
    $('wtools').innerHTML = `<div class="wms" role="group" aria-label="Menu">${G[1].map(([m, n]) => `<button data-m="${m}" aria-pressed="${m == A.m}">${n}</button>`).join('')}</div>${seg('s', [[0, 'Now'], ...LOOK.map((l, i) => [i + 1, l[0]])], 'Look')}<div class="row">${seg('dev', [['computer', 'Computer'], ['phone', 'Phone']], 'Screen')}<select id="wrealm" aria-label="Realm">${KEYS.map((q, i) => `<option value="${q}">${R10[i].n}</option>`).join('')}</select></div><div class="row wk">${A.s ? `<button id="wkeep" aria-pressed="${k == A.s}">${k == A.s ? 'Kept' : 'Keep ' + LOOK[A.s - 1][0]} for ${G[0]}</button><button id="wall">Keep it for all menus</button>` : ''}<button id="wnext">Next: ${GROUPS[(A.g + 1) % GROUPS.length][0]}</button></div>`; $('wrealm').value = A.realm;
    const n = Object.keys(A.keep).length; $('wsend').hidden = !n; $('wcnt').textContent = `${n} of ${GROUPS.length} groups kept`; $('wcopy').textContent = 'Copy what I kept'; $('wout').hidden = true;
  }
  function paint() { $('wbox').replaceChildren(scene(A.dev, A.s)); size(); }
  function list() { $('wname').textContent = GROUPS[A.g][1].find(q => q[0] == A.m)[1]; const L = $('wlist'); L.replaceChildren(...LOOK.map(([n, t], i) => { const c = el('div', 'wc' + (A.keep[A.g] == i + 1 ? ' on' : '')), p = el('div', 'wp'), b = el('button', 'kp', A.keep[A.g] == i + 1 ? 'Kept' : 'Keep for ' + GROUPS[A.g][0]); b.dataset.k = i + 1; b.setAttribute('aria-pressed', A.keep[A.g] == i + 1); p.append(scene('phone', i + 1)); p.inert = true; const d = el('div', 'wt'); d.append(el('h3', '', n), el('p', '', t)); c.append(p, d, b); return c; })); size(); }
  function load() { const k = A.realm; if (D[k] && I) return; wrong = false; Promise.all([I || get('data/look-icons.json'), D[k] || get(`data/menu-${k}.json`)]).then(([i, d]) => { I = i; D[k] = d; if (A.realm == k) all(); }, () => { wrong = true; all(); }); }
  const all = () => { tools(); paint(); list(); };
  function set(o) { Object.assign(A, o); save(); all(); load(); }
  function keep(s, g = A.g) { if (A.keep[g] == s) delete A.keep[g]; else A.keep[g] = s; save(); tools(); list(); }
  const text = () => 'White menus, what I keep:\n' + GROUPS.map(([n], i) => `- ${n}: ${A.keep[i] ? LOOK[A.keep[i] - 1][0] : 'nothing yet'}`).join('\n');
  function init() {
    inited = true; all(); load();
    $('wgroups').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { const g = +b.dataset.g; set({ g, m: GROUPS[g][1][0][0] }); $('wgroups').children[g].focus({ preventScroll: true }); } });
    $('wtools').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const d = b.dataset; let f = ''; if (d.set) { set({ [d.set]: d.set == 's' ? +d.v : d.v }); f = `[data-set=${d.set}][data-v="${d.v}"]`; } else if (d.m) { set({ m: d.m }); f = `[data-m=${d.m}]`; } else if (b.id == 'wkeep') { keep(A.s); f = '#wkeep'; } else if (b.id == 'wall') { for (const i in GROUPS) A.keep[i] = A.s; save(); tools(); list(); f = '#wall'; } else if (b.id == 'wnext') { const g = (A.g + 1) % GROUPS.length; set({ g, m: GROUPS[g][1][0][0] }); f = '#wnext'; } if (f) $('wtools').querySelector(f)?.focus({ preventScroll: true }); });
    $('wtools').addEventListener('change', e => { if (e.target.id == 'wrealm') { set({ realm: e.target.value }); $('wrealm').focus({ preventScroll: true }); } });
    /* the sample itself: choices can be tapped, × opens it again */
    $('wbox').addEventListener('submit', e => e.preventDefault()); $('wbox').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.x) return paint(); if (b.closest('.opts') && b.hasAttribute('aria-pressed')) for (const q of b.closest('.opts').querySelectorAll('[aria-pressed]')) q.setAttribute('aria-pressed', q == b); });
    $('wlist').addEventListener('click', e => { const b = e.target.closest('.kp'); if (b) { const s = +b.dataset.k; keep(s); $('wlist').querySelector(`[data-k="${s}"]`).focus({ preventScroll: true }); } });
    $('wcopy').onclick = async () => { const t = text(); try { await navigator.clipboard.writeText(t); $('wcopy').textContent = 'Copied'; } catch (e) { $('wout').hidden = false; $('wout').value = t; $('wout').select(); } }; new ResizeObserver(() => { if (live) size(); }).observe($('wstage'));
  }
  return { open() { live = true; if (!inited) init(); size(); const t = $('tw'); t.parentNode.scrollLeft = t.offsetLeft - t.parentNode.clientWidth / 2 + t.offsetWidth / 2; }, close() { live = false; }, set, keep, text, GROUPS, get state() { return A; }, get ready() { return !!(I && D[A.realm]); } };
})();
