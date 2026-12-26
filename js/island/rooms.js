/* The inside of a building: a small open-front room in the realm's style, furnished by building and level.
   build() returns the drawing and the round things you cannot walk through. */
const Rooms = (() => {
  const K = Kit, T = THREE, PI = Math.PI, B = K.box, C = K.cyl, S = K.ball, G = (x, z, o, f) => K.group(x, o.y || 0, z, o, f), gold = '#e0b040', lamp = ['#ffcf6a', 1.7], fire = ['#ff7a1f', 2.2];
  const table = (w, d, c, x, z, r = 0) => G(x, z, { r }, () => { B(w, .05, d, c, 0, .26); for (const a of [-1, 1]) for (const b of [-1, 1]) B(.05, .26, .05, c, a * w * .42, 0, b * d * .38); });
  const chair = (c, x, z, r) => G(x, z, { r }, () => { B(.2, .04, .2, c, 0, .15); B(.2, .22, .03, c, 0, .19, -.09); for (const a of [-1, 1]) for (const b of [-1, 1]) B(.025, .15, .025, c, a * .08, 0, b * .08); });
  const rack = (x, z, c, n) => G(x, z, {}, () => { B(.12 * n + .15, .04, .12, c, 0, .12); B(.12 * n + .15, .04, .08, c, 0, .42); for (let i = 0; i < n; i++) { const a = (i - (n - 1) / 2) * .13; K.rod([a, .05, .06], [a, .72, 0], .012, '#8a6238'); i % 3 == 0 ? K.cone(.03, .12, '#c3ccd3', a, .7, 0, 6) : i % 3 == 1 ? B(.03, .3, .02, '#d5dbe0', a, .5, 0) : S(.05, '#5f666e', a, .74, 0); } });
  const dummy = (x, z, c) => G(x, z, {}, () => { C(.12, .14, .04, c, 0, 0, 0, 12); C(.02, .02, .5, c, 0, 0, 0, 6); C(.09, .08, .2, '#c9a860', 0, .22, 0, 10); S(.075, '#d8c08a', 0, .5); B(.34, .03, .03, c, 0, .36); });
  const banner = (x, z, a, b, h = .8) => { B(.3, h, .02, a, x, 1.45 - h, z); B(.3, .06, .025, b, x, 1.4 - h * .5, z); K.add(new T.ConeGeometry(.15, .14, 3), a, x, 1.4 - h - .02, z, o => { o.rotation.x = PI; o.scale.z = .08; }); B(.36, .03, .03, gold, x, 1.45, z); };
  const shelf = (x, z, c, goods) => G(x, z, {}, () => { for (let i = 0; i < 3; i++) { B(.8, .03, .2, c, 0, .2 + i * .32); for (let j = 0; j < 4; j++) goods(-.28 + j * .19, .23 + i * .32, i * 4 + j); } for (const a of [-1, 1]) B(.03, 1, .2, c, a * .4); });
  /* An open closet with clothes on a rail */
  const wardrobe = (x, z, s) => { G(x, z, {}, () => { B(.92, .06, .34, s.trim); B(.86, 1.0, .03, s.wood, 0, .06, -.14); for (const a of [-1, 1]) { B(.04, 1.0, .3, s.wood, a * .42, .06); G(a * .44, .15, { r: a * -1.05 }, () => { B(.4, .96, .03, s.wood, a * -.2 * -1, .08); B(.28, .36, .035, s.trim, a * .2, .16); B(.28, .36, .035, s.trim, a * .2, .6); S(.025, gold, a * .35, .55, .03); }); } B(.96, .08, .38, s.trim, 0, 1.06); K.gable(.96, .16, .3, s.wood, 0, 1.14, 0); S(.045, gold, 0, 1.33); K.rod([-.4, .92, 0], [.4, .92, 0], .012, gold);
    [s.cloth[0], '#f3ead6', s.cloth[1], '#3f6fb0', '#e6b13c'].forEach((c, i) => { const q = (i - 2) * .15; K.cone(.075, .12, c, q, .8, 0, 8); C(.06, .085, .36 - .05 * (i % 2), c, q, .46 + .05 * (i % 2), 0, 10); }); for (const q of [-.24, .02, .24]) { B(.07, .06, .14, '#5a3a26', q, .06, .02); B(.07, .06, .14, '#5a3a26', q + .09, .06, .02); } }); return { x, z }; };
  function build(r, t, l) {
    const s = Realms.STYLE[r], W = ROOM.w, D = ROOM.d, solid = [], stands = [], boats = []; let closet = null; const stop = (x, z, q) => solid.push([x, z, q]), g = K.make(() => {
      // Floor, walls with openings of light, and a rug
      B(W * 2 + .3, .16, D * 2 + .3, s.wood, 0, -.17); for (let i = 0; i < 10; i++) B(W * .2 - .012, .02, D * 2, s.floor, (i - 4.5) * W * .2, -.015);
      for (const [w, d, x, z] of [[W * 2 + .3, .15, 0, -D - .07], [.15, D * 2 + .3, -W - .07, 0], [.15, D * 2 + .3, W + .07, 0]]) { B(w, 1.55, d, s.wall, x, 0, z); B(w + .04, .12, d + .04, s.wood, x, 0, z); B(w + .06, .09, d + .06, s.trim, x, 1.55, z); }
      for (let i = 0; i < 5; i++) { const x = (i - 2) * W * .49; B(.12, 1.55, .08, s.wall2, x, 0, -D + .02); }
      for (const x of [-W * .73, W * .73]) { B(.34, .42, .03, ['#bfe3f2', 1.25], x, .72, -D + .02); B(.4, .04, .05, s.wood, x, .7, -D + .03); B(.03, .42, .04, s.wood, x, .72, -D + .03); }
      for (const a of [-1, 1]) for (const z of [-D * .4, D * .45]) { C(.015, .015, .14, s.trim, a * (W - .1), .98, z, 5); S(.055, r == 9 ? ['#9ff0ea', 1.6] : lamp, a * (W - .1), 1.16, z); }
      B(1.5 + .3 * l, .012, 1.1 + .15 * l, s.cloth[0], 0, .006, .35); B(1.3 + .3 * l, .014, .9 + .15 * l, s.cloth[1], 0, .007, .35); B(1.15 + .3 * l, .016, .75 + .15 * l, s.cloth[0], 0, .008, .35);
      B(.7, .02, .3, '#5a4632', 0, .004, D - .12); // doormat
      if (t == 'hall') {
        for (let i = 0; i < l; i++) B(1.7 - i * .3, .08, 1.0 - i * .2, i % 2 ? s.wall2 : s.wood, 0, i * .08, -D + .55); stop(0, -D + .5, .72);
        G(0, -D + .5, { y: l * .08 }, () => { B(.42, .08, .36, s.cloth[0], 0, .2); B(.46, .2, .4, l > 1 ? gold : s.wood); B(.46, .7 + .1 * l, .06, l > 2 ? gold : s.wood, 0, 0, -.18); B(.36, .5, .04, s.cloth[0], 0, .28, -.15); for (const a of [-1, 1]) { B(.06, .34, .36, l > 1 ? gold : s.wood, a * .23); S(.05, l > 1 ? gold : s.trim, a * .23, .76 + .1 * l, -.18); } });
        for (const x of [-1, 1]) { banner(x * 1.05, -D + .05, s.cloth[0], s.cloth[1]); if (l > 1) banner(x * 1.47, -D + .05, s.cloth[1], s.cloth[0], .6); }
        closet = wardrobe(-2.36, -D + .24, s); stop(-2.55, -D + .2, .32); stop(-2.17, -D + .2, .32);
        table(1.0, .42, s.wood, -1.75, .3, PI / 2); stop(-1.75, .05, .33); stop(-1.75, .55, .33); for (let i = 0; i < 2 + l; i++) { S(.045, ['#c23f2e', '#e6b13c', '#5f8a3a'][i % 3], -1.75 + (i % 2) * .12 - .06, .35, -.05 + i * .17); } for (const z of [0, .6]) chair(s.wood, -1.3, z, -PI / 2);
        if (l > 1) { table(1.0, .42, s.wood, 1.75, .3, PI / 2); stop(1.75, .05, .33); stop(1.75, .55, .33); for (const z of [0, .6]) chair(s.wood, 1.3, z, PI / 2); for (let i = 0; i < 4; i++) S(.04, gold, 1.75 + (i % 2) * .12 - .06, .34, 0 + i * .18); }
        if (l > 2) { for (const x of [-.95, .95]) { C(.09, .12, 1.5, s.wall2, x, 0, -.75, 12); C(.14, .1, .08, gold, x, 1.45, -.75, 12); stop(x, -.75, .15); } K.add(new T.TorusGeometry(.4, .02, 6, 26), gold, 0, 1.75, .3, o => o.rotation.x = PI / 2); for (let i = 0; i < 6; i++) S(.045, lamp, Math.cos(i * 1.047) * .4, 1.81, .3 + Math.sin(i * 1.047) * .4); }
      } else if (t == 'work') {
        G(-1.9, -D + .5, {}, () => { B(.8, .6, .6, '#77706c'); B(.5, .36, .05, fire, 0, .12, .29); B(.9, .1, .7, '#5e5854', 0, .6); C(.17, .28, .9, '#77706c', 0, .7, 0, 10); }); stop(-1.9, -D + .5, .5);
        G(-.75, -.75, { r: .3 }, () => { C(.15, .19, .24, s.wood, 0, 0, 0, 10); B(.4, .1, .15, '#5d6068', 0, .3); B(.16, .08, .15, '#5d6068', 0, .24); B(.2, .03, .06, fire, .02, .4); }); stop(-.75, -.75, .24);
        table(1.2, .5, s.wood, 1.2, -D + .55); stop(.9, -D + .5, .34); stop(1.5, -D + .5, .34); for (let i = 0; i < 2 + l * 2; i++) B(.06 + .03 * (i % 3), .05, .06, ['#c3ccd3', '#c9803c', '#8a6238'][i % 3], .72 + i * .14, .31, -D + .45 + (i % 2) * .18);
        B(1.0, .5, .03, s.wood, 1.2, .75, -D + .03); for (let i = 0; i < 5; i++) { K.rod([.82 + i * .19, 1.18, -D + .07], [.82 + i * .19, .9, -D + .07], .012, '#8a6238'); B(.08, .05, .03, '#8d959c', .82 + i * .19, .84, -D + .06); }
        if (l > 1) { shelf(2.2, .2, s.wood, (x, y, i) => S(.05, ['#8d959c', '#c9803c', '#9b6cff'][i % 3], x, y + .04, 0)); stop(1.95, .2, .22); stop(2.45, .2, .22); K.put('resource_lumber', -2.35, .6, { s: .9, r: 1.5 }); stop(-2.35, .6, .32); }
        if (l > 2) { for (const [x, y, q] of [[-.35, 1.0, .26], [.02, 1.22, .17]]) K.add(new T.TorusGeometry(q, .05, 6, 12), gold, x, y, -D + .1); K.put('resource_stone', -2.35, 1.5, { s: .9 }); stop(-2.35, 1.5, .28); }
      } else if (t == 'market') {
        const goods = (x, y, i) => i % 4 == 0 ? C(.045, .04, .12, ['#c23f2e', '#3f6d94', gold][i % 3], x, y, 0, 8) : i % 4 == 1 ? S(.05, '#e6b13c', x, y + .04, 0) : i % 4 == 2 ? B(.09, .09, .09, s.cloth[i % 2], x, y) : S(.05, '#5f8a3a', x, y + .04, 0);
        /* A long counter with the four ships this market sells, as models */
        B(3.3, .34, .5, s.wood, 0, 0, -.95); B(3.44, .05, .62, s.trim, 0, .34, -.95); for (let i = 0; i < 9; i++) stop((i - 4) * .4, -.95, .32); for (const x of [-1.26, -.42, .42, 1.26]) { C(.33, .35, .04, s.cloth[1], x, .39, -.95, 24); C(.29, .31, .03, ['#3f9fb0', 1], x, .425, -.95, 24); boats.push([x, .455, -.95, 1]); }
        shelf(-1.7, -D + .2, s.wood, goods); stop(-1.95, -D + .2, .22); stop(-1.45, -D + .2, .22); K.put('barrel', -2.65, -1.35, { s: 1.6 }); stop(-2.65, -1.35, .2);
        /* Stands for the four costumes this market sells */
        for (const [x, z] of [[-2.25, .95], [-2.25, -.35], [2.25, -.35], [2.25, .95]]) { C(.36, .4, .1, s.wood, x, 0, z, 24); C(.33, .36, .06, s.trim, x, .1, z, 24); C(.3, .3, .02, s.cloth[0], x, .155, z, 24); stop(x, z, .4); stands.push([x, .17, z]); }
        if (l > 1) { shelf(1.7, -D + .2, s.wood, goods); stop(1.95, -D + .2, .22); stop(1.45, -D + .2, .22); K.put('sack', 2.7, -1.25, { s: 1.7 }); stop(2.7, -1.25, .18); K.put('crate_A_big', -2.6, 1.8, { s: 1.4, r: .3 }); stop(-2.6, 1.8, .2); }
        if (l > 2) { B(.45, .24, .28, '#8a5a30', 0, 0, -1.95); B(.47, .07, .3, gold, 0, .24, -1.95); stop(0, -1.95, .28); for (let i = 0; i < 9; i++) S(.04, gold, -.15 + (i % 4) * .1, .33, -2.03 + (i % 3) * .07); for (let i = 0; i < 6; i++) B(.24, .02, .5, s.cloth[i % 2], (i - 2.5) * .24, 1.42, -D + .32, 0); }
      } else if (t == 'yard') {
        B(3.4, .03, 2.4, '#c9a860', 0, .01, .1); for (const a of [-1, 1]) B(3.5, .05, .07, s.wood, 0, .01, .1 + a * 1.2);
        rack(-1.6, -D + .2, s.wood, 3 + l); stop(-1.9, -D + .15, .25); stop(-1.3, -D + .15, .25); dummy(-1.1, -.5, s.wood); stop(-1.1, -.5, .2); K.put('target', 1.6, -D + .35, { s: 2.6 }); stop(1.6, -D + .3, .26);
        if (l > 1) { dummy(0, -.8, s.wood); stop(0, -.8, .2); K.put('target', .8, -D + .35, { s: 2.6 }); stop(.8, -D + .3, .26); banner(0, -D + .05, s.cloth[0], s.cloth[1]); }
        if (l > 2) { dummy(1.1, -.5, s.wood); stop(1.1, -.5, .2); rack(2.35, .9, s.wood, 4); stop(2.35, .9, .32); C(.16, .2, .3, s.trim, -2.4, 0, .9, 12); C(.05, .02, .16, gold, -2.4, .3, .9, 8); S(.09, gold, -2.4, .52, .9, 1, .9, 1); stop(-2.4, .9, .24); }
      } else {
        for (let i = 0; i < l; i++) C(.95 - i * .2, 1 - i * .2, .1, i % 2 ? s.trim : s.wall2, 0, i * .1, -.75, 26); K.group(0, l * .1, -.75, { s: .8 + .12 * l }, () => Realms.monument(r, .75)); stop(0, -.75, .98);
        for (const x of [-1, 1]) for (const z of l > 1 ? [-1.3, .2] : [-1.3]) { C(.16, .2, .5, s.wall2, x * 1.9, 0, z, 12); C(.2, .16, .05, gold, x * 1.9, .5, z, 12); stop(x * 1.9, z, .24); x * z > 0 ? (C(.05, .02, .14, gold, x * 1.9, .55, z, 8), S(.08, gold, x * 1.9, .74, z)) : K.add(new T.OctahedronGeometry(.11), ['#9b6cff', 1.3], x * 1.9, .7, z); }
        for (const x of [-1, 1]) banner(x * 1.05, -D + .05, s.cloth[0], s.cloth[1]); if (l > 2) for (let i = 0; i < 8; i++) { const a = i * PI / 4 + .39; C(.03, .035, .12 + .04 * (i % 2), '#fff6dd', Math.cos(a) * 1.12, 0, -.75 + Math.sin(a) * 1.12, 8); S(.03, fire, Math.cos(a) * 1.12, .17 + .04 * (i % 2), -.75 + Math.sin(a) * 1.12, .8, 1.5, .8); }
      }
    }); return { g, solid, stands: stands.concat(boats), closet };
  }
  return { build };
})();
