/* The people in the stands of the Arena: the game's own characters, much lighter (tools/studio/pack_crowd.py), under the banner of their realm.
   In every realm sit people in everyday clothes and in costumes, two shopkeepers with their apron, two critters and a young pet.
     Crowd.cheer(k, realm)   they jump and throw up their arms. k from 0 to 1. The people of `realm` are the loudest
     Crowd.win(realm)        somebody won: all of them cheer, and then the wave
     Crowd.wave()            the wave goes around once
   One realm is one shape, so the whole crowd is about 20 things to draw. What moves is worked out by the graphics card: see MOVE. */
const Crowd = (() => {
  const T = THREE, PI = Math.PI, Y = ARENA_Y, BIG0 = .5, GAP = .34, DIR = 'assets/crowd/';
  const U = { uE: { value: new Float32Array(10) }, uT: { value: 0 }, uW: { value: -9 }, uCalm: { value: calm ? 0 : 1 } }, stands = []; let C = null, B = null, mat, cloth, waved = -1, ready = false, last0 = 0;
  /* aQ: where they stand around the Arena (an angle), how high their step is, a number that makes everyone a bit different, and what this point is:
     0 body, 1 left arm, 2 right arm, 3 left arm with something in it, 4 right arm with something in it, 5 animal; plus 8 times the realm. aF: how far along a flag. */
  const MOVE = `
    float w0=mod(aQ.w,8.),rl=floor(aQ.w/8.+.01),ph=aQ.z,up1=uE[int(rl+.5)]*(.72+.28*fract(ph*7.3)),dA=aQ.x-uW;dA=atan(sin(dA),cos(dA));float wv=exp(-dA*dA/.05)*step(-8.,uW),up0=max(up1,wv);
    float rr=8.+(aQ.y-${(Y + .55).toFixed(2)})/.62*.95;vec3 se=vec3(cos(aQ.x)*rr,aQ.y,sin(aQ.x)*rr),fw=vec3(-cos(aQ.x),0.,-sin(aQ.x)),sd=vec3(fw.z,0.,-fw.x);
    vec3 lp=position-se;lp=vec3(dot(lp,sd),lp.y,dot(lp,fw));`;
  const ARMS = `
    float sg=(w0==1.||w0==3.)?-1.:1.,th=w0==0.||w0==5.?0.:w0>2.5?.13*sin(uT*1.7+ph*30.)*uCalm+up0*.34*sin(uT*8.+ph*20.)*uCalm:up0*(2.45+.35*sin(uT*9.+ph*25.)*uCalm)+.07*(1.+sin(uT*1.3+ph*40.)*uCalm);th*=sg;float cs=cos(th),sn=sin(th);`;
  const PIV = `vec2 pv=vec2(sg*${(.19 * BIG0).toFixed(4)},${(.465 * BIG0).toFixed(4)});`;
  const dress = (m, flag) => { m.onBeforeCompile = s => { Object.assign(s.uniforms, U); /* a little light of their own, so nobody is lost in the shadow of the walls */ s.fragmentShader = s.fragmentShader.replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n totalEmissiveRadiance+=diffuseColor.rgb*.16;');
    s.vertexShader = 'attribute vec4 aQ;' + (flag ? 'attribute float aF;' : '') + 'uniform float uE[10];uniform float uT,uW,uCalm;\n' + s.vertexShader
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>\n${MOVE}${ARMS}{vec3 q=vec3(dot(objectNormal,sd),objectNormal.y,dot(objectNormal,fw));q.xy=vec2(q.x*cs-q.y*sn,q.x*sn+q.y*cs);objectNormal=sd*q.x+vec3(0.,q.y,0.)+fw*q.z;}`)
      .replace('#include <begin_vertex>', `vec3 transformed;{${PIV}vec2 d=lp.xy-pv;if(w0!=0.&&w0!=5.)lp.xy=pv+vec2(d.x*cs-d.y*sn,d.x*sn+d.y*cs);
        ${flag ? 'lp.z+=sin(aF*5.-uT*(6.+up0*5.)*uCalm+ph*20.)*.034*aF;lp.y-=aF*aF*.02;' : ''}
        float lean=(.05*sin(uT*1.1+ph*37.)+up0*.10*sin(uT*7.+ph*11.))*uCalm,turn=.22*sin(uT*.45+ph*50.)*uCalm*(1.-up0),ct=cos(turn),st=sin(turn);lp.xz=vec2(lp.x*ct+lp.z*st,lp.z*ct-lp.x*st);lp.x+=lp.y*lean;
        lp.y+=(abs(sin(uT*(6.+ph*1.8)+ph*40.))*.13*up1+wv*.10+.004*sin(uT*2.1+ph*60.))*uCalm;transformed=se+sd*lp.x+vec3(0.,lp.y,0.)+fw*lp.z;}`); }; m.customProgramCacheKey = () => 'crowd' + (flag ? 'F' : ''); return m; };

  /* ---------- Putting one person together ---------- */
  const lin = h => { const c = Kit.col('#' + h.replace('#', '')); return [c.r, c.g, c.b]; }, LOUD = { Glow: 1.5, Lava: 1.35, Core: 1.4, Fire: 1.3, Bolt: 1.25, Spark: 1.5 }, FACE0 = { Eyes: '17120f', Shine: 'ffffff', Shine2: '8f7a70', Mouth: '7a2f28', Teeth: 'ffffff', Freckles: 'b0704a', Cheeks: 'f0917e' };
  /* A bag collects points. Everything is given in the size of a character (feet at 0, looking along z). */
  const bag = () => ({ p: [], n: [], c: [], q: [], i: [], f: [], uv: [] });
  function put(G, S, P, N, ix, col, arm) { const { a, y, ph, r, s } = S, ca = Math.cos(a), sa = Math.sin(a), R0 = 8 + S.k * .95, o = G.p.length / 3, n = P.length / 3; for (let i = 0; i < n; i++) { let x = P[i * 3], h = P[i * 3 + 1], z = P[i * 3 + 2], u = N[i * 3], v = N[i * 3 + 1], w = N[i * 3 + 2]; const m = typeof arm == 'function' ? arm(i) : arm, L = S.lift[m];
      /* somebody who holds something has that arm up already */if (L) { const c = Math.cos(L), q = Math.sin(L), px = m % 2 ? -.19 : .19, dx = x - px, dy = h - .465; x = px + dx * c - dy * q; h = .465 + dx * q + dy * c; [u, v] = [u * c - v * q, u * q + v * c]; }
      x *= s; h *= s; z *= s; G.p.push(ca * R0 - sa * x - ca * z, y + h, sa * R0 + ca * x - sa * z); G.n.push(-sa * u - ca * w, v, ca * u - sa * w); const k = typeof col == 'function' ? col(i) : col; G.c.push(k[0], k[1], k[2]); G.q.push(a, y, ph, m + r * 8); } for (let i = 0; i < ix.length; i++) G.i.push(o + ix[i]); return o; }
  /* A piece of the file: lv 0 is sharp, 1 is light */
  function piece(G, S, d, lv, q, pal, still) { const [at, v, t] = d.m[lv], o1 = at + t * 6, o2 = o1 + v * 6, o3 = o2 + v * 3, X = new Int16Array(B, o1, v * 3), M = new Int8Array(B, o2, v * 3), s = new Uint8Array(B, o3, v), b = new Uint8Array(B, o3 + v, v); put(G, S, Array.from(X, x => x / 32767 * q), Array.from(M, x => x / 127), new Uint16Array(B, at, t * 3), i => pal[s[i]], still != null ? still : i => b[i] == 1 ? S.hold[0] : b[i] == 2 ? S.hold[1] : 0); }
  /* A simple shape from three.js */
  function solid(G, S, g, c, arm, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) { g.rotateX(rx).rotateY(ry).rotateZ(rz).translate(x, y, z); const n = g.attributes.position.count; put(G, S, g.attributes.position.array, g.attributes.normal.array, g.index ? g.index.array : [...Array(n).keys()], lin(c), arm); g.dispose(); }
  const hand = s => [s * .27, .23, .05];
  /* What a shopkeeper holds up, in the left hand: the arm is up already, so these hang upside down */
  const GOODS0 = [
    (G, S, n) => { const [x, y, z] = hand(-1); solid(G, S, new T.SphereGeometry(.085, n, 5).scale(1, 2, .55), '#4a9ad0', 3, x, y - .14, z); solid(G, S, new T.ConeGeometry(.1, .13, 4).scale(1, 1, .4), '#2f78b0', 3, x, y - .32, z); } /* a fish */,
    (G, S, n) => { const [x, y, z] = hand(-1); solid(G, S, new T.SphereGeometry(.12, n, 5).scale(1, 1.25, 1), '#b5502e', 3, x, y - .2, z); solid(G, S, new T.CylinderGeometry(.03, .03, .2, 5), '#f6ead0', 3, x, y - .03, z); } /* a ham */,
    (G, S, n) => { const [x, y, z] = hand(-1); solid(G, S, new T.SphereGeometry(.085, n, 5).scale(1, 2.5, 1), '#d9963c', 3, x, y - .15, z, 0, 0, .25); } /* a loaf */,
    (G, S, n) => { const [x, y, z] = hand(-1); solid(G, S, new T.CylinderGeometry(.07, .1, .15, n), '#c4613a', 3, x, y - .08, z); solid(G, S, new T.SphereGeometry(.12, n, 5), '#4f9a48', 3, x, y - .22, z); solid(G, S, new T.SphereGeometry(.055, 5, 4), '#f58ab4', 3, x + .03, y - .32, z + .05); } /* a plant */,
    (G, S, n) => { const [x, y, z] = hand(-1); solid(G, S, new T.CylinderGeometry(.02, .02, .14, 5), '#8a5a34', 3, x, y - .06, z); solid(G, S, new T.CylinderGeometry(.07, .13, .16, n), '#ffd873', 3, x, y - .18, z, PI); } /* a lamp */];
  const HATS = [0, 0, '#ffffff', '#e2c06a', 0], APRON = ['#dcecf6', '#f6ece4', '#ffffff', '#8fb96a', '#e6cdf0'];
  function person(G, S, R, lv) {
    const f = R.fits.find(q => q.id == S.fit), CL = { ...FACE0, Skin: S.sk, Hair: S.hc }; for (const k in f.colors) CL[k] = f.colors[k].slice(1); Object.assign(CL, S.dye); const pal = d => d.s.map(k => lin(CL[k] || '888888').map(x => x * (LOUD[k] || 1)));
    for (const d of [f, C.head, C.face[Folk.FACES[S.f]], f.hands && !lv ? C.hands : 0, f.hat < 2 && !S.toque ? (f.hat ? C.under : C.hair)[Folk.HAIR[S.h]] : 0]) if (d) piece(G, S, d, lv, 1.6, pal(d));
    const n = lv ? 5 : 8;
    if (S.shop != null) { /* the apron, and a hat for the baker and the gardener */ const g = new T.CylinderGeometry(.262, .30, .30, n, 1, true, -.72, 1.44); solid(G, S, g, APRON[S.shop], 0, 0, .335, .0); GOODS0[S.shop](G, S, n); if (S.shop == 2) { solid(G, S, new T.CylinderGeometry(.2, .17, .16, n), '#ffffff', 0, 0, 1.0, 0); solid(G, S, new T.SphereGeometry(.25, n, 5).scale(1, .62, 1), '#ffffff', 0, 0, 1.13, 0); } if (S.shop == 3) { solid(G, S, new T.CylinderGeometry(.40, .42, .03, n + 2), '#e2c06a', 0, 0, .95, 0); solid(G, S, new T.SphereGeometry(.23, n, 5).scale(1, .75, 1), '#e2c06a', 0, 0, .98, 0); } }
    if (S.flag) { const [x, y, z] = hand(1); solid(G, S, new T.CylinderGeometry(.016, .016, .84, 4), '#c99a5b', 4, x, y - .22, z); solid(G, S, new T.SphereGeometry(.034, 5, 4), '#f0bc3c', 4, x, y - .65, z); }
  }
  function flagOf(G, S, lv) { const [x, y, z] = hand(1), [u, v, w, h] = Flags.place(S.r), n = lv ? 3 : 7, P = [], N = [], ix = [], A = [];
    /* The arm turns the flag over, so it is made upside down: the cloth hangs from the end of the pole and flies outward */
    for (let i = 0; i <= n; i++) for (const j of [0, 1]) { const k = i / n; P.push(x - k * .69, y - .64 + j * .46, z); N.push(0, 0, 1); A.push([k, u + k * w, v + (1 - j) * h]); } for (let i = 0; i < n; i++) { const a = i * 2; ix.push(a, a + 1, a + 2, a + 1, a + 3, a + 2); }
    put(G, S, P, N, ix, [1, 1, 1], 4); for (const [k, a, b] of A) { G.f.push(k); G.uv.push(a, b); } }
  const pack = (G, flag) => { const g = new T.BufferGeometry(), F = (k, n, A = Float32Array) => g.setAttribute(k == 'q' ? 'aQ' : k == 'f' ? 'aF' : { p: 'position', n: 'normal', c: 'color', uv: 'uv' }[k], new T.BufferAttribute(new A(G[k]), n)); F('p', 3); F('n', 3); F('q', 4); if (flag) { F('f', 1); F('uv', 2); } else F('c', 3); g.setIndex(G.i); g.computeBoundingSphere(); g.boundingSphere.radius += .8; return g; };

  /* ---------- Who sits where ---------- */
  const ROW = 84, banner = i => PI / 2 + .5 + i * (TAU - 1) / 9, off = (a, b) => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b)));
  const bowls = [...Array(8)].map((_, i) => PI / 2 + .45 + i * (TAU - .9) / 7);
  function seats() {
    const rnd = rng(77), by = REALMS.map(() => []); for (let k = 0; k < 3; k++) for (let i = 0; i < ROW; i++) { const a = (i + .5 * (k % 2)) / ROW * TAU + (rnd() - .5) * .022, skip = rnd() < .12; if (off(a, PI / 2) < GAP || skip || !k && bowls.some(b => off(a, b) < .07)) continue; let r = 0; for (let j = 1; j < 10; j++) if (off(a, banner(j)) < off(a, banner(r))) r = j; by[r].push({ a, k, y: Y + .55 + k * .62, r, ph: rnd() }); }
    return by.map((L, r) => {
      const R = rng(900 + r * 31), any = (l, i) => l[Math.floor(R() * l.length) % l.length], mix = l => { for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; };
      const front = mix(L.filter(s => !s.k)), rest0 = mix(L.filter(s => s.k)); front.slice(0, 3).forEach((s, i) => s.pet = i); const people = mix([...front.slice(3), ...rest0]), costumes = C.realms[r].fits.slice(1).map(f => f.id), dyes = Folk.slots(r, 'starter').map(q => q[0]);
      people.forEach((s, i) => { const keeper = i < 2, cos = !keeper && i % 5 < 2; Object.assign(s, { fit: cos ? costumes[(i * 3 + (i / 5 | 0)) % costumes.length] : 'starter', sk: Folk.SKINS[R() * 6 | 0], hc: Folk.HAIRC[R() * (R() < .15 ? 11 : 6) | 0], h: R() * 10 | 0, f: R() * Folk.FACES.length | 0, dye: {} }); if (keeper) { s.shop = (r * 2 + i * (r % 2 ? 1 : 3)) % 5; s.toque = s.shop == 2 || s.shop == 3; } if (!cos) for (const d of dyes.slice(0, 2)) if (R() < .62) s.dye[d] = any(Folk.CLOTH.slice(0, 11)); });
      /* flags mostly at the back, so nobody has one in their face */ people.filter(s => s.shop == null).sort((a, b) => b.k - a.k || a.ph - b.ph).forEach((s, i) => s.flag = s.k == 2 ? i % 5 < 3 : s.k == 1 && s.ph < .16);
      for (const s of L) { s.s = BIG0 * (.93 + .14 * s.ph); s.hold = [s.shop != null ? 3 : 1, s.flag ? 4 : 2]; s.lift = { 3: -2.55, 4: 2.62 }; } return L; });
  }
  function make(L, r) {
    const R = C.realms[r], out = []; for (const lv of [0, 1]) { const G = bag(), F = bag(); for (const s of L) if (s.pet != null) { const d = R.animals[s.pet], z = d.size, big = Math.min(.40 / (z[4] - z[1]), .56 / (z[3] - z[0]), .62 / (z[5] - z[2])); piece(G, { ...s, s: big }, d, lv, d.q, d.pal.map(lin), 5); } else { person(G, s, R, lv); if (s.flag) flagOf(F, s, lv); }
      const m = new T.Mesh(pack(G), mat), f = new T.Mesh(pack(F, true), cloth); m.castShadow = !lv; m.receiveShadow = f.receiveShadow = true; m.visible = f.visible = false; scene.add(m, f); out.push(m, f); }
    const a = banner(r); stands[r] = { m: out, x: Math.cos(a) * 9, z: Math.sin(a) * 9 };
  }
  async function build() {
    mat = dress(new T.MeshStandardMaterial({ vertexColors: true, roughness: .66 })); cloth = dress(new T.MeshStandardMaterial({ map: Flags.sheet(), roughness: .8, side: T.DoubleSide }), true);
    const want = (n, k = 1) => fetch(DIR + n).then(r => { if (!r.ok) throw Error(n); return n.endsWith('json') ? r.json() : r.arrayBuffer(); }).catch(e => { if (k > 4) throw e; return new Promise(r => setTimeout(r, 1500 * k)).then(() => want(n, k + 1)); });
    try { const d = await want('index.json'), b = await want('crowd.bin?v=' + d.v); C = d; B = b; const L = seats(); for (let r = 0; r < 10; r++) { make(L[r], r); await new Promise(q => setTimeout(q, 0)); } ready = true; shade(); } catch (e) { console.warn('The crowd did not load', e); }
  }

  /* ---------- What they do ---------- */
  const goal0 = new Float32Array(10); let hold0 = 0, front0 = -1;
  function cheer(k = 1, r = -1) { for (let i = 0; i < 10; i++) goal0[i] = Math.max(goal0[i], i == r ? Math.min(1, k * 1.25) : r < 0 ? k : k * .75); hold0 = Math.max(hold0, .5 + k * 2.6); }
  /* Somebody won: everyone jumps, and the wave follows */
  function win(r = -1) { cheer(1, r); wave(); }
  function wave() { if (front0 < 0 && !calm) front0 = 0; }
  /* hidden: 2, the walls are in front of everybody, 1, you only see who sits across from the gate */
  function frame(t, dt, hidden) {
    if (!ready) return; U.uT.value = t % 3600; hold0 -= dt; const E = U.uE.value; for (let i = 0; i < 10; i++) { if (hold0 <= 0) goal0[i] = 0; E[i] += (goal0[i] - E[i]) * Math.min(1, dt * (goal0[i] > E[i] ? 9 : 1.6)); }
    /* By themselves they do the wave once a minute, at the same moment for everyone */ const n = Math.floor((typeof Net == 'undefined' ? Date.now() : Net.now()) / 60000); if (n != waved) { if (waved >= 0) wave(); waved = n; }
    if (front0 >= 0) { front0 += dt / 5.5; U.uW.value = PI / 2 + front0 * TAU; if (front0 > 1.04) { front0 = -1; U.uW.value = -9; } }
    if (t - last0 < .2 && t >= last0) return; last0 = t; const p = cam.position, near = innerWidth < 700 ? 9 : 14, D = Math.hypot(p.x, p.z), out = D > 150 && !far || hidden == 2; for (const s of stands) if (s) { const gone = out || hidden == 1 && (s.x * p.x + s.z * p.z > 0 || Math.abs(s.x * p.z - s.z * p.x) / D > 6), c = !far && Math.hypot(p.x - s.x, p.y - Y - 1, p.z - s.z) < near; s.m.forEach((m, i) => m.visible = !gone && (i < 2) == c); }
  }
  return { build, cheer, win, wave, frame, get ready() { return ready; }, get stands() { return stands; } };
})();
