/* A weapon in your hands wherever you want, and hitting other players with it (Ethan's rules).
   A hit takes hearts. At zero you wake up at home and lose 10 credits, but no XP and nothing from your hold. Nobody gets those credits.
   You are safe on your own island, at the Lantern market, inside buildings, on a ship and during a mini game or while a panel is open.
   The one who hits says so (`hit`: [realm, when]). The one who is hit checks it: close enough, a real weapon, not safe. They answer with `hh`: [who hit, when, hearts left]. */
const Fights = (() => {
  const COST = 10; let out = false, sent = 0; const heard = {}, told = {}, btn = $('bweap');
  const foot = () => !!my && pos.x < 500 && !aboard && !rest && !Lift.on && !far;
  const safeAt = (r, x, z) => { if (x > 500) return true; const n = nearLand(x, z); return n.l.kind == 'trade' && n.d < 1.5 || n.l.kind == 'home' && n.l.i === r && n.d < 1; };
  /* The best player to hit from here: near, and in front of you */
  function aim(reach) { let b = null, bs = 1e9; if (!out) return b; for (const p of others()) { const q = p.presence, f = figs[p.peer]; if (q.ab === true || q.ry != null || !f || !f.g.visible || safeAt(q.r, f.x, f.z)) continue; const d = Math.max(0, Math.hypot(f.x - pos.x, f.z - pos.z) - .16), s = d + Math.abs(wrap(Math.atan2(f.x - pos.x, f.z - pos.z) - pos.a)) * .25; if (d < reach && s < bs) { bs = s; b = { p, f, d }; } } return b; }
  /* Can the attack of a pet hit this player? */
  function openTo(p) { const q = p.presence, f = figs[p.peer]; return q.ab === true || q.ry != null || typeof q.big == 'string' || !f || f.x == null || !f.g.visible || safeAt(q.r, f.x, f.z) || Math.hypot(f.x - pos.x, f.z - pos.z) > 7 ? null : { p, f }; }
  const middle = t => new THREE.Vector3(t.f.g.position.x, t.f.g.position.y + .3 * t.f.k * 1.4, t.f.g.position.z), power = w => w.stats[0] > 6 ? 2 : 1;
  function hit(t, pet, far) { sent = Math.max(Net.now(), sent + 1); say({ hit: pet ? [t.p.presence.r, sent, 1] : [t.p.presence.r, sent] }); const v = middle(t); if (pet) Arms.burst(v.x, v.y, v.z, ['#ff6a4d', '#ffffff', '#ffd23a'], 10, 1.2, .07); else if (!far) Blow.hit(me, v.x, v.y, v.z); }
  /* The blow of somebody else, so everybody sees it land. A shot shows it by itself */
  function seen(q, a) { const w = Arms.one(q.r, Arms.id0(q.wp)), t = a[0] === me ? figs.me : figs[others().find(o => o.presence.r === a[0])?.peer]; if (a[2] === 1 || !w || w.far || !t?.g.visible || pos.x > 500) return; const p = t.g.position; Blow.hit(q.r, p.x, p.y + .2, p.z); }
  /* Called for every other player after each change */
  function hear(p) {
    const q = p.presence, a = q.hit, h = q.hh; if (Array.isArray(a) && typeof a[1] == 'number' && heard[p.peer] !== a[1]) { const first = !(p.peer in heard); heard[p.peer] = a[1]; if (!first || Math.abs(Net.now() - a[1]) < 3000) seen(q, a); if (a[0] === me && (!first || Math.abs(Net.now() - a[1]) < 3000)) struck(p); }
    if (Array.isArray(h) && typeof h[1] == 'number' && told[p.peer] !== h[1]) { const first = !(p.peer in told); told[p.peer] = h[1]; const f = figs[p.peer], n = Math.max(0, Math.min(Food.MAX, num(h[2]) | 0)); if (first && Math.abs(Net.now() - h[1]) > 3000 || h[0] !== me) return; if (n) { if (f) Armory.pop(new THREE.Vector3(f.x, f.g.position.y + .75, f.z), '♥'.repeat(n), 'gold'); } else toast('You knocked out ' + nameOf(q.r) + '.'); }
  }
  function struck(p) {
    const q = p.presence, w = q.hit[2] === 1 ? q.rd === 1 && Pet.read(players[q.r]).pet?.s == 2 && { far: true, stats: [7] } : Arms.one(q.r, Arms.id0(q.wp)), f = figs[p.peer]; if (!w || !foot() || view != 'play' || !f || safeAt(me, pos.x, pos.z)) return; const d = Math.hypot(num(q.x) - pos.x, num(q.z) - pos.z); if (d > (w.far ? 8 : 2.2)) return;
    const name = nameOf(q.r); if (!Foes.hurtMe(power(w), () => { const c = Math.min(COST, Math.floor(my.credits)); my.credits -= c; return name + ' knocked you out. You woke up at home' + (c ? ' and lost ' + c + ' credits.' : '.'); })) return; const ko = Foes.koAt === last; say({ hh: [q.r, Net.now(), ko ? 0 : my.hl] }); if (!ok1 && !ko) { ok1 = true; toast(name + ' hit you!¦Take out your weapon to hit back, or go home. You are safe there and at the Lantern market.'); }
  }
  let ok1 = false;
  function set(v) { out = v; if (v) Fishing.put(false); Armory.bar?.(true); acts(); }
  /* The button of the menu puts away what is in your hands, rod or weapon. Taking them out is the round button, key F (swap in js/fishing.js) */
  btn.setAttribute('aria-pressed', true); btn.onclick = () => { Fishing.put(false); if (out) set(false); };
  function frame() { btn.classList.toggle('off', !out && !Fishing.rod || view != 'play'); if (out && !foot() && !(aboard && view != 'ride')) set(false); /* on a ship you keep it in your hand */ }
  return { aim, middle, open: openTo, petHit: t => hit(t, true), hit, hear, frame, set, power, get out() { return out; } };
})();
