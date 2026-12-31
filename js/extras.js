/* Pieces for on top of a costume (js/island/finery.js): a figure in the workshop wears the armor, one in the market the rest. Walk up to it to see and buy them. The closet in the Realm House holds what a player owns.
   my.xo: the pieces you own. my.look.x: the ones you wear, so others see them through the look (`lk`). Players only get the pieces of their own realm. */
const Extras = (() => {
  const T = THREE, SEEN = 134217728, SOLD = { work: 'Workshop', market: 'Market' }, NAME = { Workshop: 'Armor', Market: 'Extras' };
  const read = o => ({ xo: Finery.clean(o?.xo) }), nameIt = (id, r = me) => Finery.NAMES[r][id], hatted = () => Folk.fit(me, my.look.o).hat > 0;
  /* Puts the figure in a free spot of the room, facing the middle. Jungle and Pirate have no armor, so their workshop has no figure */
  const R0 = .27, SPOTS = [[0, .95], [0, -1.5], [-.95, -1.35], [.95, -1.35], [-1.35, 1.3], [1.35, 1.3], [-1.0, 1.1], [1.0, 1.1], [-1.5, -.9], [1.5, -.9], [0, -.2], [-.7, .5], [.7, .5]];
  function furnish(q, r, t) {
    const L = SOLD[t] ? Finery.sold(r, SOLD[t]) : []; q.figure = null; if (!L.length) return;
    const clear = (x, z) => [0, .5].every(k => [...Array(k ? 10 : 1)].every((_, i) => q.free(x + Math.cos(i * .628) * k * .9, z + Math.sin(i * .628) * k * .9))) && !(q.stands || []).some(s => Math.hypot(s[0] - x, s[2] - z) < .75) && !(q.racks || []).some(s => Math.hypot(s.x - x, s.z - z) < 1.15) && Math.hypot(x, z - (q.front - .9)) > .8, s = SPOTS.slice(1).concat([SPOTS[0]]).find(p => clear(...p)); if (!s) return;
    const [x, z] = s, st = Realms.STYLE[r], base = Kit.make(() => { Kit.cyl(R0, R0 + .04, .09, st.wood, 0, 0, 0, 28); Kit.cyl(R0 - .03, R0 - .03, .02, st.trim, 0, .09, 0, 28); }), g = new T.Group(), man = Folk.person(r, Folk.stand('starter') + '|' + L.join(), false, shade); flat(base); man.position.y = .11; g.add(base, man); g.position.set(x, 0, z); g.rotation.y = Math.atan2(-x, 1.4 - z); q.g.add(g);
    const hit = (u, w) => Math.hypot(u - x, w - z) < R0 + .03, free = q.free, taken = q.taken, drop = q.drop; q.taken = (u, w) => hit(u, w) || taken(u, w); q.free = (u, w) => free(u, w) && Math.hypot(u - x, w - z) > R0 + .1; q.drop = () => { drop?.(); q.g.remove(g); Folk.free(man); base.traverse(o => { if (o.isMesh) o.geometry.dispose(); }); }; q.figure = { x, z, w: SOLD[t] };
  }
  const near = () => { const f = roomNow?.figure; return f ? { d: Math.hypot(roomNow.x + f.x - pos.x, f.z - pos.z), w: f.w } : null; }, says = w => 'Look at the ' + NAME[w].toLowerCase(), sign = () => { const f = roomNow?.figure; if (f) label('figure', NAME[f.w], roomNow.x + f.x, 1.12, f.z, 'gold'); };
  /* own: you have it. look: a visitor. lock: needs a rank. poor: needs credits. buy */
  function state(id, r) { const [, rk, c] = Finery.item(id), own = r === me, got = own && my.xo.includes(id); return { id, r, rk, c, got, on: got && my.look.x.includes(id), hat: id == 'head' && own && hatted(), st: got ? 'own' : !own ? 'look' : my.rk < rk ? 'lock' : my.credits < c ? 'poor' : 'buy' }; }
  const put = (id, on) => { my.look.x = Finery.clean(on ? [...my.look.x, id] : my.look.x.filter(k => k != id)); wear(); save(); };
  /* w: Workshop, Market, or nothing for all you own */
  function open(w, r = me) {
    if (w && r === me && !(my.met & SEEN)) { my.met |= SEEN; save(); }
    const L = w ? Finery.sold(r, w) : my.xo; panel(w ? NAME[w] : 'Your extras', p => {
      for (const id of L) { const o = state(id, r), t = o.on ? 'Take off' : o.got ? 'Wear' : 'Buy'; item(p, nameIt(id, r), o.st == 'look' ? 'Only players of this realm can wear it.' : o.st == 'lock' ? 'You can buy it from rank ' + o.rk + '.' : money(o.c), t, () => { if (o.got) put(id, !o.on); else buy(id); open(w, r); }, !(o.got ? 1 : o.st == 'buy'), 1); tag(p, id, o); }
      if (!L.length) p.append(el('p', 'You have no extras yet. The market and the workshop sell them.'));
    }, w ? [] : [['Back', closetPanel]], ['extras', { w, r }]);
  }
  function buy(id) { const o = state(id, me); if (o.st != 'buy') return; my.credits -= o.c; my.xo = Finery.clean([...my.xo, id]); put(id, true); hud(); }
  return { read, furnish, near, says, sign, open, nameIt, state, hatted, sold: Finery.sold };
})();
