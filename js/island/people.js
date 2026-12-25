/* Player pieces for the ten realms, and the Leviathan. */
const Folk = (() => {
  const K = Kit, T = THREE, PI = Math.PI, B = K.box, C = K.cyl, S = K.ball;
  // coat, trim, legs, skin
  const LOOK = [['#35589c', '#e3b341', '#3b4458', '#e8b48c'], ['#f4efe4', '#c4613a', '#e8b48c', '#d9a27a'], ['#b5302a', '#e0b040', '#2f3a4a', '#e6bd92'], ['#7a5a34', '#5fae4a', '#a5713d', '#a9713f'], ['#f0dcb4', '#2f9c9a', '#e2c793', '#b97f4e'], ['#6d5a48', '#8a5a34', '#4a4038', '#f0c4a2'], ['#7d2b2b', '#e3b341', '#2b2b35', '#d99e70'], ['#4b4650', '#ff7a2a', '#2f2b33', '#c88a62'], ['#f7f3ea', '#4d97d8', '#dfe6ee', '#e8b48c'], ['#2f9c94', '#f0a4b4', '#227a78', '#8fd0b4']];
  const HAT = [
    () => { K.add(new T.SphereGeometry(.1, 14, 8, 0, PI * 2, 0, PI * .52), '#aab4bd', 0, .47, -.006); B(.2, .02, .03, '#e3b341', 0, .47, .075); K.tube([[0, .57, .02], [0, .63, -.03], [0, .6, -.11], [0, .52, -.14]], .028, '#c8392c', 10); },
    () => { K.add(new T.SphereGeometry(.094, 12, 7, 0, PI * 2, 0, PI * .5), '#5a3a22', 0, .475, -.012); for (let i = 0; i < 9; i++) { const a = -.6 + i * (PI + 1.2) / 8; S(.022, i == 4 ? '#e0b040' : '#e6c04a', Math.cos(a) * .097, .5, -Math.sin(a) * .097 + .0, 1.4, .8, 1); } },
    () => { K.cone(.19, .12, '#d9b36a', 0, .5, 0, 16); S(.03, '#b5302a', 0, .62, 0); },
    () => { K.add(new T.SphereGeometry(.094, 12, 7, 0, PI * 2, 0, PI * .5), '#2a1c14', 0, .475, -.012); C(.1, .1, .025, '#d9a03a', 0, .49, 0, 12); for (let i = -2; i < 3; i++) K.add(new T.ConeGeometry(.026, .19, 6), i % 2 ? '#e8633a' : '#5fae4a', i * .037, .59, -.05, o => { o.rotation.z = -i * .28; o.scale.z = .4; }); },
    () => { S(.105, '#f7f0e0', 0, .52, -.005, 1.08, .72, 1.08); S(.07, '#f7f0e0', 0, .58, -.01, 1.1, .7, 1.1); S(.024, '#2f9c9a', 0, .55, .1); },
    () => { K.add(new T.SphereGeometry(.1, 14, 8, 0, PI * 2, 0, PI * .5), '#7d848b', 0, .475, -.004); for (const s of [-1, 1]) K.tube([[s * .085, .52, 0], [s * .15, .54, 0], [s * .16, .62, .01]], .02, '#efe6d2', 8); S(.075, '#d8893a', 0, .405, .05, 1, .9, .7); },
    () => { K.add(new T.SphereGeometry(.094, 12, 7, 0, PI * 2, 0, PI * .5), '#2a1c14', 0, .465, -.012); K.add(new T.CylinderGeometry(.16, .13, .04, 3), '#22222a', 0, .53, 0, o => o.rotation.y = PI); S(.085, '#22222a', 0, .54, 0, 1, .7, 1); S(.02, '#efe9dc', 0, .565, .085); B(.045, .03, .012, '#1b1b20', .034, .455, .08); },
    () => { K.add(new T.SphereGeometry(.096, 12, 7, 0, PI * 2, 0, PI * .5), '#6b3226', 0, .475, -.006); for (const s of [-1, 1]) K.add(new T.CylinderGeometry(.03, .03, .03, 10), '#ffb547', s * .036, .5, .09, o => o.rotation.x = PI / 2); S(.075, '#8a3a20', 0, .4, .05, 1.05, 1.1, .75); },
    () => { K.add(new T.SphereGeometry(.094, 12, 7, 0, PI * 2, 0, PI * .5), '#f0d58a', 0, .475, -.012); K.add(new T.TorusGeometry(.085, .013, 6, 18), '#ffd76a', 0, .63, 0, o => o.rotation.x = PI / 2); for (const s of [-1, 1]) for (let i = 0; i < 3; i++) S(.075 - i * .013, '#ffffff', s * (.1 + i * .055), .33 + i * .035, -.09, 1.5, .55, .3); },
    () => { K.shell(.095, '#f0a4b4', 0, .475, -.006); for (let i = 0; i < 5; i++) K.cone(.02, .08, '#e8c56a', (i - 2) * .035, .555 - Math.abs(i - 2) * .012, .03, 5); K.add(new T.ConeGeometry(.07, .2, 4), '#5fc2b0', 0, .3, -.13, o => { o.rotation.x = -.6; o.scale.x = .25; }); }];
  function person(r) { // about .55 tall, faces +z
    const [coat, trim, legs, skin] = LOOK[r], g = new T.Group();
    const leg = s => { const l = K.make(() => { B(.075, .15, .09, legs, 0, -.15); B(.085, .05, .13, r == 1 || r == 4 ? '#a5713d' : '#4a3222', 0, -.17, .015); }); l.position.set(s * .055, .17, 0); return l; };
    const arm = s => { const a = K.make(() => { S(.05, r ? coat : '#aab4bd'); B(.055, .15, .06, coat, 0, -.15); S(.035, skin, 0, -.17, 0); if (s > 0) TOOL[r](); else if (r == 0 || r == 5) { K.add(new T.CylinderGeometry(.1, .1, .02, 14), r ? '#b8392e' : '#35589c', -.045, -.1, .02, o => o.rotation.z = PI / 2); S(.03, '#e3b341', -.06, -.1, .02); } }); a.position.set(s * .125, .345, 0); return a; };
    g.add(K.make(() => { C(.085, r == 1 || r == 2 || r == 4 ? .125 : .105, r == 1 || r == 2 || r == 4 ? .24 : .19, coat, 0, r == 1 || r == 2 || r == 4 ? .11 : .16, 0, 12); C(.108, .108, .025, trim, 0, .2, 0, 12); S(.09, r ? coat : '#aab4bd', 0, .34, 0, 1.1, .55, .9); if (r == 1) K.rod([-.09, .36, .05], [.08, .2, .09], .025, trim); S(.088, skin, 0, .46, 0); for (const s of [-1, 1]) S(.014, '#1c1c22', s * .034, .465, .08); HAT[r](); if ([0, 5, 6].includes(r)) K.add(new T.CylinderGeometry(.09, .16, .27, 10, 1, true, PI * .62, PI * .76), ['#c8392c', , , , , '#8f8577', '#22222a'][r], 0, .24, -.005); }));
    const L = [leg(-1), leg(1)], A = [arm(-1), arm(1)]; g.add(...L, ...A); g.userData = { L, A }; return g;
  }
  const staff = (c, tip) => { C(.014, .014, .5, c, 0, -.38, .05, 6); tip(.13); };
  const TOOL = [
    () => { B(.022, .3, .03, '#d5dbe0', 0, -.16, .06); B(.09, .02, .035, '#e3b341', 0, -.165, .06); },
    () => staff('#a5713d', y => K.cone(.03, .1, '#e0b040', 0, y, .05, 6)),
    () => staff('#7fa045', y => { S(.045, ['#ffb35a', 1.6], 0, y - .02, .1); }),
    () => staff('#8a6238', y => { K.cone(.035, .1, '#8f927a', 0, y, .05, 5); S(.025, '#e8633a', .02, y - .04, .05); }),
    () => K.tube([[0, -.17, .05], [0, -.05, .1], [0, .1, .08], [0, .17, .0]], .016, '#d5dbe0', 10),
    () => { C(.014, .014, .34, '#7a5134', 0, -.24, .05, 6); K.add(new T.CylinderGeometry(.08, .08, .02, 12, 1, false, 0, PI), '#c3ccd3', 0, .06, .06, o => o.rotation.set(0, PI / 2, PI / 2)); },
    () => K.tube([[0, -.17, .04], [0, -.05, .09], [0, .09, .09]], .016, '#d5dbe0', 8),
    () => { C(.016, .016, .3, '#7a5230', 0, -.22, .05, 6); B(.07, .08, .14, '#5d6068', 0, .06, .05); },
    () => staff('#e6b84a', y => S(.045, ['#8fd6ff', 1.7], 0, y, .05)),
    () => { C(.013, .013, .46, '#e8c56a', 0, -.34, .05, 6); for (const s of [-1, 0, 1]) C(.01, .01, .11, '#e8c56a', s * .035, .12, .05, 5); B(.085, .015, .015, '#e8c56a', 0, .115, .05); }];
  function leviathan() {
    const sk = '#1f6f6a', sk2 = '#2f8a7c', fin = '#e8633a', g = new T.Group(), spike = (r, h, x, y, z, a) => K.add(new T.ConeGeometry(r, h, 4), fin, x, y, z, o => { o.rotation.z = a; o.scale.z = .35; });
    const hump = (R, t) => K.make(() => { K.add(new T.TorusGeometry(R, t, 12, 30, PI * 1.1), sk, 0, -.12, 0, o => o.rotation.z = -.15); for (let i = 0; i < 8; i++) { const a = .1 + i * .38; spike(t * .42, t, Math.cos(a) * (R + t * 1.1), Math.sin(a) * (R + t * 1.1) - .12, 0, a - PI / 2); } });
    const head = K.make(() => { K.tube([[-.9, -.7, 0], [-.35, .5, 0], [-.3, 1.4, 0], [.1, 2.05, 0], [.75, 2.1, 0]], .33, sk, 36); S(1, sk, .95, 2.15, 0, .46, .37, .4); S(1, sk2, 1.37, 2.1, 0, .42, .21, .28); S(1, sk2, 1.28, 1.83, 0, .4, .1, .24); for (const s of [-1, 1]) { S(.1, '#ffd34d', 1.15, 2.3, s * .29); S(.05, '#141414', 1.2, 2.3, s * .36, .7, 1.6, 1); K.add(new T.ConeGeometry(.1, .62, 7), fin, .67, 2.55, s * .22, o => o.rotation.z = .75); for (let i = 0; i < 4; i++) K.add(new T.ConeGeometry(.032, .13, 5), '#fff6dd', 1.33 + i * .11, 1.95, s * (.21 - i * .035), o => o.rotation.z = PI); } for (const [x, y, a] of [[-.72, .55, 1.2], [-.68, 1.0, 1.45], [-.62, 1.45, 1.3], [-.42, 1.9, 1], [-.05, 2.3, .6]]) spike(.15, .42, x, y, 0, a); });
    const parts = [head, hump(.95, .36), hump(.72, .29), hump(.45, .2)]; g.add(...parts); g.userData = { parts }; return g;
  }
  return { person, leviathan };
})();
