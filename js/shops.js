/* Ian's six shops: fish market, butcher shop, bakery, garden, decor shop and the port at the dock. Each has a shopkeeper; walk up to them inside and press the button.
   A shop is a building like the others (BUILD in js/data.js). Visitors may buy and sell too, but orders are only for the shops of your own.
     my.so  { d: day, k: orders filled that day (bits of ORDERS), m: what a player did for the first time: 1 sold or cooked, 2 baked, 4 planted, 8 put something down }
     my.bo  [fast until, strong until], in the time of the shared clock. Cooked fish makes you faster, cooked meat makes you stronger against critters. The strength never counts against players, and nothing of it counts in the Arena
     my.dg  diving gear from the port: 0, 1 or 2
   Cooked food is `c-` and the id of the food. Wheat is `wheat` and cannot be eaten: the baker makes bread, rolls and cake from it. */
const Shops = (() => {
  const KEEPER = { fish: 'Talk to the fishmonger', butcher: 'Talk to the butcher', bakery: 'Talk to the baker', garden: 'Talk to the gardener', decor: 'Look at the furniture', port: 'Talk to the harbor master' }, ORDERS = ['fish', 'butcher', 'bakery'], KIND = ['easy', 'medium', 'tough'];
  /* What a shop pays, for each level of the shop: easy, medium, tough. Cooking costs COOK and needs that level of the shop. A meal works for this many minutes */
  const PAY = { fish: [[4, 9, 22], [4, 10, 25], [5, 12, 28]], butcher: [[3, 7, 16], [3, 8, 18], [4, 10, 22]] }, COOK = [2, 4, 6], MEAL = [2, 4, 6], FAST = 1.25, STRONG = 1.3;
  /* name, wheat, credits, hearts, level of the bakery */
  const BAKE = { bread: ['Bread', 1, 1, 1], rolls: ['Sweet rolls', 3, 2, 3], cake: ['Honey cake', 6, 4, 6] }, BREADS = Object.keys(BAKE), GEAR = [['Your own lungs', 45, 0], ['Diving mask', 65, 300], ['Diving helmet', 90, 1000]];
  const has = t => t in KEEPER, day = () => Daily.today(), own = r => r === me;
  const read = o => ({ so: { d: num(o?.so?.d), k: num(o?.so?.k) & 7, m: num(o?.so?.m) & 15 }, bo: [0, 1].map(i => Math.max(0, num(o?.bo?.[i]))), dg: Math.max(0, Math.min(2, num(o?.dg) | 0)) });
  const did = b => { my.so.m |= b; };

  /* ---------- Food ---------- */
  const rawOf = id => typeof id == 'string' && id.startsWith('c-') ? id.slice(2) : null, isFish = id => !!Fishing.all[id], levelOf = id => (Fishing.all[id] || Critters.all[id])?.lv, cookable = id => levelOf(id) != null && !Fishing.all[id]?.rare;
  /* How many hearts it gives, or 0 for what is not made here. Cooked food gives one more than raw */
  const heals = id => BAKE[id] ? BAKE[id][3] : rawOf(id) && cookable(rawOf(id)) ? Math.min(6, [2, 4, 6][levelOf(rawOf(id))] + 1) : 0;
  const nameIt = id => { if (id == 'wheat') return 'Wheat'; if (BAKE[id]) return BAKE[id][0]; const r = rawOf(id); if (!r || !cookable(r)) return ''; return isFish(r) ? 'Cooked ' + Fishing.all[r].name.toLowerCase() : "Chef's " + Critters.all[r].food.toLowerCase(); };
  const about = id => { const r = rawOf(id); return !r ? '' : ' Makes you ' + (isFish(r) ? 'faster' : 'stronger against critters') + ' for ' + MEAL[levelOf(r)] + ' minutes.'; };
  function ate(id) { const r = rawOf(id); if (!r) return; const i = isFish(r) ? 0 : 1; my.bo[i] = Math.max(my.bo[i], Net.now()) + MEAL[levelOf(r)] * 6e4; my.bo[i] = Math.min(my.bo[i], Net.now() + 20 * 6e4); toast(i ? 'You feel strong! Critters will notice.' : 'You feel light on your feet!'); }
  const on = i => !!my && my.bo[i] > Net.now(), left = i => Math.ceil((my.bo[i] - Net.now()) / 6e4), status = () => [on(0) && 'Fast for ' + left(0) + ' more minute' + (left(0) == 1 ? '' : 's') + '.', on(1) && 'Strong for ' + left(1) + ' more minute' + (left(1) == 1 ? '' : 's') + '.'].filter(Boolean).join(' ');

  /* ---------- Orders: one a day for each of the three food shops, the same all day ---------- */
  function order(t) { const i = ORDERS.indexOf(t), d = day(), l = Math.max(1, lvl(t)), k = (d * (i + 3) + me) % l; if (t == 'bakery') { const id = BREADS[k]; return { id, n: [5, 2, 1][k], pay: [30, 45, 60][k] }; } const L = (t == 'fish' ? Object.values(Fishing.all).filter(f => !f.rare) : Object.values(Critters.all)).filter(f => f.r === me && f.lv == k)[0]; return L && { id: L.id, n: [3, 2, 1][k], pay: [30, 45, 60][k] }; }
  const open1 = t => { if (my.so.d !== day()) { my.so.d = day(); my.so.k = 0; } return !(my.so.k & 1 << ORDERS.indexOf(t)); };
  function fill(t) { const o = order(t); if (!o || !open1(t) || !(my.food[o.id] >= o.n)) return; use(o.id, o.n); my.so.k |= 1 << ORDERS.indexOf(t); my.credits += o.pay; did(t == 'bakery' ? 2 : 1); save(); Ranks.add('order' + t, 20); Daily.did('order'); Sound.play('xp'); toast('Order filled! +' + o.pay + ' credits.'); }
  function use(id, n = 1) { if ((my.food[id] -= n) < 1) delete my.food[id]; }

  /* ---------- At the counter ---------- */
  const many = n => n + (n == 1 ? ' heart' : ' hearts'), credits = n => n + (n == 1 ? ' credit' : ' credits');
  /* Two buttons on one line of a list */
  const more = (p, txt, f, off) => { const b = el('button', txt); b.disabled = !!off; b.onclick = f; p.lastChild.append(b); };
  function orderRow(p, t, again) { const o = order(t); if (!o) return; const done = !open1(t), have = num(my.food[o.id]), name = Food.nameIt(o.id).toLowerCase(); item(p, 'Order of today', done ? 'Done! There is a new one tomorrow.' : 'Somebody would like ' + o.n + ' × ' + name + '. You have ' + Math.min(have, 99) + '. Pays ' + credits(o.pay) + '.', done ? '✓' : 'Hand over', () => { fill(t); again(); }, done || have < o.n, 1); tag(p, 'order', { ...o, done, have }); }
  function sell(id, n) { if (!(my.food[id] > 0)) return; use(id); my.credits += n; did(1); save(); Sound.play('credits'); }
  function cook(id) { const v = levelOf(id); if (!(my.food[id] > 0) || my.credits < COOK[v]) return; if (num(my.food['c-' + id]) >= 99) return; my.credits -= COOK[v]; use(id); Food.get('c-' + id); did(1); save(); Ranks.add('cook', 3); Sound.play('build'); }
  function kitchen(t, r, l) {
    const again = () => kitchen(t, r, l), fish = t == 'fish', L = Object.keys(my.food).filter(id => my.food[id] > 0 && levelOf(id) != null && isFish(id) == fish).sort((a, b) => levelOf(b) - levelOf(a));
    panel(BUILD[t].n, p => {
      if (own(r)) orderRow(p, t, again);
      for (const id of L) { const v = levelOf(id), rare = Fishing.all[id]?.rare, pay = rare ? Fishing.price(id) + 10 * (l - 1) : PAY[t][l - 1][v]; item(p, Food.nameIt(id) + (my.food[id] > 1 ? ' × ' + my.food[id] : ''), rare ? 'Very rare! It already hangs on your fish wall.' : l > v ? 'Cooked it gives ' + many(heals('c-' + id)) + ' and makes you ' + (fish ? 'faster' : 'stronger') + ' for ' + MEAL[v] + ' minutes.' : 'A ' + BUILD[t].n.toLowerCase() + ' of level ' + (v + 1) + ' can cook this.', rare ? '' : 'Cook for ' + COOK[v], () => { cook(id); again(); }, l <= v || my.credits < COOK[v], 1); more(p, 'Sell for ' + pay, () => { sell(id, pay); again(); }); tag(p, id, { v, rare, pay, l }); }
      if (!L.length) p.append(el('p', fish ? 'Bring me fish! Catch them at the end of your dock, or from your ship.' : 'Bring me meat! Beat the critters on your island for it.'));
      const s = status(); p.append(el('p', (s ? s + ' ' : '') + 'You eat with the Food button.' + (l < 3 && own(r) ? ' A higher level cooks tougher ' + (fish ? 'fish' : 'food') + ' and pays more.' : '')));
    }, [], t);
  }
  function bake(id) { const [n, w, c] = BAKE[id]; if (num(my.food.wheat) < w || my.credits < c || num(my.food[id]) >= 99) return; my.credits -= c; use('wheat', w); Food.get(id); did(2); save(); Ranks.add('cook', 3); Sound.play('build'); }
  function bakery(r, l) {
    const again = () => bakery(r, l), w = num(my.food.wheat); panel('Bakery', p => { if (own(r)) orderRow(p, 'bakery', again); BREADS.forEach((id, i) => { const [n, k, c, h] = BAKE[id]; item(p, n + (my.food[id] ? ' (you have ' + my.food[id] + ')' : ''), 'Gives ' + many(h) + '. ' + (l > i ? k + ' wheat and ' + credits(c) + '.' : 'A bakery of level ' + (i + 1) + ' can bake this.'), 'Bake', () => { bake(id); again(); }, l <= i || w < k || my.credits < c, 1); if (!i) more(p, 'Bake 10', () => { for (let j = 0; j < 10; j++) bake(id); again(); }, w < 10 || my.credits < c * 10); tag(p, id, { lock: l <= i && i + 1 }); }); p.append(el('p', 'You have ' + w + ' wheat.' + (w ? '' : ' Gather it at Farm island and take it home.'))); }, [], 'bakery');
  }
  function buy(k) { const c = Things.price(k); if (my.credits < c || my.rk < Things.rankFor(k) || num(my.it[k]) >= 99) return; my.credits -= c; Things.give(k); save(); Sound.play('credits'); toast(Things.nameIt(k) + ' is in your bag. ' + (Things.isPlant(k) ? 'Plant it on your island, or in your ' + Realms.HALL[me] + ' in a pot' : 'Go where you want it') + ', and press Decorate.'); }
  /* A row for something to buy */
  function forSale(p, k, l, again) { const c = Things.price(k), rk = Things.rankFor(k), lv = Things.levelFor(k), n = num(my.it[k]), d = Things.isPlant(k) ? Seeds.PLANTS[Things.plant(k)][2] : Things.LIST[k].d; item(p, Things.nameIt(k) + (n ? ' (' + n + ' in your bag)' : ''), d + (d.endsWith('.') ? ' ' : '. ') + (l < lv ? 'For sale from level ' + lv + ' of this shop.' : my.rk < rk ? 'For sale from rank ' + rk + '. You are rank ' + my.rk + '.' : ''), 'Buy for ' + c.toLocaleString('en-US'), () => { buy(k); again(); }, l < lv || my.rk < rk || my.credits < c, 1); tag(p, k, { c, n, d, lock: l < lv ? 'level ' + lv : my.rk < rk ? 'rank ' + rk : '' }); }
  const room = p => { const n = Things.space(p); return n ? 'Your island and ' + Realms.HALL[me] + ' have room for ' + n + (p ? ' plants' : ' things') + '; ' + Things.used(p) + ' stand there now.' + (n < 30 ? ' A higher level gives room for 10 more.' : '') : 'You need your own ' + BUILD[p ? 'garden' : 'decor'].n.toLowerCase() + ' to put these down.'; };
  function garden(r, l) { panel('Garden', p => { p.append(el('p', 'Seeds of ' + REALMS[r].n + '. They grow by themselves, also while you are away.')); for (let i = 0; i < 5; i++) forSale(p, 'p' + (r * 5 + i), l, () => garden(r, l)); p.append(el('p', room(true) + ' Every realm has seeds of its own, so visit the others for more.')); }, [], ['garden', r]); }
  function decor(r, l) { panel('Decor shop', p => { for (const k of Object.keys(Things.LIST).sort((a, b) => Things.levelFor(a) - Things.levelFor(b) || Things.rankFor(a) - Things.rankFor(b))) forSale(p, k, l, () => decor(r, l)); p.append(el('p', room(false))); }, [], 'decor'); }
  function port(r, l) {
    panel('The port', p => { p.append(el('p', 'Ahoy! My ships stand on the counter. Walk up to one to see it.')); if (own(r)) for (let i = 1; i < 3; i++) { const [n, s, c] = GEAR[i], got = my.dg >= i; item(p, n, 'Stay under water for ' + s + ' seconds at a shipwreck, instead of ' + GEAR[Math.min(my.dg, i - 1)][1] + '. ' + (got ? '' : l <= i ? 'For sale from level ' + (i + 1) + ' of the port.' : ''), got ? 'Yours' : 'Buy for ' + c.toLocaleString('en-US'), () => { if (my.credits < c || my.dg >= i) return; my.credits -= c; my.dg = i; save(); Sound.play('upgrade'); toast('The ' + n.toLowerCase() + ' is yours. Try it at a shipwreck.'); port(r, l); }, got || l <= i || my.credits < c, 1); tag(p, i, { got, c, s, lock: l <= i && i + 1 }); } }, [], ['port', own(r)]);
  }
  function open(t, r, l) { t == 'fish' || t == 'butcher' ? kitchen(t, r, l) : t == 'bakery' ? bakery(r, l) : t == 'garden' ? garden(r, l) : t == 'decor' ? decor(r, l) : port(r, l); }
  /* Is somebody close enough to the counter? */
  const atCounter = q => !!q?.keeper && Math.hypot(pos.x - q.x, pos.z + 1) < 2.1;
  /* Ships that a port of this level sells: the first two, then one more with each level */
  const sells = (i, l) => i <= l + 1;
  return { has, read, heals, nameIt, about, ate, status, open, atCounter, sells, order, fill, KEEPER, PAY, BAKE, GEAR, get fast() { return on(0) ? FAST : 1; }, get strong() { return on(1) ? STRONG : 1; }, air: () => GEAR[my.dg][1] };
})();
