/* Players vs henchmen: the engine under all 50 games. Rules only, no drawing (that is stage.js), so games can be tested without a screen.
   A game puts itself on the list with Versus.add({ ... }):
     no, id      number and henchman                    n, how, keys   name, one line of rules, what the buttons do
     vs          [players, henchmen]                    twist, hard    what changes halfway, and what only happens on hard
     floor(t,G)  height and color of a tile             cam            'top' (default), 'side', 'race' or 'down'
     init(G)     set up G.s                             step(G, dt)    every 1/60 second
     bot(G, p)   what a computer player presses         time(G)        [won, text] when the time is up
     draw(G, d)  what to draw, see stage.js             hud(G)         short texts for the top of the screen
   Games with one player are a race when played together, and everybody sees the others in it (Ethan's wish). They are in G.guests, only for drawing: rules never use them.
     spot(G)     {x, y, z, f, e} that others get of you. Left out: your place on the stage. e is one number more, for what you carry and the like
     guest(G, q) sets q.x, q.y, q.z (and q.f) to where q is drawn. q.X, q.Y, q.Z, q.F and q.e are what they sent, q.k is their side: 1, -1, 2, -2 …, and q.wide says if the screen is wider than high
     lane        true when guest() already keeps people apart. Otherwise they start next to each other
     Use others(G) in draw for what belongs to them: a boat, a ball, wings
   Units: the stage is a circle of about 7, a player is .8 tall. y is up, z comes toward the viewer.
   Nothing is left to luck: everything random comes from G.r(), so the same seed is the same challenge for everyone.
   Playing together: `seats` are the places of real players and `me` is the place of the player at this device. Rules may use G.human (place 0) but never G.me,
   because G.me is another player on every device. Everything a player sees about themselves (cues, streak, stars, `hud`, `draw`) uses G.me. No Math.sin, cos, atan2 or hypot in rules, use Exact. */
if (typeof module != 'undefined') global.Exact = require('../exact.js');
const Versus = (() => {
  const PI = Math.PI, TAU = PI * 2, HEX = .42, W = HEX * Math.sqrt(3), games = [], hyp = Exact.hypot, cos = Exact.cos, sin = Exact.sin;
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), wrap = a => Exact.atan2(sin(a), cos(a)), mix = (a, b, k) => a + (b - a) * k, dist = (a, b) => hyp(a.x - b.x, a.z - b.z), near = (v, to, by) => v < to ? Math.min(to, v + by) : Math.max(to, v - by);
  const lots = s => { const f = () => { const s = f.s = f.s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; f.s = s; return f; }; /* f.s is where the row is now, so a game can be wound back (rewind.js) */
  const PAL = {
    mushroom: { a: '#4d6b34', b: '#5b7d3c', c: '#c8372f', low: '#22160e', hot: '#a06bff' }, greek: { a: '#cbbf9f', b: '#b9aa86', c: '#c4613a', low: '#28587a', hot: '#ffc23a' },
    china: { a: '#8a5a3a', b: '#774a2f', c: '#c8412c', low: '#173a33', hot: '#ffb52e' }, jungle: { a: '#587834', b: '#48682b', c: '#e2a33a', low: '#0f5560', hot: '#c8f04a' },
    desert: { a: '#dcac66', b: '#cc9a55', c: '#2f9c9a', low: '#7a4c22', hot: '#ffd34a' }, viking: { a: '#b4d2ee', b: '#96bbdd', c: '#b8392e', low: '#123f5e', hot: '#7fe0ff' },
    pirate: { a: '#8a6238', b: '#785230', c: '#e0b040', low: '#0c5570', hot: '#5fe0c0' }, volcano: { a: '#443a40', b: '#372f34', c: '#ff7a1f', low: ['#ff4a10', 1.5], hot: '#ff8a2a' },
    sky: { a: '#c6defc', b: '#a4c6f0', c: '#4d97d8', low: '#6aa9e0', hot: '#ffe14a' }, sea: { a: '#4a938e', b: '#3a7981', c: '#f0a4b4', low: '#062f47', hot: '#7ff0ff' } };
  /* Extra danger a player can switch on before a game. Each one adds to the reward. */
  const CURSES = { heart: ['One heart', 'One hit and you are out'], ice: ['Slippery', 'You slide when you stop'], rush: ['Rush', 'Everything is a quarter faster'], fog: ['Darkness', 'You only see what is close'] };
  const LEVELS = ['Easy', 'Normal', 'Hard'], INTRO = 3;

  /* ---------- Tiles ---------- */
  const FIND = {}, GRID = []; for (let i = -11; i <= 11; i++) for (let j = -11; j <= 11; j++) { const x = W * (i + j / 2), z = HEX * 1.5 * j, d = hyp(x, z); if (d < 7.05) { const t = { i, j, x, z, d, a: Exact.atan2(z, x), q: Math.max(Math.abs(i), Math.abs(j), Math.abs(i + j)), n: GRID.length }; GRID.push(t); FIND[i + ',' + j] = t; } }
  { const r = lots(4242); GRID.forEach(t => t.r = r()); }
  const DIRS = [[1, 0], [0, 1], [-1, 1], [-1, 0], [0, -1], [1, -1]];
  const cell = (x, z) => { const j = z / (HEX * 1.5), i = x / W - j / 2, k = -i - j; let a = Math.round(i), b = Math.round(j); const n = Math.round(k), da = Math.abs(a - i), db = Math.abs(b - j), dn = Math.abs(n - k); if (da > db && da > dn) a = -b - n; else if (db > dn) b = -a - n; return [a, b]; };

  function create(game, o = {}) {
    const L = o.level ?? 1, seed = o.seed ?? 7, r = lots(seed * 131 + games.indexOf(game) * 977 + L), curse = o.curses || {}, realm = game.realm, pal = PAL[realm], tiles = GRID.map(t => ({ ...t, h: 0, c: pal.a, mark: null })), by = {}; tiles.forEach(t => by[t.i + ',' + t.j] = t);
    const G = { game, L, r, realm, pal, tiles, t: -INTRO, len: game.len || 45, R: game.R || 6.3, players: [], foes: [], shots: [], warns: [], walls: [], pops: [], timers: [], s: {}, twist: false, last: false, over: false, won: false, text: '', hearts: curse.heart ? 1 : game.hearts || [4, 3, 3][L], curse, streak: 0, best: 0, dark: curse.fog ? .75 : 0, shake: 0, cueT: 0, cueText: '', mood: 0, watch: !!o.watch };
    G.at = (x, z) => { const [a, b] = cell(x, z); return by[a + ',' + b]; }; G.tile = (i, j) => by[i + ',' + j]; G.nb = t => DIRS.map(d => by[(t.i + d[0]) + ',' + (t.j + d[1])]).filter(Boolean);
    G.int = n => Math.floor(r() * n); G.pick = a => a[Math.floor(r() * a.length)]; G.shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = G.int(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    /* How fast everything goes: faster on higher levels, faster as time passes, and once more in the last stand */
    G.pace = () => [.92, 1.12, 1.34][L] * (1 + .32 * clamp(G.t / G.len)) * (G.last ? 1.15 : 1) * (curse.rush ? 1.25 : 1);
    G.after = (s, f) => { G.timers.push({ t: G.t + s, f }); }; G.cue = (text, good, s = 1.6) => { G.cueText = text; G.good = good; G.cueT = s; }; G.pop = (x, z, text, c = '#ffffff', y = 1.3) => { G.pops.push({ x, z, y, text, c, t: 0 }); if (G.pops.length > 14) G.pops.shift(); };
    G.alive = () => G.players.filter(p => !p.out); G.live = () => G.foes.filter(f => !f.out); G.closest = (q, list) => { let b = null, m = 1e9; for (const p of list) { const d = dist(p, q); if (d < m) { m = d; b = p; } } return b; };
    G.end = (won, text) => { if (G.over) return; G.over = true; G.won = won; G.text = text; G.endT = G.t; G.shots = []; G.warns = []; for (const f of G.foes) if (!f.out || won) f.do(won ? 'lose' : 'win'); const star = G.foes[0]; star && star.say(won ? 'lose' : 'win'); };

    /* ---------- Players ---------- */
    const [np, nf] = game.vs; for (let i = 0; i < np; i++) { const a = PI / 2 + (i ? (i % 2 ? 1 : -1) * Math.ceil(i / 2) * Math.min(.5, 4.4 / np) : 0), R0 = game.start ?? 4.2; G.players.push({ i, x: cos(a) * R0, z: sin(a) * R0, y: 0, vx: 0, vz: 0, vy: 0, f: PI, hearts: G.hearts, inv: 0, hurt: 0, stun: 0, dash: 0, cool: 0, score: 0, hits: 0, out: false, bot: G.watch || !(o.seats || [0]).includes(i), in: { x: 0, z: 0, a: false, b: false }, was: {}, ground: true, lag: 0, act: 0, kx: 0, kz: 0, skill: [.93, .9, .92][L] - .025 * i }); }
    G.me = G.players[o.me ?? 0]; for (const p of G.players) { p.x0 = p.x; p.z0 = p.z; }
    G.home = p => { p.x = p.x0; p.z = p.z0; p.y = 0; p.vx = p.vz = p.vy = 0; };
    /* A player is hit: loses a heart, is thrown back and cannot be hit again for a moment */
    G.hit = (p, x = 0, z = 0, n = 1) => { if (p.inv > 0 || p.out || G.over || G.t < 0) return false; p.hearts -= n; p.hits++; p.inv = 1.4; p.hurt = .45; p.stun = Math.max(p.stun, .3); const d = hyp(p.x - x, p.z - z) || 1; p.kx = (p.x - x) / d * 3.4; p.kz = (p.z - z) / d * 3.4; if (p === G.me) { G.streak = 0; G.shake = .35; } G.pop(p.x, p.z, p.hearts > 0 ? '-1' : 'Out!', '#ff6a4d'); if (p.hearts <= 0) p.out = true; if (!G.alive().length) G.end(false, game.lost || 'Everyone is out.'); return true; };
    /* A point for a player. Points in a row without being hit build a streak. */
    G.score = (p, n = 1, text) => { p.score += n; if (p === G.me && n > 0) { G.streak += n; G.best = Math.max(G.best, G.streak); } G.pop(p.x, p.z, text || (n > 0 ? '+' + n : '' + n), n > 0 ? '#ffe07a' : '#ff6a4d'); }; G.total = () => G.players.reduce((s, p) => s + p.score, 0);

    /* ---------- Henchmen ---------- */
    G.foe = (o = {}) => { const f = { id: game.id, i: G.foes.length, x: 0, z: 0, y: 0, f: 0, s: .75, hp: 1, inv: 0, out: false, touch: 0, vx: 0, vz: 0, move: { name: 'enter', n: 0 }, ...o };
      f.do = (name, d) => { f.move = { name, d, n: f.move.n + 1 }; }; f.say = k => { f.line = { k, n: (f.line?.n || 0) + 1 }; };
      /* A move that lands: name, how long it takes, and what happens at that moment */
      f.strike = (name, d, fn) => { f.do(name, d); G.after(d * .54, () => { if (!f.out && !G.over) fn(); }); }; f.turn = (x, z, dt, k = 8) => { if (hyp(x - f.x, z - f.z) > .05) f.f += wrap(Exact.atan2(x - f.x, z - f.z) - f.f) * Math.min(1, dt * k); };
      f.go = (x, z, v, dt) => { const d = hyp(x - f.x, z - f.z); if (d < .02) return true; const s = Math.min(d, v * dt); f.x += (x - f.x) / d * s; f.z += (z - f.z) / d * s; f.turn(x, z, dt); return d < v * dt * 1.5; };
      f.hurt = (n = 1) => { if (f.inv > 0 || f.out || G.over) return false; f.hp -= n; f.inv = f.wait ?? .8; if (f.hp <= 0) { f.out = true; f.do('lose'); f.goneT = G.t; } else f.do('hurt'); return true; }; G.foes.push(f); return f; };

    /* ---------- Dangers ---------- */
    /* A red circle that fills up. When it is full, everyone inside is hit. */
    G.warn = (x, z, R, life, fn, o = {}) => { G.warns.push({ x, z, r: R, life, t: 0, fn, ...o }); };
    G.shot = o => { const s = { x: 0, z: 0, y: .5, vx: 0, vz: 0, vy: 0, g: 0, r: .22, c: pal.hot, life: 6, at: 'p', ...o }; G.shots.push(s); return s; };
    G.floor = (x, z) => { const t = G.at(x, z); return t ? t.h : hyp(x, z) < 7 ? 0 : -9; };
    G.wall = (x, z, R) => { const w = { x, z, r: R }; G.walls.push(w); return w; };
    function shots(dt) {
      for (const s of G.shots) { s.life -= dt; s.vy -= s.g * dt; s.x += s.vx * dt; s.z += s.vz * dt; s.y += s.vy * dt; if (s.step) s.step(s, dt); if (s.dead) continue;
        if (s.wall !== false) for (const w of G.walls) if (hyp(s.x - w.x, s.z - w.z) < w.r + s.r * .5) { if (s.bounce > 0) { s.bounce--; const nx = (s.x - w.x), nz = (s.z - w.z), d = hyp(nx, nz) || 1, k = 2 * (s.vx * nx + s.vz * nz) / d / d; s.vx -= k * nx; s.vz -= k * nz; } else s.life = 0; }
        if (s.at == 'p' || s.at == 'both') for (const p of G.players) if (!p.out && p.inv <= 0 && hyp(p.x - s.x, p.z - s.z) < s.r + .27 && Math.abs(p.y + .4 - s.y) < s.r + .45) { if (s.meet ? s.meet(p, s) : (G.hit(p, s.x - s.vx, s.z - s.vz), true)) { s.life = 0; break; } }
        if (s.at == 'f' || s.at == 'both') for (const f of G.foes) if (!f.out && hyp(f.x - s.x, f.z - s.z) < s.r + (f.body || .5)) { if (s.foe ? s.foe(f, s) : (f.hurt(), true)) { s.life = 0; break; } }
        if (s.g && s.y < G.floor(s.x, s.z) + .1 && s.vy < 0) { s.land && s.land(s); s.life = Math.min(s.life, 0); } else if (hyp(s.x, s.z) > (s.far || 7.4)) { if (s.bounce > 0) { s.bounce--; const d = hyp(s.x, s.z), nx = s.x / d, nz = s.z / d, k = 2 * (s.vx * nx + s.vz * nz); if (k > 0) { s.vx -= k * nx; s.vz -= k * nz; } } else s.life = 0; } }
      G.shots = G.shots.filter(s => s.life > 0 && !s.dead);
    }
    function move(p, dt) {
      const i = p.in, still = p.stun > 0, v = (game.speed || 3.3) * (p.slow ?? 1) * (p.dash > 0 ? 2.5 : 1); let ix = still ? 0 : i.x, iz = still ? 0 : i.z; const n = hyp(ix, iz); if (n > 1) { ix /= n; iz /= n; } if (p.dash > 0) { ix = p.dx; iz = p.dz; }
      const k = Math.min(1, dt * (curse.ice || game.ice ? 2.6 : 14)); p.vx += (ix * v - p.vx) * k; p.vz += (iz * v - p.vz) * k; const drag = Math.max(0, 1 - dt * 5); p.kx *= drag; p.kz *= drag; let x = p.x + (p.vx + p.kx + (p.wx || 0)) * dt, z = p.z + (p.vz + p.kz + (p.wz || 0)) * dt;
      const solid = (a, b, c) => { const q = .22; let ex = x - a, ez = z - b, d = hyp(ex, ez); if (d < c + q && d > 1e-4) { x = a + ex / d * (c + q); z = b + ez / d * (c + q); } }; for (const w of G.walls) solid(w.x, w.z, w.r); const t0 = G.at(p.x, p.z), from = Math.max(p.y, t0 ? t0.h : 0); const T = G.at(x, z); if (T) for (const q of [T, ...G.nb(T)]) if (q.h > from + .38) solid(q.x, q.z, .38);
      if (!game.edge) { const d = hyp(x, z); if (d > G.R) { x *= G.R / d; z *= G.R / d; } } p.x = x; p.z = z; if (n > .15 && p.dash <= 0 && !still) p.f += wrap(Exact.atan2(ix, iz) - p.f) * Math.min(1, dt * 16);
      const g = G.floor(p.x, p.z); if (p.ground && g < p.y - .42) p.ground = false; if (p.ground) { p.y += (g - p.y) * Math.min(1, dt * 18); } else { p.vy -= 16 * dt; p.y += p.vy * dt; if (p.y <= g && g > -.7 && p.vy <= 0 && p.y > g - .6) { p.y = g; p.vy = 0; p.ground = true; game.land && game.land(G, p); } if (p.y < -1.1) G.fell(p); }
      if (p.ground && g > -.5) { p.sx = p.x; p.sz = p.z; }
    }
    /* Someone fell off the stage or into a hole */
    G.fell = p => { if (p.out) return; if (game.fell) { if (game.fell(G, p)) return; } p.inv = 0; G.hit(p, p.x, p.z); if (p.out) { p.y = -3; return; } const ok = G.tiles.filter(t => t.h > -.3 && t.h < .3 && t.d < 5.6 && !t.bad), b = G.closest({ x: p.x * .8, z: p.z * .8 }, ok.length ? ok : G.tiles); p.x = b.x; p.z = b.z; p.y = 1.2; p.vy = 0; p.ground = false; p.kx = p.kz = p.vx = p.vz = 0; p.inv = 1.8; };

    /* ---------- Computer players ---------- */
    /* How dangerous a spot is, tt seconds from now */
    G.danger = (x, z, tt, p) => { let c = 0; for (const w of G.warns) { const left = w.life - w.t; if (!w.soft && left < tt + 1 && hyp(x - w.x, z - w.z) < w.r + .35) c += 6; } for (const s of G.shots) if ((s.at == 'p' || s.at == 'both') && !s.good) { const sx = s.x + s.vx * tt, sz = s.z + s.vz * tt, D = hyp(x - sx, z - sz); if (D < s.r + .75) c += 5 * (1 - D / (s.r + .8)) + 1; } for (const f of G.foes) if (!f.out && f.touch) { const D = hyp(x - f.x - (f.vx || 0) * tt, z - f.z - (f.vz || 0) * tt); if (D < f.touch + .6) c += 6 * (1 - D / (f.touch + .9)); } if (game.edge || game.holes) { const t = G.at(x, z); if (!t || t.h < -.4 || t.bad) c += 9; } if (hyp(x, z) > G.R) c += 2; return c + (game.danger ? game.danger(G, x, z, tt, p) : 0); };
    /* Walks toward a spot while staying out of danger */
    G.steer = (p, gx, gz, o = {}) => { if (G.t < p.lag) { if (p.go2) { p.in.x = p.go2[0]; p.in.z = p.go2[1]; } return; } p.lag = G.t + .07 + .05 * r(); const v = (game.speed || 3.3) * (p.slow ?? 1); let best = 1e9, bx = 0, bz = 0; for (let k = -1; k < 14; k++) { const a = k * TAU / 14, dx = k < 0 ? 0 : cos(a), dz = k < 0 ? 0 : sin(a); let c = 0; for (const tt of [.14, .32, .6]) { const x = p.x + dx * v * tt, z = p.z + dz * v * tt; c += G.danger(x, z, tt, p) * (tt < .2 ? 1.4 : 1); if (tt < .4) for (const w of G.walls) if (hyp(x - w.x, z - w.z) < w.r + .2) c += tt < .2 ? 3 : 1; } c += hyp(p.x + dx * v * .32 - gx, p.z + dz * v * .32 - gz) * (o.w ?? 1.1); if (dx * p.in.x + dz * p.in.z > .8) c -= .12; if (r() > p.skill + .06) c += r() * 3; if (c < best) { best = c; bx = dx; bz = dz; } } const d = hyp(gx - p.x, gz - p.z), k = d < .25 && best < 1 ? d * 3 : o.slow ?? 1; p.in.x = bx * k; p.in.z = bz * k; p.go2 = [p.in.x, p.in.z]; p.risk = best; };
    G.go = (p, x, z, k = 1) => { const d = hyp(x - p.x, z - p.z); if (d < .08) { p.in.x = p.in.z = 0; return true; } const m = Math.min(1, d * 4) * k; p.in.x = (x - p.x) / d * m; p.in.z = (z - p.z) / d * m; return d < .25; };
    /* Presses a button for one moment */
    G.press = (p, b = 'a') => { if (!p.was[b]) p.in[b] = true; }; G.lucky = (p, k = 1) => r() < 1 - (1 - p.skill) * k;

    /* ---------- One step ---------- */
    G.human = G.players[0]; G.input = { x: 0, z: 0, a: false, b: false };
    G.step = dt => {
      G.t += dt; G.shake = Math.max(0, G.shake - dt); if (G.cueT > 0) G.cueT -= dt; for (const q of G.pops) q.t += dt; G.pops = G.pops.filter(q => q.t < 1.1); if (G.over) { for (const p of G.players) if (!p.out && !game.free && p.y > 0) p.y = Math.max(0, p.y - dt * 3); return; } if (G.t < 0) { if (!G.hello && G.t > -INTRO + .2) { G.hello = true; G.foes[0] && G.foes[0].say('enter'); } return; }
      if (!G.begun) { G.begun = true; for (const f of G.foes) if (f.move.name == 'enter') f.do('idle'); game.begin && game.begin(G); }
      if (!G.twist && G.t > G.len * .45) { G.twist = true; G.banner = { a: 'Twist!', b: game.twist, t: G.t }; for (const f of G.live()) if (!f.busy) f.do('roar'); G.foes[0] && G.foes[0].say('threat'); game.onTwist && game.onTwist(G); }
      if (!G.last && G.t > G.len - 10) { G.last = true; G.banner = { a: 'Last stand!', b: 'Ten seconds. Everything speeds up.', t: G.t }; game.onLast && game.onLast(G); }
      for (const q of G.timers) if (q.t <= G.t) { q.done = true; if (!G.over) q.f(); } G.timers = G.timers.filter(q => !q.done);
      for (const p of G.players) { p.inv = Math.max(0, p.inv - dt); p.hurt = Math.max(0, p.hurt - dt); p.stun = Math.max(0, p.stun - dt); p.dash = Math.max(0, p.dash - dt); p.cool = Math.max(0, p.cool - dt); p.act = Math.max(0, p.act - dt); if (p.out) { p.in.x = p.in.z = 0; continue; }
        if (p.bot) { p.in.a = p.in.b = false; p.in.tap = null; game.bot(G, p, dt); } else Object.assign(p.in, G.feed ? G.feed[p.i] : G.input); const can = p.stun <= 0; p.tap = can && p.in.a && !p.was.a; p.tap2 = can && p.in.b && !p.was.b; p.was = { a: p.in.a, b: p.in.b };
        /* A flick of the stick in one of four directions: 0 right, 1 down, 2 left, 3 up */
        { const m = hyp(p.in.x, p.in.z); p.flick = null; if (m > .55 && !p.held) { p.held = true; p.flick = Math.abs(p.in.x) > Math.abs(p.in.z) ? (p.in.x > 0 ? 0 : 2) : (p.in.z > 0 ? 1 : 3); } else if (m < .3) p.held = false; }
        if (game.free) continue; if (game.jump && p.tap && p.ground) { p.vy = game.jump === true ? 4.9 : game.jump; p.ground = false; p.tap = false; }
        if ((game.jump ? p.tap2 : game.dash && p.tap) && p.cool <= 0 && hyp(p.in.x, p.in.z) > .2) { const m = hyp(p.in.x, p.in.z); p.dash = .17; p.cool = 1; p.dx = p.in.x / m; p.dz = p.in.z / m; } move(p, dt); if (p.out && G.over) return; }
      for (const f of G.foes) f.inv = Math.max(0, f.inv - dt);
      game.step(G, dt); if (G.over) return; shots(dt);
      for (const w of G.warns) { w.t += dt; if (w.t >= w.life && !w.done) { w.done = true; if (!w.soft) for (const p of G.players) if (!p.out && hyp(p.x - w.x, p.z - w.z) < w.r + .1 && !(w.low && p.y > .3)) G.hit(p, w.x, w.z); w.fn && w.fn(w); } } G.warns = G.warns.filter(w => !w.done);
      for (const f of G.foes) if (!f.out && f.touch && !game.free) for (const p of G.players) if (!p.out && hyp(p.x - f.x, p.z - f.z) < f.touch && p.y < 1) G.hit(p, f.x, f.z);
      if (!G.over && G.t >= G.len) { const e = game.time ? game.time(G) : [true, 'You lasted all ' + G.len + ' seconds.']; G.end(e[0], e[1]); }
    };
    if (game.floor) for (const t of tiles) { const e = game.floor(t, G); t.h = e[0]; t.c = e[1]; t.h0 = t.h; t.c0 = t.c; } else for (const t of tiles) { t.c = t.r < .5 ? pal.a : pal.b; t.h0 = 0; t.c0 = t.c; }
    G.nf = nf; game.init(G);
    /* 1 star for winning, 2 with at most one hit, 3 without a hit. Games without hearts say it themselves. */
    G.stars = () => !G.won ? 0 : G.me.out || np > 1 && !G.me.score && G.total() > 2 ? 1 : game.stars ? game.stars(G) : G.me.hits < 1 ? 3 : G.me.hits < 2 ? 2 : 1;
    return G;
  }
  /* The others in a race who can be seen right now, and a place next to you for games where everybody stands still */
  const others = G => (G.guests || []).filter(q => q.on), beside = (q, gap, back = .3) => { q.x = q.X + q.k * gap; q.y = q.Y; q.z = q.Z - back * Math.abs(q.k); };
  const add = (realm, list) => list.forEach(g => { g.realm = realm; games.push(g); });
  return { add, others, beside, create, games, CURSES, LEVELS, PAL, INTRO, HEX, W, GRID, cell, clamp, wrap, mix, dist, near, lots, TAU };
})();
if (typeof module != 'undefined') module.exports = Versus;
