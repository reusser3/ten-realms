/* Mushroom forest henchmen: the forest is awake and it is hungry. How moves are written is at the top of henchmen.js. */
(() => {
  const round = n => Math.round(n * 100) / 100, { timing } = Henchmen;
Henchmen.add('mushroom', [
  { id: 'snapbud', n: 'Snapbud', no: 'N02', game: 'Root Stomp', tag: 'It turned to face you. Flowers do that', who: 'The most beautiful flower in the forest grows where the path ends. There used to be more path. Its roots drink whatever stops to look.',
    how: 'Every stomp sends a wave across the floor: jump it. On harder levels the stomps come in pairs, so it is jump, jump. After a long attack its roots are stuck and you can strike.',
    style: { breath: 1.2, stride: .5, step: .25, pace: .8, sway: .16, swing: .15, hunch: .1, scan: .3, open: .02 },
    names: { strike: 'Double bite', combo: 'Snap, snap, tear', heavy: 'Swallow whole', sig: 'Thorn bloom', fury: 'Garden of teeth', stomp: 'Root stomp', double: 'Twin stomp' },
    m: {
      idle: '1.6 look.3 tiltL.3|.9 look.5 tiltL.7 low.3|.25^ tiltR.5 jaw.5|.2! tiltR.5|1.3 -',
      walk: 'low.5 wide.3 jaw.15',
      enter: '.01 up-4.6 nod1.6 raise.9|1.1~ up-2 nod1.5 raise.95|.5^ up0 nod.9 raise1 bend.3|.5 nod.7 wide.6 spinL|.4^ bend-.4 wide1.1 jaw1.2 lean-.3 burn|.6~ = low.2|.5 -',
      threat: '.7 low1 bend.7 tiltL.8 wide.4|.8~ low1.1 bend.9 fwd.4 tiltR.9 jaw.5 reach.5|.12! low.9 bend1 fwd.5 jaw0|.3 =|.4 -',
      roar: '.45 bend.8 nod1 cross.9|.2^ bend-.6 nod-.6 jaw1.5 wide1.2|1~ bend-.7 nod-.5 jaw1.6 wide1.3 lookL.5|.4~ = lookR1|.4 -',
      strike: '.55 bend-.7 low-.5 jaw1.4 drag.6 crouch.3|.16! bend1.2 low.9 fwd1.2 reach.8 jaw1.3|.09 = jaw-1.3|.3 = tiltL1.2 lookR.6|.3 bend.3 tiltR.4|.4 -',
      combo: '.4 bankL.6 bend-.4 jaw1 lookR.4|.14! bend.9 twR1 jaw1 fwd.6 low.5|.08 = jaw-1|.28^ bankR.7 bend-.5 jaw1.2 twL.5|.14! bend1 twL1.1 jaw1.2 fwd1 low.5|.08 = jaw-1.2|.3^ up.7 bend-.8 raise.8 jaw1.5 fwd.9|.2! up0 bend1.3 low.6 pound1.1 fwd1.7|.35 = tiltL.9|.5 -',
      heavy: '.9~ bend-1 nod-.9 jaw1.7 raise.9 crouch.6|.4~ = burn.5|.17! bend1.6 low1.1 fwd1.5 jaw1.7 pound|.12 = jaw-1.7|.6^ bend-.9 nod-1.2 fwd.6|.2 = jaw.4|.18 = jaw0|.2 = jaw.4 nod-.9|.5 -',
      sig: '.5 crouch1 cross1.2 nod1.4 bend.7|.4~ = crouch.2 spinL.25|.17! up.5 crouch-.4 spinL.75 bend-.5 wide1.5 jaw1.4 nod-.6|.3 up0 crouch.6 wide1.3 jaw1.2|.5 -',
      fury: '.4 bend-.5 jaw1 raise.4|.13! bend1 fwd.6 jaw1 low.6|.25^ up.9 raise1 jaw.6 bend-.4|.18! up0 crouch.9 pound1.2 bend.6 stomp0|.3 crouch.7 cross1.1 bend.8 nod1|.5 = spinL1.0|.14! crouch.2 wide1.6 jaw1.5 bend-.6|.35~ raise1 bend-.9 jaw1.8 nod-.6 burn|.16! bend1.6 fwd2 low1 jaw1.8|.09 = jaw-1.8|.35 = tiltR1.3|.35 = tiltL2.6|.6 -',
      win: '.8 fwd.8 low.6 jaw.2|.5 fwd.8 bend-.5 nod-1 jaw.9 raise.8|.7~ = jaw.7 tiltL.4|.4 fwd.8 low1 tiltL.9|.9 fwd.8 low1.1 tiltR.9 jaw.4|.8 -',
      lose: '.25^ bend-.7 jaw1.3 raise.9|.5~ bend-.4 tiltL.9 jaw.7 wide.4 bankL.3|.5 bend.6 nod.9 bankR.4 crouch.6|.45! drop.95 bend.3 nod.4 raise.5 jaw.8 dark.6|.4 = jaw-.4 dark.4|.6 =',
      stomp: '.32^ crouch-.3 raise.7 bend-.2 stompL.9 stompR.7 up.55 jaw.4|.36! up0 crouch.9 pound.8 bend.4|.22 crouch.6 wide.5|.3 -',
      double: '.32^ crouch-.3 raise.7 bend-.2 stompL.9 stompR.7 up.55|.36! up0 crouch.9 pound.8 bend.4|.32^ up.75 raise1 bend-.4 jaw.8 stompL1 stompR1|.36! up0 crouch1.1 pound1.1 bend.6|.2 crouch.7 wide.7|.34 -' },
    exact: ['stomp', 'double'],
    plan: (L, r, LEN) => {
        /* Two waves are at least 0.65 seconds apart everywhere, so a jump in the game must be shorter than that. */
        const o = [{ t: 0, act: 'threat' }], speed = [3.2, 4.2, 5.2][L]; let t = 2.4, n = 0;
        while (t < LEN - 3.2) { const q = t / LEN; if (++n % [4, 5, 7][L] == 0) { o.push({ t, act: 'stun' }); t += timing('snapbud', 'stun').d + .1; continue; } const two = L && q > .15 && r() < [0, .3, .55][L]; o.push({ t, act: two ? 'double' : 'stomp', speed: round(speed * (1 + .35 * q)) }); t += (two ? 1.9 : 1.2) + [1, .55, .3][L] * (1 - .35 * q); }
        return o;
      },
    lines: { enter: ['You came so close. Everyone does.', 'My roots felt you an hour ago.'], threat: ['Lean in. Smell the flower.', 'You are standing on my dinner table.'], hurt: ['I grow back. You do not.'], win: ['The path is a little shorter now.'], lose: ['Dry... roots...'] } },
  { id: 'tunneler', n: 'Truffle Tunneler', no: 'N03', game: 'Whack-a-Truffle', tag: 'The ground is not empty', who: 'Hunters set traps for him. He digs under the traps, then under the hunters, then under the house. By morning there is only a hole.',
    how: 'He bursts out of the holes with your truffles in his claws. Hit him before he goes under. When he comes all the way out he stays longer and counts double. Leave the baby mushrooms alone.',
    sinks: 1, style: { breath: 1.5, stride: .7, step: .3, pace: 1.2, sway: .2, swing: .5, hunch: .5, scan: .22, open: .15, bounce: .06 },
    names: { strike: 'Undermine', combo: 'Rake and gore', heavy: 'Cave in', sig: 'Claw frenzy', fury: 'The floor gives way', pop: 'Burst out', fake: 'Rumble', surge: 'Full surge', bonk: 'Driven back' },
    m: {
      idle: '1.2 nod.4 lookL.3|.18^ nod.1 lookL.7 tiltL.4|.7 =|.18^ nod.1 lookR.7 tiltR.4|.7 =|1 -',
      walk: 'bend.5 low.4 guard.4 wide.2',
      enter: '.01 up-3.8 reach1.6 raise.3|.5~ up-3.4 reach1.7 raise.3|.18! up-1.7 raise1|.35 up-1.6 raise.5 wide.7|.3~ = bend.5|.4^ up0 bend.6 drag.5 fwd.4|.3^ bend-.4 wide1.1 jaw1.2 nod-.5 burn|.6~ = lookL.5|.4 -',
      threat: '.4 bend.9 low.5 dragR.7 reachL.9 crouch.7|.35 = dragR0 reachL-1 twL.5|.35 bend.9 low.5 crouch.7 reachR.9 dragL.7 twR.5|.5~ bend1 crouch.9 low.8 jaw.6 wide.5 fwd.5|.5 -',
      roar: '.4 bend.8 nod.8 pound1 crouch.6|.22^ bend-.5 nod-.8 wide1.3 raise.2 jaw1.4 crouch-.2|.45~ = tiltL.6|.45~ = tiltR1.2|.2! bend.8 pound1.3 crouch.8 jaw1|.5 -',
      strike: '.55 crouch1 bend.8 drag1.2 low.3|.2~ =|.15! fwd1.4 bend-.5 raise.8 reach.2 crouch-.4 jaw.8|.3 = wide.4|.35 bend.3 fwd.8 pound.5|.4 -',
      combo: '.35 twL.8 cockL.9 bend.3|.13! twR.9 crossL1.1 fwd.6 bend.5 stepL.5|.2 = cockR.8|.13! twL.9 crossR1.1 crossL-1.1 cockR-.8 fwd1.1 stepL-.5 stepR.5|.35 bend.8 low1 crouch.7 drag.6 fwd.9|.15! bend-.2 nod-.9 fwd1.9 jaw1.1 reach.3|.3 = |.5 -',
      heavy: '.6^ up.2 raise1 bend-.6 nod-.5|.55~ = jaw.9|.2! up0 raise0 pound1.25 bend1 crouch1.1 low.3|.25 =|.35~ = twL.4 bend.1|.35~ = twR.8|.45 up-.5 crouch.4|.5 up0',
      sig: '.3 bend.4 cockR.9 twR.4|.13! crossR1.1 twL.6 bend.6 fwd.3|.14! crossL1.2 twR.7 bend.6 fwd.7 cockR.4|.14! crossR1.1 twL.8 bend.7 fwd1.1 cockL.4|.14! crossL1.3 twR.9 bend.8 fwd1.5 cockR.5|.16! grab1.1 fwd2 bend.9 jaw1|.35 = cross.4|.5 -',
      fury: '.35 bend.9 crouch1 pound1|.35 up-2.6 reach1.5 raise.3 fwd.5|.5~ up-3.7 raise1 fwd1.5|.16! up.5 raise1 fwd1.8 jaw1.2 bend-.5|.25 up0 crouch.7 pound1.1 bend.7 fwd1.8|.25 = twL1 cockL|.13! crossL1.2 twR.8 bend.6 fwd2.2|.25 cockR1 twR1 bend.4 fwd2.2|.13! crossR1.2 twL.9 bend.7 fwd2.6|.3^ raise1.05 bend-.6 fwd2.5 jaw1.4|.3~ = burn.4|.17! pound1.3 bend1.1 crouch1.1 fwd2.8|.4 =|.7 -',
      win: '.7 bend.6 low.5 fwd.6|.4 bend.7 crouch.5 reachL.9 fwd.6|.3 = reachL-.9 dragL.7|.3 bend.7 crouch.5 reachR.9 fwd.6|.3 = reachR-.9 dragR.7|.4^ bend-.4 wide.9 jaw1.1 nod-.4 fwd.6|.7~ =|.6 -',
      lose: '.2^ bend-.6 raise.5 jaw1|.5~ bend.3 crossL.9 crossR.6 nod.6|.5! up-1.5 raise.9 nod-.5 jaw.9|.35~ = tiltL.6|.4 = tiltR.9 raise.05|1.1 up-4.6 raise1.05',
      pop: '.3! up.1 raise.95 bend-.2 jaw1.1|.15 up-.6 wide.9 bend.3 jaw.6|.55~ = low.4 lookL.4|.28 up-.7 raise.6 bend.2|.22 up-4.2 raise1',
      surge: '.32! up.8 raise1 bend-.4 jaw1.3|.18 up0 crouch.6 wide.8|.3^ raise1.05 bend-.5 crouch-.2|.17! raise0 pound1.3 bend1 crouch1|.3 =|.35~ bend.2 lookL.7 wide.9 jaw.8 twL.5|.35~ bend.2 lookR.7 wide.9 jaw.8 twR.5|.33 crouch.6 raise.7|.4 up-4.2 raise1',
      fake: '.01 up-4.2 raise.9|.35~ up-3 raise1|.2 = twL.5|.34 up-4.2 raise.9',
      bonk: '.07^ up-.9 nod1.2 wide1 crouch.4|.35 = tiltL.9 nod-.3 dark.5|.3~ up-1 tiltR.7 wide.7 jaw.9 burn|.48 up-4.2 raise1',
      hidden: '1 up-4.6 raise1' },
    set: { pop: { open: 1 }, surge: { open: 1 }, fake: { open: 1, quiet: 1, dust: [0, 1, 2] }, bonk: { open: 1 } },
    exact: ['pop', 'surge', 'fake', 'bonk'],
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
    air: 1, hover: .35, style: { breath: 1.1, bob: 1.1, tailspeed: 1.1, scan: .2, pace: .9, open: 0 },
    names: { strike: 'Drag and shock', combo: 'Whip and wither', heavy: 'Drowning in air', sig: 'Choking waltz', fury: 'The last breath', puff: 'Spore ring', lash: 'Lash' },
    m: {
      idle: '1.2 bell.5 tall.15|.8 grip.4 crouch.2|1 bell.7 tall.3 bankL.3|.9 grip.3 bankR.3|.9 -',
      walk: 'lean.4 tb.5 tr.6 bell.4 low.2',
      enter: '.01 up7 grip1.4 bell-.4 dark.7|1.5 up1.6 grip.6 spinL.5 dark.5|.7 up.3 tall.5 spinL.5 bell.6|.3 = grip.9 burn|.45^ up.3 tall1.1 grip-.6 bell1.2 jaw1|.5~ =|.5 -',
      threat: '.6 tall.3 grip.8 up.5 bell-.3|.6~ up.6 tfL.9 tfR.3 grip-.4 lookL.5 jaw.4|.6~ up.6 tfR.9 tfL.3 grip-.4 lookR.5 jaw.6|.5 -',
      roar: '.5 grip1.4 crouch.7 bell-.5 nod.7|.25^ tall1.4 grip-.7 up.8 bell1.4 jaw1.3 bend-.3|1~ = whirlL.4|.4 = whirlR.9|.5 -',
      strike: '.6 up.6 tf.9 grip.8 lean-.4|.16! up.1 tf1.1 grip-.8 lean.6 fwd1.1|.3 = grip1.2|.5~ grip1.6 tf.8 fwd.3 lean-.3 jaw.9 burn|.5 -',
      combo: '.35 whirlL.9 tsL.7 tw0 bankR.4|.15! whirlR1 tsL1.1 bankL.5 fwd.5 grip-.5|.32 whirlR1.1 tsR.8 bankL.6 grip.3|.15! whirlL1 tsR1.2 bankR.6 fwd1 grip-.6|.35 up.9 tr1 tb1 grip.5|.18! up0 tf1.3 tb.3 fwd1.4 lean.6 grip-.8|.6 -',
      heavy: '.9 up1.6 tall1 grip.4 bell1.2 whirlL.5|.5~ = jaw1.2 burn.6 grip.7|.2! up-.1 tall.9 grip-.9 bell-.6 crouch1|.4 =|.5 grip1 up.3 bell.8|.5 -',
      sig: '.35 whirlL.5 tall.3 grip.7 up.4|.6> spinL1 tall1 grip-.3 fwd.8 goL.9 bankL.6 up.5|.35! spinL.6 fwd1.6 tall1.2 grip-.6 bankL.5|.55> spinL.7 goR.9 fwd1 tall1 bankR.6 up.5|.3! spinL.7 fwd1.7 tall1.3 grip-.7|.35 grip.8 fwd.8|.5 -',
      fury: '.5 up1.2 grip1 bell1 tall.4|.17! up0 tall1 grip-.7 crouch.6|.35^ up.8 tfL1.2 whirlL.7 grip.3|.14! tfL1.1 whirlR.6 fwd.8 up.3 grip-.8|.25 up.8 tfR1.2 whirlR.7 fwd.8|.14! tfR1.1 whirlL.6 fwd1.4 up.3 grip-.8|.6> spinL2 tall1.2 up1 fwd1.2|.6~ up2 grip1.6 bell1.6 jaw1.4 burn fwd1|.2! up-.1 tall1.5 grip-1 bell-.6 crouch.8 fwd1.3 jaw1|.5 =|.7 -',
      win: '1 up.8 tall.4 fwd.7 spinL.25|1 up1.1 tall.7 bell.8 fwd.9 spinL.25|.6~ = jaw1 grip.6 burn.5|1 up.6 grip.4 spinL.5|.6 -',
      lose: '.25^ up.5 tall1 jaw1 bell.8|.7~ up.3 grip1 bankL.5 lookR.5|.7 up.1 bankR.9 grip.4 tall.2 dark.5|.6! fallR.85 tall1 grip.5 bell-.8 nod.6 dark.8|.9 = tall.2 bell-.3 dark.1',
      puff: '.7^ up1.1 bell1.3 grip.6 tall.35|.18~ = burn.5 bell.3|.17! up-.1 bell-.7 tall.8 grip-.5 crouch.4|.3 = tall.2|.35 -',
      lash: '.33 tfL1.4 grip.4 lean-.4 up.4 whirlR.3|.17! tfL.9 grip-1 lean.6 fwd.6 whirlL.1|.25 = grip.7|.35 -' },
    exact: ['puff', 'lash'],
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
    style: { breath: 1.9, stride: .7, step: .45, pace: 1.7, sway: .13, swing: .2, hunch: .35, scan: .26, open: .05, tail: .07, tailspeed: 2.1, kink: .3 },
    names: { strike: 'Acorn cannon', combo: 'Claw, claw, crush', heavy: 'Nothing leaves the tree', sig: 'Hoard fury', fury: 'Winter is here', sleep: 'Sleep', growl: 'Growl in his sleep', stir: 'Eyes open', wake: 'Search', spot: 'Catch you' },
    m: {
      idle: '.8 lookL.6 low.2|.12^ lookR.7 nod.2|.8 =|.12^ lookR.2 tiltR.6 guardL.2|.9 = jaw.2|1.2 -',
      walk: 'bend.5 low.7 guard.3 tail-.2 crouch.4',
      enter: '.01 up6 fwd-3 flip-1 crouch.5 guard.8|.55> up4.6 fwd-1.4 flip.7 guard.8|.3! up0 flip.3 fwd0 crouch1.1 bend.8 pound1|.5 = lookL.5|.5 bend.2 crouch.5 twR.4 guard.7 low.4|.3^ bend-.3 wide.8 jaw1.2 tail.5 burn|.5~ =|.4 -',
      threat: '.5 guard.8 crouch.5 bend.4 tail.7|.35 = twL.5 lookR.4 jaw.4|.12! = jaw-.4|.12 = jaw.5|.12! = jaw-.5|.5~ bend.7 low1 fwd.5 tail.9 grab.8 jaw.7|.4 -',
      roar: '.4 crouch.9 bend.7 cross.8 tail-.5|.2^ crouch-.3 bend-.6 wide1.1 tail1 jaw1.4 nod-.4|.5~ = |.15! pound1.1 bend.6 crouch.6 jaw1|.2^ wide1.1 bend-.5 jaw1.3 crouch-.2|.4~ =|.4 -',
      strike: '.5 twR.9 cockR1.1 crouch.5 reachL.5 bend-.2 tail.5|.2~ = lean-.3|.14! twL1 reachR1.25 lean.5 fwd.8 stepR.7 tail-.4|.12 = guardR.3|.4 twL.5 crouch.3 fwd.5 lookR.4|.4 -',
      combo: '.3 raiseL.7 twL.5 crouch.3|.12! crossL1 bend.7 twR.5 fwd.5 jaw.5|.22 raiseR.7 twR.6 bend.2 fwd.5|.12! crossR1 bend.7 twL.6 fwd1|.3^ up.9 raise1 bend-.5 fwd1.4 jaw1|.19! up0 pound1.2 bend1.1 crouch.9 fwd2|.3 =|.5 -',
      heavy: '.6 crouch.9 grab.9 bend.6 tail-.4|.5~ = twR.7 tail.9|.45> spinL1 crouch.3 reach1 bend0 fwd.7 tail.2|.15! spinL.0 raise0 reach1.3 lean.6 fwd1.3 jaw1.2 bend.4|.4 = guard.2|.5 -',
      sig: '.3^ raise1 bend-.4 up.3|.14! up0 pound1.15 bend.8 crouch.7|.2^ raise1 bend-.4 up.4 fwd.4|.14! up0 pound1.15 bend.9 crouch.8 twL.5 fwd.4|.2^ raise1.05 bend-.5 up.6 fwd.8|.15! up0 pound1.2 bend1.1 crouch1 twR.6 fwd1|.45~ = jaw1.2 low.5 burn.5|.5 -',
      fury: '.4 crouch1 low1 bend.6 tail.9|.17! fwd1.5 up.2 reach1.2 jaw1 lean.4|.15 = jaw-1 grab.4|.3 fwd1.2 twL.9 cockL1|.13! fwd1.5 crossL1.2 twR.9|.45> spinR1 tail.9 fwd1.7 lashL1|.12! spinR.0 lashR1.2 tail.4 fwd1.9 bend.5 pound.7|.45^ up1.9 flip1 guard1 fwd1.5|.15^ up2 raise1 jaw1.4 fwd1.8|.2! up0 pound1.3 bend1.2 crouch1.1 fwd2.4|.5 = low.4 jaw1|.7 -',
      win: '.7 fwd.6 bend.3 guard.6 low.3|.5 fwd.6 guard.9 bend-.2 tail.8 lookL.4|.6~ = jaw.9 nod-.4|.6 fwd.6 cross1.1 bend.5 low.6 tail.4|.7 = lookR.8 jaw.3|.7 -',
      lose: '.2^ bend-.6 raiseR.7 wideL.8 jaw1.1|.4 stepL.7 twR.6 bend.1 grabR.7 fwd-.4|.4 stepR.6 twL.5 bend.4 grabL.8 nod.7 fwd-.5|.5! keel1 bend-.3 wide.8 nod-.4 jaw.7 dark.4|.25^ = reachR.6 dark.1|.7 = reachR-.6 jaw-.5 dark.5',
      sleep: '2 dark1 nod1 bend.5 crouch.5 grab.7 tail.7|2 dark1 nod1.1 bend.6 crouch.55 grab.68 tail.75',
      growl: '.35~ dark1 nod.8 bend.4 crouch.5 grab.8 tail.8 jaw.5 twL.3|.6~ dark1 nod.9 bend.5 crouch.5 grab.8 tail.6 jaw.6 lashL.5|.55 dark1 nod1 bend.5 crouch.5 grab.7 tail.7',
      stir: '.11! nod1 bend.5 crouch.5 grab.7 tail.7 burn|.4 nod.5 bend.4 crouch.4 grab.8 tail.9 burn1.2|.39 low.4 bend.2 guard.5 tail.6 burn1.2',
      wake: '.35 lookL1.2 twL.7 low.5 guard.6 tail.6 burn1.2|.3 =|.4 lookR1.2 twR.7 low.5 guard.6 tail.6 burn1.2|.35 = tiltR.5|.4 low.5 guard.5 tail.6 burn1.2',
      spot: '.3^ bend-.5 lookL.0 raiseR1 jaw1.2 burn1.2 up.2|.5~ = |.2! up0 reachR1.3 lean.6 twL.6 fwd.7 jaw1.3 burn1.2|.7~ =|.75 nod1 bend.5 crouch.5 grab.7 tail.7 dark.7' },
    set: { growl: { open: 1, next: 'sleep' }, stir: { open: 1, next: 'wake' }, wake: { open: 1, next: 'sleep' }, spot: { open: 1, next: 'sleep' } },
    exact: ['growl', 'stir', 'wake', 'spot'],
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
    air: 1, hover: .25, style: { bob: 2.3, wing: 9.5, flap: 1.15, wingx: .16, scan: .3, pace: 3, breath: 2.6 },
    names: { strike: 'Swarm dive', combo: 'Left, right, behind you', heavy: 'Blackout', sig: 'Death circle', fury: 'No moon tonight', sow: 'Seed dive', sowall: 'Triple dive' },
    m: {
      idle: '.9 bankL.4 lookR.3|.15^ tiltL.8 jaw.4|.6 =|.8 bankR.4 up.3|.15^ tiltR.7|.9 -',
      walk: 'lean.7 trail.3 jaw.2',
      enter: '.01 up6 fwd-6 goL5 bankR1.6 beat.4|.9> up2 fwd2 goL2.4 bankR1.5|.7> up.8 goR2.6 fwd1.6 bankL1.5|.5 up.6 bankL.2 cloak1 flap-1|.45^ up.9 cloak0 wup1 jaw1.4 rear.3|.5~ =|.4 -',
      threat: '.5 cloak1 flap-1.1 up.4 low.6|.5~ = lookL.5 burn.5|.15^ wup.9 jaw1.3 fwd.8 low.5|.6~ = tiltR.6|.4 -',
      roar: '.4 wdn1 crouch.6 nod.6 flap-.8|.18^ wup1.1 up1 jaw1.6 nod-.7 bend-.4|.9~ = beat1.4 bankL.4|.4 -',
      strike: '.45 up1.4 rear.4 wup.8 beat.6|.12 = flap-1 wback1 lean1|.22! up-.2 fwd2.4 lean1.2 wback1.1 flap-1 jaw1.2|.3^ up1.2 fwd2 rear.6 wup.5|.45 -',
      combo: '.35 goL1.4 bankL1.1 up.7|.2! goR.4 fwd2 bankR.7 lean.8 up0 jaw1|.3^ goR1.8 up1.1 bankR1.3 fwd1.2|.2! goL.5 fwd2.2 bankL.8 lean.8 up0 jaw1|.35> up1.5 spinL.5 fwd3.2 goL0|.2! up.1 fwd1.2 lean.9 jaw1.3|.3^ up.9 spinL.5|.45 -',
      heavy: '.7 up2.4 cloak1.1 flap-1.1 nod.7|.5~ = spinL1 burn.6|.25! up-.2 fwd1.6 wup.3 cloak0 lean1.3 jaw1.4|.15^ wfwd1.2 up.2 fwd1.6|.4~ = cloak.6 jaw.7|.5 -',
      sig: '.4 up.9 bankL.8 beat.6|1.05> spinL1 up1.3 bankL1.3 fwd.5 beat1|.3! spinL.5 up0 fwd2.3 lean1 jaw1.3 wback.7|.4^ spinL.5 up1.2 fwd1 bankL.6|.5 -',
      fury: '.4 cloak1 flap-1.1 crouch.4|.16^ wup1 up1.3 jaw1.2|.2! up0 fwd2 lean1 wback.9 jaw1|.35^ goL1.8 up1.2 bankL1.2 fwd1.4|.2! goR.3 up0 fwd2.3 lean1 bankR.5 jaw1|.35^ goR1.9 up1.4 bankR1.2 fwd1.4|.5> rollR1 up1.8 goR.6 fwd1.4|.5~ up2.2 cloak1.2 flap-1.1 burn fwd1.2|.23! up-.2 fwd2.8 cloak0 lean1.3 wback1 jaw1.5|.4^ up1 fwd1.6 rear.5 wup1 jaw1|.6 -',
      win: '.8 up.6 fwd.6 bankL.6|.7 up.9 fwd1 bankR.6 wup.4|.5 up.4 fwd1 cloak1 flap-1.1 low.4|.7~ = lookL.5 burn.4|.6~ = lookR1 jaw.8|.6 -',
      lose: '.2^ up.6 wup1 jaw1.2 rear.5|.5> up1 rollL1 fwd-.4 beat1.5 wup.3|.3 up.5 bankR1.1 wback.6 flap-.6|.45! up0 drop1 wdn.3 wback.4 flap-1.2 nod-.6 dark.5|.8 = wdn-.3 dark.4',
      sow: '.35^ up1 rear.6 wup.7 beat.6|.18 up.9 lean.9 wback.9 flap-1|.31! up-.5 fwd1.9 lean.9 wback1 flap-1 jaw1|.3^ up.5 fwd1.5 rear.5 wup.6|.36 -',
      sowall: '.4^ up1.1 rear.6 wup.7 beat.6|.28 up1 lean1 wback1 flap-1 rollL.5|.38! up-.5 fwd1.7 lean.8 rollL.5 jaw1.2|.5^ up.7 fwd1 rear.6 wup.8|.54 -' },
    place: [[0, 1.1, 0, 1], [-4.3, .5, -1.3, .7], [4.3, 1.6, -1.3, .7]],
    set: { sow: { solo: 1 }, sowall: { wave: .3, hits: [.36, .503, .646] } },
    exact: ['sow', 'sowall'],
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
