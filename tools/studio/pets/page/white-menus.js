/* The tab "White menus": every menu of the game in the Showroom look (showroom.js), on a mock game screen, next to how it was.
   ../look_pictures/menus.js opens each menu in the real game and saves what it says, ../pack_menus.py puts that in data/.
   In the game all these menus are made by panel() and item() in js/ui.js. */
const Whites = (() => {
  const $ = i => document.getElementById(i), KEYS = Shop.KEYS, R10 = Shop.REALMS, SIZE = { computer: [1280, 720], phone: [390, 760] };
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
  const ALL = GROUPS.flatMap(([, L], g) => L.map(([m, n]) => ({ m, n, g }))), nameOf = m => ALL.find(q => q.m == m);
  const LIVE = ['character', 'closet', 'game', 'result', 'chat']; /* menus with your own character in it */
  let A = { m: 'building', s: 1, dev: innerWidth < 700 ? 'phone' : 'computer', realm: 'china', say: {} };
  try { const o = JSON.parse(localStorage.getItem('showroom-menus') || '{}'); if (nameOf(o.m)) A.m = o.m; if (KEYS.includes(o.realm)) A.realm = o.realm; if (o.say && typeof o.say == 'object') for (const { m } of ALL) if (o.say[m] && typeof o.say[m] == 'object') A.say[m] = { ok: !!o.say[m].ok, t: String(o.say[m].t || '').slice(0, 400) }; } catch (e) { }
  const save = () => { try { localStorage.setItem('showroom-menus', JSON.stringify(A)); } catch (e) { } };
  let I = null, E = null, D = {}, P = {}, shots = null, inited = false, live = false, wrong = false, sc = 1; const get = u => fetch(u).then(r => { if (!r.ok) throw Error(u); return r.json(); }), ready = () => !!(I && E && D[A.realm]);

  /* How it was: the menu exactly as the game has it */
  function before(id) { const [, html, side] = D[A.realm].menus[id], b = new DOMParser().parseFromString(html, 'text/html').body, W0 = document.createElement('div'), box = document.createElement('div'); for (const e of b.querySelectorAll('.badge')) { const i = new Image(); i.alt = ''; i.className = 'badge'; i.src = 'data:image/webp;base64,' + I['rank-' + e.getAttribute('src').match(/(\w+)\.png/)[1]]; e.replaceWith(i); } W0.className = 'wm w0' + (side ? ' side' : ''); box.className = 'box'; box.append(...b.childNodes); W0.append(box); return W0; }
  function paint(fresh) {
    const [W, H] = SIZE[A.dev], m = document.createElement('div'); m.className = `mk ${A.dev == 'phone' ? 'ph' : 'pc'} wmk`; m.style.cssText = `width:${W}px;height:${H}px;background-image:url("data/look-${A.realm}-day${A.dev == 'phone' ? '-phone' : ''}.webp")`;
    if (LIVE.includes(A.m) && A.s && ready() && !Turntable.kit) Turntable.people().then(() => paint(1), () => { wrong = true; }); const wait = !ready() || LIVE.includes(A.m) && A.s && !Turntable.kit;
    if (wait) { const w = document.createElement('div'); w.className = 'lwait'; w.textContent = wrong ? 'The menus did not load. Reload the page to try again.' : 'Opening the menus'; m.append(w); } else if (!A.s) m.append(before(A.m)); else { const e = Showroom.render(A.m, { D: D[A.realm], I, E, ph: A.dev == 'phone', realm: A.realm, places: P[A.realm] }); if (fresh) e.classList.add('new'); m.append(e); }
    $('wbox').replaceChildren(m); size(); if (A.s && !wait) Turntable.show(m.firstChild, W, H, sc, A.realm);
  }
  function size() { const w = $('wstage').clientWidth - 2 * parseFloat(getComputedStyle($('wstage')).paddingLeft), [W, H] = SIZE[A.dev], h = Math.max(A.dev == 'phone' ? 560 : 200, innerHeight * (A.dev == 'phone' ? .86 : .74)); sc = Math.min(w / W, h / H, 1.1); $('wbox').style.cssText = `width:${W * sc}px;height:${H * sc}px`; if ($('wbox').firstChild) $('wbox').firstChild.style.transform = `scale(${sc})`; Turntable.size(sc); }
  const seg = (k, L, l) => `<div class="seg" role="group" aria-label="${l}">${L.map(([v, n]) => `<button data-set="${k}" data-v="${v}" aria-pressed="${A[k] == v}">${n}</button>`).join('')}</div>`;
  function tools() {
    const q = nameOf(A.m), i = ALL.indexOf(q), say = A.say[A.m]; $('wgroups').innerHTML = GROUPS.map(([n, L], g) => `<button data-g="${g}" aria-pressed="${g == q.g}">${n}<small>${L.filter(([m]) => A.say[m]?.ok).length || ''}${L.some(([m]) => A.say[m]?.ok) ? ' of ' : ''}${L.length} ${L.some(([m]) => A.say[m]?.ok) ? 'good' : 'menus'}</small></button>`).join('');
    $('wtools').innerHTML = `<div class="wms" role="group" aria-label="Menu">${GROUPS[q.g][1].map(([m, n]) => `<button data-m="${m}" aria-pressed="${m == A.m}">${A.say[m]?.ok ? '✓ ' : ''}${n}</button>`).join('')}</div><div class="row wk"><button id="wprev">Previous</button><button id="wgood" aria-pressed="${!!say?.ok}">${say?.ok ? 'Good' : 'This one is good'}</button><button id="wnext">Next: ${ALL[(i + 1) % ALL.length].n}</button></div><div class="row">${seg('s', [[0, 'Before'], [1, 'Showroom']], 'Look')}${seg('dev', [['computer', 'Computer'], ['phone', 'Phone']], 'Screen')}<select id="wrealm" aria-label="Realm">${KEYS.map((k, j) => `<option value="${k}">${R10[j].n}</option>`).join('')}</select></div><label class="wnote">What should change in ${q.n}?<input id="wsay" maxlength="400" placeholder="Leave it empty if nothing"></label>`; $('wrealm').value = A.realm; $('wsay').value = say?.t || ''; count();
  }
  function count() { const L = ALL.filter(q => A.say[q.m]?.ok || A.say[q.m]?.t); $('wsend').hidden = !L.length; $('wcnt').textContent = `${ALL.filter(q => A.say[q.m]?.ok).length} good, ${ALL.filter(q => A.say[q.m]?.t).length} to change`; $('wcopy').textContent = 'Copy my notes'; $('wout').hidden = true; }
  const text = () => { const ok = ALL.filter(q => A.say[q.m]?.ok && !A.say[q.m].t), ch = ALL.filter(q => A.say[q.m]?.t); return 'White menus in Showroom:\n' + (ok.length ? 'Good: ' + ok.map(q => q.n).join(', ') + '\n' : '') + (ch.length ? 'Change:\n' + ch.map(q => `- ${q.n}: ${A.say[q.m].t}`).join('\n') : ''); };
  function list() { if (!shots) return; $('wlist').innerHTML = GROUPS.map(([n, L]) => `<h3>${n}</h3><div class="wg">${L.map(([m, t]) => `<button data-m="${m}"><img alt="" loading="lazy" src="data:image/webp;base64,${shots[m]}"><span>${t}</span></button>`).join('')}</div>`).join(''); }
  function load() { const k = A.realm; if (D[k] && P[k] && I && E) return; wrong = false; Promise.all([I || get('data/look-icons.json'), E || get('data/menu-all.json'), D[k] || get(`data/menu-${k}.json`)]).then(([i, e, d]) => { I = i; E = e; D[k] = d; if (A.realm == k) paint(1); return P[k] || get(`data/place-${k}.json`); }).then(p => { if (P[k]) return; P[k] = p; if (A.realm == k) paint(); }).catch(() => { if (!ready()) { wrong = true; paint(); } }); }
  function set(o) { Object.assign(A, o); save(); tools(); paint(1); load(); }
  function init() {
    inited = true; tools(); paint(); load(); get('data/menu-shots.json').then(d => { shots = d; list(); }).catch(() => { }); const step = d => set({ m: ALL[(ALL.indexOf(nameOf(A.m)) + d + ALL.length) % ALL.length].m }), back = f => $('wtools').querySelector(f)?.focus({ preventScroll: true }), up = () => $('wstage').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
    $('wgroups').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { const g = +b.dataset.g; set({ m: GROUPS[g][1][0][0] }); $('wgroups').children[g].focus({ preventScroll: true }); } });
    $('wtools').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const d = b.dataset; if (d.set) { set({ [d.set]: d.set == 's' ? +d.v : d.v }); back(`[data-set=${d.set}][data-v="${d.v}"]`); } else if (d.m) { set({ m: d.m }); back(`[data-m=${d.m}]`); } else if (b.id == 'wgood') { const q = A.say[A.m] = A.say[A.m] || { ok: false, t: '' }; q.ok = !q.ok; save(); tools(); back('#wgood'); } else { step(b.id == 'wnext' ? 1 : -1); back('#' + b.id); } });
    $('wtools').addEventListener('change', e => { if (e.target.id == 'wrealm') { set({ realm: e.target.value }); $('wrealm').focus({ preventScroll: true }); } }); $('wtools').addEventListener('input', e => { if (e.target.id == 'wsay') { const q = A.say[A.m] = A.say[A.m] || { ok: false, t: '' }; q.t = e.target.value.trim(); save(); count(); } });
    /* the sample itself works: choices, tabs and pages can be tapped, × opens it again */
    $('wbox').addEventListener('submit', e => e.preventDefault()); $('wbox').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.x) return paint(1); if (A.s && Showroom.tap(A.m, b)) { const key = ['sel', 'tab', 'page', 'flip', 'add', 'set', 'look'].find(k => k in b.dataset), f = `[data-${key}="${CSS.escape(b.dataset[key])}"]` + ('v' in b.dataset ? `[data-v="${CSS.escape(b.dataset.v)}"]` : ''); paint(); $('wbox').querySelector(f)?.focus({ preventScroll: true }); } });
    $('wlist').addEventListener('click', e => { const b = e.target.closest('button'); if (b) { set({ m: b.dataset.m, s: 1 }); up(); } });
    $('wcopy').onclick = async () => { const t = text(); try { await navigator.clipboard.writeText(t); $('wcopy').textContent = 'Copied'; } catch (e) { $('wout').hidden = false; $('wout').value = t; $('wout').select(); } }; new ResizeObserver(() => { if (live) size(); }).observe($('wstage'));
    const tick = t => { requestAnimationFrame(tick); if (live && A.s && !document.hidden) { const b = $('wbox').getBoundingClientRect(); if (b.bottom > 0 && b.top < innerHeight) Turntable.frame(t); } }; requestAnimationFrame(tick);
  }
  return { open() { live = true; if (!inited) init(); size(); const t = $('tw'); t.parentNode.scrollLeft = t.offsetLeft - t.parentNode.clientWidth / 2 + t.offsetWidth / 2; }, close() { live = false; }, set, text, GROUPS, ALL, get state() { return A; }, get ready() { return ready() && !!P[A.realm]; } };
})();
