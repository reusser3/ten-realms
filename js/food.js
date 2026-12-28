/* Food is for eating: it gives health back. my.food holds how much a player has: the id of a critter (its food) `wheat` of the Farm island (not eaten), or what the shops make of these (js/shops.js).
   my.hl is your health on foot, from 1 to 6. */
const Food = (() => {
  const MAX = 6, HEAL = [2, 4, 6], CAP = 99, heals = id => Shops.heals(id) || HEAL[Critters.all[id]?.lv] || Fishing.heals(id) || Pet.heals(id), nameIt = id => Shops.nameIt(id) || Critters.all[id]?.food || Fishing.all[id]?.name || Pet.foodName(id) || '';
  /* Your health as a row of hearts, red for what you have */
  let was = MAX;
  const hearts = n => { const r = el('span', null, 'hearts'); r.setAttribute('role', 'img'); r.setAttribute('aria-label', 'Health ' + n + ' of ' + MAX); for (let i = 0; i < MAX; i++) r.append(el('i', null, i < n ? i >= was ? 'on new' : 'on' : i < was ? 'gone' : '')); was = n; return r; }, many = n => n + (n == 1 ? ' heart' : ' hearts');
  let at = -9;
  /* Only what we know, and never more than 99 of it */
  const clean = o => { const r = {}; if (o && typeof o == 'object') for (const k of Object.keys(o).slice(0, 160)) if (heals(k) || k == 'wheat') { const n = Math.min(CAP, Math.floor(num(o[k]))); if (n > 0) r[k] = n; } return r; };
  const get = (id, n = 1) => { my.food[id] = Math.min(CAP, num(my.food[id]) + n); }, have = () => Object.keys(my.food).filter(k => my.food[k] > 0 && heals(k)).sort((a, b) => heals(a) - heals(b)), missing = () => MAX - my.hl;
  /* What the Eat button picks: the biggest food that does not go to waste, or else the smallest one */
  const best = () => { const A = have(), P = A.filter(k => !k.startsWith('c-')), L = P.length ? P : A, m = missing(); return [...L].reverse().find(k => heals(k) <= m) || L[0]; };
  function eat(id) { if (!id || !(my.food[id] > 0) || missing() < 1 && !id.startsWith('c-') || last - at < .9 || aboard) return; at = last; const n = Math.min(missing(), heals(id)); if (--my.food[id] < 1) delete my.food[id]; my.hl += n; my.met |= 32768; Shops.ate(id); save(); Foes.bar(); const y = ground(pos.x, pos.z), k = sizeAt(pos.x); Arms.burst(pos.x, hop.y + .5 * k, pos.z, ['#8fe388', '#ffffff', '#ffe08a'], 16, 1.2 * k + .3, .14 * k + .02); Armory.pop(new T.Vector3(pos.x, y + 1.15 * k, pos.z), nameIt(id) + (n ? ', +' + many(n) : ''), 'gold'); if (!$('panel').hidden) show(); }
  function show() {
    if (!(my.met & 32768)) { my.met |= 32768; save(); } const L = have().reverse(), full = missing() < 1;
    panel('Your food', p => { p.append(hearts(my.hl), el('p', (full ? 'You feel great.' : 'Eat something to get healthy again, or sleep in your bed.') + (Shops.status() ? ' ' + Shops.status() : ''))); for (const id of L) item(p, nameIt(id) + (my.food[id] > 1 ? ' × ' + my.food[id] : ''), heals(id) >= MAX ? 'Fills all your hearts' + (Shops.about(id) && '.' + Shops.about(id)) : 'Gives ' + many(heals(id)) + (Shops.about(id) && '.' + Shops.about(id)), 'Eat', () => { eat(id); }, full && !id.startsWith('c-') || aboard, 1), tag(p, id), Fishing.all[id] && (b => { b.onclick = () => { Fishing.sell(id); Sound.play('credits'); show(); }; p.lastChild.append(b); })(el('button', 'Sell for ' + Fishing.price(id))); if (my.food.wheat) item(p, 'Wheat × ' + my.food.wheat, lvl('bakery') ? 'Take it to your bakery. The baker makes bread from it.' : 'Build a bakery at home. The baker makes bread from it.'); if (!L.length) p.append(el('p', 'You have no food yet. Fight critters on your island, or catch a fish at your dock.')); }, [], 'food');
  }
  /* The Eat button is there when you are hurt and have something to eat */
  function frame() { const b = $('beat'), on = !!my && view == 'play' && !far && !aboard && !rest && missing() > 0 && have().length > 0; if (b.hidden == on) b.hidden = !on; $('bfood').classList.toggle('off', !my || !(have().length || my.met & 16384)); }
  $('beat').onclick = () => eat(best()); $('bfood').onclick = () => { $('panel').hidden ? show() : close(); };
  return { MAX, hearts, clean, get, eat, best, show, frame, have, heals, nameIt, get at() { return at; } };
})();
