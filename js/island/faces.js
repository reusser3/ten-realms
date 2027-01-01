/* Faces, put together from parts that players choose one by one. Nothing has to be loaded.
     Faces.PARTS              [key, name, the choices] for the character screen. Saves keep the numbers, so only add choices at the end of a list
     Faces.make(f, rich)      the shapes for people.js: a list of { slot, X, M, I, G, F }. F says what moves in an emote: 1 the eyes, 2 the brows, 3 the mouth
     Faces.clean(f), pack(f)  f is a list with a number for every part; an older save has one number for the whole face
   Everything is drawn on the front of the head: blob() is a round shape, line() a stroke, both with x (to the side) and y (how high). */
const Faces = (() => {
  const T = THREE, { front, V } = Head, S = Math.sin, K = Math.cos, PI = Math.PI, EX = .082, EY = .685, EW = .034, EH = .050, BY = .768, MY = .583, NY = .635;
  const PARTS = [
    ['e', 'Eyes', ['Round', 'Lashes', 'Happy', 'Big', 'Small', 'Sleepy', 'Wide awake', 'Determined', 'Wink', 'Cat', 'Stars', 'Hearts']],
    ['b', 'Eyebrows', ['Bold', 'Soft', 'Thin', 'Bushy', 'Angry', 'Worried', 'Raised', 'Round', 'None']],
    ['n', 'Nose', ['Button', 'Tiny', 'Round', 'Big', 'Long', 'Pointy', 'Wide', 'Snub', 'None']],
    ['m', 'Mouth', ['Smirk', 'Big smile', 'Smile', 'Small smile', 'Grin', 'Laugh', 'Surprised', 'Tongue', 'Serious', 'Grumpy', 'One tooth', 'Cat', 'Fangs', 'Lips']],
    ['d', 'Facial hair', ['None', 'Moustache', 'Big beard', 'Curled moustache', 'Thin moustache', 'Goatee', 'Short beard', 'Sideburns', 'Long beard', 'Braided beard']],
    ['x', 'Extras', ['None', 'Freckles', 'Rosy cheeks', 'Round glasses', 'Square glasses', 'Eye patch', 'Scar', 'Beauty mark', 'War paint', 'Plaster']],
    ['i', 'Eye color', ['17120f', '5a3317', '8a5a1f', '2f7a3f', '2f8f8f', '2f6fc0', '7fa8c8', '7a4fc0', 'c0392b', 'd99a1f']]];
  /* The seven faces from before, in parts: Smirk, Big smile, Lashes, Freckles, Happy, Moustache, Big beard */
  const OLD = [[0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 1, 0, 0, 0], [1, 2, 0, 3, 0, 2, 0], [0, 0, 0, 0, 0, 1, 0], [2, 1, 0, 1, 0, 2, 0], [0, 0, 0, 2, 1, 0, 0], [0, 0, 0, 2, 2, 0, 0]];
  const clean = f => { if (f === -1) return -1; if (Number.isInteger(f)) return [...(OLD[f] || OLD[0])]; return PARTS.map((p, i) => { const v = Array.isArray(f) ? f[i] : 0; return Number.isInteger(v) && v >= 0 && v < p[2].length ? v : 0; }); };
  const pack = f => { f = clean(f); return f === -1 ? '-1' : f.join('.'); }, read = s => s == '-1' ? -1 : clean(/^\d$/.test(s) ? +s : String(s).split('.').map(Number));
  let out, rich, grp = 0;
  const put = (slot, g, F = grp, sh = 1) => { if (!g.attributes.normal) g.computeVertexNormals(); const n = g.attributes.position.count; out.push({ slot, X: g.attributes.position.array, M: g.attributes.normal.array, I: [...g.index.array], G: typeof sh == 'number' ? new Array(n).fill(sh) : Array.from({ length: n }, (_, i) => sh(g.attributes.position.getX(i), g.attributes.position.getY(i))), F }); };
  /* Filled round shape: dome is how far it comes out in the middle, form(x, y) may move its points (both -1 to 1) */
  function blob(slot, cx, cy, rx, ry, { up = .002, dome = .008, form, n = 24, sh, pow = 2 } = {}) {
    const m = rich ? 5 : 3; n = rich ? n : Math.ceil(n / 2); const X = [], I = []; for (let i = 0; i <= m; i++) for (let j = 0; j < n; j++) { const q = i / m, a = j / n * PI * 2; let u = q * Math.sign(K(a)) * Math.pow(Math.abs(K(a)), 2 / pow), v = q * Math.sign(S(a)) * Math.pow(Math.abs(S(a)), 2 / pow); if (form) [u, v] = form(u, v); const x = cx + u * rx, y = cy + v * ry, p = front(x, y, i == m ? -.003 : up + dome * Math.sqrt(1 - q * q)); X.push(p.x, p.y, p.z); if (i < m) { const A = i * n + j, B = i * n + (j + 1) % n; I.push(A, A + n, B, B, A + n, B + n); } }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(X, 3)); g.setIndex(I); put(slot, g, grp, sh);
  }
  /* A stroke through the points [x, y], R: how thick, one number or a list */
  function line(slot, L, R, { up = .002, flat = 1, sh = 1 } = {}) {
    const cv = new T.CatmullRomCurve3(L.map(p => V(p[0], p[1], 0))), n = (rich ? 5 : 3) * (L.length - 1), m = rich ? 8 : 5, X = [], I = [], P = Array.from({ length: n + 1 }, (_, i) => { const q = cv.getPoint(i / n); return front(q.x, q.y, up); }), t = V(), u = V(), s = V(), R1 = Array.isArray(R) ? R : [R, R];
    P.forEach((p, i) => { t.copy(P[Math.min(n, i + 1)]).sub(P[Math.max(0, i - 1)]).normalize(); u.copy(Head.normal(front(p.x, p.y))); s.crossVectors(u, t).normalize(); const r = Coat.lerp(i / n, R1.map((_, k) => k / (R1.length - 1)), R1); for (let j = 0; j < m; j++) { const a = j / m * PI * 2, c = K(a) * r, e = S(a) * r * flat; X.push(p.x + s.x * c + u.x * e, p.y + s.y * c + u.y * e, p.z + s.z * c + u.z * e); if (i < n) { const A = i * m + j, B = i * m + (j + 1) % m; I.push(A, B, A + m, B, B + m, A + m); } } });
    for (const [i, d] of [[0, 1], [n, -1]]) { const k = X.length / 3, r = R1[i ? R1.length - 1 : 0], q = P[i].clone().addScaledVector(t.copy(P[i]).sub(P[i + d]).normalize(), r * .7); X.push(q.x, q.y, q.z); for (let j = 0; j < m; j++) { const A = i * m + j, B = i * m + (j + 1) % m; I.push(...(d > 0 ? [B, A, k] : [A, B, k])); } }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(X, 3)); g.setIndex(I); put(slot, g, grp, sh);
  }
  const both = f => { f(1); f(-1); }, arc = (w, h, cx, cy, n = 6, tilt = 0) => Array.from({ length: n + 1 }, (_, i) => { const t = i / n * 2 - 1; return [cx + w * t, cy + h * (1 - t * t) + tilt * t]; });

  function eye(s, k, w = EW, h = EH, { cut, low, cat, lit = 1, y = EY } = {}) { const x = s * EX, form = cut == null && low == null ? null : (u, v) => [u, Math.max(low == null ? -2 : low, Math.min(cut == null ? 2 : cut(u * s), v))];
    blob('Eyes', x, y, w, h, { dome: .012, up: 0, form }); if (k) blob('Iris', x, y - h * .06, w * .80, h * .80, { dome: .0125, up: .0016, form: form && ((u, v) => { const q = form(u * .8, v * .8); return [q[0] / .8, q[1] / .8]; }), sh: (a, b) => .75 + .6 * Math.max(0, Math.min(1, (y - b) / h * .8 + .4)) }), blob('Pupil', x, y - h * .02, cat ? w * .16 : w * .42, h * (cat ? .66 : .44), { dome: .0125, up: .0034, form: form && ((u, v) => { const q = form(u * .44, v * .44); return [q[0] / .44, q[1] / .44]; }) });
    else if (cat) blob('Iris', x, y, w * .84, h * .84, { dome: .0125, up: .0014, form }), blob('Pupil', x, y, w * .2, h * .74, { dome: .0125, up: .0034 });
    if (lit) { const top = cut ? Math.min(.40, cut(0) - .34) : .38; blob('Shine', x + w * .30, y + h * top, w * .30, h * .24 * (cut ? .8 : 1), { up: .0125, dome: .003, n: 14 }); blob('Shine2', x - w * .30, y - h * .42, w * .16, h * .12, { up: .0115, dome: .0025, n: 10 }); } }
  const EYES = [
    k => both(s => eye(s, k)),
    k => both(s => { eye(s, k); [[.75, .62, .030, .030], [.95, .30, .040, .012], [.40, .88, .018, .044]].forEach(([a, b, dx, dy]) => { const x = s * (EX + EW * a), y = EY + EH * b; line('Eyes', [[x, y], [x + s * dx * .8, y + dy * .75]], [.0075, .002], { up: .006 }); }); }),
    () => both(s => line('Eyes', arc(EW * 1.15, .020, s * EX, EY - .006), .0095, { up: .004 })),
    k => both(s => eye(s, k, EW * 1.28, EH * 1.16)),
    k => both(s => eye(s, k, EW * .68, EH * .66)),
    k => both(s => { eye(s, k, EW * 1.08, EH, { cut: () => .22 }); blob('Lid', s * EX, EY, EW * 1.16, EH * 1.08, { dome: .0135, up: .0028, form: (u, v) => [u, Math.max(v, .16)] }); }),
    k => both(s => { blob('Teeth', s * EX, EY, EW * 1.30, EH * 1.10, { dome: .010, up: 0 }); blob(k ? 'Iris' : 'Eyes', s * (EX - .003), EY, EW * .74, EH * .70, { dome: .006, up: .0085 }); if (k) blob('Pupil', s * (EX - .003), EY, EW * .40, EH * .38, { dome: .005, up: .0115 }); blob('Shine', s * EX + EW * .22, EY + EH * .28, EW * .2, EH * .16, { up: .0155, dome: .002, n: 12 }); }),
    k => both(s => { const c = u => .34 + .42 * u; eye(s, k, EW * 1.1, EH * .96, { cut: c, low: -.72 }); blob('Lid', s * EX, EY, EW * 1.18, EH * 1.06, { dome: .0135, up: .0028, form: (u, v) => [u, Math.max(v, c(u * s) - .06)] }); }),
    k => { eye(-1, k); line('Eyes', arc(EW * 1.15, .016, EX, EY - .006), .0095, { up: .004 }); },
    k => both(s => { eye(s, k, EW * 1.2, EH * .92, { cat: 1 }); line('Eyes', [[s * (EX + EW * .8), EY + EH * .5], [s * (EX + EW * 1.75), EY + EH * 1.05]], [.010, .002], { up: .005 }); }),
    k => both(s => { const star = (u, v) => { const a = Math.atan2(v, u), q = Math.hypot(u, v), z = .58 + .42 * Math.pow(Math.abs(K((a - PI / 2) * 2.5)), 1.6); return [u * z, v * z]; }; blob('Eyes', s * EX, EY, EW * 1.5, EW * 1.5, { form: star, n: 40, dome: .009 }); blob('Star', s * EX, EY, EW * 1.18, EW * 1.18, { form: star, n: 40, dome: .010, up: .005 }); }),
    k => both(s => { const heart = (u, v) => [u, v * .86 + .34 * Math.sqrt(Math.abs(u)) * Math.hypot(u, v) - .12]; blob('Eyes', s * EX, EY, EW * 1.34, EW * 1.5, { form: heart, n: 36, dome: .009 }); blob('Heart', s * EX, EY, EW * 1.08, EW * 1.22, { form: heart, n: 36, dome: .010, up: .005 }); blob('Shine', s * EX - EW * .45, EY + EW * .5, .006, .006, { up: .016, dome: .002, n: 10 }); })];
  const brow = (s, a, b, c, R) => line('Brow', [[s * EX * .48, BY + a], [s * EX * 1.0, BY + b], [s * EX * 1.56, BY + c]], R, { up: .006, flat: .85 });
  const BROWS = [
    () => { brow(1, -.012, .002, .012, [.0125, .0135, .007]); brow(-1, -.006, .006, .024, [.0125, .0135, .007]); },
    () => both(s => brow(s, 0, .008, -.002, [.011, .0125, .007])),
    () => both(s => brow(s, 0, .012, .002, [.006, .0075, .003])),
    () => both(s => { for (let i = 0; i < 7; i++) { const x = EX * (.50 + i * .165), y = BY - .010 + .014 * S(i / 6 * PI); line('Brow', [[s * x, y - .006], [s * (x + .016), y + .012], [s * (x + .034), y + .012]], [.011, .013, .003], { up: .007, sh: .86 + .1 * (i % 3) }); } }),
    () => both(s => brow(s, -.024, -.004, .022, [.0135, .0145, .008])),
    () => both(s => brow(s, .020, .008, -.014, [.011, .0115, .006])),
    () => { brow(1, .012, .032, .020, [.0115, .0125, .006]); brow(-1, -.012, -.006, .000, [.0125, .013, .007]); },
    () => both(s => line('Brow', arc(EX * .52, .024, s * EX * 1.02, BY - .010), [.008, .0125, .007], { up: .006, flat: .85 })),
    () => {}];
  /* Every nose but the first one: the head is made flat there (people.js) and gets a piece of skin with the nose in it */
  function bump(w, h, f) {
    w = Math.max(w, .056); h = Math.max(h, .054); const m = rich ? 13 : 6, n = rich ? 36 : 16, X = [], M = [], I = [], e = .0012, q = (x, y) => { const p = front(x, y, .0010); p.z += f(x, y - NY); return p; };
    for (let i = 0; i <= m; i++) for (let j = 0; j < n; j++) { const a = j / n * PI * 2, r = i / m, x = K(a) * w * r, y = NY + S(a) * h * r, p = q(x, y), u = q(x + e, y).sub(q(x - e, y)), v = q(x, y + e).sub(q(x, y - e)), t = u.cross(v).normalize(); if (i == m) p.z -= .004; X.push(p.x, p.y, p.z); M.push(t.x, t.y, t.z); if (i < m) { const A = i * n + j, B = i * n + (j + 1) % n; I.push(A, A + n, B, B, A + n, B + n); } }
    out.push({ slot: 'Skin', X, M, I, G: new Array(X.length / 3).fill(1), F: 0 });
  }
  const hill = (x, y, a, b) => { const q = (x / a) * (x / a) + (y / b) * (y / b); return Math.exp(-q * 1.1); };
  const ballN = (y, z, a, b, c, sh) => { const p = front(0, NY + y), g = new T.SphereGeometry(1, rich ? 18 : 10, rich ? 12 : 7).scale(a, b, c).translate(0, NY + y, p.z + z); put('Skin', g, 0, sh); };
  const NOSES = [
    null,
    () => bump(.040, .034, (x, y) => .012 * hill(x, y, .013, .011)),
    () => { bump(.055, .05, (x, y) => .012 * hill(x, y, .034, .030)); ballN(0, .012, .029, .026, .026); },
    () => { bump(.07, .065, (x, y) => .016 * hill(x, y, .045, .040)); ballN(-.004, .020, .042, .037, .037); },
    () => { bump(.045, .085, (x, y) => (.020 + .020 * Math.max(0, Math.min(1, (.05 - y) / .08))) * hill(x, 0, .016, 1) * Math.max(0, Math.min(1, (y + .045) / .014)) * Math.max(0, Math.min(1, (.082 - y) / .05))); ballN(-.030, .026, .020, .017, .018); },
    () => bump(.045, .050, (x, y) => .052 * Math.max(0, 1 - Math.hypot(x / .030, (y + .008) / (y > -.008 ? .046 : .022)))),
    () => { bump(.065, .040, (x, y) => .016 * hill(x, y, .030, .020)); ballN(-.004, .008, .020, .018, .020); both(s => { const g = new T.SphereGeometry(1, 12, 8).scale(.0125, .011, .012), p = front(s * .020, NY - .009); g.translate(p.x, p.y, p.z + .006); put('Skin', g, 0); }); },
    () => { bump(.050, .045, (x, y) => .014 * hill(x, y, .024, .024)); ballN(.006, .012, .023, .019, .020); both(s => blob('Mouth', s * .009, NY - .007, .0038, .0030, { up: .022, dome: .002, n: 10 })); },
    () => bump(.044, .042, () => 0)];
  const lipline = (w, d, cx = 0, t = 0, r = .0068) => line('Mouth', arc(w, -d, cx, MY + d * .8, 8, t), [r * .7, r, r, r * .7], { up: .004 });
  const open = (w, h, { y = MY + .012, up = .2, teeth = 1, tongue = 0, slot = 'Mouth' } = {}) => { const form = (u, v) => [u, v > up + .10 * u * u ? up + .10 * u * u : v]; blob(slot, 0, y, w, h, { form, dome: .004, up: .002, n: 30 }); if (teeth) blob('Teeth', 0, y + h * (up - .16), w * .80, h * .20, { dome: .002, up: .0055, n: 20, pow: 3 }); if (tongue) blob('Tongue', 0, y - h * .66, w * .50, h * .30, { dome: .003, up: .0050, n: 18 }); };
  const MOUTHS = [
    () => line('Mouth', [-1, -.75, -.5, -.25, 0, .25, .5, .75, 1].map(t => [.052 * t + .012, MY + .017 * t * t + .010 * t]), [.0055, .007, .007, .0055], { up: .005 }),
    () => open(.056, .046, { y: MY + .006 }),
    () => lipline(.056, .024),
    () => lipline(.036, .014),
    () => { const f = (u, v) => [u, v * (1 - .35 * u * u) + .34 * u * u]; blob('Mouth', 0, MY + .002, .066, .024, { form: f, dome: .004, n: 30, pow: 3.2 }); blob('Teeth', 0, MY + .002, .059, .018, { form: f, dome: .004, up: .0045, n: 30, pow: 3.4 }); line('Mouth', [-.9, -.45, 0, .45, .9].map(t => [.058 * t, MY + .002 + .34 * .020 * t * t]), .0016, { up: .0085 }); for (const x of [-.033, -.011, .011, .033]) line('Mouth', [[x, MY - .012 + 1.6 * x * x * 4], [x, MY + .016 + x * x * 6]], .0014, { up: .0085 }); },
    () => open(.066, .056, { y: MY + .005, tongue: 1 }),
    () => { blob('Mouth', 0, MY, .020, .026, { dome: .004 }); blob('Tongue', 0, MY - .012, .012, .009, { dome: .002, up: .005, n: 14 }); },
    () => { lipline(.052, .020); blob('Tongue', .016, MY - .016, .017, .024, { up: .006, dome: .007 }); line('Mouth', [[.016, MY - .002], [.016, MY - .022]], .0016, { up: .0135 }); },
    () => line('Mouth', [[-.040, MY], [0, MY + .001], [.040, MY]], [.005, .007, .005], { up: .004 }),
    () => line('Mouth', arc(.046, .020, 0, MY - .012, 8), [.0048, .0072, .0072, .0048], { up: .004 }),
    () => { lipline(.054, .020); blob('Teeth', .016, MY - .009, .0095, .0125, { dome: .004, up: .005, pow: 3, n: 16 }); },
    () => both(s => line('Mouth', arc(.021, -.014, s * .021, MY + .006, 6), [.0065, .0068, .0045], { up: .005 })),
    () => { lipline(.054, .018); both(s => blob('Teeth', s * .030, MY - .006, .0075, .016, { form: (u, v) => [v < 0 ? u * (1 + v) : u, v], dome: .004, up: .005, n: 16 })); },
    () => { blob('Lips', 0, MY + .007, .036, .013, { form: (u, v) => [u, v > 0 ? v * (.72 + .5 * Math.min(1, Math.abs(u) * 3.4) - .62 * u * u) : v * .45], dome: .007, n: 30 }); blob('Lips', 0, MY - .005, .030, .013, { dome: .008, n: 26 }); line('Mouth', [[-.034, MY + .003], [0, MY - .0005], [.034, MY + .003]], .0022, { up: .0095 }); }];
  /* ---------- Facial hair, from locks like the hair ---------- */
  const P = (x, y, up) => front(x, y, up), N = p => Head.normal(front(p.x, p.y)), tuft = (H, L, o) => H.lock(L, L.map(N), { h: .010, seg: 7, ...o });
  const stache = (H, tip, w = .020) => both(s => { for (let i = 0; i < 4; i++) { const y = MY + .032 - i * .007; tuft(H, [P(s * .002, y + .004, .012), P(s * .034, y + .002, .022 - i * .003), P(s * (.070 - i * .006), y - .012 + tip * .3, .016), P(s * (.104 - i * .012), y - .012 + tip, .008)], { w: w * (1 - i * .1), h: .013, root: .6, full: .35 }); } });
  /* Rows of locks from the cheeks to the chin. wide: how far up the sides (degrees), len: how far down each one goes */
  const chin = (H, { wide, len, rows = 3, w = .026, y0 = MY - .018, gap = .034, thick = .020 }) => { for (let k = rows - 1; k >= 0; k--) { const n = Math.round(wide / 9) - (k % 2); for (let i = 0; i < n; i++) { const a = ((i + .5) / n * 2 - 1) * wide, q = Math.abs(a) / wide, x = S(a * PI / 180) * .205, top = (Math.abs(x) < gap ? y0 : y0 + .020) + (q > .45 ? (q - .45) * .22 : 0) - k * .022, L = len(q) * (1 - k * .05); if (Math.abs(x) > .196) continue; const A = P(x, top, .004 + .003 * k), B = P(x * 1.01, top - L * .45, thick + .004 * (rows - k)), E = B.clone(); E.y = top - L; E.x = x * (1 - .25 * (1 - q)) + H.j(.01); E.z = Math.max(front(Math.min(.19, Math.abs(E.x)), Math.max(.42, E.y)).z + thick * .5, B.z - .008); H.lock([A, B, E], [N(A), N(B), N(B)], { w, h: .014, root: .55, full: .45, seg: 8, dark: .76 }); } } };
  const BEARDS = [
    () => {},
    H => stache(H, .018),
    H => { chin(H, { wide: 82, len: q => .19 - .09 * q, rows: 4, w: .030, thick: .034 }); stache(H, -.008, .022); },
    H => both(s => { for (let i = 0; i < 3; i++) { const y = MY + .030 - i * .007; tuft(H, [P(s * .002, y, .012), P(s * .045, y - .008, .020), P(s * .092, y - .004, .018), P(s * .118, y + .028, .020), P(s * (.100 + i * .004), y + .050 - i * .003, .024), P(s * .088, y + .036, .022)], { w: .013, h: .012, seg: 14, root: .6, full: .25, tip: .2 }); } }),
    H => both(s => { for (let i = 0; i < 2; i++) tuft(H, [P(s * .006, MY + .030 - i * .005, .006), P(s * .034, MY + .024 - i * .005, .009), P(s * .062, MY + .010, .006)], { w: .0075, h: .006, root: .7 }); }),
    H => { for (const [x, l] of [[0, .088], [-.017, .076], [.017, .076], [-.031, .055], [.031, .055], [-.008, .070], [.009, .068]]) { const A = P(x, MY - .026, .004), B = P(x, MY - .026 - l * .5, .022), E = B.clone().add(V(-x * .7, -l * .5, .004)); H.lock([A, B, E], [N(A), N(B), N(B)], { w: .017, h: .013, root: .6, seg: 7 }); } },
    H => { chin(H, { wide: 84, len: q => .072 - .012 * q, rows: 3, w: .022, thick: .010 }); stache(H, -.010, .015); },
    H => both(s => { for (let i = 0; i < 7; i++) { const y = .715 - i * .019, x = s * (.186 - (i % 2) * .016 - Math.max(0, i - 3) * .005); H.lock([P(x, y + .016, .002), P(x * 1.005, y - .006, .014), P(x * .985, y - .034, .010)], [N(P(x, y)), N(P(x, y)), N(P(x, y))], { w: .022, h: .010, root: .6, seg: 6 }); } }),
    H => { chin(H, { wide: 80, len: q => .29 - .20 * Math.pow(q, .8), rows: 4, w: .030, thick: .036 }); stache(H, -.022, .022); },
    H => { chin(H, { wide: 82, len: q => .125 - .045 * q, rows: 3, w: .028, thick: .028 }); stache(H, -.014, .020); both(s => { const A = V(s * .050, MY - .115, .232), [e, t] = H.braid([A, V(s * .054, MY - .175, .250), V(s * .050, MY - .235, .248)], .022, rich ? 4 : 3, .7, V(0, 0, 1)); H.band(e, t, .013, .006); H.free([e, e.clone().add(V(0, -.018, .002)), e.clone().add(V(0, -.038, 0))], { w: .013, h: .011 }, V(0, 0, 1)); }); }];
  /* ---------- Extras ---------- */
  const rim = (x, y, a, b, pow, w = .0055) => { const n = rich ? 36 : 18, m = rich ? 7 : 4, X = [], I = [], z = front(Math.abs(x), y).z + .030, tl = -Math.sign(x) * .30; for (let i = 0; i < n; i++) { const t = i / n * PI * 2, c = K(t), s = S(t), px = Math.sign(c) * Math.pow(Math.abs(c), 2 / pow), py = Math.sign(s) * Math.pow(Math.abs(s), 2 / pow), l = Math.hypot(c, s); for (let j = 0; j < m; j++) { const q = j / m * PI * 2, e = K(q) * w; X.push(x + px * a + c / l * e, y + py * b + s / l * e, z + S(q) * w + px * a * tl); const A = i * m + j, B = i * m + (j + 1) % m, n1 = (i + 1) % n * m; I.push(A, n1 + j, B, B, n1 + j, n1 + (j + 1) % m); } } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(X, 3)); g.setIndex(I); put('Frame', g, 0); return z; };
  const rod = (slot, L, r) => { const g = new T.TubeGeometry(new T.CatmullRomCurve3(L.map(p => V(...p))), rich ? 12 : 6, r, rich ? 7 : 4, false); put(slot, g, 0); };
  const glasses = (a, b, pow) => { const y = EY - .002; let z; both(s => { z = rim(s * (EX + .002), y, a, b, pow); }); rod('Frame', [[-EX + a - .002, y + .006, z + a * .29], [0, y + .014, z + a * .29 + .006], [EX - a + .002, y + .006, z + a * .29]], .005); both(s => rod('Frame', [[s * (EX + a), y + .006, z - a * .30], [s * .178, y + .006, z - .050], [s * .212, y + .004, .040], [s * .216, y, -.010]], .0048)); };
  const EXTRAS = [
    () => {},
    () => both(s => [[.098, .012], [.120, -.004], [.104, -.018], [.082, -.006]].forEach(([x, y]) => blob('Freckles', s * x, MY + .050 + y, .0062, .0062, { dome: .002, up: .0006, n: 10 }))),
    () => both(s => blob('Cheeks', s * .120, EY - EH * 1.10, .026, .016, { dome: .0012, up: .0004, n: 20 })),
    () => glasses(.050, .050, 2), () => glasses(.052, .042, 3.6),
    () => { blob('Patch', EX, EY + .002, EW * 1.55, EH * 1.20, { dome: .016, up: .006, pow: 2.6, form: (u, v) => [u * (v < 0 ? 1 + v * .35 : 1), v] }); const n = 40, L = []; for (let i = 0; i <= n; i++) { const a = i / n * 360, t = .62 - .30 * K((a - 25) / 57.3) * 0, y = .745 + .085 * -S((a - 10) / 57.3); let lo = .05, hi = 1.3; for (let q = 0; q < 14; q++) { const m = (lo + hi) / 2; if (Head.at(a, m).y > y) lo = m; else hi = m; } const p = Head.at(a, lo, .008); L.push([p.x, p.y, p.z]); } rod('Patch', L, .0065); },
    () => { line('Scar', [[-EX - .030, EY + .098], [-EX - .012, EY + .050], [-EX - .004, EY - .050], [-EX + .004, EY - .095]], [.003, .0075, .0075, .003], { up: .0015, flat: .6 }); for (const y of [.078, -.062, -.080]) line('Scar', [[-EX - .030, EY + y + .003], [-EX + .012, EY + y - .003]], [.003, .0055, .003], { up: .0018, flat: .6 }); },
    () => blob('Pupil', .070, MY + .018, .0062, .0062, { dome: .004, up: .0006, n: 12 }),
    () => both(s => { for (const [k, c] of [[0, 'Paint'], [1, 'Paint2'], [2, 'Paint']]) line(c, [[s * .078, EY - .070 - k * .018], [s * .115, EY - .064 - k * .018], [s * .150, EY - .052 - k * .018]], [.0065, .0075, .004], { up: 0, flat: .45 }); }),
    () => { const c = .55, s0 = .32, at = (u, v) => [-.112 + u * K(s0) - v * S(s0), EY - .072 + u * S(s0) + v * K(s0)]; line('Plaster', [at(-.030, 0), at(0, 0), at(.030, 0)], .0125, { up: .001, flat: .35 }); line('Plaster2', [at(-.008, 0), at(.008, 0)], .0085, { up: .0045, flat: .25 }); }];
  const made = new Map();
  function make(f, fine) {
    f = clean(f); if (f === -1) return []; const key = f.join() + fine; if (made.has(key)) return made.get(key); out = []; rich = fine; const L = out, k = f[6], patch = f[5] == 5;
    grp = 1; EYES[f[0]](k); if (patch) for (let i = L.length - 1; i >= 0; i--) { let x = 0; for (let j = 0; j < L[i].X.length; j += 3) x += L[i].X[j]; if (x > 0) L.splice(i, 1); } grp = 2; BROWS[f[1]](); grp = 0; if (NOSES[f[2]]) NOSES[f[2]](); grp = 3; MOUTHS[f[3]](); grp = 0; EXTRAS[f[5]](); if (f[4]) L.push(...Hair.with(fine, 11 + f[4], H => BEARDS[f[4]](H)).map(o => o.slot == 'Locks' ? { ...o, slot: 'Beard0' } : o)); out = null;
    made.set(key, L); if (made.size > 30) made.delete(made.keys().next().value); return L;
  }
  /* Takes the nose off the packed head */
  const flatten = (X, M, n) => { for (let i = 0; i < n; i++) { const x = X[i * 3], y = X[i * 3 + 1]; if (X[i * 3 + 2] > .1 && Math.abs(x) < .046 && Math.abs(y - NY) < .044) { const p = front(x, y), t = Head.normal(p); X[i * 3 + 2] = p.z; M[i * 3] = t.x * 127; M[i * 3 + 1] = t.y * 127; M[i * 3 + 2] = t.z * 127; } } };
  return { PARTS, clean, pack, read, make, flatten };
})();
