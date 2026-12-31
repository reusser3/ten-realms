/* The seven weapon skills, one for each kind of weapon. Ideas approved by Ethan (Training tab of the ideas page, tools/studio/pets).
   You raise them with the sixty training games (js/ways.js and js/yard). The master trial is three of those games in a row. It masters the skill, and unlocks the trick of your realm (TRICKS) for those weapons.
   Skills only count against critters on your own island. Never in the Arena and never against other players: there every weapon and player is equal.
   Saved as my.sk: for each skill [level 0 to 10, points toward the next, 1 if mastered]. */
const Training = (() => {
  const T = THREE, K = Kit, S = Math.sin, C = Math.cos, PI = Math.PI, V = (x, y, z) => new T.Vector3(x, y, z), cl = (v, a, b) => Math.max(a, Math.min(b, v)), MAX = 10, need = l => 20 + 10 * l;
  const IDS = ['Q', 'H', 'L', 'T', 'S', 'B', 'M'];
  /* name, what a higher level gives (n is the level) */
  const SK = {
    Q: ['Quick blades', n => 'Every hit in a row does ' + n * 2 + '% more, up to 5 in a row.'],
    H: ['Heavy hitters', n => 'You are ready for the next swing ' + n * 3 + '% sooner.'],
    L: ['Long reach', n => 'Hits with the tip do ' + n * 6 + '% more.'],
    T: ['Throwing', n => 'You throw ' + n * 4 + '% farther and hit ' + n * 2 + '% harder.'],
    S: ['Bows and shooters', n => 'Your aim is steadier: ' + n * 4 + '% more damage.'],
    B: ['Blasters', n => 'Your blast also hits critters close by, for ' + n * 5 + '% of the damage.'],
    M: ['Magic', n => 'You wait ' + n * 3 + '% less between spells.']
  };
  /* What a mastered skill adds, by realm: name, what it does */
  const TRICKS = [['Sleepy spores', 'hits make critters slow for a moment'], ['Hero’s third', 'every third hit in a row lands harder'], ['Flow', 'every hit without a miss makes you a bit faster'], ['Pounce', 'hits you make from a jump do more'], ['Sand in the eyes', 'every third hit makes a critter miss its next attack'], ['Big shove', 'every third hit knocks a critter back'], ['Double trouble', 'every third hit counts twice'], ['Burn', 'hits keep burning for a moment'], ['Updraft', 'every third hit tosses a critter up'], ['Riptide', 'hits pull a critter closer to you']];
  /* The weapons of every skill */
  const W = {}; for (const [k, l] of Object.entries({
    Q: 'twig thorn gladius serpent sunblade dao fan jade machete jaguar dagger scimitar khopesh vsword frost cutlass shark krakenb ember featherb rainbow starsaber swordf eel',
    H: 'mace acorn labrys obsidian tiki scarab axe1 runeh raven baxe anchorh smith baxe2 flail molten stormh coralclub clawh',
    L: 'scythe spear staff halberd quetzal jackal vane trid',
    T: 'javelin discus darts meteor bolas boomer knives taxe harpoon coals plane chakram starfs',
    S: 'sling vbow moonbow ballista repeater pbow hornbow longbow flint firebow harpbow manta',
    B: 'pipe puffl rockets dcannon piranha firepot horn bomb blunder deckc steam mortar balloong bubble puffer',
    M: 'glow zeus idolm lampm sunstaff aurora lantern phoenix comet pearl'
  })) for (const id of l.split(' ')) W[id] = k;
  const kindOf = w => W[w.id] || 'Q';
  const read = o => ({ sk: IDS.map((_, i) => { const a = o?.sk?.[i], l = cl(num(a?.[0]) | 0, 0, MAX); return [l, cl(num(a?.[1]) | 0, 0, need(l)), a?.[2] ? 1 : 0]; }), ...Ways.read(o) });
  const skill = k => my.sk[IDS.indexOf(k)], yardLevel = () => pos.x > 500 ? num((baseOf(pos.x) === me ? my : players[baseOf(pos.x)])?.plots?.[plotOf(pos.x)]?.l, 1) : 0;
  function learn(k, n) { const s = skill(k); if (s[0] >= MAX) return 0; let up = 0; s[1] += n; while (s[0] < MAX && s[1] >= need(s[0])) { s[1] -= need(s[0]); s[0]++; up++; } if (s[0] >= MAX) s[1] = 0; save(); return up; }

  /* ---------- Shapes ---------- */
  const made = {}, G0 = (g, c, x = 0, y = 0, z = 0, f) => K.add(g, c, x, y, z, f);
  const dark = (c, k = .7) => '#' + new T.Color(c).multiplyScalar(k).getHexString(), SHAPE = {
    ball: c => { K.ball(.17, c, 0, .17, 0); G0(new T.TorusGeometry(.172, .018, 6, 22), dark(c), 0, .17, 0); }, orb: c => { K.ball(.13, [c, 1.35], 0, .16, 0); G0(new T.TorusGeometry(.2, .014, 6, 26), [c, 1.2], 0, .16, 0, o => o.rotation.x = 1.2); },
    leaf: c => { for (const s of [-1, 1]) K.ball(.12, c, s * .035, .15, 0, .62, 1.25, .14); K.rod([0, .02, 0], [0, .3, 0], .009, dark(c)); }, disc: c => { G0(new T.CylinderGeometry(.21, .21, .045, 26).rotateX(PI / 2), c, 0, .22, 0); G0(new T.CylinderGeometry(.13, .13, .05, 22).rotateX(PI / 2), '#fff4dc', 0, .22, .005); G0(new T.CylinderGeometry(.06, .06, .055, 18).rotateX(PI / 2), dark(c), 0, .22, .01); },
    shroom: c => { K.cyl(.06, .08, .2, '#f0e2c8', 0, 0, 0, 12); K.ball(.18, c, 0, .22, 0, 1, .7, 1); for (let i = 0; i < 6; i++) K.ball(.03, '#fff3e0', S(i * 1.9) * .12, .29 - .03 * (i % 2), C(i * 1.9) * .12, 1, .6, 1); }, nut: c => { K.ball(.17, c, 0, .17, 0, .9, 1.1, .9); K.ball(.175, dark(c), 0, .25, 0, .95, .5, .95); K.cyl(.015, .02, .08, dark(c, .5), 0, .32, 0, 6); },
    stalk: c => { K.cyl(.04, .05, .62, c, 0, 0, 0, 9); for (let i = 0; i < 4; i++) { K.cyl(.05, .05, .02, dark(c), 0, .13 + .14 * i, 0, 9); K.ball(.07, c, (i % 2 ? .09 : -.09), .2 + .13 * i, 0, 1.2, .3, .6); } }, snake: c => { for (let i = 0; i < 9; i++) K.ball(.075 - .004 * i, i % 2 ? c : dark(c, .85), S(i * .8) * .06, .06 + .055 * i, 0); K.ball(.085, c, 0, .56, .04, 1, .8, 1.25); for (const s of [-1, 1]) K.ball(.017, '#1a1210', s * .045, .59, .12); },
    dummy: c => { K.cyl(.02, .026, .14, '#7a5230', 0, 0, 0, 7); K.cyl(.1, .085, .24, c, 0, .12, 0, 13); for (const y of [.17, .29]) G0(new T.TorusGeometry(.097, .011, 6, 16).rotateX(PI / 2), '#8a3a24', 0, y, 0); K.ball(.08, c, 0, .44, 0); K.rod([-.2, .29, 0], [.2, .29, 0], .021, dark(c, .85)); for (const s of [-1, 1]) K.ball(.013, '#2a1a10', s * .03, .46, .073); K.cone(.1, .1, '#8a3a24', 0, .5, 0, 11); },
    barrel: c => { K.cyl(.13, .13, .3, c, 0, 0, 0, 14); K.cyl(.15, .15, .14, c, 0, .08, 0, 14); for (const y of [.05, .25]) G0(new T.TorusGeometry(.137, .012, 6, 20).rotateX(PI / 2), '#5a626c', 0, y, 0); }, log: c => { G0(new T.CylinderGeometry(.13, .13, .34, 14), c, 0, .17, 0); for (const y of [0, .335]) G0(new T.CylinderGeometry(.11, .11, .02, 14), '#e8c890', 0, y, 0); }, sack: c => { K.ball(.16, c, 0, .18, 0, 1, 1.2, 1); K.cyl(.05, .07, .06, dark(c), 0, .36, 0, 10); K.rod([0, .4, 0], [0, 1.1, 0], .012, '#c9b08a'); },
    lantern: c => { K.ball(.14, [c, 1.3], 0, .17, 0, 1, 1.1, 1); for (const y of [.02, .31]) K.cyl(.07, .07, .03, '#e0b040', 0, y, 0, 12); }, star: c => { for (let i = 0; i < 5; i++) { const a = i * TAU / 5; G0(new T.ConeGeometry(.06, .16, 4), [c, 1.3], S(a) * .11, .2 + C(a) * .11, 0, o => { o.rotation.z = -a; o.scale.z = .5; }); } K.ball(.08, [c, 1.3], 0, .2, 0, 1, 1, .6); }, ring: c => { G0(new T.TorusGeometry(.24, .032, 9, 30), c, 0, .3, 0); K.cyl(.014, .018, .08, dark(c), 0, 0, 0, 7); },
    mask: c => { K.box(.26, .32, .08, c, 0, .03, 0); for (const s of [-1, 1]) { K.ball(.035, '#fff4dc', s * .06, .24, .045); K.ball(.018, '#1a1210', s * .06, .24, .075); } K.box(.15, .035, .03, '#1a1210', 0, .09, .04); K.box(.05, .08, .04, dark(c), 0, .15, .05); for (let i = -1; i < 2; i++) K.cone(.035, .12, '#e8483a', i * .08, .35, 0, 7); }, rock: c => { K.ball(.17, c, 0, .13, 0, 1.1, .9, 1); K.ball(.1, dark(c, .85), .12, .1, .05); K.ball(.09, c, -.12, .08, .06); }, fish: c => { K.ball(.12, c, 0, .16, 0, 1.6, .9, .55); K.cone(.09, .14, dark(c), 0, 0, 0, 5).position.set(-.23, .16, 0); for (const s of [-1, 1]) K.ball(.018, '#1a1210', .12, .19, s * .055); },
    bird: c => { K.ball(.1, c, 0, .18, 0, .8, .8, 1.3); K.ball(.065, c, 0, .26, .12); K.cone(.025, .08, '#f0a030', 0, .24, .2, 7).rotation.x = PI / 2; for (const s of [-1, 1]) K.ball(.11, dark(c, .85), s * .15, .21, 0, 1.3, .2, .7); }, kite: c => { G0(new T.OctahedronGeometry(.22), c, 0, .28, 0, o => o.scale.set(.8, 1.15, .12)); K.rod([0, .05, 0], [.08, -.12, 0], .008, '#ffffff'); }, flame: c => { K.ball(.11, [c, 1.5], 0, .14, 0); K.cone(.085, .24, [c, 1.5], 0, .18, 0, 10); }, pillar: c => { K.cyl(.09, .1, .52, c, 0, .04, 0, 12); K.box(.26, .05, .26, dark(c, .9), 0, 0, 0); K.box(.26, .05, .26, dark(c, .9), 0, .55, 0); },
    boat: c => { K.box(.24, .09, .46, c, 0, 0, 0); K.cyl(.014, .016, .44, '#5a3b25', 0, .08, 0, 7); K.box(.02, .24, .24, '#f4ead2', .02, .2, 0); }, clam: c => { K.ball(.19, c, 0, .08, 0, 1, .4, .9); K.ball(.19, c, 0, .17, -.05, 1, .4, .9); K.ball(.05, [ '#fbf6ff', 1.2], 0, .13, .1); }, cloud: c => { for (const [x, y, r] of [[0, .22, .14], [.14, .19, .11], [-.14, .19, .11], [.05, .3, .1]]) K.ball(r, c, x, y, 0); }, wave: c => { for (let i = -2; i < 3; i++) K.ball(.12, c, i * .13, .12 + .03 * (2 - Math.abs(i)), 0, 1, 1.2, .7); for (let i = -2; i < 3; i++) K.ball(.05, '#ffffff', i * .13, .27 + .03 * (2 - Math.abs(i)), .04); }
  };
  const model = (shape, c, extra) => { const k = shape + c + (extra || ''), g = made[k] = made[k] || K.make(() => { SHAPE[shape](c); if (extra == 'shield') { G0(new T.CylinderGeometry(.17, .17, .035, 22).rotateX(PI / 2), '#8f959a', 0, .27, .17); K.ball(.045, '#e0b040', 0, .27, .19); } }); const m = flat(g.clone()); return m; };

  /* ---------- Getting better ---------- */
  /* The card after a round */
  function reward(k, pts, xp, head, again, more, n) {
    const up = learn(k, pts), s = skill(k); if (pts > 0) Ranks.add('train', xp); Sound.play(up ? 'level' : 'happy'); my.met |= 268435456; save(); panel(head, p => { p.append(el('p', '+' + pts + ' for ' + SK[k][0].toLowerCase() + '.' + (up ? ' You are level ' + s[0] + ' now!' : ''))); if (more) p.append(more); meter(p, k); p.append(el('p', gives(k))); }, [['Other games', () => open(), ''], ['Again', () => { close(); again(); }, 'go']], ['trained', { n }]);
  }
  const gives = k => skill(k)[0] ? SK[k][1](skill(k)[0]) : 'At level 1: ' + SK[k][1](1);
  function meter(p, k) { const s = skill(k), b = el('div', '', 'skbar'), i = el('i'); i.style.width = (s[0] >= MAX ? 100 : s[1] / need(s[0]) * 100) + '%'; b.append(i); p.append(el('p', 'Level ' + s[0] + (s[0] >= MAX ? ', the top' : ', ' + (need(s[0]) - s[1]) + ' more for level ' + (s[0] + 1)) + (s[2] ? '. Mastered' : '')), b); }
  /* The master trial is passed */
  function master(k) { const s = skill(k), first = !s[2]; s[2] = 1; learn(k, 30); if (first) Ranks.add('master', 60); Sound.play('level'); Arms.burst(pos.x, .9, pos.z, ['#ffd23a', '#ffffff', '#ff6a8a'], 40, 2.4, .16); const [n, d] = TRICKS[me]; panel('You are a master!', p => { p.append(el('p', SK[k][0] + ': you passed the master trial.')); p.append(el('p', (first ? 'New: ' : '') + n + '. With these weapons, ' + d + '.')); }); acts(); }

  /* The menu with all games is in js/ways.js */
  const open = () => Ways.open();

  /* ---------- What a skill does in a fight with a critter ---------- */
  let combo = 0, lastHit = -9, flow = 0, third = 0;
  const able = k => my ? skill(k) : [0, 0, 0], quick = w => { const k = kindOf(w), s = able(k); let q = 1; if (k == 'H' || k == 'M') q -= .03 * s[0]; if (s[2] && me == 2) q -= .06 * Math.min(5, flow); return q; }, far = w => kindOf(w) == 'T' ? 1 + .04 * able('T')[0] : 1, miss = () => { flow = 0; combo = 0; };
  /* Called for every hit on a critter: how much it does, and what else happens */
  function hit(c, n, w, tip) {
    const k = kindOf(w), s = able(k), l = s[0]; if (last - lastHit > 2.4) combo = third = 0; lastHit = last; combo++; flow++; third++; let m = 1; if (k == 'Q') m += .02 * l * Math.min(5, combo - 1); if (k == 'L' && tip) m += .06 * l; if (k == 'T') m += .02 * l; if (k == 'S') m += .04 * l;
    let fx = ''; if (s[2]) { const t3 = third % 3 == 0; if (me == 0) fx = 'slow'; else if (me == 1 && t3) m *= 1.75; else if (me == 3 && hop.on) m *= 1.6; else if (me == 4 && t3) fx = 'dizzy'; else if (me == 5 && t3) fx = 'shove'; else if (me == 6 && t3) m *= 2; else if (me == 7) fx = 'burn'; else if (me == 8 && t3) fx = 'toss'; else if (me == 9) fx = 'pull'; }
    Critters.hit(c, Math.max(1, +(n * m).toFixed(2)), w); if (fx) Critters.effect(c, fx); if (k == 'B' && l) for (const o of Critters.list) if (o !== c && !o.dead && !o.back && o.st != 'down' && o.g.visible && Math.hypot(o.x - c.x, o.z - c.z) < 1) Critters.hit(o, Math.max(1, +(n * .05 * l).toFixed(2)), w);
  }
  return { read, open, hit, quick, far, miss, SK, IDS, TRICKS, kindOf, model, meter, gives, reward, master, skill, yardLevel, learn };
})();
