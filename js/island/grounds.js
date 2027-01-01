/* The stage of the Arena becomes a realm (Ethan's pick "The stage becomes a realm"). The tiles flip over into the ground of a realm, and then its plants grow along the edge.
   A game against a henchman shows the realm of that henchman, a weapon game the one its colors belong to. While nobody plays, the temple floor and the ten realms take turns,
   by the shared clock, so everyone sees the same. The hills are steps you can walk over, and the plants stand where nobody can walk. Only for the eyes: no rule of a game reads this.
     Grounds.shape(r)     the ground of realm r, for Colosseum.stage
     Grounds.grow(r, how) lets the plants of realm r grow: 'walk' for people on the stage, 'game' behind a game, 'low' beside a game seen from the side. null takes them away */
const Grounds = (() => {
  const S = Math.sin, C = Math.cos, LAND = [['#3f7d4c', '#56945a', '#c9b98e', '#1f6a78', '#a58c6a'], ['#a9ad62', '#bdb873', '#ecdcb4', '#2a7fb0', '#d8c79e'], ['#86a95a', '#9bbd68', '#dcc99c', '#2a7f88', '#c9b78a'], ['#4c8038', '#5f9640', '#d9c186', '#1c7f8a', '#b59a62'], ['#dfb06a', '#e8bf7c', '#efd39b', '#2a92a8', '#c99a58'], ['#c3d3df', '#aebfcd', '#8f959a', '#3a6a94', '#9a9890'], ['#93a653', '#a9b662', '#e6cd95', '#1a86a0', '#d3b57c'], ['#4a4142', '#5b4c4a', '#342f33', '#ff5a1a', '#7a6460'], ['#8cc266', '#a5d47a', '#e8dcc0', '#5aa4e4', '#e2d3a4'], ['#5b9a94', '#478088', '#c9b88a', '#1a6a90', '#d8c79a']];
  /* Which plants, the tall ones first. Tall ones stand at every third place */
  const TALL = [['tall', 'trio'], ['cypress', 'olive'], ['cherry', 'bamboo'], ['giant', 'palm'], ['oasis', 'palm'], ['mount', 'birch'], ['palm', 'palm2'], ['ember', 'spikes'], ['pinkt', 'goldt'], ['coralr', 'tallk']], SMALL = [['fern', 'curls', 'lights', 'trio2'], ['lavender', 'bush', 'pots'], ['peony', 'pine', 'rocks'], ['broad', 'flower', 'stone'], ['cactus', 'round', 'dry', 'pots'], ['heath', 'berry', 'stump', 'pine'], ['shells', 'bush', 'loot'], ['flower', 'spikes', 'stone'], ['cbush', 'dandy', 'crys'], ['tubes', 'brain', 'anem', 'conch']];
  const HEX = .727, near = (p, x, z, n) => Math.max(0, Math.round(n - Math.hypot(p.x - x, p.z - z) / HEX)), RIM = .05;
  const DIM = .62, tone = c => Array.isArray(c) ? [c[0], c[1] * DIM] : [c, DIM], shape = r => p => { const [h, c] = plan(r, p); return [h, tone(c)]; }, plan = (r, p) => { const [a, b, way, water, edge] = LAND[r]; if (p.d > 6.95) return [RIM, p.r < .5 ? edge : a]; const pond = near(p, -3.7, 2.1, 2.6); if (pond) return [-.05 * pond, r == 7 ? [water, 1.5] : [water, 1.15]]; const hill = Math.max(near(p, 3.7, -3.1, 4.2), near(p, -4.0, -3.3, 3.2)); return [.05 * hill, !hill && Math.abs(p.x - 1.1 * S(p.z * .55)) < .62 ? way : p.r < .45 ? a : b]; };
  const sets = {}; let cur = null;
  function make(r, how) {
    const P = Homes.plants(r), id = n => P.findIndex(p => p.id == n), list = [], N = 23, tall = TALL[r].map(id).filter(k => k >= 0), small = SMALL[r].map(id).filter(k => k >= 0); let n = 0;
    for (let i = 0; i < N; i++) { const a = TAU / 4 + .36 + (i + .5) / N * (TAU - .72), z = S(a), big = i % 3 == 1; if (how == 'game' && z > .45 || how == 'low' && (z > -.2 || big)) continue; const L = big ? tall : small; if (!L.length) continue; const k = L[n++ % L.length], s = (big ? .85 : 1.05) / Math.max(big ? 1.6 : .55, P[k].size || 1) * (how == 'walk' ? big ? 2.7 : 1.25 : big ? 2.2 : 1), d = 7.18 + (i % 2) * .1; list.push({ k, x: C(a) * d, y: ARENA_Y + RIM - .02, z: z * d, s: 0, s1: s * (.88 + .12 * S(i * 5)), r: i * 2.4 }); }
    const f = Homes.flora({ i: r, S: 1 }, list); f.g.visible = false; scene.add(f.g); return { f, list, t: 0, on: false };
  }
  function grow(r, how) { const key = r == null ? null : r + how; if (key === cur) return; if (cur && sets[cur]) { sets[cur].on = false; sets[cur].t = 0; } cur = key; if (!key) return; const q = sets[key] = sets[key] || make(r, how); q.on = true; q.t = 0; q.how = how; }
  const back = u => { u = Math.max(0, Math.min(1, u)); return 1 + 2.4 * (u - 1) ** 3 + 1.4 * (u - 1) ** 2; };
  function frame(dt) {
    for (const k in sets) { const q = sets[k]; if (!q.on && !q.f.g.visible) continue; if (q.on && q.t > 4.4) { q.f.update(q.how == 'walk' ? 'walk' : 'sail', 0, 0); continue; } q.t += calm ? 9 : dt; let most = 0; q.list.forEach((o, i) => { o.s = q.on ? o.s1 * back((q.t - 1.7 - i * .06) / .6) : Math.max(0, Math.min(o.s, o.s1 * (1 - q.t / .45))); if (q.on && q.t < 1.7 + i * .06) o.s = 0; most = Math.max(most, o.s); }); q.f.g.visible = most > 0; q.f.update(q.how == 'walk' ? 'walk' : 'sail', 0, 0, true); if (q.on && q.t > 4.4 || !q.on && !most) shade(); }
  }
  /* Whose turn it is while nobody plays: half a minute the temple, a minute and a half a realm */
  const turn = () => { const n = Math.floor(Net.now() / 120000), u = Net.now() % 120000; return u < 30000 ? null : n % 10; };
  const PALS = { forest: 0, marble: 1, wood: 2, sand: 4, ice: 5, lava: 7, sky: 8, sea: 9 }, edge = (r, p) => [0, r == null ? p.r < .5 ? '#303a5c' : '#262e4c' : tone(LAND[r][p.r < .5 ? 4 : 0])];
  return { shape, grow, frame, turn, PALS, edge, PLANTS: r => [TALL[r], SMALL[r]] };
})();
