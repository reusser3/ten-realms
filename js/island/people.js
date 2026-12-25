/* The Castle player piece and the Leviathan. */
const Folk = (() => {
  const K = Kit, T = THREE, PI = Math.PI;
  function knight() { // about .5 tall, faces +z
    const g = new T.Group(), leg = s => { const l = K.make(() => { K.box(.075, .15, .09, '#3b4458', 0, -.15); K.box(.085, .05, .13, '#5b3a22', 0, -.17, .015); }); l.position.set(s * .055, .17, 0); return l; };
    const arm = s => { const a = K.make(() => { K.ball(.05, '#aab4bd', 0, 0, 0); K.box(.055, .15, .06, '#35589c', 0, -.15); K.ball(.035, '#e8b48c', 0, -.17, 0); if (s > 0) { K.box(.022, .3, .03, '#d5dbe0', 0, -.16, .06, 0); K.box(.09, .02, .035, '#e3b341', 0, -.165, .06); } else { K.add(new T.CylinderGeometry(.1, .1, .02, 14), '#35589c', -.045, -.1, .02, o => o.rotation.z = PI / 2); K.ball(.03, '#e3b341', -.06, -.1, .02); } }); a.position.set(s * .125, .345, 0); return a; };
    g.add(K.make(() => { K.cyl(.085, .105, .19, '#35589c', 0, .16, 0, 12); K.cyl(.107, .107, .025, '#e3b341', 0, .2, 0, 12); K.ball(.09, '#aab4bd', 0, .34, 0, 1.1, .55, .9); K.ball(.088, '#e8b48c', 0, .46, 0); for (const s of [-1, 1]) K.ball(.014, '#1c1c22', s * .034, .465, .08); K.add(new T.SphereGeometry(.1, 14, 8, 0, PI * 2, 0, PI * .52), '#aab4bd', 0, .47, -.006); K.box(.2, .02, .03, '#e3b341', 0, .47, .075); K.tube([[0, .57, .02], [0, .63, -.03], [0, .6, -.11], [0, .52, -.14]], .028, '#c8392c', 10); K.add(new T.CylinderGeometry(.09, .16, .27, 10, 1, true, PI * .62, PI * .76), '#c8392c', 0, .24, -.005); }));
    const L = [leg(-1), leg(1)], A = [arm(-1), arm(1)]; g.add(...L, ...A); g.userData = { L, A }; return g;
  }
  function leviathan() {
    const sk = '#1f6f6a', sk2 = '#2f8a7c', fin = '#e8633a', g = new T.Group(), spike = (r, h, x, y, z, a) => K.add(new T.ConeGeometry(r, h, 4), fin, x, y, z, o => { o.rotation.z = a; o.scale.z = .35; });
    const hump = (R, t) => K.make(() => { K.add(new T.TorusGeometry(R, t, 12, 30, PI * 1.1), sk, 0, -.12, 0, o => o.rotation.z = -.15); for (let i = 0; i < 8; i++) { const a = .1 + i * .38; spike(t * .42, t, Math.cos(a) * (R + t * 1.1), Math.sin(a) * (R + t * 1.1) - .12, 0, a - PI / 2); } });
    const head = K.make(() => { K.tube([[-.9, -.7, 0], [-.35, .5, 0], [-.3, 1.4, 0], [.1, 2.05, 0], [.75, 2.1, 0]], .33, sk, 36); K.ball(1, sk, .95, 2.15, 0, .46, .37, .4); K.ball(1, sk2, 1.37, 2.1, 0, .42, .21, .28); K.ball(1, sk2, 1.28, 1.83, 0, .4, .1, .24); for (const s of [-1, 1]) { K.ball(.1, '#ffd34d', 1.15, 2.3, s * .29); K.ball(.05, '#141414', 1.2, 2.3, s * .36, .7, 1.6, 1); K.add(new T.ConeGeometry(.1, .62, 7), fin, .67, 2.55, s * .22, o => o.rotation.z = .75); for (let i = 0; i < 4; i++) K.add(new T.ConeGeometry(.032, .13, 5), '#fff6dd', 1.33 + i * .11, 1.95, s * (.21 - i * .035), o => o.rotation.z = PI); } for (const [x, y, a] of [[-.72, .55, 1.2], [-.68, 1.0, 1.45], [-.62, 1.45, 1.3], [-.42, 1.9, 1], [-.05, 2.3, .6]]) spike(.15, .42, x, y, 0, a); });
    const parts = [head, hump(.95, .36), hump(.72, .29), hump(.45, .2)]; g.add(...parts); g.userData = { parts }; return g;
  }
  return { knight, leviathan };
})();
