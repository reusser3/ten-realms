/* Mushroom forest henchmen: fun and goofy. They try very hard to be scary and it never quite works.
   Every cast member has: who they are, lines, acts (moves), and a plan (what they do in their game).
   An act: d seconds long, hits = the parts of it (0 to 1) at which it lands, loop, next, stay (hold the last frame), p (the model's own attack movement), f (extra movement). */
(() => {
  const { ease, pulse } = Henchmen, V = (x, y, z) => new THREE.Vector3(x, y, z), PI = Math.PI, sin = Math.sin, cos = Math.cos, TAU2 = PI * 2;
  const bounce = u => Math.abs(sin(u * PI)), wob = (u, n) => sin(u * PI * 2 * n) * (1 - u), one = i => () => [MushroomModels.make(i, true)];
  const round = n => Math.round(n * 100) / 100;
  /* Turns part of a body around a point that stays where it is */
  const turnAt = (o, c, x, y, z) => { const a = c.clone().applyEuler(o.rotation).add(o.position); o.rotation.x += x; o.rotation.y += y; o.rotation.z += z; o.position.copy(a.sub(c.clone().applyEuler(o.rotation))); };

  /* Spins a whole body around its middle, c high, and not around its feet */
  const spin = (b, axis, a, c) => { b.pivot.rotation[axis] += a; b.pivot.position.y += c * (1 - cos(a)); b.pivot.position[axis == 'z' ? 'x' : 'z'] += (axis == 'z' ? 1 : -1) * c * sin(a); };

  /* ---------- Snapbud ---------- */
  const NECK = V(0, 1.5, -.3), head = (b, x, y = 0, z = 0) => turnAt(b.j.main, NECK, x, y, z);
  const mouth = (b, k) => { b.j['upper pod'].rotation.x -= .62 * k; b.j['lower pod'].rotation.x += .5 * k; };
  const petals = (b, k) => { const q = new THREE.Quaternion(); for (const n in b.j) if (/^(crown|ruff)/.test(n)) { const a = +n.slice(n.startsWith('crown') ? 5 : 4) * PI / 6 + PI / 12; b.j[n].quaternion.premultiply(q.setFromAxisAngle(V(-cos(a), sin(a), 0), k)); } };
  const leaves = (b, k) => { for (const s of [-1, 1]) b.j['leaf' + s].rotation.z += s * k; };
  const stomp = (b, u, a, h) => { const up = pulse(u, a - .3, a - .12, a - .07, a), land = pulse(u, a - .02, a + .02, a + .05, a + .26); b.pivot.position.y += h * up; b.squash(-.16 * up + .32 * land); leaves(b, .75 * up - .3 * land); petals(b, .3 * land - .25 * up); mouth(b, .5 * land); for (const s of [-1, 1]) b.j['foot' + s].rotation.x -= .5 * up; };

  /* ---------- Truffle Tunneler ---------- */
  const claws = (b, x, z = 0) => { for (const s of [-1, 1]) { b.j['spade' + s].rotation.x += x; b.j['spade' + s].rotation.z += s * z; } };
  const HOLE = -3.1, rise = (b, u, a, c) => { const k = pulse(u, 0, a, c, 1), o = pulse(u, a * .7, a, a, a + .12); b.pivot.position.y += HOLE * (1 - k) + .22 * o; b.squash(-.14 * o); };

  /* ---------- Nutmeg ---------- */
  /* Moves the acorn, both paws and the arms that hold it */
  const hold = (b, y, z, only) => { const a = b.j.acorn; if (!only) { a.position.y += y; a.position.z += z; } for (const s of [-1, 1]) { const p = b.j['paw' + s], m = b.j['arm' + s], sh = b.home['arm' + s]; p.position.y += y; p.position.z += z; const d = p.position.clone().sub(sh); m.position.lerpVectors(sh, p.position, .5); m.scale.z = d.length() / 1.018; m.quaternion.setFromUnitVectors(V(0, 0, 1), d.normalize()); } };
  const nap = (b, t) => { const s = sin(t * 2.1); b.eyes(0); b.squash(.07 + .045 * s); b.pivot.rotation.x += .12 + .03 * s; b.pivot.rotation.z += .07; hold(b, -.03 + .02 * s, -.05); };
  const snoring = (fx, t) => { fx.snore(t, .45, 2.3, .5); fx.bubble(.2 + .09 * sin(t * 2.1), .24, 1.36, 1.02); };

  /* ---------- Berry Bats: three brothers, Berry in the middle ---------- */
  const SPOT = [[0, .75, 0, 1], [-1.75, .55, -.25, .72], [1.75, .95, -.25, .72]], WHO = ['Berry', 'Jam', 'Pip'];
  const fly = (b, i) => { const [x, y, z, k] = SPOT[i]; b.pivot.position.set(x, y, z); b.pivot.scale.setScalar(k); };
  const fold = (b, k) => { for (const s of [-1, 1]) { const w = b.j['wing' + s]; w.rotation.z += (-s * .9 - w.rotation.z) * k; w.rotation.y += (s * .9 - w.rotation.y) * k; } };
  const dive = (b, u) => { const k = pulse(u, .2, .55, .56, .95), up = pulse(u, 0, .2, .24, .5); b.pivot.position.y += .55 * up - .55 * k; b.pivot.position.z += 1.5 * k; b.pivot.rotation.x += .75 * pulse(u, .22, .42, .46, .6) - .6 * pulse(u, .55, .68, .74, .95); };
  const bats = f => (b, u, t, h, i, o) => { fly(b, i); f && f(b, u, t, i, o || {}); };

  Henchmen.add('Mushroom forest', [
    {
      id: 'snapbud', n: 'Snapbud', game: 'Root Stomp', no: 'N02', tag: 'The biggest star in the flower bed',
      who: 'A flower who is sure this is a show and you bought a ticket. Snapbud bows for claps nobody gave, right in the middle of the fight.',
      quirk: 'Cannot resist taking a bow. Mixes up "bite" and "bravo".',
      how: 'Stomps send a wave across the floor: jump it. On harder levels the stomps come in pairs, so it is jump, jump. While Snapbud bows you are safe.',
      levels: ['Slow waves, one at a time', 'Faster waves and some double stomps', 'Fast waves, many doubles, short bows'],
      lines: {
        enter: ['Please, please, hold your applause! No, wait. Do not.', 'The show is starting. Front row gets stomped.', 'You may throw flowers. Not me. Other flowers.'],
        taunt: ['And now, my famous bow!', 'That one was for the people in the back.', 'Did somebody clap? I heard a clap.'],
        hurt: ['My petals! These are my good petals!', 'Boo! We do not hit the star!', 'That was not in the script!'],
        oops: ['Ow! Who put my foot there?', 'I bit the wrong thing. It was me.', 'Pretend you did not see that.'],
        win: ['Encore! That means I squash you again.', 'Thank you, thank you, I grew this talent myself.', 'Five stars. I counted them. They were all me.'],
        lose: ['The show is... over. Water me.', 'I shall be in my flower pot.', 'Worst audience ever. Same time tomorrow?']
      },
      build: one(0),
      acts: {
        idle: { d: 3, loop: 1, f: (b, u, t) => { b.pivot.rotation.z += .04 * sin(t * 2.1); head(b, 0, .12 * sin(t * 1.05), .05 * sin(t * 2.1)); } },
        enter: { d: 1.7, f: (b, u) => { const k = ease(u, 0, .45); b.pivot.position.y += -3 * (1 - k) + .35 * pulse(u, .3, .45, .45, .62); b.pivot.rotation.y += TAU2 * 2 * (1 - ease(u, 0, .7)); petals(b, .7 * (1 - ease(u, .45, .7)) - .3 * pulse(u, .65, .75, .85, 1)); leaves(b, .9 * pulse(u, .6, .72, .85, 1)); mouth(b, .8 * pulse(u, .66, .74, .86, 1)); } },
        stomp: { d: 1.1, hits: [.55], f: (b, u) => stomp(b, u, .55, .95) },
        double: { d: 1.8, hits: [.36, .72], f: (b, u) => { stomp(b, u, .36, .8); stomp(b, u, .72, .8); } },
        taunt: { d: 2.2, f: (b, u) => { const k = pulse(u, .12, .35, .6, .8); head(b, .75 * k, 0, .1 * sin(u * 14) * k); b.pivot.rotation.x += .12 * k; leaves(b, 1.05 * k); petals(b, -.25 * pulse(u, .75, .85, .92, 1)); b.eyes(1 - k); } },
        snap: { d: 2.26, hits: [.48, .66], p: u => u },
        hurt: { d: .8, f: (b, u) => { b.squash(.3 * wob(u, 2)); head(b, -.4 * pulse(u, 0, .12, .3, .9), 0, .35 * wob(u, 3)); petals(b, .5 * pulse(u, 0, .1, .4, 1)); b.eyes(.1); mouth(b, .7 * (1 - u)); } },
        oops: { d: 2.4, f: (b, u) => { const bite = pulse(u, .08, .2, .24, .28), ow = ease(u, .28, .34) * (1 - ease(u, .85, 1)); mouth(b, bite + .9 * ow * bounce(u * 9)); head(b, .9 * pulse(u, .08, .24, .3, .4), .5 * pulse(u, .08, .24, .3, .4), .15 * sin(u * 40) * ow); if (ow > 0) { b.eyes(1 + .3 * ow); b.pivot.position.y += .42 * ow * bounce(u * 9); b.pivot.rotation.z += .22 * sin(u * 9 * PI) * ow; b.j['foot1'].rotation.x -= .9 * ow; leaves(b, .8 * ow * sin(u * 30)); } } },
        win: { d: 2.6, loop: 1, f: (b, u) => { const k = bounce(u * 4); b.pivot.position.y += .4 * k; b.squash(.14 * (1 - k) - .06); b.pivot.rotation.y += TAU2 * ease(u, .5, 1); petals(b, -.25 * k + .15); leaves(b, .9 * k); mouth(b, .55 * k); } },
        lose: { d: 2.6, stay: 1, f: (b, u, t) => { const k = ease(u, .1, .8); head(b, .95 * k, .25 * k, .28 * k); petals(b, .85 * k); leaves(b, -.55 * k); b.squash(.24 * k + .02 * sin(t * 2)); b.eyes(1 - .8 * k); mouth(b, .18 * k); }, fx: (fx, u, t) => { if (u > .7) fx.tears(t, .1, 1.35, .95); } }
      },
      plan: (L, r, LEN) => {
        /* Two waves are at least 0.65 seconds apart everywhere, so a jump in the game must be shorter than that. */
        const o = [], speed = [3.2, 4.2, 5.2][L]; let t = 1.5, n = 0;
        while (t < LEN - 3) { const k = t / LEN, v = round(speed * (1 + .35 * k)); if (++n % [4, 5, 7][L] == 0) { o.push({ t, act: 'taunt' }); t += Henchmen.timing('snapbud', 'taunt').d + .2; continue; } const two = L && k > .15 && r() < [0, .3, .55][L]; o.push({ t, act: two ? 'double' : 'stomp', speed: v }); t += (two ? 1.8 : 1.1) + [1, .6, .35][L] * (1 - .35 * k); }
        return o;
      }
    },
    {
      id: 'tunneler', n: 'Truffle Tunneler', game: 'Whack-a-Truffle', no: 'N03', tag: 'Never lost. Just early.',
      who: 'A mole who calls himself the greatest explorer under the ground. He has no idea where he is. He took your truffles because he thought they were map pins.',
      quirk: 'Often comes up backwards and gives his whole speech to nobody.',
      how: 'He pops out of the holes with your truffles. Bonk him before he ducks. If he comes up backwards he stays longer and counts double. Leave the baby mushrooms alone.',
      levels: ['Stays up a long time, few baby mushrooms', 'Quicker, and he fakes now and then', 'Very quick, with many baby mushrooms'],
      lines: {
        enter: ['Aha! The beach! Wait. This is not the beach.', 'I know exactly where I am. Where am I?', 'Left at the big root, they said. There are only big roots.'],
        taunt: ['You will never find me! I cannot either!', 'My map says you lose. My map is a leaf.', 'I dug this hole on purpose!'],
        hurt: ['Ow! Is it raining hammers?', 'Right on the mushroom hat!', 'I saw stars! Which way is north?'],
        oops: ['Surrender! ...Hello? Where did you go?', 'Behold my scary face! Why is nobody screaming?', 'Oh. You are over there. I knew that.'],
        win: ['Another fine discovery: your truffles!', 'I name this place... Mine!', 'Victory! Now, which hole is home?'],
        lose: ['I meant to lose. It is a shortcut.', 'Keep the truffles. They smell like you now.', 'Going down! Please hold the lift.']
      },
      build: one(1),
      acts: {
        idle: { d: 3, loop: 1, f: (b, u, t) => { b.pivot.rotation.y += .35 * sin(t * 1.3) * ease(sin(t * .7), -.2, .4); b.squash(.025 * sin(t * 3)); } },
        enter: { d: 2.4, f: (b, u) => { { const k = ease(u, .04, .28); b.pivot.position.y += HOLE * (1 - k) + .25 * pulse(u, .2, .28, .28, .36); } b.pivot.rotation.y += PI * (1 - ease(u, .62, .74)); claws(b, -1.3 * pulse(u, .25, .35, .5, .62)); b.eyes(1 + .3 * pulse(u, .7, .76, .88, 1)); if (u > .74) b.pivot.position.y += .3 * bounce((u - .74) / .13) * (u < .87 ? 1 : 0); } },
        pop: { d: 1.5, hits: [.22], f: (b, u) => { rise(b, u, .22, .8); claws(b, -1.1 * pulse(u, .15, .3, .7, .85), .3 * sin(u * 30)); b.pivot.rotation.z += .1 * sin(u * 16); } },
        fake: { d: .9, f: (b, u) => { b.pivot.position.y += HOLE + 1.15 * pulse(u, .1, .35, .6, .9); b.j['truffle patch'].rotation.z += .3 * sin(u * 34); } },
        wrong: { d: 2.6, hits: [.13], f: (b, u) => { rise(b, u, .13, .88); b.pivot.rotation.y += PI * (1 - ease(u, .66, .72)); claws(b, -1.2 * pulse(u, .13, .22, .45, .55), .35 * sin(u * 40) * (u < .5 ? 1 : 0)); b.pivot.rotation.z += .16 * sin(u * 20) * pulse(u, .15, .2, .4, .5); b.eyes(1 + .35 * pulse(u, .7, .74, .84, .9)); } },
        bonk: { d: 1.3, f: (b, u) => { const k = pulse(u, 0, .06, .16, .3); b.squash(.55 * k + .22 * wob(ease(u, .2, .8), 2)); b.eyes(u < .3 ? .08 : 1.2); claws(b, -.6 * k, .8 * k); b.pivot.rotation.z += .18 * sin(u * 22) * ease(u, .2, .4); b.pivot.position.y += HOLE * ease(u, .74, 1); }, fx: (fx, u, t) => fx.stars(t, pulse(u, .08, .16, .66, .78), 0, 2.5, .1) },
        hidden: { d: 1, loop: 1, f: b => { b.pivot.position.y += HOLE - .4; } },
        taunt: { d: 2.4, f: (b, u) => { b.pivot.rotation.y += .5 * sin(u * PI * 6); b.pivot.position.y += .16 * bounce(u * 6); claws(b, -1.35 * pulse(u, .05, .2, .85, 1), .5 * sin(u * PI * 12)); b.j['truffle patch'].rotation.z += .3 * sin(u * PI * 12); } },
        hurt: { d: .8, f: (b, u) => { b.squash(.34 * wob(u, 2)); b.eyes(.08); claws(b, -.8 * (1 - u), .5 * (1 - u)); }, fx: (fx, u, t) => fx.stars(t, 1 - u, 0, 2.5, .1) },
        oops: { d: 3, f: (b, u) => { b.pivot.rotation.y += PI * (ease(u, 0, .08) - ease(u, .7, .78)); claws(b, -1.3 * pulse(u, .1, .2, .45, .55), .4 * sin(u * 44) * (u < .5 ? 1 : 0)); b.pivot.rotation.z += .09 * sin(u * 26) * pulse(u, .5, .56, .64, .7); b.eyes(1 + .35 * pulse(u, .78, .82, .92, 1)); } },
        win: { d: 1.6, loop: 1, f: (b, u) => { const k = bounce(u * 2); b.pivot.position.y += .5 * k; b.squash(.16 * (1 - k) - .06); claws(b, -1.5 * k, .3 * sin(u * PI * 4)); b.pivot.rotation.z += .16 * sin(u * TAU2); } },
        lose: { d: 3.2, stay: 1, f: (b, u) => { b.pivot.position.y -= 2.65 * ease(u, .15, .8); b.pivot.rotation.z += .12 * sin(u * 26) * (1 - u); b.eyes(1 - .6 * ease(u, 0, .3)); const s = b.j.spade1; s.rotation.x -= 2.5 * ease(u, .1, .4); s.position.y += .75 * ease(u, .3, .8); s.rotation.z += .4 * sin(u * 34); } }
      },
      plan: (L, r, LEN) => {
        const o = [], HOLES = 7; let t = 1, last = -1, n = 0;
        while (t < LEN - 3) {
          const k = t / LEN; let hole; do hole = Math.floor(r() * HOLES); while (hole == last); last = hole; n++;
          const act = n % 6 == 0 ? 'wrong' : L && n % [9, 5, 4][L] == 0 ? 'fake' : 'pop', d = round(act == 'pop' ? [2.1, 1.6, 1.25][L] * (1 - .25 * k) : act == 'wrong' ? 2.6 : .9);
          const baby = []; if (r() < [.25, .5, .75][L]) { let b; do b = Math.floor(r() * HOLES); while (b == hole); baby.push(b); }
          o.push({ t, act, d, hole, baby, worth: act == 'wrong' ? 2 : act == 'fake' ? 0 : 1 }); t += d + [.5, .35, .2][L];
        }
        return o;
      }
    },
    {
      id: 'puffbell', n: 'Puffbell', game: 'Puffbell Panic', no: 'N01', tag: 'So sorry about this',
      who: 'A very polite floating mushroom who holds her breath when she is excited. That is a problem, because she is always excited. She says sorry before every attack.',
      quirk: 'Gets the hiccups. Sometimes puffs up too far and flies around the room like a balloon.',
      how: 'She swells up and lets go of a ring of spores with a gap in it. The gap glows first: stand there. Hiccups send out one small puff down one glowing lane.',
      levels: ['Wide gaps, no hiccups', 'Smaller gaps, and the hiccups start', 'Narrow gaps, quick puffs and many hiccups'],
      lines: {
        enter: ['Good evening! I will be your danger today.', 'Oh! Guests! I must not get excited. I am excited.', 'Hello! Sorry! In advance!'],
        taunt: ['After you. No, really, after you.', 'Would you like spores with that?', 'Do mind the gap, dear.'],
        hurt: ['How rude! Good hit, though.', 'Oh my! Right in the bell!', 'I beg your pardon!'],
        oops: ['Too much air! Too much a-a-air!', 'Excuse m- hic! Oh no.', 'Wheeee! I mean, help!'],
        win: ['I won? I am so sorry! Hooray!', 'Well played. Tea and spores?', 'Oh, do not be sad. Have a sneeze.'],
        lose: ['Pfffffff. Well done, dear.', 'I seem to be a rug now.', 'That took my breath away. All of it.']
      },
      build: one(2),
      acts: {
        idle: { d: 3, loop: 1, f: (b, u, t) => { b.pivot.rotation.z += .06 * sin(t * 1.4); b.pivot.rotation.y += .15 * sin(t * .8); } },
        enter: { d: 2.4, f: (b, u) => { const k = 1 - ease(u, 0, .7); b.pivot.position.y += 3.6 * k; b.pivot.position.x += .9 * sin(u * 9) * k; b.pivot.rotation.z += .4 * sin(u * 9) * k; b.pivot.rotation.x += .35 * pulse(u, .72, .8, .88, 1); } },
        puff: { d: 1.7, hits: [.62], f: (b, u) => { const k = pulse(u, 0, .5, .59, .64), out = pulse(u, .61, .66, .7, .98); b.pivot.scale.multiplyScalar(1 + .34 * k); b.pivot.position.y += .2 * k - .28 * out; b.squash(-.12 * k * sin(u * 60) * .4 + .3 * out); b.eyes(u > .3 && u < .6 ? 1.3 : out > .3 ? .08 : 1); const q = 1 + .3 * out; b.j.bell.scale.x *= q; b.j.bell.scale.z *= q; b.pivot.rotation.z += .035 * sin(u * 90) * k; } },
        hiccup: { d: .9, hits: [.4], f: (b, u) => { const k = pulse(u, .34, .4, .43, .7); b.pivot.position.y += .4 * k; b.squash(-.2 * k + .1 * pulse(u, .1, .25, .3, .38)); b.eyes(1 + .35 * k); b.j.bell.position.y += .28 * k; b.pivot.rotation.z += .12 * wob(ease(u, .4, 1), 2) * (u > .4 ? 1 : 0); } },
        taunt: { d: 2.3, f: (b, u) => { b.pivot.rotation.y += TAU2 * ease(u, .05, .55); b.pivot.rotation.x += .4 * pulse(u, .55, .7, .8, .95); b.pivot.position.y -= .2 * pulse(u, .55, .7, .8, .95); b.eyes(1 - pulse(u, .58, .68, .8, .9)); } },
        hurt: { d: .8, f: (b, u) => { b.squash(.36 * wob(u, 2.5)); b.pivot.position.y += .25 * sin(u * PI); b.eyes(.08); b.j.bell.rotation.z += .3 * wob(u, 3); } },
        oops: { d: 3.4, f: (b, u, t) => { const big = pulse(u, 0, .28, .3, .85), go = pulse(u, .3, .36, .74, .95); b.pivot.scale.multiplyScalar(1 + .55 * big); b.eyes(1 + .4 * big); const a = (u - .3) * 26; b.pivot.position.x += .95 * sin(a * .8) * go; b.pivot.position.z += .5 * (cos(a) - 1) * go; b.pivot.position.y += (.45 + .35 * sin(a * 1.3)) * go; spin(b, 'z', -TAU2 * 2 * ease(u, .3, .9), 2.1); b.pivot.rotation.x += .1 * sin(t * 30) * go; } },
        win: { d: 2, loop: 1, f: (b, u) => { const k = bounce(u * 2); b.pivot.position.y += .35 * k; b.squash(.13 * (1 - k) - .05); b.pivot.rotation.z += .2 * sin(u * TAU2); b.pivot.rotation.y += TAU2 * ease(u, .5, 1); b.j.bell.rotation.z -= .12 * sin(u * TAU2); } },
        lose: { d: 2.8, stay: 1, f: (b, u, t) => { const k = ease(u, .1, .85); b.squash(.62 * k + .02 * sin(t * 1.7) * k); b.pivot.rotation.z += .3 * sin(u * 30) * k * (1 - k) * 2; b.eyes(1 - .75 * k); b.j.bell.rotation.z += .2 * k; } }
      },
      plan: (L, r, LEN) => {
        /* 12 lanes around her. The next gap is at most 3 lanes away: at 3.5 from her that takes a running speed of about 3 a second. */
        const o = [], LANES = 12, wide = [4, 3, 2][L]; let t = 1.5, gap = Math.floor(r() * LANES), n = 0;
        while (t < LEN - 3) {
          const k = t / LEN, step = 1 + Math.floor(r() * [2, 3, 3][L]); gap = (gap + (r() < .5 ? -step : step) + LANES) % LANES; n++;
          o.push({ t, act: 'puff', gap, wide, speed: round([3, 3.8, 4.6][L] * (1 + .25 * k)) }); t += 1.7 + [1.1, .6, .25][L] * (1 - .4 * k);
          if (L && n % [9, 4, 3][L] == 0) { o.push({ t, act: 'hiccup', lane: (gap + Math.floor(r() * wide)) % LANES }); t += .9 + [.6, .5, .35][L]; }
        }
        return o;
      }
    },
    {
      id: 'nutmeg', n: 'Nutmeg', game: "Don't Wake Nutmeg", no: 'N05', tag: 'All nuts are my nuts',
      who: 'A squirrel with ten thousand acorns who knows each one by name. Guarding them is hard work, so mostly he naps on top of the pile and guards them in his dreams.',
      quirk: 'Talks in his sleep, counts wrong, and hugs his favorite acorn, Gerald.',
      how: 'Sneak acorns off his pile while he snores. When his bubble pops he is about to wake: freeze! If he sees you move you drop them all. If he only mumbles and the bubble is still there, keep going.',
      levels: ['Long naps, slow to wake', 'Shorter naps and some mumbling', 'Light sleeper, lots of mumbling, long stares'],
      lines: {
        enter: ['Ten thousand acorns. All here. Nobody breathe on them.', 'This is Gerald. Do not look at Gerald.', 'I am wide awake and always wi... zzz.'],
        taunt: ['I can smell a thief. Or soup.', 'I count them every night. One, two, eleven...', 'Gerald saw you.'],
        sleep: ['Zzz... seven... eight... potato...', 'Zzz... no, Gerald, you drive...', 'Zzz... not the soup again...'],
        spot: ['WHO is touching Kevin?', 'I saw that! Put down Barbara!', 'Thief! Nut thief! Thut nief!'],
        hurt: ['Not the tail! It is my pillow!', 'Hey! I am a sleepy little animal!', 'Gerald, cover me!'],
        oops: ['Ow. Gerald. We talked about this.', 'Gravity is a thief too.', 'Who dropped that? Me. I did.'],
        win: ['Ten thousand and still ten thousand!', 'Nobody robs the nap king!', 'We did it, Gerald!'],
        lose: ['Kevin! Barbara! Little Steve! Come back!', 'I closed my eyes for one winter!', 'At least I still have you, Gerald.']
      },
      build: one(3),
      acts: {
        idle: { d: 3, loop: 1, f: (b, u, t) => { hold(b, .03 * sin(t * 3), 0); b.pivot.rotation.z += .03 * sin(t * 1.5); } },
        enter: { d: 2.6, f: (b, u) => { b.pivot.position.y += .5 * bounce(u * 4) * (1 - ease(u, .5, .52)); b.pivot.position.z -= 2.4 * (1 - ease(u, 0, .5)); b.pivot.rotation.y += .6 * sin(u * 24) * pulse(u, .55, .62, .85, .95); hold(b, .08 * pulse(u, .55, .65, .85, .95), -.12 * pulse(u, .55, .65, .85, .95)); b.eyes(1 + .25 * pulse(u, .55, .6, .85, .95)); } },
        sleep: { d: 3, loop: 1, f: (b, u, t) => nap(b, t), fx: (fx, u, t) => snoring(fx, t) },
        mumble: { d: 1.5, next: 'sleep', f: (b, u, t) => { nap(b, t); const k = pulse(u, .1, .25, .75, .95); b.pivot.rotation.z += .16 * sin(u * 20) * k; hold(b, .1 * k * sin(u * 26), 0); b.j.plume.rotation.z += .25 * sin(u * 26) * k; }, fx: (fx, u, t) => snoring(fx, t) },
        stir: { d: .9, hits: [.12], next: 'wake', f: (b, u, t) => { const k = 1 - ease(u, .5, 1); b.eyes(ease(u, .55, .8), 1); b.eyes(.07 + .15 * ease(u, .8, 1), -1); b.pivot.rotation.x += .12 * k; b.pivot.rotation.z += .07 * k; b.j.plume.rotation.z -= .5 * pulse(u, .05, .2, .6, 1); b.squash(-.08 * pulse(u, .4, .6, .8, 1)); }, fx: (fx, u) => { if (u < .12) fx.bubble(.29 + u, .24, 1.36, 1.02); } },
        wake: { d: 1.8, next: 'sleep', f: (b, u) => { b.eyes(1.38); b.pivot.rotation.y += .85 * sin(u * TAU2); b.squash(-.07); b.j.plume.rotation.z -= .2; hold(b, .1, -.1); } },
        spot: { d: 2.45, next: 'sleep', hits: [.7], p: u => u },
        taunt: { d: 2.2, f: (b, u) => { const k = pulse(u, .08, .25, .75, .95); hold(b, .42 * k, -.1 * k); b.pivot.rotation.z += .16 * sin(u * PI * 8) * k; b.eyes(1 - k); } },
        hurt: { d: .8, f: (b, u) => { b.squash(.3 * wob(u, 2)); b.eyes(.08); b.j.plume.rotation.z -= .7 * (1 - u); hold(b, .15 * (1 - u), -.12 * (1 - u)); } },
        oops: { d: 2.6, f: (b, u) => { const up = pulse(u, .04, .16, .2, .26), a = b.j.acorn, f = (u - .16) / .22; hold(b, .45 * up, 0, 1); if (u > .16 && u < .38) { a.position.y += .5 + 1.55 * f + 3.2 * f * (1 - f) - .55 * f; a.position.z -= .8 * f; a.rotation.x += f * 9; } else if (u <= .16) a.position.y += .45 * up; else if (u < .62) { const g = (u - .38) / .24; a.position.y += 1.5 - 1.5 * g + 1.3 * g * (1 - g); a.position.z += -.8 + .8 * g + .35 * sin(g * PI); a.rotation.x += g * 6.28; } const hit = pulse(u, .37, .4, .44, .6); b.squash(.38 * hit); b.eyes(u > .37 && u < .55 ? .08 : u < .37 && u > .16 ? 1.35 : 1); b.pivot.rotation.z += .14 * sin(u * 26) * pulse(u, .42, .5, .8, .95); }, fx: (fx, u, t) => fx.stars(t, pulse(u, .4, .46, .82, .94), 0, 2.55, 0) },
        win: { d: 1.8, loop: 1, f: (b, u) => { const k = bounce(u * 2); b.pivot.position.y += .5 * k; b.squash(.15 * (1 - k) - .05); hold(b, .4 + .12 * k, -.08); b.j.plume.rotation.z += .22 * sin(u * TAU2 * 2); b.pivot.rotation.z += .1 * sin(u * TAU2); } },
        lose: { d: 2.4, stay: 1, f: (b, u, t) => { const k = ease(u, .05, .5); b.squash(.14 * k + .03 * sin(t * 16) * k); b.eyes(1 - .92 * k); hold(b, .16 * k, -.14 * k); b.pivot.rotation.x += .14 * k; b.pivot.rotation.z += .05 * sin(t * 5) * k; b.j.plume.rotation.x -= .25 * k; }, fx: (fx, u, t) => { if (u > .35) fx.tears(t, 0, 1.62, .62, .32); } }
      },
      plan: (L, r, LEN) => {
        /* Every real waking starts with `stir` (the bubble pops). `mumble` is only sleep talk. */
        const o = []; let t = 0;
        while (t < LEN) {
          const k = t / LEN, d = round([4.6, 3.6, 2.8][L] * (1 - .25 * k) * (.75 + r() * .5)); o.push({ t, act: 'sleep', d }); t += d;
          if (L && r() < [0, .4, .65][L]) { o.push({ t, act: 'mumble' }); t += 1.5; const e = round(.8 + r()); o.push({ t, act: 'sleep', d: e }); t += e; }
          const s = [1.2, .95, .75][L], w = round([1.4, 1.8, 2.2][L] * (.8 + r() * .5)); o.push({ t, act: 'stir', d: s }); t += s; o.push({ t, act: 'wake', d: w, watching: true }); t += w;
        }
        return o.filter(m => m.t < LEN - 1.6).map(m => m.d && m.t + m.d > LEN ? { ...m, d: round(LEN - m.t) } : m);
      }
    },
    {
      id: 'berrybat', n: 'Berry Bats', game: 'Creeping Brambles', no: 'N04', tag: 'Three brothers, one brain, taking turns',
      who: 'Berry, Jam and Pip plant brambles everywhere because they want the whole floor to be jam. All three believe they are the boss.',
      quirk: 'Argue in mid-air, then crash into each other.',
      how: 'A bat dives and drops a seed on a tile, and brambles creep out from there. Stomp the growing tips before they cover the floor. After a crash all three are dizzy and nothing gets planted.',
      levels: ['One bat at a time, slow brambles', 'Faster brambles, sometimes all three dive', 'Fast brambles, many triple dives, fewer crashes'],
      lines: {
        enter: ['Berry: Fear us! Jam: Fear ME! Pip: I left the oven on.', 'Berry: We are the night! Pip: It is lunchtime.', 'Jam: I am in front! Berry: You are upside down.'],
        taunt: ['Berry: I am the boss. Jam: Since when? Berry: Tuesday.', 'Pip: Are we the good guys? Berry: PIP.', 'Jam: That tile is mine! Berry: They are all ours! Jam: Mine first!'],
        hurt: ['Berry: Ow! Jam: Ha! Ow!', 'Pip: Do we get a snack for that?', 'Berry: My good wing! Jam: You have two!'],
        oops: ['Berry: LEFT! Jam: YOUR left! Pip: What is left? *bonk*', 'Jam: You flew into me! Berry: You stood in the sky!', 'Pip: I see six of us.'],
        win: ['All: JAM! JAM! JAM! JAM! Jam: Yes?', 'Berry: I planned that. Jam: You screamed the whole time.', 'Pip: Did we win? Berry: Yes, Pip. Pip: Did WE win?'],
        lose: ['Berry: Retreat! Jam: You retreat! Pip: I am already home.', 'Berry: This is your fault. Jam: Pip!', 'Pip: Can we be fruit flies next time?']
      },
      build: () => [0, 1, 2].map(() => MushroomModels.make(4, true)), names: WHO,
      acts: {
        idle: { d: 3, loop: 1, f: bats((b, u, t, i) => { b.pivot.position.y += .14 * sin(t * 2 + i * 2); b.pivot.rotation.z += .1 * sin(t * 1.4 + i * 2); }) },
        enter: { d: 2.4, f: bats((b, u, t, i) => { const k = 1 - ease(u, 0, .75 + i * .08), a = u * 9 + i * 2.1; b.pivot.position.x += 1.6 * sin(a) * k; b.pivot.position.y += 3.4 * k; b.pivot.rotation.z += .6 * cos(a) * k; b.pivot.rotation.y += .5 * sin(a) * k; b.eyes(1 + .25 * pulse(u, .8, .86, .94, 1)); }) },
        sow: { d: 1.5, hits: [.55], f: bats((b, u, t, i, o) => { if (i == (o.who || 0)) dive(b, u); else b.pivot.rotation.y += (i == 1 ? .7 : -.7) * pulse(u, .1, .3, .7, 1); }) },
        sowall: { d: 2.1, hits: [.39, .55, .71], f: bats((b, u, t, i) => dive(b, Math.max(0, Math.min(1, (u - i * .16) / .7)))) },
        taunt: { d: 2.6, f: bats((b, u, t, i) => { const k = pulse(u, .02, .12, .86, 1), who = Math.floor(u * 9) % 3 == i; b.pivot.rotation.y += [.5 * sin(u * 16), 1.05, -1.05][i] * k; b.pivot.position.x *= 1 - .22 * k; if (who) { b.pivot.position.y += .22 * k; b.pivot.rotation.x += .3 * sin(u * 80) * k; b.j.bite.scale.y *= 1 + 1.4 * k; } }) },
        hurt: { d: .8, f: bats((b, u) => { b.squash(.3 * wob(u, 2)); b.eyes(.08); b.pivot.position.y += .3 * sin(u * PI); b.pivot.rotation.z += .5 * wob(u, 2); }) },
        oops: { d: 3.2, hits: [.3], f: bats((b, u, t, i) => { const back = pulse(u, 0, .16, .18, .3), hit = pulse(u, .28, .3, .34, .5), far = ease(u, .3, .4) * (1 - ease(u, .8, 1)), s = [0, -1, 1][i]; b.pivot.position.x += s * .55 * back - s * 1.02 * pulse(u, .2, .3, .32, .44); b.squash(.4 * hit); if (u > .3) { b.eyes(hit > .3 ? .08 : 1 + .2 * far); b.pivot.rotation.z += .4 * sin(t * 5 + i * 2) * far; b.pivot.position.y += (.3 * sin(t * 3.1 + i) - .35) * far; b.pivot.position.x += .18 * sin(t * 4 + i * 2) * far; } else b.pivot.rotation.z -= s * .35 * pulse(u, .16, .24, .28, .3); }), fx: (fx, u, t) => fx.stars(t, pulse(u, .3, .36, .74, .86) * 1.4, 0, 3.15, .1, 1.35) },
        win: { d: 2.4, loop: 1, f: bats((b, u, t, i) => { const a = u * TAU2 + i * TAU2 / 3; b.pivot.position.set(1.45 * sin(a), 1 + .3 * sin(a * 2), .55 * cos(a)); b.pivot.rotation.z -= .35 * cos(a); spin(b, 'x', TAU2 * ease(u, i * .3, i * .3 + .26), 1.35 * SPOT[i][3]); }) },
        lose: { d: 2.2, stay: 1, f: bats((b, u, t, i) => { const v = Math.max(0, Math.min(1, u * 1.5 - i * .22)), k = v * v, down = ease(v, .8, 1), [x, y, r] = [[0, -.08, 0], [-.62, .02, 1.45], [.1, 1.5, 3.05]][i]; b.pivot.position.x += (x - b.pivot.position.x) * k; b.pivot.position.y += (y + (i == 2 ? 1.1 : i == 1 ? .28 : 0) - b.pivot.position.y) * k; b.pivot.position.x -= i == 1 ? .75 * k : 0; { const a = (r + TAU2) * k, c = 1.35 * SPOT[i][3], n = v < 1 ? 1 - k : 0; b.pivot.rotation.z += a; b.pivot.position.y += c * (1 - cos(a)) * n; b.pivot.position.x += c * sin(a) * n; } fold(b, .85 * down); b.squash(.22 * pulse(v, .9, .97, .98, 1)); b.eyes(1 - .8 * down); }), fx: (fx, u, t) => fx.stars(t, ease(u, .8, .95), 0, 3, .2, 1) }
      },
      plan: (L, r, LEN) => {
        const o = [], TILES = 37; let t = 1.2, n = 0, who = 0; const pick = k => { const s = new Set(); while (s.size < k) s.add(Math.floor(r() * TILES)); return [...s]; };
        while (t < LEN - 3.5) {
          const k = t / LEN, grow = round([1.5, 1.15, .85][L] * (1 - .25 * k)); n++;
          if (n % [4, 5, 7][L] == 0) { o.push({ t, act: 'oops' }); t += 3.4; }
          else if (L && n % [9, 4, 3][L] == 0) { o.push({ t, act: 'sowall', tiles: pick(3), grow }); t += 2.1 + [2.4, 1.6, 1.1][L]; }
          else { o.push({ t, act: 'sow', who, tiles: pick(1), grow }); who = (who + 1) % 3; t += 1.5 + [1.8, 1.1, .7][L] * (1 - .3 * k); }
        }
        return o;
      }
    }
  ]);
})();
