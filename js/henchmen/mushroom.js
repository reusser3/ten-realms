/* Mushroom forest henchmen: the forest is awake and it is hungry. How this works is at the top of henchmen.js. */
(() => {
  const V = (x, y, z) => new THREE.Vector3(x, y, z), PI = Math.PI, sin = Math.sin, cos = Math.cos, round = n => Math.round(n * 100) / 100, { pulse, ease, slam, timing } = Henchmen;
  /* Snapbud turns his head on the stem */
  const NECK = V(0, 1.5, -.3), turn = (b, x, y, z) => { const o = b.j.main, a = NECK.clone().applyEuler(o.rotation).add(o.position); o.rotation.x += x; o.rotation.y += y; o.rotation.z += z; o.position.copy(a.sub(NECK.clone().applyEuler(o.rotation))); };
  const bite = (b, k) => { b.j['upper pod'].rotation.x -= .5 * k; b.j['lower pod'].rotation.x += .42 * k; };
  const petals = (b, k) => { const q = new THREE.Quaternion(); for (const n in b.j) if (/^(crown|ruff)/.test(n)) { const a = +n.slice(n.startsWith('crown') ? 5 : 4) * PI / 6 + PI / 12; b.j[n].quaternion.premultiply(q.setFromAxisAngle(V(-cos(a), sin(a), 0), k)); } };
  const leaves = (b, k) => { for (const s of [-1, 1]) b.j['leaf' + s].rotation.z += s * k; };
  const stomp = (b, u, a, k, t) => { const up = pulse(u, a - .32, a - .1, a - .07, a), dn = pulse(u, a - .01, a + .02, a + .08, a + .3); b.pivot.position.y += .75 * up; b.pivot.rotation.x += .16 * dn - .12 * up; turn(b, -.25 * up + .4 * dn, 0, 0); leaves(b, .6 * up - .35 * dn); petals(b, -.2 * up + .16 * dn); for (const s of [-1, 1]) b.j['foot' + s].rotation.x -= .4 * up; k.shake(b, t, 2 * pulse(u, a, a + .01, a + .06, a + .14)); };
  const wave = (...at) => (x, u) => { for (const a of at) x.dust((u - a) / .24, 0, 0, 1.15); };
  /* Truffle Tunneler: how deep he sits in the ground */
  const DEEP = -3.2, HAND = (b, x, z = 0) => { for (const s of [-1, 1]) { b.j['spade' + s].rotation.x += x; b.j['spade' + s].rotation.z += s * z; } };
  /* Nutmeg: moves the acorn, both paws and the arms that hold it */
  const hold = (b, y, z) => { const a = b.j.acorn; a.position.y += y; a.position.z += z; for (const s of [-1, 1]) { const p = b.j['paw' + s], m = b.j['arm' + s], sh = b.home['arm' + s]; p.position.y += y; p.position.z += z; const d = p.position.clone().sub(sh); m.position.lerpVectors(sh, p.position, .5); m.scale.z = d.length() / 1.018; m.quaternion.setFromUnitVectors(V(0, 0, 1), d.normalize()); } };
  const rest = (b, t) => { const s = sin(t * 1.5); b.pivot.rotation.x += .15 + .025 * s; b.j.plume.rotation.x += .1 + .03 * s; hold(b, -.05 + .02 * s, -.08); };
  /* The three Berry Bats, the biggest in the middle */
  const SPOT = [[0, .75, 0, 1], [-1.8, .55, -.35, .74], [1.8, 1, -.35, .74]];
  const dive = (b, u) => { const k = pulse(u, .22, .55, .58, .96), up = pulse(u, 0, .22, .26, .52); b.pivot.position.y += .7 * up - .55 * k; b.pivot.position.z += 1.9 * k; b.pivot.rotation.x += .85 * pulse(u, .24, .44, .5, .62) - .5 * pulse(u, .56, .68, .74, .95); b.glow(pulse(u, 0, .12, .6, .9)); };

  Henchmen.add('mushroom', [
    { id: 'snapbud', n: 'Snapbud', no: 'N02', game: 'Root Stomp', tag: 'It turned to face you. Flowers do that', who: 'The most beautiful flower in the forest grows where the path ends. There used to be more path. Its roots drink whatever stops to look.',
      how: 'Every stomp sends a wave across the floor: jump it. On harder levels the stomps come in pairs, so it is jump, jump. After a long attack its roots are stuck and you can strike.',
      kind: 'brute', d: 2.26, hit: [.46, .64], w: .3, far: 2.6, enter: 'rise', fall: 'front', flat: .85, turn, bite, own: ['Double bite', 'Swallow whole'],
      sig: ['Thorn bloom', 2, [.52], (b, u, k, t) => { const c = pulse(u, .04, .28, .42, .5), o = pulse(u, .48, .53, .7, .92); petals(b, .75 * c - .35 * o); leaves(b, -.4 * c + .9 * o); turn(b, .4 * c - .3 * o, 0, 0); bite(b, 1.2 * o); k.shake(b, t, 1.2 * c + 2 * pulse(u, .51, .53, .6, .72)); }],
      names: { stomp: 'Root stomp', double: 'Twin stomp' },
      acts: k => ({ stomp: { d: 1.2, hits: [.56], f: (b, u, t) => { b.glow(pulse(u, 0, .2, .7, 1)); stomp(b, u, .56, k, t); }, fx: wave(.56) }, double: { d: 1.9, hits: [.37, .72], f: (b, u, t) => { b.glow(pulse(u, 0, .15, .8, 1)); stomp(b, u, .37, k, t); stomp(b, u, .72, k, t); }, fx: wave(.37, .72) } }),
      plan: (L, r, LEN) => {
        /* Two waves are at least 0.65 seconds apart everywhere, so a jump in the game must be shorter than that. */
        const o = [{ t: 0, act: 'threat' }], speed = [3.2, 4.2, 5.2][L]; let t = 2.4, n = 0;
        while (t < LEN - 3.2) { const q = t / LEN; if (++n % [4, 5, 7][L] == 0) { o.push({ t, act: 'stun' }); t += timing('snapbud', 'stun').d + .1; continue; } const two = L && q > .15 && r() < [0, .3, .55][L]; o.push({ t, act: two ? 'double' : 'stomp', speed: round(speed * (1 + .35 * q)) }); t += (two ? 1.9 : 1.2) + [1, .55, .3][L] * (1 - .35 * q); }
        return o;
      },
      lines: { enter: ['You came so close. Everyone does.', 'My roots felt you an hour ago.'], threat: ['Lean in. Smell the flower.', 'You are standing on my dinner table.'], hurt: ['I grow back. You do not.'], win: ['The path is a little shorter now.'], lose: ['Dry... roots...'] } },
    { id: 'tunneler', n: 'Truffle Tunneler', no: 'N03', game: 'Whack-a-Truffle', tag: 'The ground is not empty', who: 'Hunters set traps for him. He digs under the traps, then under the hunters, then under the house. By morning there is only a hole.',
      how: 'He bursts out of the holes with your truffles in his claws. Hit him before he goes under. When he comes all the way out he stays longer and counts double. Leave the baby mushrooms alone.',
      kind: 'brute', d: 2.72, hit: [.57], w: .1, far: 1.8, arms: ['spade-1', 'spade1'], enter: 'rise', fall: 'sink', own: ['Undermine', 'Cave in'],
      sig: ['Claw frenzy', 2, [.3, .44, .58, .72], (b, u, k, t) => { [.3, .44, .58, .72].forEach((a, i) => { const s = i % 2 ? 1 : -1, w = pulse(u, a - .13, a - .05, a - .04, a), h = pulse(u, a - .03, a, a + .03, a + .1); b.j['spade' + s].rotation.x += -1.5 * w + .6 * h; b.pivot.rotation.y -= s * .3 * h; b.pivot.position.z += .35 * h; k.shake(b, t, pulse(u, a, a + .01, a + .03, a + .08)); }); }],
      names: { pop: 'Burst out', fake: 'Rumble', surge: 'Full surge', bonk: 'Driven back' },
      acts: k => ({
        pop: { d: 1.5, hits: [.2], f: (b, u, t) => { const q = slam(u, 0, .2) - ease(u, .82, 1); b.pivot.position.y += DEEP * (1 - q) - .9 * pulse(u, .2, .3, .8, .9); HAND(b, -1.2 * pulse(u, .1, .22, .34, .5) + .3 * pulse(u, .4, .5, .75, .85)); b.pivot.rotation.x += .16 * pulse(u, .3, .45, .75, .85); b.glow(pulse(u, .15, .3, .75, .9)); k.shake(b, t, pulse(u, .18, .2, .26, .4)); }, fx: (x, u) => { x.dust((u - .14) / .3, 0, 0, 1.1); x.dust((u - .84) / .16, 0, 0, .9); } },
        surge: { d: 2.7, hits: [.12], f: (b, u, t) => { const q = slam(u, 0, .12) - ease(u, .88, 1); b.pivot.position.y += DEEP * (1 - q) + .5 * pulse(u, .1, .16, .18, .26); HAND(b, -1.45 * pulse(u, .08, .16, .3, .36) + .5 * pulse(u, .34, .38, .5, .6)); b.pivot.rotation.x += .3 * pulse(u, .33, .38, .5, .64); b.pivot.rotation.y += .35 * sin(u * 12) * pulse(u, .55, .62, .8, .86); b.glow(pulse(u, .1, .16, .82, .92)); k.shake(b, t, 2 * pulse(u, .35, .37, .44, .54)); }, fx: (x, u) => { x.dust((u - .08) / .22, 0, 0, 1.3); x.dust((u - .36) / .2, 0, 1, 1.2); x.ring((u - .36) / .16, 0, .6, 4); } },
        fake: { d: .9, f: (b, u, t) => { b.pivot.position.y += DEEP + 1.05 * pulse(u, .1, .4, .6, .95); k.shake(b, t, 1.6); }, fx: (x, u) => x.dust(u, 0, 0, .9) },
        bonk: { d: 1.2, f: (b, u, t) => { const q = pulse(u, 0, .06, .2, .42); b.pivot.position.y -= .55 * q; b.pivot.rotation.x -= .22 * q; HAND(b, .3 * q, .5 * q); b.eyes(1 - .8 * q); b.glow(1.2 * pulse(u, .32, .46, .6, .75)); b.pivot.position.y += DEEP * ease(u, .62, 1); }, fx: (x, u) => { x.dust(u / .3, 0, 0, .9); x.dust((u - .7) / .3, 0, 0, 1); } },
        hidden: { d: 1, loop: 1, f: b => { b.pivot.position.y += DEEP - .4; } }
      }),
      plan: (L, r, LEN) => {
        const o = [], HOLES = 7; let t = 1, last = -1, n = 0;
        while (t < LEN - 3) {
          const k = t / LEN; let hole; do hole = Math.floor(r() * HOLES); while (hole == last); last = hole; n++;
          const act = n % 6 == 0 ? 'surge' : L && n % [9, 5, 4][L] == 0 ? 'fake' : 'pop', d = round(act == 'pop' ? [2.1, 1.6, 1.25][L] * (1 - .25 * k) : act == 'surge' ? 2.7 : .9);
          const baby = []; if (r() < [.25, .5, .75][L]) { let b; do b = Math.floor(r() * HOLES); while (b == hole); baby.push(b); }
          o.push({ t, act, d, hole, baby, worth: act == 'surge' ? 2 : act == 'fake' ? 0 : 1 }); t += d + [.5, .35, .2][L];
        }
        return o;
      },
      lines: { enter: ['You built on my ceiling.', 'I counted your steps from below.'], threat: ['Which hole? Guess.', 'There is nothing solid under you.'], hurt: ['I have deeper holes.'], win: ['By morning, only a hole.'], lose: ['Too... much... light...'] } },
    { id: 'puffbell', n: 'Puffbell', no: 'N01', game: 'Spore Panic', tag: 'Do not breathe in', who: 'She drifts between the trees without a sound. The air around her glitters, and that is the last thing anyone notices before the forest goes quiet.',
      how: 'She rises, then drops and lets go of a ring of spores with a gap in it. The gap glows first: stand there. A lash strikes down one single glowing lane.',
      kind: 'fly', d: 3.66, hit: [.42], w: .24, far: 2.6, enter: 'swoop', fall: 'sink', own: ['Drag and shock', 'Drowning in air'],
      turn: (b, x, y, z) => { b.pivot.rotation.x += x * .5; b.pivot.rotation.y += y * .8; b.pivot.rotation.z += z * .5; }, bite: (b, k) => { b.j.bell.position.y += .16 * k; b.j.bell.rotation.x -= .16 * k; },
      sig: ['Choking waltz', 2.6, [.34, .6], (b, u, k) => { const q = pulse(u, .06, .2, .8, .96), a = u * 10; b.pivot.rotation.y += PI * 4 * ease(u, .08, .9); b.pivot.position.x += 1.1 * sin(a) * q; b.pivot.position.z += (1 - cos(a)) * .8 * q; b.pivot.rotation.z -= .3 * cos(a) * q; k.jaw(b, q); }],
      names: { puff: 'Spore ring', lash: 'Lash' },
      acts: k => ({
        puff: { d: 1.7, hits: [.62], f: (b, u, t) => { const up = pulse(u, 0, .42, .52, .62), dn = pulse(u, .6, .64, .72, 1); b.pivot.position.y += .95 * up - .3 * dn; b.j.bell.position.y += .3 * up - .1 * dn; b.j.bell.rotation.x -= .22 * up; k.shake(b, t, 1.3 * pulse(u, .25, .45, .55, .62) + 2 * pulse(u, .61, .63, .7, .8)); b.glow(pulse(u, .05, .3, .7, .95)); }, fx: (x, u) => x.dust((u - .62) / .3, 0, 0, 1.2) },
        lash: { d: 1.1, hits: [.45], p: u => .42 * pulse(u, 0, .42, .56, 1), quiet: 1, f: (b, u) => { b.pivot.rotation.x += .3 * pulse(u, .3, .45, .55, .8); b.glow(pulse(u, 0, .15, .6, .9)); } }
      }),
      plan: (L, r, LEN) => {
        /* 12 lanes around her. The next gap is at most 3 lanes away: at 3.5 from her that takes a running speed of about 3 a second. */
        const o = [{ t: 0, act: 'threat' }], LANES = 12, wide = [4, 3, 2][L]; let t = 2.4, gap = Math.floor(r() * LANES), n = 0;
        while (t < LEN - 3) {
          const k = t / LEN, step = 1 + Math.floor(r() * [2, 3, 3][L]); gap = (gap + (r() < .5 ? -step : step) + LANES) % LANES; n++;
          o.push({ t, act: 'puff', gap, wide, speed: round([3, 3.8, 4.6][L] * (1 + .25 * k)) }); t += 1.7 + [1.1, .6, .25][L] * (1 - .4 * k);
          if (L && n % [9, 4, 3][L] == 0) { o.push({ t, act: 'lash', lane: (gap + Math.floor(r() * wide)) % LANES }); t += 1.1 + [.6, .45, .3][L]; }
        }
        return o;
      },
      lines: { enter: ['Hush. Breathe deeply.', 'The birds stopped singing when I came.'], threat: ['You are holding your breath. How long?', 'It is already in the air.'], hurt: ['You only shook more loose.'], win: ['Quiet. At last.'], lose: ['The wind... is clean...'] } },
    { id: 'nutmeg', n: 'Nutmeg', no: 'N05', game: 'Don\'t Wake Nutmeg', tag: 'One eye is always half open', who: 'His hoard fills the hollow of the oldest tree. Among the acorns lie helmets, boots and a sword. Their owners also thought he was asleep.',
      how: 'Sneak acorns off his hoard while his eyes are dark. When they start to burn he is about to wake: freeze. If he sees you move you drop them all. A growl in his sleep means nothing. Keep going.',
      kind: 'brute', d: 2.45, hit: [.7], w: .24, far: 2.8, tail: 'plume', enter: 'stalk', fall: 'back', own: ['Acorn cannon', 'Nothing leaves the tree'],
      sig: ['Hoard fury', 2, [.36, .54, .72], (b, u, k, t) => { for (const a of [.36, .54, .72]) { const up = pulse(u, a - .15, a - .06, a - .05, a), dn = pulse(u, a - .02, a + .01, a + .04, a + .12); hold(b, .5 * up - .16 * dn, .05 * up + .1 * dn); b.pivot.position.y += .35 * up; b.pivot.rotation.x += .22 * dn - .12 * up; k.shake(b, t, 2 * pulse(u, a, a + .01, a + .04, a + .1)); } b.j.plume.rotation.z += .2 * sin(u * 30) * pulse(u, .1, .2, .8, .95); }],
      names: { sleep: 'Sleep', growl: 'Growl in his sleep', stir: 'Eyes open', wake: 'Search', spot: 'Catch you' },
      acts: k => ({
        sleep: { d: 4, loop: 1, f: (b, u, t) => { rest(b, t); b.eyes(0); } },
        growl: { d: 1.5, next: 'sleep', f: (b, u, t) => { rest(b, t); b.eyes(0); const q = pulse(u, .1, .25, .7, .95); k.shake(b, t, 1.6 * q); b.j.plume.rotation.z += .3 * q; b.pivot.rotation.y += .2 * q; } },
        stir: { d: .9, hits: [.12], next: 'wake', f: (b, u, t) => { const q = 1 - ease(u, .5, 1); b.pivot.rotation.x += .15 * q; hold(b, -.05 * q, -.08 * q); b.eyes(.12 + .5 * ease(u, .05, .3) + .38 * ease(u, .6, 1)); b.glow(1.1 * ease(u, .02, .14)); } },
        wake: { d: 1.8, next: 'sleep', f: (b, u) => { b.glow(1.2); b.pivot.rotation.y += .95 * sin(u * PI * 2); b.pivot.rotation.x += .1; hold(b, .1, -.1); b.j.plume.rotation.z -= .2; } },
        spot: { d: 2.45, next: 'sleep', hits: [.7], p: u => u, f: (b, u) => b.glow(1.2 * pulse(u, 0, .06, .8, 1)) }
      }),
      plan: (L, r, LEN) => {
        /* Every real waking starts with `stir` (his eyes begin to burn). `growl` is only sleep. */
        const o = []; let t = 0;
        while (t < LEN) {
          const k = t / LEN, d = round([4.6, 3.6, 2.8][L] * (1 - .25 * k) * (.75 + r() * .5)); o.push({ t, act: 'sleep', d }); t += d;
          if (L && r() < [0, .4, .65][L]) { o.push({ t, act: 'growl' }); t += 1.5; const e = round(.8 + r()); o.push({ t, act: 'sleep', d: e }); t += e; }
          const s = [1.2, .95, .75][L], w = round([1.4, 1.8, 2.2][L] * (.8 + r() * .5)); o.push({ t, act: 'stir', d: s }); t += s; o.push({ t, act: 'wake', d: w, watching: true }); t += w;
        }
        return o.filter(m => m.t < LEN - 1.6).map(m => m.d && m.t + m.d > LEN ? { ...m, d: round(LEN - m.t) } : m);
      },
      lines: { enter: ['Ten thousand. I will know if one is gone.', 'That sword? He was quieter than you.'], threat: ['I can smell your hands on them.', 'Put. It. Back.'], hurt: ['Winter is long. I remember faces.'], win: ['Your boots will fit nicely on the pile.'], lose: ['My... hoard...'] } },
    { id: 'berrybat', n: 'Berry Bats', no: 'N04', game: 'Creeping Brambles', tag: 'Three shadows, one hunt', who: 'They plant brambles in a circle around whoever sleeps in the forest. By sunrise the circle is closed, and they come back for breakfast.',
      how: 'A bat dives and drops a seed on a tile, and brambles creep out from there. Stomp the growing tips before they cover the floor. After a triple dive the swarm is slow and nothing gets planted.',
      kind: 'fly', d: 2.9, hit: [.53], w: .1, far: 1.6, wings: ['wing-1', 'wing1'], fall: 'left', own: ['Swarm dive', 'Blackout'], names: { sow: 'Seed dive', sowall: 'Triple dive' },
      build: () => [0, 1, 2].map(() => Henchmen.models.mushroom.make(4, true)), place: (b, i) => { const [x, y, z, k] = SPOT[i]; b.pivot.position.set(x, y, z); b.pivot.scale.setScalar(k); },
      turn: (b, x, y, z) => { b.pivot.rotation.x += x * .5; b.pivot.rotation.y += y * .8; b.pivot.rotation.z += z * .5; }, bite: (b, k) => { b.j.bite.scale.y *= 1 + 1.6 * k; },
      sig: ['Death circle', 2.6, [.5], (b, u, k, t, i) => { const q = pulse(u, .04, .24, .78, .97), a = u * 11 + i * PI * 2 / 3, p = b.pivot.position; p.x += (1.9 * sin(a) - p.x) * q; p.z += (1.2 + 1.5 * cos(a) - p.z) * q; p.y += (1 + .35 * sin(a * 2) - p.y) * q; b.pivot.rotation.y += (a + PI / 2) * q % (PI * 2); b.pivot.rotation.z -= .4 * q; }],
      acts: k => ({
        sow: { d: 1.5, hits: [.56], f: (b, u, t, i, o) => { if (i == (o.who || 0)) dive(b, u); else { b.pivot.rotation.x += .15; b.glow(.4); } } },
        sowall: { d: 2.1, hits: [.4, .56, .72], f: (b, u, t, i) => dive(b, Math.max(0, Math.min(1, (u - i * .16) / .7))) }
      }),
      plan: (L, r, LEN) => {
        const o = [{ t: 0, act: 'threat' }], TILES = 37; let t = 2.4, n = 0, who = 0; const pick = k => { const s = new Set(); while (s.size < k) s.add(Math.floor(r() * TILES)); return [...s]; };
        while (t < LEN - 3.5) {
          const k = t / LEN, grow = round([1.5, 1.15, .85][L] * (1 - .25 * k)); n++;
          if (n % [4, 5, 7][L] == 0) { o.push({ t, act: 'stun' }); t += 3.2; }
          else if (L && n % [9, 4, 3][L] == 0) { o.push({ t, act: 'sowall', tiles: pick(3), grow }); t += 2.1 + [2.4, 1.6, 1.1][L]; }
          else { o.push({ t, act: 'sow', who, tiles: pick(1), grow }); who = (who + 1) % 3; t += 1.5 + [1.8, 1.1, .7][L] * (1 - .3 * k); }
        }
        return o;
      },
      lines: { enter: ['Sleep. We will watch over you.', 'We were here before you closed your eyes.'], threat: ['The circle is almost closed.', 'One of us is behind you.'], hurt: ['Two more in the dark.'], win: ['Breakfast.'], lose: ['Back... to the cave...'] } }
  ]);
})();
