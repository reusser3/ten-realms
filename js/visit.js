/* Visiting. Nobody sets foot on the island of another player without asking, every single time.
   A visitor asks at the dock (`ask`), the owner says yes or no (`let`), and that yes is good for one visit. It ends when the visitor boards their ship again,
   goes anywhere else, or when the owner sends them home. A realm nobody plays has no owner to ask, so it is open.
   `let` holds one number for each visitor: the number of what they asked for yes, the same number below 0 for no, 1 for go home. */
const Visit = (() => {
  let pass = null, asked = null, given = {}; const heard = {}, key = r => 'r' + r;
  const free = r => r === me || !players[r]?.name, ok = r => free(r) || pass?.r === r, online = r => others().some(p => p.presence.r === r);
  const waiting = r => asked?.r === r && last - asked.t < 25, give = (r, k) => { given = { ...given, [key(r)]: k }; say({ let: given }); };
  function ask(r) { asked = { r, k: Date.now(), t: last }; say({ ask: { to: r, k: asked.k } }); toast('You asked ' + nameOf(r) + ' if you can land.'); acts(); }
  const invite = r => { give(r, Date.now()); toast(nameOf(r) + ' can come over once.'); }, sendHome = r => { give(r, 1); toast('You sent ' + nameOf(r) + ' home.'); };
  /* Is this player on my island, or in one of my buildings? */
  function here(p) { const x = num(p.presence.x), z = num(p.presence.z); if (x > 500) return baseOf(x) === me; const l = homeOf(me); return p.presence.ab !== true && Math.hypot(x - l.x, z - l.z) < l.R + 7; } /* the dock counts too */
  /* What another player tells everyone. Called for each of them after every change. */
  function hear(p) {
    const q = p.presence, a = 'a' + p.peer, b = 'l' + p.peer, r = q.r; if (q.ask && q.ask.to === me && heard[a] !== q.ask.k) { heard[a] = q.ask.k; const k = num(q.ask.k); if (k > 1) toast(nameOf(r) + ' wants to land on your island.', [['Let them in', () => give(r, k)], ['Not now', () => give(r, -k)]]); }
    const v = num(q.let?.[key(me)]), old = heard[b], first = old === undefined; if (v === old) return; heard[b] = v; if (!v) return;
    if (asked?.r === r && v === asked.k) { pass = { r }; asked = null; say({ ask: null }); toast(nameOf(r) + ' lets you in. Welcome!'); }
    else if (asked?.r === r && v === -asked.k) { asked = null; say({ ask: null }); toast(nameOf(r) + ' says not now.'); }
    else if (first) return; else if (v === 1) { if (pass?.r === r) { pass = null; toast('The visit is over. ' + nameOf(r) + ' sent you back to your ship.'); } }
    else if (v > 1) { pass = { r }; toast(nameOf(r) + ' invites you over. Sail to their island.'); }
    acts();
  }
  function frame() { if (!pass || !my) return; const l = pos.x > 500 ? null : nearLand(pos.x, pos.z).l, on = !aboard && (l ? l.kind == 'home' && l.i === pass.r : baseOf(pos.x) === pass.r); if (on) pass.on = true; else if (pass.on) pass = null; }
  return { ok, free, online, waiting, ask, invite, sendHome, here, hear, frame, get pass() { return pass; } };
})();
