/* Three looks each for the menu, the top bar, the clothes in the market, the ships in the port and the sale card, and three square ones for the mini map (square-map.js). The rooms, clothes and ships are the ones of the game:
   shop-kit.js holds the game code (packed by ../pack_shop.py) and displays.js builds the new displays in it. The pictures come from ../look_pictures. */
const Looks = (() => {
  const $ = i => document.getElementById(i), KEYS = Shop.KEYS, R10 = Shop.REALMS, TH = Displays.TH, RARE = Displays.RARE;
  const MENU = [['map', 'Map'], ['ship', 'Ship'], ['food', 'Food'], ['family', 'Family'], ['chat', 'Chat'], ['emote', 'Emote'], ['weapon', 'Weapon'], ['reset', 'Reset']];
  const GOOD = ['Spore dust', 'Marble', 'Silk', 'Amber', 'Spices', 'Furs', 'Sea glass', 'Obsidian', 'Cloud wool', 'Pearls'], TIER = ['Common', 'Rare', 'Epic', 'Legendary'];
  const PRICE = { fit: [100, 250, 600, 1500], ship: [300, 800, 2000, 5000] }, RANK = { fit: [10, 20, 30, 40], ship: [12, 25, 35, 50] };
  const SHOPS = ['market', 'port'], shop = () => SHOPS.includes(A.place), base = () => A.place == 'port' ? 4 : 0, style = () => A[A.place == 'port' ? 'ship' : 'fit'];
  const PARTS = {
    menu: ['Menu', [['Game pieces', 'Round wooden pieces with a small 3D picture of your own ship, weapon and family. Nothing extra to tap.'], ['Realm banner', 'A cloth banner in the color of your realm. Picture and word side by side, so it is the easiest one to read.'], ['One bag', 'Only a bag on the screen. Tap it and everything fans out. Most room for the game, but one tap more every time.']]],
    bar: ['Top bar', [['Treasure shelf', 'Your rank badge fills up like a ring, credits get a gold plate, and your goods stand on a wooden shelf.'], ['Realm ribbon', 'One ribbon in the color of your realm. The badge hangs in the middle, and the gold edge at the bottom is your XP.'], ['Floating treasures', 'No boxes at all. Big pictures and bold numbers right on the game. What you don’t have yet is faded.']]],
    map: ['Mini map', [['From above', 'Your real island, photographed in the game from straight above: every house, tree, road and hill.'], ['Little houses', 'Also photographed in the game, but leaning a bit, so you see the fronts of the houses and the tall trees.'], ['Signs', 'A clean drawing with a sign for every building: a crown for the Realm House, a shirt for the market, a fish for the fish market.']]],
    fit: ['Clothes in the market', [['Collector’s cases', 'Every costume stands in a lit glass case built in the style of the realm, like a figure in a collection.'], ['Live show', 'Real villagers with their own faces wear the costumes on a small stage. They turn around and wave.'], ['Hall of heroes', 'Your own character wears them, so you see how it looks on you. The rarer it is, the higher it stands.']]],
    ship: ['Ships in the port', [['Ships in bottles', 'Each ship floats in a big glass bottle on a carved sideboard.'], ['Floating harbor', 'The ships float in a long basin: water, lava, clouds or an aquarium, whatever fits the realm.'], ['Harbor steps', 'The counter becomes a staircase. The best ship stands at the top on its own cradle.']]],
    card: ['Price card', [['Price board', 'A wooden board with a rarity ribbon. A lock shows how far away you are, instead of a faded Buy button.'], ['Realm shelf', 'All four in one row with pictures, so you can jump straight to the one you want.'], ['Showroom', 'No card at all. A big name, arrows on both sides and one price button. You see the most of the costume or ship.']]]
  };
  /* What Ethan picked on 27 December 2026 */
  const PICK = { computer: { menu: 2, bar: 2, map: 2, fit: 1, ship: 2, card: 3 }, phone: { menu: 3, bar: 3, map: 2, fit: 1, ship: 2, card: 3 } };
  let A = { menu: 2, bar: 2, map: 1, sea: 0, fit: 1, ship: 1, card: 1, realm: 'china', place: 'island', dev: innerWidth < 700 ? 'phone' : 'computer', sky: 'day', rich: 0, gal: 1, keep: {} };
  try { const o = JSON.parse(localStorage.getItem('realm-looks') || '{}'); for (const k in A) if (typeof o[k] == typeof A[k] && k != 'dev') A[k] = o[k]; } catch (e) { }
  Object.assign(A, PICK[A.dev]); if (!KEYS.includes(A.realm)) A.realm = 'china'; for (const k in PARTS) if (!(A[k] in [0, ...PARTS[k][1]])) A[k] = 1; A.sea = +!!A.sea; if (![1, 2, 3].includes(A.gal)) A.gal = 1; if (!A.keep) A.keep = {}; A.place = 'island'; /* always start outside, where the menu, the bar and the mini map are */ if (A.sky != 'night') A.sky = 'day';
  const save = () => { try { localStorage.setItem('realm-looks', JSON.stringify(A)); } catch (e) { } };
  let I = {}, thumbs = {}, live = false, inited = false, open3 = true, sel = -1, bought = new Set(), W = 1280, H = 720, sc = 1;
  const ri = () => KEYS.indexOf(A.realm), pic = k => I[k] ? `<img alt="" src="data:image/webp;base64,${I[k]}">` : '<img alt="">', icon = k => pic(['ship', 'family', 'emote', 'weapon', 'good'].includes(k) ? k + '-' + A.realm : k), num = n => n.toLocaleString('en-US');
  const you = () => A.rich ? { rk: 50, cr: 20000, xp: 62, res: [84, 61, 23, 12, 37] } : { rk: 5, cr: 256, xp: 40, res: [14, 4, 2, 0, 0] };
  const badge = rk => 'rank-' + (rk >= 50 ? 'levi' : rk >= 40 ? 'gold' : rk >= 30 ? 'silver' : rk >= 20 ? 'bronze' : rk >= 10 ? 'stone' : 'wood');

  /* ---------- The menu and the top bar ---------- */
  function menu(s, all = true) {
    const L = all ? MENU : MENU.slice(0, 4); if (!s) return `<div class="m0">${L.map(([k, n]) => `<button>${n}</button>`).join('')}</div>`;
    if (s == 1) return `<div class="m1">${L.map(([k, n]) => `<button class="${k == 'reset' ? 'sm' : ''}"><span class="d"></span>${icon(k)}<b>${n}</b></button>`).join('')}</div>`;
    if (s == 2) return `<div class="m2">${L.map(([k, n]) => `<button>${icon(k)}${n}</button>`).join('')}</div>`;
    const at = i => { const [n, r, k] = i < 3 ? [3, 100, i] : [5, 198, i - 3], a = Math.PI * (.5 * k / (n - 1) + .5); return `--x:${Math.round(Math.cos(a) * r)}px;--y:${Math.round(Math.sin(a) * r)}px`; };
    return `<div class="m3 ${open3 ? 'open' : ''}"><div class="o">${MENU.map(([k, n], i) => `<button style="${at(i)}" ${open3 ? '' : 'tabindex="-1"'}>${icon(k)}<b>${n}</b></button>`).join('')}</div><button data-bag aria-expanded="${open3}">${pic('bag')}<b>${open3 ? 'Close' : 'Menu'}</b></button></div>`;
  }
  function bar(s, solo) {
    const y = you(), N = ['Timber', 'Stone', GOOD[ri()], 'Crystal', 'Iron'], K = ['timber', 'stone', 'good', 'crystal', 'iron'], z = n => n ? '' : 'z', so = solo ? ' solo' : '';
    if (!s) return `<div class="t0">${solo ? '' : `<span><b>Rank</b>${y.rk}<i style="width:${y.xp}%"></i></span>`}<span class="crd"><b>Credits</b>${num(y.cr)}</span>${solo ? '' : N.map((n, i) => `<span><b>${n}</b>${y.res[i]}</span>`).join('')}</div>`;
    const cell = i => `<span class="${z(y.res[i])}" title="${N[i]}">${icon(K[i])}<b class="n">${y.res[i]}</b></span>`, cr = `<span class="crd" title="Credits">${pic('credits')}<b class="n">${num(y.cr)}</b></span>`;
    if (s == 1) return `<div class="t1${so}"><div class="ring" style="--p:${y.xp}">${pic(badge(y.rk))}<b class="n">${y.rk}</b></div>${cr}${solo ? '' : `<div class="sh wood">${[0, 1, 2, 3, 4].map(cell).join('')}</div>`}</div>`;
    if (s == 2) { if (solo) return `<div class="t2 solo"><div class="wg">${cr}</div></div>`; const q = y.xp * 2; return `<div class="t2"><div class="wg l" style="--q:${Math.min(100, q)}%">${cr}${cell(0)}${cell(1)}</div><div class="md">${pic(badge(y.rk))}<b class="n">Rank ${y.rk}</b></div><div class="wg r" style="--q:${Math.max(0, q - 100)}%">${[2, 3, 4].map(cell).join('')}</div></div>`; }
    return `<div class="t3${so}">${solo ? '' : `<span title="Rank">${pic(badge(y.rk))}<b class="n">${y.rk}</b><i class="xp"><u style="width:${y.xp}%"></u></i></span>`}${cr}${solo ? '' : [0, 1, 2, 3, 4].map(cell).join('')}</div>`;
  }
  const mini = (s, st = {}) => `<div class="mm"><canvas data-mm="${s}" ${st.big ? 'data-big="1"' : ''}></canvas></div>`;
  const colors = r => { const t = TH[r]; return `--c:${['#7a3fb0', '#b5402a', '#a8261f', '#2f6d33', '#2a5fa8', '#8a2b2a', '#262a3a', '#8f2415', '#2f7fc4', '#127f7c'][r]};--m:${r == 5 ? '#d9b25a' : t.m}`; };

  /* ---------- The sale card ---------- */
  const info = i => { const kind = i < 4 ? 'fit' : 'ship', t = i % 4, r = ri(), f = (kind == 'fit' ? Shop.Folk.fits(r) : Shop.Ships.list(r))[t + 1], y = you(); return { kind, t, f, p: PRICE[kind][t], rk: RANK[kind][t], lv: kind == 'ship' ? Math.max(1, t) : 1, low: y.rk < RANK[kind][t], got: bought.has(A.realm + i), rare: RARE[t], tier: TIER[t] }; };
  const stats = f => `<div class="st">${Shop.Ships.STATS.map((n, i) => `<span>${n}</span><div role="img" aria-label="${f.stats[i]} of 10">${[...Array(10)].map((_, j) => `<i class="${j < f.stats[i] ? 'y' : ''}"></i>`).join('')}</div>`).join('')}</div>`;
  const lock = q => `<div class="lock">${pic('lock')}<b>Opens at rank ${q.rk}${q.lv > 1 ? ` and port level ${q.lv}` : ''}. You are rank ${you().rk}.</b><div><i style="width:${you().rk / q.rk * 100}%"></i></div></div>`;
  const buy = q => q.got ? `<button class="buy own" disabled>${q.kind == 'fit' ? 'In your closet' : 'At your dock'}</button>` : `<button class="buy" data-buy>Buy ${pic('credits')} ${num(q.p)}</button>`;
  function card(s, i) {
    const q = info(i), y = you(), ship = q.kind == 'ship';
    if (!s) return `<div class="s0"><h2>${ship ? 'Ships' : 'Costumes'} for sale</h2><div class="it"><div><b>${q.f.name}</b><p>${q.tier}. ${q.got ? 'You own this.' : num(q.p) + ' credits.' + (q.low ? ` For sale from rank ${q.rk}. You are rank ${y.rk}.` : '')}</p></div><button class="buy" ${q.low || q.got ? 'disabled' : 'data-buy'}>${q.got ? 'Owned' : 'Buy'}</button></div>${ship ? stats(q.f) : ''}<div class="ft"><button data-go="-1">Previous</button><button data-go="1">Next</button><button data-x>Close</button></div></div>`;
    if (s == 1) return `<div class="s1 wood" style="--r:${q.rare}"><div class="in"><span class="rib">${q.tier}</span><h2>${q.f.name}</h2>${ship ? stats(q.f) : ''}${q.low && !q.got ? lock(q) + `<div class="pr">${pic('credits')}${num(q.p)}</div>` : buy(q)}</div><div class="nav"><button data-go="-1">Previous</button><button data-go="1">Next</button><button data-x>Close</button></div></div>`;
    if (s == 2) { const b = ship ? 4 : 0; return `<div class="s2" style="${colors(ri())}"><button class="x" data-x aria-label="Close">×</button><div class="th">${[0, 1, 2, 3].map(k => { const o = info(b + k); return `<button data-i="${k}" aria-label="${o.f.name}" aria-pressed="${b + k == i}" style="--r:${o.rare}">${thumbs[A.realm] ? `<img alt="" src="data:image/webp;base64,${thumbs[A.realm][b + k]}">` : ''}${o.low && !o.got ? pic('lock').replace('<img', '<img class="lo"') : ''}</button>`; }).join('')}</div><div class="tx" style="--r:${q.rare}"><h2>${q.f.name}</h2><b>${q.tier}</b></div><div class="bx">${ship ? stats(q.f) : ''}${q.low && !q.got ? lock(q) + `<div class="pr">${pic('credits')}${num(q.p)}</div>` : buy(q)}</div></div>`; }
    return `<div class="s3" style="--r:${q.rare}"><button class="x" data-x aria-label="Close">×</button><h2>${q.f.name}</h2><div class="ge" role="img" aria-label="${q.tier}">${[0, 1, 2, 3].map(k => `<i class="${k > q.t ? 'e' : ''}"></i>`).join('')}</div><button class="ar a1" data-go="-1" aria-label="Previous">‹</button><button class="ar a2" data-go="1" aria-label="Next">›</button><div class="dn">${ship ? `<div class="sts">${Shop.Ships.STATS.map((n, k) => `<span><b class="n">${q.f.stats[k]}</b>${n}</span>`).join('')}</div>` : ''}${q.low && !q.got ? `<div class="no">${pic('lock')}Rank ${q.rk} &nbsp;${pic('credits')}${num(q.p)}</div>` : buy(q)}</div></div>`;
  }

  /* ---------- The room in 3D ---------- */
  const T = THREE; let R, scene, cam, cur, job = 0, t0 = 0, last = 0, pan = 0, drag = null, moved = false, eye = null, to = null, view = null, tags = []; const sun = new T.DirectionalLight(Shop.Kit.col('#ffe2b8'), 3), V = new T.Vector3(), files = {};
  const get = (u, on) => files[u] = files[u] || fetch(u).then(async r => { if (!r.ok) throw Error(u); if (!on || !r.body) return r.json(); const rd = r.body.getReader(), L = []; let n = 0; for (; ;) { const { done, value } = await rd.read(); if (done) break; L.push(value); on(n += value.length); } return JSON.parse(await new Blob(L).text()); }).catch(e => { delete files[u]; throw e; });
  function start() {
    R = new T.WebGLRenderer({ antialias: true }); R.outputEncoding = T.sRGBEncoding; R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = .87; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap; scene = new T.Scene(); scene.background = Shop.Kit.col('#2b180d'); cam = new T.PerspectiveCamera(46, 1, .05, 60);
    sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); Object.assign(sun.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: 1, far: 20 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .02; sun.shadow.radius = 3; sun.position.set(-3.6, 7, 4.4); scene.add(sun, new T.HemisphereLight(Shop.Kit.col('#c4ad98'), Shop.Kit.col('#6b4a30'), 1.35));
    const c = R.domElement; c.setAttribute('aria-label', 'The shop in 3D. Drag to look around, tap something to see it up close.');
    c.addEventListener('pointerdown', e => { drag = [e.clientX, pan]; moved = false; }); addEventListener('pointermove', e => { if (!drag) return; const d = e.clientX - drag[0]; if (Math.abs(d) > 6) moved = true; if (sel < 0) pan = Math.max(-1, Math.min(1, drag[1] - d / sc / W * 2)); }); for (const k of ['pointerup', 'pointercancel']) addEventListener(k, () => drag = null);
    c.addEventListener('click', e => { if (moved || !cur) return; const b = c.getBoundingClientRect(), x = (e.clientX - b.left) / sc, y = (e.clientY - b.top) / sc; let m = 110, k = -1; cur.items.forEach((q, i) => { V.set(...q.mid).project(cam); if (V.z > 1) return; const d = Math.hypot((V.x + 1) / 2 * W - x, (1 - V.y) / 2 * H - y); if (d < m) { m = d; k = i; } }); if (k >= 0) pick(k); });
  }
  const phone = () => A.dev == 'phone';
  function goal() {
    if (sel >= 0) { const [a, b, f] = Displays.aim(cur.items[sel]), p = phone(), low = base() ? 55 : 0, dx = !p && A.card < 2 ? W * .14 : 0, dy = p ? [120, 140 + low, 135 + low, 20][A.card] : A.card == 2 ? 100 + low : A.card == 3 ? -10 : 0; return { a, b, f: p ? 52 : f, dx, dy, far: p ? 1.12 : A.card == 2 ? 1.12 : 1 }; }
    const [a, b, f] = Displays.aim(A.place), p = phone(), k = A.place == 'port' ? 1.25 : 1.9; return { a: [a[0] + pan * (p ? .2 : .35), a[1], a[2]], b: [b[0] + pan * (p ? k : .7), b[1], b[2]], f: p ? 66 : f, dx: 0, dy: p ? 40 : 0, far: 1 };
  }
  function look(jump, dt) {
    const g = goal(), a = g.a.map((v, i) => g.b[i] + (v - g.b[i]) * g.far), n = [...a, ...g.b, g.f, g.dx, g.dy], k = jump || !eye ? 1 : 1 - Math.exp(-dt * 5.5); eye = eye ? eye.map((v, i) => v + (n[i] - v) * k) : n;
    cam.position.set(eye[0], eye[1], eye[2]); cam.fov = eye[6]; cam.aspect = W / H; cam.setViewOffset(W, H, eye[7], eye[8], W, H); cam.lookAt(eye[3], eye[4], eye[5]); cam.updateMatrixWorld(); cur.see(cam.position); cur.you.visible = false;
  }
  function draw(t, jump, dt = .016) {
    if (!cur || !shop()) return; cur.tick(t, sel); look(jump, dt); R.render(scene, cam);
    for (const [i, el] of tags) { const q = cur.items[i], up = A[q.kind] ? q.mid[1] - (q.kind == 'fit' ? .47 : .36) : q.mid[1] + (q.kind == 'fit' ? .42 : .34); V.set(q.mid[0], up, q.mid[2]).project(cam); const x = (V.x + 1) / 2 * W, y = (1 - V.y) / 2 * H, on = V.z < 1 && x > -40 && x < W + 40; el.style.visibility = on ? 'visible' : 'hidden'; if (on) el.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%)`; }
  }
  function tick(t) { requestAnimationFrame(tick); if (!live || document.hidden) return; if (!shop()) { if (t - mapT > 60) { mapT = t; maps(); } return; } const dt = Math.min(.05, (t - last) / 1000); last = t; const b = $('lbox').getBoundingClientRect(); if (b.bottom < 0 || b.top > innerHeight) return; draw(calm() ? 1 : t / 1000, false, dt); }
  /* The little maps on the page: the one in the game screen moves, the samples below are drawn once */
  let mapT = 0; const mst = (o = {}) => { const [c, m] = colors(ri()).match(/#\w+/g); return { r: ri(), sea: !!A.sea, night: A.sky == 'night', rich: A.rich, t: calm() ? -2.6 : performance.now() / 1000, still: calm(), c, m, ...o }; }, calm = () => matchMedia('(prefers-reduced-motion:reduce)').matches;
  function maps() { for (const c of $('lbox').querySelectorAll('[data-mm]')) MiniMaps.draw(c, +c.dataset.mm, mst({ zoom: sc }), phone()); }
  function smallMaps() { let i = 0; for (const c of document.querySelectorAll('#llist [data-mm]')) MiniMaps.draw(c, +c.dataset.mm, mst({ t: -2.6, still: true, sea: c.dataset.sea == '1' })); }
  async function room() {
    const J = ++job, k = A.realm, w = x => { const u = document.querySelector('#lbox .lwait u'); if (u) u.style.width = x + '%'; };
    try {
      const S = Shop.store, sp = A.place; if (!S.index) { Object.assign(S, await get('data/shop-shared.json', n => w(8 + n / 66e2 * .2))); await Shop.Folk.load(); await Shop.start(); }
      if (!S['homes/' + k + '-in-market3']) Object.assign(S, await get(`data/shop-${k}.json`, n => w(28 + n / 26e5 * 62))); if (J != job) return; w(94); await new Promise(r => setTimeout(r, 20)); if (J != job) return;
      let n; await new Promise(ok => n = Displays.make(ri(), sp, style(), ok)); if (J != job) { n.drop(); return; } if (cur) { scene.remove(cur.g); cur.drop(); } cur = n; scene.add(cur.g); cur.g.updateMatrixWorld(true); eye = null; paint(); R.compile(scene, cam); draw(1, true);
    } catch (e) { console.error(e); if (J == job) { const u = document.querySelector('#lbox .lwait'); if (u) u.textContent = 'This did not load. Tap Market or Port to try again.'; } }
  }

  /* ---------- Page ---------- */
  function size() { [W, H] = phone() ? [390, 760] : [1280, 720]; const w = $('lstage').clientWidth - 2 * parseFloat(getComputedStyle($('lstage')).paddingLeft), h = Math.max(phone() ? 480 : 300, innerHeight * (phone() ? .8 : .68)); sc = Math.min(w / W, h / H, 1.05); const b = $('lbox'); b.style.width = W * sc + 'px'; b.style.height = H * sc + 'px'; const m = b.querySelector('.mk'); if (m) m.style.transform = `scale(${sc})`; if (R) { R.setPixelRatio(Math.min(2, sc * (devicePixelRatio || 1))); R.setSize(W, H, false); if (cur) draw(performance.now() / 1000, true); } if (!shop()) maps(); for (const e of document.querySelectorAll('.lp .mk')) { const p = e.parentNode, s = +e.dataset.s; e.style.transform = `scale(${s})`; e.style.left = (e.dataset.c ? (p.clientWidth - W0(e) * s) / 2 : p.clientWidth - W0(e) * s) + 'px'; } }
  const W0 = e => +e.dataset.w;
  const photo = () => `data/look-${A.realm}-${A.sky}${phone() ? '-phone' : ''}.webp`;
  function paint() {
    const m = $('lbox').querySelector('.mk'), sh = shop(); m.className = 'mk ' + (phone() ? 'ph' : 'pc') + (sh ? '' : ' isl'); m.style.cssText = `width:${W}px;height:${H}px;transform:scale(${sc});${colors(ri())};${sh ? '' : `background-image:url("${photo()}")`}`; m.replaceChildren(); tags = [];
    const mw = (phone() ? MiniMaps.SMALL : MiniMaps.SIZE)[A.map]; m.style.setProperty('--mw', mw[0] + 'px'); m.style.setProperty('--mh', mw[1] + 'px');
    if (!sh) { m.innerHTML = bar(A.bar) + mini(A.map) + menu(A.menu); maps(true); return; }
    m.append(R.domElement); const d = document.createElement('div'); let h = bar(A.bar, true);
    if (!cur) h += '<div class="lwait">Opening the ' + A.place + '<i><u></u></i></div>'; else if (sel >= 0) h += card(A.card, base() + sel); else h += cur.items.map((q, i) => { const o = info(base() + i); return !A[q.kind] ? '' : `<button class="tag" data-i="${i}" aria-label="${o.f.name}" style="--r:${o.rare}"><span>${o.got ? 'Yours' : o.low ? pic('lock') + 'Rank ' + o.rk : pic('credits') + num(o.p)}</span></button>`; }).join('') + `<div class="lhint">${phone() ? 'Drag to look around. Tap to see it.' : 'Tap a ' + (base() ? 'ship' : 'costume') + ' to see it up close.'}</div>`;
    d.innerHTML = h; m.append(...d.children); tags = [...m.querySelectorAll('.tag')].map(e => [+e.dataset.i, e]); if (cur) draw(performance.now() / 1000, false, 0);
  }
  function pick(i) { sel = i; paint(); }
  const seg = (k, L, l) => `<div class="seg" role="group" aria-label="${l}">${L.map(([v, n]) => `<button data-set="${k}" data-v="${v}">${n}</button>`).join('')}</div>`;
  function tools() {
    const P = { island: ['menu', 'bar', 'map'], market: ['fit', 'card'], port: ['ship', 'card'] }[A.place], sh = shop(), N = { fit: 'Clothes', ship: 'Ships', card: 'Price card', menu: 'Menu', bar: 'Top bar', map: 'Mini map' };
    $('ltools').innerHTML = `<div class="row">${seg('place', [['island', 'Island'], ['market', 'Market'], ['port', 'Port']], 'Place')}${seg('dev', [['computer', 'Computer'], ['phone', 'Phone']], 'Screen')}</div>` + P.map(k => `<div class="pickrow"><b>${N[k]}</b>${seg(k, [[0, 'Now'], ...PARTS[k][1].map((p, i) => [i + 1, p[0]])], N[k])}</div>`).join('') + `<div class="row">${sh ? '' : seg('sea', [[0, 'On foot'], [1, 'At sea']], 'Where you are') + seg('sky', [['day', 'Day'], ['night', 'Night']], 'Time')}${seg('rich', [[0, 'Rank 5'], [1, 'Rank 50']], 'Your rank')}<select id="lrealm" aria-label="Realm">${KEYS.map((k, i) => `<option value="${k}">${R10[i].n}</option>`).join('')}</select></div>`;
    $('lrealm').value = A.realm; for (const b of $('ltools').querySelectorAll('[data-set]')) b.setAttribute('aria-pressed', String(A[b.dataset.set]) == b.dataset.v);
  }
  /* A picture of a shop: 0 the clothes, 1 the ships */
  const shot = (k, s, n) => `<u class="sp" style="background-image:url('data/look-${k}-${s}.webp');background-position:0 ${n * 100}%"></u>`;
  /* Small live samples of the menu, the bar and the card */
  function sample(k, s) {
    if (k == 'menu') return `<span class="lp" style="background-image:url('data/look-${A.realm}-day.webp');background-position:70% 40%"><div class="mk ph" data-w="300" data-s=".72" style="width:300px;height:560px;background:none;${colors(ri())}"><div style="position:absolute;inset:-70px 0 0">${swap(() => menu(s))}</div></div></span>`;
    if (k == 'bar') return `<span class="lp low" style="background-image:url('data/look-${A.realm}-day.webp');background-position:50% 30%"><div class="mk ph" data-w="390" data-s=".86" data-c="1" style="width:390px;height:170px;background:none;${colors(ri())}"><div style="position:absolute;inset:16px 0 0">${bar(s)}</div></div></span>`;
    if (k == 'fit') return `<span class="lp pic">${shot(A.realm, s, 0)}</span>`;
    if (k == 'ship') return `<span class="lp pic">${shot(A.realm, s, 1)}</span>`;
    if (k == 'map') return `<span class="lp mms" style="background-image:url('data/look-${A.realm}-day.webp')"><canvas data-mm="${s}"></canvas><canvas data-mm="${s}" data-sea="1"></canvas></span>`;
    return `<span class="lp pic"><img loading="lazy" alt="" src="data/look-card-${s}.webp"></span>`;
  }
  const picked = (k, s) => { const L = Object.keys(PICK).filter(d => PICK[d][k] == s); return L.length ? `<em class="pk">Your pick${L.length < 2 ? ' for ' + L[0] : ''}</em>` : ''; };
  const swap = f => { const o = open3; open3 = true; const h = f(); open3 = o; return h.replace(/<button/g, '<span class="bt"').replace(/<\/button>/g, '</span>').replace(/class="bt" class="/g, 'class="bt '); };
  function list() {
    /* what still needs a pick comes first */ $('llist').innerHTML = Object.entries(PARTS).sort((a, b) => !!PICK.phone[a[0]] - !!PICK.phone[b[0]]).map(([k, [n, L]]) => `<section id="l-${k}"><h2>${n}</h2><p class="lead">${{ menu: 'These replace the dark buttons on the right.', bar: 'This replaces the white boxes at the top.', map: 'A plain square with a lot inside. Left is on foot, right is at sea. The arrow is you, yellow is your goal, red dots are critters. Tapping it still opens the big map.', fit: 'The market sells only costumes now, so the ship counter is gone and the four costumes get the whole room. The pictures show the realm you chose above.', ship: 'In the real port at your dock, with its own room and the harbor master. All 40 ships you can buy.', card: 'This replaces the white card that opens when you tap a costume or a ship.' }[k]}</p><div class="lk n${L.length}">${L.map((p, i) => `<div class="lc" data-k="${k}" data-s="${i + 1}"><button class="see" aria-label="Show ${p[0]}">${sample(k, i + 1)}</button><div class="lt"><h3>${p[0]}</h3>${picked(k, i + 1)}<p>${p[1]}</p></div>${PICK.phone[k] ? '' : `<button class="kp" data-k="${k}|${i + 1}"></button>`}</div>`).join('')}</div></section>`).join('') + `<section><h2>Every costume and ship</h2><p class="lead">All ten realms in each style. Tap a picture to walk in.</p><div class="seg" id="lgseg" role="group" aria-label="Style">${[1, 2, 3].map(i => `<button data-g="${i}">${Displays.names.market[i]} + ${Displays.names.port[i].toLowerCase()}</button>`).join('')}</div><div id="lgal"></div></section>`; gallery(); marks(); smallMaps();
  }
  function gallery() { $('lgal').innerHTML = KEYS.map((k, i) => `<div><i>${[0, 1].map(n => `<button data-r="${k}" data-p="${SHOPS[n]}" aria-label="${R10[i].n}, ${SHOPS[n]}">${shot(k, A.gal, n)}</button>`).join('')}</i><span>${R10[i].n}</span></div>`).join(''); for (const b of $('lgseg').children) b.setAttribute('aria-pressed', +b.dataset.g == A.gal); }
  const kept = () => Object.keys(PARTS).filter(k => !PICK.phone[k]).flatMap(k => PARTS[k][1].map((_, i) => i + 1).filter(s => A.keep[k + '|' + s]).map(s => [k, s]));
  function marks() { for (const b of document.querySelectorAll('#llist .kp')) { const on = !!A.keep[b.dataset.k]; b.setAttribute('aria-pressed', on); b.textContent = on ? 'Kept' : 'Keep'; } for (const c of document.querySelectorAll('#llist .lc')) c.classList.toggle('on', A[c.dataset.k] == +c.dataset.s); const n = kept().length; $('lsend').hidden = !n; $('lcnt').textContent = n + ' kept'; $('lcopy').textContent = 'Copy what I kept'; $('lout').hidden = true; }
  const text = () => 'Mini map, what I keep:\n' + Object.entries(PARTS).filter(([k]) => !PICK.phone[k]).map(([k, [n, L]]) => { const q = L.filter((_, i) => A.keep[k + '|' + (i + 1)]).map(p => p[0]); return `- ${n}: ${q.length ? q.join(', ') : 'nothing yet'}`; }).join('\n');
  function set(k, v) {
    const was = { ...A }, room0 = () => shop() ? A.realm + A.place + style() : ''; const r0 = room0(); if (k in PARTS || k == 'rich' || k == 'sea') v = +v; A[k] = v; if (k == 'dev') Object.assign(A, PICK[v]);
    if (k == 'menu' || k == 'bar' || k == 'map' || k == 'sea') A.place = 'island'; if (k == 'fit') A.place = 'market'; if (k == 'ship') A.place = 'port'; if (k == 'card' && !shop()) A.place = 'market'; if (k == 'card' && sel < 0) sel = 2; if (k == 'place' || k == 'realm' || k != 'card' && A.place != was.place) sel = -1; if (k == 'menu' || k == 'dev') open3 = true; save(); tools(); marks();
    if (A.realm != was.realm) { thumbs[A.realm] || get(`data/look-${A.realm}.json`).then(d => { thumbs[A.realm] = d; paint(); }).catch(() => { }); list(); size(); }
    const re = room0() != r0; if (shop() && !R) start(); if (re && cur) { scene.remove(cur.g); cur.drop(); cur = null; } if (re) job++; if (k == 'dev' || re) { eye = null; pan = 0; } size(); paint(); if (shop() && !cur && (re || k == 'place')) room();
  }
  const up = () => { $('lstage').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); };
  function init() {
    inited = true; tools(); list(); size(); paint(); const redraw = () => { maps(); smallMaps(); }, begin = () => MiniMaps.load().then(() => { redraw(); document.fonts.load('20px "Lilita One"').then(redraw, () => { }); }, () => setTimeout(begin, 4000)); MiniMaps.onphoto = redraw; begin(); get('data/look-icons.json').then(d => { I = d; list(); size(); paint(); }).catch(() => { }); get(`data/look-${A.realm}.json`).then(d => { thumbs[A.realm] = d; }).catch(() => { });
    $('ltools').addEventListener('click', e => { const b = e.target.closest('[data-set]'); if (b) { const { set: k, v } = b.dataset; set(k, v); $('ltools').querySelector(`[data-set="${k}"][data-v="${v}"]`)?.focus({ preventScroll: true }); } }); $('ltools').addEventListener('change', e => { if (e.target.id == 'lrealm') set('realm', e.target.value); });
    $('lbox').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const d = b.dataset; if ('bag' in d) { open3 = !open3; const m = b.closest('.m3'); m.classList.toggle('open', open3); b.setAttribute('aria-expanded', open3); b.querySelector('b').textContent = open3 ? 'Close' : 'Menu'; } else if (d.i) pick(+d.i); else if (d.go) { pick((sel + +d.go + 4) % 4); } else if ('x' in d) pick(-1); else if ('buy' in d) { bought.add(A.realm + (base() + sel)); paint(); } });
    $('llist').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; const d = b.dataset; if (d.k) { if (A.keep[d.k]) delete A.keep[d.k]; else A.keep[d.k] = 1; save(); marks(); } else if (d.g) { A.gal = +d.g; save(); gallery(); } else if (d.r) { A[d.p == 'port' ? 'ship' : 'fit'] = A.gal; A.place = 'island'; sel = -1; if (cur) { scene.remove(cur.g); cur.drop(); cur = null; job++; } if (A.realm != d.r) set('realm', d.r); set('place', d.p); up(); } else { const c = b.closest('.lc'); if (c) { set(c.dataset.k, c.dataset.s); up(); } } });
    $('lcopy').onclick = async () => { const t = text(); try { await navigator.clipboard.writeText(t); $('lcopy').textContent = 'Copied'; } catch (e) { $('lout').hidden = false; $('lout').value = t; $('lout').select(); } }; new ResizeObserver(() => { if (live) size(); }).observe($('lstage')); requestAnimationFrame(tick); if (shop()) { start(); size(); paint(); room(); }
  }
  return { colors, open() { live = true; if (!inited) init(); size(); marks(); }, close() { live = false; }, text, set, pick, get state() { return A; }, get ready() { return !!cur && shop(); }, snap() { draw(3.1, true); }, stop() { live = false; } };
})();
