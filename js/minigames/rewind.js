/* Playing one of the games in versus/ or clash/ together, without waiting for each other. No drawing and no internet in here: big-games.js does that.
   Every device works out the whole game by itself, from the same seed and the same buttons, so all of them see the same game.
   Your own buttons count at once. The buttons of others arrive a moment later: until then their last ones are used. When that turns out to be wrong,
   the game is wound back to that moment and played forward again, all within one frame.
   For this the rules may only use G.r() for chance, Exact for sums with angles, and nothing that is different on another device (see G.me in engine.js).
   Rewind.save(G) remembers everything a game knows, and Rewind.load(it) puts it back into the very same objects. What only drawing needs is kept out with Rewind.hide.
   Test it with: node tools/studio/together_test.js */
const Rewind = (() => {
  const hide = (o, ...keys) => { for (const k of keys) Object.defineProperty(o, k, { value: o[k], writable: true, configurable: true, enumerable: false }); };
  const PLAIN = Object.prototype;
  function save(G) {
    const seen = new Set([G]), todo = [G], out = []; const look = v => { if (v !== null && typeof v == 'object' && !seen.has(v)) { seen.add(v); todo.push(v); } };
    while (todo.length) { const o = todo.pop(), p = Object.getPrototypeOf(o); if (Array.isArray(o)) { const a = o.slice(); out.push([0, o, a]); for (const v of a) look(v); } else if (p === PLAIN) { const k = Object.keys(o), v = new Array(k.length); for (let i = 0; i < k.length; i++) look(v[i] = o[k[i]]); out.push([1, o, k, v]); } else if (o instanceof Map) { const a = [...o]; out.push([2, o, a]); for (const [k, v] of a) { look(k); look(v); } } else if (o instanceof Set) { const a = [...o]; out.push([3, o, a]); for (const v of a) look(v); } }
    return { out, r: G.r.s, rb: G.rb && G.rb.s, G };
  }
  function load(s) {
    for (const [t, o, a, v] of s.out) {
      if (t == 0) { o.length = a.length; for (let i = 0; i < a.length; i++) o[i] = a[i]; } else if (t == 2) { o.clear(); for (const [k, q] of a) o.set(k, q); } else if (t == 3) { o.clear(); for (const q of a) o.add(q); }
      else { const now = Object.keys(o); let same = now.length == a.length; if (same) for (let i = 0; i < a.length; i++) if (now[i] !== a[i]) { same = false; break; } if (!same) for (const k of now) delete o[k]; for (let i = 0; i < a.length; i++) o[a[i]] = v[i]; }
    }
    s.G.r.s = s.r; if (s.G.rb) s.G.rb.s = s.rb;
  }

  /* ---------- Buttons as short text: the stick, a, b and where you aim, and a tap on the stage behind it ---------- */
  const enc = i => { const q = v => Math.max(0, Math.min(30, Math.round((v || 0) * 15) + 15)), aim = i.aim == null ? 0 : 1 + ((Math.round((i.aim + Math.PI) / (2 * Math.PI) * 256) % 256) + 256) % 256; const c = (((q(i.x) * 31 + q(i.z)) * 4 + (i.a ? 1 : 0) + (i.b ? 2 : 0)) * 257 + aim).toString(36); return i.tap ? c + '_' + Math.round(i.tap.x * 50) + '_' + Math.round(i.tap.z * 50) + (i.tap.hold ? '_1' : '') : c; };
  const read = {}, CENTER = enc({}), small = v => Math.max(-20, Math.min(20, (parseInt(v, 10) || 0) / 50));
  const dec = c => { if (read[c]) return read[c]; const [s, x, z, h] = c.split('_'); let v = parseInt(s, 36); if (!(v >= 0 && v < 31 * 31 * 4 * 257)) v = parseInt(CENTER, 36); const aim = v % 257; v = Math.floor(v / 257); const ab = v % 4; v = Math.floor(v / 4); if (Object.keys(read).length > 5000) for (const k in read) delete read[k]; return read[c] = { x: (Math.floor(v / 31) - 15) / 15, z: (v % 31 - 15) / 15, a: !!(ab & 1), b: !!(ab & 2), aim: aim ? (aim - 1) / 256 * 2 * Math.PI - Math.PI : null, tap: x == null ? null : { x: small(x), z: small(z), hold: !!h }, drag: null, jumped: false }; };
  const bare = c => c.split('_')[0];

  /* ---------- One game that is played together ---------- */
  /* seats: the places of the real players. me: my place. Everything is counted in steps of 1/60 second. */
  function together(G, { seats, me }) {
    const EVERY = 8, KEEP = 240, log = {}, used = {}, known = {}, gone = {}, ack = {}; let n = 0, dirty = Infinity, snaps = [], replayed = 0; for (const s of seats) { log[s] = []; used[s] = []; known[s] = 0; gone[s] = Infinity; ack[s] = 0; }
    hide(G, 'feed', 'input', 'fx', 'spark', 'redo'); G.feed = G.players.map(() => dec(CENTER));
    /* Sparks that were already shown are not shown again when a moment is played for the second time */
    const flew = new Map(), spark = G.spark; if (spark) G.spark = (x, y, z, c, k) => { const id = n + ':' + Math.round(x) + ':' + Math.round(z); if (flew.has(id)) return; flew.set(id, n); if (flew.size > 300) for (const [q, at] of flew) if (at < n - 300) flew.delete(q); spark(x, y, z, c, k); };
    const code = (s, i) => i >= gone[s] ? 'bot' : i < known[s] ? log[s][i] : known[s] ? bare(log[s][known[s] - 1]) : CENTER;
    function one() { if (n % EVERY == 0) snaps.push({ n, s: save(G) }); for (const s of seats) { const c = code(s, n); used[s][n] = c; if (c == 'bot') G.players[s].bot = true; else { G.players[s].bot = false; G.feed[s] = dec(c); } } G.step(1 / 60); n++; }
    const api = {
      get n() { return n; }, known, gone, seats, me, get replayed() { return replayed; }, get steady() { let m = Infinity; for (const s of seats) m = Math.min(m, gone[s] < Infinity ? Math.max(known[s], gone[s]) >= gone[s] ? Infinity : known[s] : known[s]); return m; },
      /* My buttons for the next step, and that step */
      play(input) { const c = enc(input); log[me][n] = c; known[me] = n + 1; one(); },
      /* Buttons of somebody else, from step `from` on. Gives false when something in between is missing. */
      hear(s, from, text) { if (s === me || !(s in log)) return false; if (!(from >= 0) || from > known[s]) return false; let i = from; for (const part of String(text).split('.')) { const [c, k] = part.split('*'), times = k ? parseInt(k, 36) : 1; if (!c || !(times > 0) || i + times > 60 * 400) break; for (let j = 0; j < times; j++, i++) if (i >= known[s]) { log[s][i] = c; if (i < n && i < gone[s] && used[s][i] !== c) dirty = Math.min(dirty, i); } } known[s] = Math.max(known[s], i); return true; },
      heard(s, k) { if (s in ack && k > ack[s]) ack[s] = k; },
      /* From step k on a computer player takes this place */
      leave(s, k) { if (!(s in gone) || !(k >= 0) || k >= gone[s]) return; const was = gone[s]; gone[s] = k; if (k < n && used[s][Math.min(was, k)] !== 'bot') dirty = Math.min(dirty, k); },
      /* Winds back and plays again when something was different */
      mend() { if (dirty >= n) { dirty = Infinity; } else { const to = n; let i = snaps.length - 1; while (i > 0 && snaps[i].n > dirty) i--; if (!snaps[i] || snaps[i].n > dirty) { api.lost = true; dirty = Infinity; return; } n = snaps[i].n; load(snaps[i].s); snaps.length = i; dirty = Infinity; while (n < to) { one(); replayed++; } } const c = Math.min(n, api.steady) - KEEP; while (snaps.length > 2 && snaps[1].n <= c) snaps.shift(); },
      /* What others still need of my buttons, as text */
      tell() { let from = known[me]; for (const s of seats) if (s !== me && gone[s] == Infinity) from = Math.min(from, ack[s]); let out = [], len = 0, i = from; while (i < known[me]) { const c = log[me][i]; let j = i + 1; while (j < known[me] && log[me][j] === c) j++; const t = j - i > 1 ? c + '*' + (j - i).toString(36) : c; if ((len += t.length + 1) > 3000) break; out.push(t); i = j; } return { f: from, d: out.join('.') }; },
      lost: false
    };
    return api;
  }
  /* A short number for how a game stands, to compare devices */
  const mark = G => { let h = 7; const add = v => { h = Math.imul(h ^ Math.round((+v || 0) * 1e6), 16777619) + 11 | 0; }; add(G.t); for (const p of G.players) { add(p.x); add(p.z); add(p.y); add(p.score); add(p.hearts); } for (const f of Array.isArray(G.foes) ? G.foes : []) if (f.x != null && !f.team && f.hp != null) { add(f.x); add(f.z); add(f.hp); } add(G.r.s); for (const s of G.shots) { add(s.x); add(s.z); } return h; };
  return { save, load, hide, enc, dec, together, mark };
})();
if (typeof module != 'undefined') module.exports = Rewind;
