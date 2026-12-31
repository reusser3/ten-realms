/* The Lantern market: an island of its own where everybody may land, and trading. Players can offer and ask for anything.
   Things in a trade have a short name: c credits, r0 to r5 resources, g0 to g9 the special good of a realm, f + id food. My goods of other realms are in my.gd.

   How a trade stays honest without a server:
   - An offer lies in the save of the one who made it (`my.of`: [{ i: number, g: gives, w: wants, to: only for this realm }]). What is given is taken out of their bag at once.
   - Who accepts pays, gets the goods, and writes `my.tk['realm:number'] = time` in their OWN save, all in one go. The owner may be offline.
   - When the game of the owner sees that, it hands over the payment and removes the offer. After that the other side forgets it.
   - Accepting and taking back happen while holding the lock of the owner's realm, after reading all saves again. So an offer can never be taken twice.
   Nobody ever writes in the save of somebody else. */
const Trade = (() => {
  const MAX = 5, KINDS = 6, TOP = 9999, N = { 0: 'timber', 1: 'stone', 3: 'crystal', 4: 'iron', 5: 'scales' }, l0 = LANDS.find(l => l.kind == 'trade');
  const known = k => typeof k == 'string' && (k == 'c' || /^r[01345]$/.test(k) || /^g[0-9]$/.test(k) || k[0] == 'f' && (k == 'fwheat' || Food.heals(k.slice(1)) > 0));
  const nameIt = k => k == 'c' ? 'credits' : k[0] == 'r' ? N[k[1]] : k[0] == 'g' ? GOODS[k[1]].toLowerCase() : Food.nameIt(k.slice(1)).toLowerCase(), text = o => Object.entries(o).map(([k, n]) => n.toLocaleString('en-US') + ' ' + (k == 'c' && n == 1 ? 'credit' : nameIt(k))).join(', ') || 'nothing';

  /* ---------- Bags ---------- */
  const bag = o => { const r = {}; if (o && typeof o == 'object') for (const k of Object.keys(o).slice(0, 12)) { const n = Math.min(TOP, Math.floor(num(o[k]))); if (n > 0 && known(k) && Object.keys(r).length < KINDS) r[k] = n; } return r; };
  const read = o => ({ gd: GOODS.map((_, i) => Math.max(0, Math.floor(num(o?.gd?.[i])))), of: (Array.isArray(o?.of) ? o.of : []).slice(0, MAX).filter(q => q && Number.isInteger(q.i)).map(q => ({ i: q.i, g: bag(q.g), w: bag(q.w), ...(REALMS[q.to] ? { to: q.to } : {}) })), on: Math.floor(num(o?.on)), tk: Object.fromEntries(Object.entries(o?.tk && typeof o.tk == 'object' ? o.tk : {}).filter(([k, v]) => /^[0-9]:[0-9]{1,7}$/.test(k) && num(v) > 0).slice(-20)) });
  const have = k => k == 'c' ? Math.floor(my.credits) : k[0] == 'r' ? my.res[+k[1]] : k[0] == 'g' ? +k[1] === me ? my.res[2] : my.gd[+k[1]] : num(my.food[k.slice(1)]);
  function add(k, n) { if (k == 'c') my.credits += n; else if (k[0] == 'r') my.res[+k[1]] += n; else if (k[0] == 'g') +k[1] === me ? my.res[2] += n : my.gd[+k[1]] += n; else { const f = k.slice(1), v = num(my.food[f]) + n; if (v > 0) my.food[f] = v; else delete my.food[f]; } }
  const move = (o, s) => { for (const k in o) add(k, o[k] * s); }, can = o => Object.entries(o).every(([k, n]) => have(k) >= n);

  /* ---------- Offers ---------- */
  const key = (r, i) => r + ':' + i, takenIn = (list, k) => list.some(p => num(p?.tk?.[k]) > 0), all = () => REALMS.map((_, r) => r === me ? my : players[r]);
  function offers() { const P = all(), L = []; P.forEach((p, r) => { if (!p?.name) return; for (const o of read(p).of) if (Object.keys(o.g).length + Object.keys(o.w).length && !takenIn(P, key(r, o.i)) && (o.to == null || o.to === me || r === me)) L.push({ ...o, r }); }); return L; }
  const online = () => !!db && !guest && !offline; let busy = false;
  /* Writes my save now and tells if it worked */
  async function store() { my.t = Math.max(Date.now(), num(my.t) + 1); hud(); return await db.doc('realms/r' + me).set(JSON.parse(JSON.stringify(my))); }
  /* Runs f with the lock of realm r and the newest saves of everybody */
  async function locked0(r, f) {
    if (busy) return; if (!online()) return toast('You need a connection to trade.'); busy = true; const t = performance.now(), holder = Math.random().toString(36).slice(2);
    try { let a; for (let k = 0; k < 6; k++) { a = await db.doc('realms/r' + r).acquire({ holder, ttlMs: 9000 }); if (a.acquired) break; await new Promise(q => setTimeout(q, 700)); } if (!a.acquired) return toast('Somebody else is at this stall. Try again in a moment.'); const S = await Promise.all(REALMS.map((_, i) => i === me ? my : db.doc('realms/r' + i).get().then(s => s.exists ? s.data() : null))); if (performance.now() - t > 7500) return toast('The connection is slow. Please try again.'); await f(S); await db.doc('realms/r' + r).release?.(holder); } catch (e) { toast('That did not work. Check the connection and try again.'); } finally { busy = false; if (isOpen()) open(); }
  }
  function post(g, w, to) {
    g = bag(g); w = bag(w); if (!online()) return toast('You need a connection to trade.'), false; if (my.of.length >= MAX || !can(g) || !Object.keys(g).length && !Object.keys(w).length) return false; move(g, -1); my.on++; my.of.push({ i: my.on, g, w, ...(to != null ? { to } : {}) }); save(); Sound.play('build'); toast(to != null ? 'You sent your offer to ' + nameOf(to) + '.' : 'Your offer hangs in the market¦It also works while you are away.'); return true;
  }
  const goods = o => [o.g, o.w].some(b => Object.keys(b).some(k => k[0] == 'g'));
  const accept = (r, i) => locked0(r, async S => {
    const o = read(S[r]).of.find(q => q.i === i), k = key(r, i); if (!o || takenIn(S, k)) return toast('Somebody was faster. This offer is gone.'); if (o.to != null && o.to !== me) return; if (!can(o.w)) return toast('You do not have enough for this.'); if (Object.entries(o.g).some(([f, n]) => f[0] == 'f' && have(f) + n > 99)) return toast('You cannot carry that much food.');
    move(o.w, -1); move(o.g, 1); my.tk = { ...my.tk, [k]: Net.now() }; let ok = false; try { ok = await store(); } catch (e) {} if (ok === false) { move(o.g, -1); move(o.w, 1); const t = { ...my.tk }; delete t[k]; my.tk = t; save(); return toast('The trade did not go through. Nothing changed.'); } if (goods(o)) Daily.did('trade'); Sound.play('credits'); toast('You traded with ' + nameOf(r) + '. You got ' + text(o.g) + '.');
  });
  const back = (i, why) => locked0(me, async S => { const o = my.of.find(q => q.i === i); if (!o || takenIn(S, key(me, i))) return; my.of = my.of.filter(q => q !== o); move(o.g, 1); await store(); toast((why || 'You took your offer back.') + ' You have ' + text(o.g) + ' again.'); });

  /* ---------- What happened while you looked away ---------- */
  let tick = 0; const seen = {}, told = {};
  function settle() {
    let n = false; for (const o of [...my.of]) { const k = key(me, o.i), b = REALMS.findIndex((_, r) => r !== me && num(players[r]?.tk?.[k]) > 0); if (b < 0) continue; my.of = my.of.filter(q => q !== o); move(o.w, 1); n = true; if (goods(o)) Daily.did('trade'); Sound.play('credits'); toast(nameOf(b) + ' took your offer. You got ' + text(o.w) + '.'); }
    for (const k in my.tk) { const [r, i] = k.split(':').map(Number), p = players[r]; if (p?.name && Net.now() - my.tk[k] > 15000 && !read(p).of.some(o => o.i === i)) { delete my.tk[k]; n = true; } } if (n) save();
  }
  /* An offer only for me comes with a question. A no goes back to who sent it (`tn`). */
  function hear() {
    for (const o of offers()) { const k = key(o.r, o.i); if (o.to !== me || seen[k]) continue; if (view != 'play') continue; seen[k] = 1; toast(nameOf(o.r) + ' wants to trade with you: ' + text(o.g) + ' for ' + text(o.w) + '.', [['Look', () => here() ? open() : toast('Sail to the Lantern market to accept it.')], ['No, thanks', () => say({ tn: k })]]); Sound.play('message'); }
    for (const p of others()) { const v = p.presence.tn; if (typeof v != 'string' || told[p.peer] === v) continue; told[p.peer] = v; const [r, i] = v.split(':').map(Number); if (r === me && my.of.some(o => o.i === i && o.to === p.presence.r)) back(i, nameOf(p.presence.r) + ' does not want this trade.'); }
  }
  const here = () => !aboard && pos.x < 500 && nearLand(pos.x, pos.z).l === l0, at = p => p.presence.ab !== true && Math.hypot(num(p.presence.x) - l0.x, num(p.presence.z) - l0.z) < l0.R + 1;

  /* ---------- The stalls ---------- */
  const isOpen = () => !$('panel').hidden && $('panel').dataset.t == 'Lantern market'; let mine = 0;
  function open() {
    if (!(my.met & 16777216)) { my.met |= 16777216; save(); }
    panel('Lantern market', p => {
      const L = offers(), own = L.filter(o => o.r === me), other = L.filter(o => o.r !== me).sort((a, b) => (b.to === me) - (a.to === me) || can(b.w) - can(a.w)); const G = GOODS.map((n, i) => i !== me && my.gd[i] ? my.gd[i] + ' ' + n.toLowerCase() : '').filter(Boolean);
      p.append(el('p', G.length ? 'From other realms you have ' + G.join(', ') + '.' : 'Trade anything with the other realms: goods, food, resources and credits.')); chips(p, 'Offers', ['From others (' + other.length + ')', 'Mine (' + own.length + ')'], i => mine == i, i => { mine = i; open(); });
      if (!mine) { if (!other.length) p.append(el('p', 'There are no offers from others now. Hang up your own.')); for (const o of other) { const ok = can(o.w); item(p, nameOf(o.r) + (o.to === me ? ', only for you' : ''), 'You get ' + text(o.g) + ' for ' + text(o.w) + '.' + (ok ? '' : ' You do not have enough.'), busy ? 'Wait…' : 'Trade', () => accept(o.r, o.i), !ok || busy, 1); tag(p, o.r, { o, ok }); } }
      else { if (!own.length) p.append(el('p', 'You have no offers.')); for (const o of own) { item(p, o.to != null ? 'For ' + nameOf(o.to) : 'For everyone', 'You give ' + text(o.g) + ' and want ' + text(o.w) + '.', busy ? 'Wait…' : 'Take back', () => back(o.i), busy); tag(p, me, { o, ok: 1 }); } }
    }, [['New offer', () => { ed = { g: {}, w: {}, to: null, side: 0, grp: 0 }; edit(); }, 'go']], ['trade', mine]);
  }
  let ed = null;
  const groups = () => [['c', 'r0', 'r1', 'r3', 'r4', 'r5'], GOODS.map((_, i) => 'g' + i), ['fwheat', 'fbread', 'frolls', 'fcake', ...Object.values(Critters.all).sort((a, b) => a.lv - b.lv || a.r - b.r).map(c => 'f' + c.id), ...Object.keys(Fishing.all).map(k => 'f' + k)]];
  function edit() {
    panel('New offer', p => {
      const side = ed.side ? ed.w : ed.g, G = groups()[ed.grp].filter(k => ed.side || have(k) > 0), full = Object.keys(side).length >= KINDS; const sum = el('div', '', 'deal'); for (const [t, o] of [['You give', ed.g], ['You want', ed.w]]) { const q = el('p'); q.append(el('b', t + ': '), document.createTextNode(text(o))); sum.append(q); } p.append(sum);
      const N0 = others().filter(at).map(o => o.presence.r).filter((r, i, a) => a.indexOf(r) == i); if (ed.to != null && !N0.includes(ed.to)) ed.to = null; if (N0.length) chips(p, 'Who is it for', ['Everyone', ...N0.map(nameOf)], i => (N0[i - 1] ?? null) === ed.to, i => { ed.to = N0[i - 1] ?? null; edit(); });
      chips(p, 'Fill in', ['What you give', 'What you want'], i => ed.side == i, i => { ed.side = i; edit(); }); chips(p, 'Kind', ['Credits and resources', 'Goods', 'Food'], i => ed.grp == i, i => { ed.grp = i; edit(); });
      if (!G.length) p.append(el('p', 'You have none of these.')); for (const k of G) {
        const top = ed.side ? TOP : have(k), n = side[k] || 0, set = v => { v = Math.max(0, Math.min(top, Math.floor(v) || 0)); if (v) side[k] = v; else delete side[k]; }, st = k == 'c' ? 5 : 1, d = el('div', '', 'item step'), a = el('div'), t = nameIt(k), box = el('span', '', 'stepper'), i = el('input'), m = el('button', '−'), q = el('button', '+'); a.append(el('div', t[0].toUpperCase() + t.slice(1)), el('p', (ed.side ? '' : 'You have ' + top.toLocaleString('en-US')) + (k[0] == 'g' && ed.side ? 'From the ' + REALMS[k[1]].n : k[0] == 'f' && ed.side ? 'Gives ' + Food.heals(k.slice(1)) + (Food.heals(k.slice(1)) == 1 ? ' heart' : ' hearts') : '')));
        i.type = 'text'; i.inputMode = 'numeric'; i.value = n; i.setAttribute('aria-label', 'How many ' + t); i.onfocus = () => i.select(); i.onchange = () => { set(+i.value.replace(/\D/g, '')); edit(); }; m.setAttribute('aria-label', 'Less ' + t); q.setAttribute('aria-label', 'More ' + t); m.disabled = !n; q.disabled = n >= top || !n && full; m.onclick = () => { set(n - st); edit(); }; q.onclick = () => { set(n + st); edit(); }; box.append(m, i, q); d.append(a, box); p.append(d); tag(p, k);
      }
      if (my.of.length >= MAX) p.append(el('p', 'You already have ' + MAX + ' offers. Take one back first.'));
    }, [[ed.to != null ? 'Send to ' + nameOf(ed.to) : 'Hang it up', () => { if (!Object.keys(ed.g).length && !Object.keys(ed.w).length) return toast('Fill in what you give and what you want.'); if (post(ed.g, ed.w, ed.to)) { mine = 1; open(); } }, 'go'], ['All offers', open]], ['offer', ed]);
  }

  /* ---------- The island ---------- */
  let hi = null, lo = null, glow = null;
  function build(l) {
    const g = new THREE.Group(), y = 0; g.position.set(l.x, y, l.z); g.scale.setScalar(l.S); hi = Homes.thing('market', true); lo = Homes.thing('marketlow'); g.add(hi, lo); const B = Homes.shared();
    for (let k = 0; k < 10; k++) { const a = Math.PI / 2 + (k + .5) * Math.PI / 5, q = B['good-' + ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'][k]], m = Homes.thing('good-' + ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'][k]), h = new THREE.Group(), s = .2 / q.w; m.position.set(-q.o[0], -q.o[1], -q.o[2]); h.add(m); h.scale.setScalar(s); h.position.set(Math.cos(a) * .807, .192, Math.sin(a) * .807); h.rotation.y = Math.PI / 2 - a; hi.add(h); }
    glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: Kit.canvas((x, w) => { const q = x.createRadialGradient(w / 2, w / 2, 0, w / 2, w / 2, w / 2); q.addColorStop(0, '#fff0b0'); q.addColorStop(.18, '#ffc85aa0'); q.addColorStop(1, '#ff9a2e00'); x.fillStyle = q; x.fillRect(0, 0, w, w); }, 128, 128), transparent: true, depthWrite: false, fog: false, blending: THREE.AdditiveBlending })); glow.position.y = .86; g.add(glow); scene.add(g);
    /* What you cannot walk through: the tower, the counters, the lantern posts and the crates */
    const O = (x, z, r, low) => l.solid.push([l.x + x * l.S, l.z + z * l.S, r * l.S, ...(low ? [1] : [])]); O(0, 0, .34); for (let k = 0; k < 10; k++) { const a = Math.PI / 2 + (k + .5) * Math.PI / 5, c = Math.cos(a), s = Math.sin(a); for (const u of [-.09, 0, .09]) O(c * .775 - s * u, s * .775 + c * u, .055, 1); O(c * .93, s * .93, .02, 1); } O(.36, .36, .06, 1); O(.43, .30, .05, 1); O(-.42, .30, .06, 1); return g;
  }
  function frame(dt, t) { if (!hi) return; const near = !far && view != 'start' && my && pos.x < 500 && Math.hypot(pos.x - l0.x, pos.z - l0.z) < 34; hi.visible = near; lo.visible = !near; const n = Homes.night.value; glow.material.opacity = .15 + .85 * n; glow.scale.setScalar((.8 + (near ? .6 : 3.4) * n) * (calm ? 1 : 1 + .03 * Math.sin(t * 2.3))); if (!my || last - tick < .7) return; tick = last; if (view != 'start') { settle(); hear(); } }
  return { read, bag, nameIt, build, frame, open, edit, post, accept, back, offers, have, add, here, text, get busy() { return busy; } };
})();
