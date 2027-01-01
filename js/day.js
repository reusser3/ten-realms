/* Day and night, sleeping, and sitting on the throne.
   Every hour has 50 minutes of day and then 10 minutes of night, at the same moment for everyone (worked out from the clock).
   When every player who is online lies in bed, the night is over for everyone. Each of them then stores the number of that night (my.nt),
   so people who come in later see the morning too. */
const Day = (() => {
  const HOUR = 3600, LIGHT = 3000; let k = 0, clock = null, dark = false, told = -1, asleep = 0, stars, moon, veil = 0, healed = false, tick = 0;
  const now = () => (clock ?? Net.now()) / 1000, hour = () => Math.floor(now() / HOUR);
  const over = n => my?.nt === n || Object.values(players).some(p => num(p?.nt) === n) || others().some(p => p.presence.nt === n);
  const isDark = () => now() % HOUR >= LIGHT && !over(hour());
  /* The number of the game day: a new one starts every morning, also when everyone slept the night away */
  const number = () => hour() + (now() % HOUR >= LIGHT && over(hour()) ? 1 : 0);
  /* Who still has to go to bed. Someone with the game in the background does not count. */
  const awake = () => others().filter(p => p.presence.idle !== true && p.presence.bed !== hour());
  const C = {}; const col = h => C[h] = C[h] || Kit.col(h);
  function build() {
    const r = rng(77), v = [], n = 420; for (let i = 0; i < n; i++) { const a = r() * TAU, y = .06 + .94 * r(), q = Math.sqrt(1 - y * y); v.push(Math.cos(a) * q * 3000, y * 3000, Math.sin(a) * q * 3000); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); stars = new T.Points(g, new T.PointsMaterial({ color: 0xffffff, size: 2.6, sizeAttenuation: false, transparent: true, depthWrite: false, fog: false })); stars.frustumCulled = false; stars.renderOrder = -4; scene.add(stars);
    moon = new T.Sprite(new T.SpriteMaterial({ map: Kit.canvas((x, w) => { const g = x.createRadialGradient(w / 2, w / 2, w * .2, w / 2, w / 2, w / 2); g.addColorStop(0, '#fdf6dd'); g.addColorStop(.2, '#fdf6dd55'); g.addColorStop(1, '#fdf6dd00'); x.fillStyle = g; x.fillRect(0, 0, w, w); x.fillStyle = '#fffbea'; x.beginPath(); x.arc(w / 2, w / 2, w * .2, 0, 7); x.fill(); x.fillStyle = '#e6dcc0'; for (const [a, b, c] of [[.45, .44, .045], [.57, .53, .035], [.46, .58, .03]]) { x.beginPath(); x.arc(w * a, w * b, w * c, 0, 7); x.fill(); } }, 128, 128), transparent: true, depthWrite: false, fog: false })); moon.scale.setScalar(620); moon.renderOrder = -3; scene.add(moon);
    glow = new T.PointLight(col('#ffb566'), 0, 6, 1.4); scene.add(glow);
  }
  let glow; const warm = new THREE.Color();
  /* Colors of the light. `inB` is inside a building, where lamps are always on. */
  function paint(inB, onMap) {
    const e = inB ? 0 : k * (onMap ? .6 : 1), dusk = Math.sin(Math.PI * e) * .8, ocean = Setting.shown == 'ocean' || Setting.shown == 'garden';
    sun.color.copy(col(ocean ? '#ffe9c2' : '#ffe2b8')).lerp(col('#ff9a58'), dusk * .7).lerp(col('#9db8ff'), e * e); sun.intensity = (ocean ? 2.3 - 1.4 * e : 3 - 2.05 * e); sky0.color.copy(col(ocean && !inB ? '#a8bcd8' : '#c4ad98')).lerp(col('#7f98d8'), e); sky0.groundColor.copy(col('#6b4a30')).lerp(col('#2a3358'), e); sky0.intensity = inB ? 1.35 : (ocean ? .56 : .9) + (ocean ? .24 : -.1) * e;
    const f = Setting.fog; scene.fog.color.copy(f); Setting.dome.material.color.setRGB(1, 1, 1); if (ocean) { scene.fog.color.lerp(col('#f0a070'), dusk * .55).lerp(col('#1a2c52'), e * e); Setting.dome.material.color.lerp(col('#ffb38a'), dusk * .6).lerp(col('#27406e'), e * e); } scene.background.copy(scene.fog.color); Setting.heaven(e * e, warm.setRGB(1, 1, 1).lerp(col('#ffb38a'), dusk * .6));
    if (mistMat) mistMat.color.setRGB(1, 1, 1).lerp(col('#4a5c8c'), e * e);
    stars.visible = moon.visible = ocean && e > .25; stars.material.opacity = moon.material.opacity = Math.max(0, (e - .25) / .75); stars.position.copy(cam.position); moon.position.set(cam.position.x + 1500, cam.position.y + 1050, cam.position.z - 2300);
    glow.intensity = my && !inB && !onMap ? (aboard ? .7 : 1.5) * e : 0; glow.distance = aboard ? 20 : pos.x > 500 ? 10 : 5; if (my) glow.position.set(pos.x, (aboard ? 2.6 : ground(pos.x, pos.z) + (pos.x > 500 ? 1.5 : .75)), pos.z); Homes.night.value = inB ? .35 : e; Kit.night.value = inB ? .35 : e;
  }
  function frame(dt, t) {
    if (!stars) build(); const d = isDark(); if (d != dark) { dark = d; if (my && view != 'start') { if (d) { if (told != hour()) { told = hour(); toast('Night is falling¦More henchmen come out now, and they pay better. ' + (others().length ? 'If everyone goes to bed, it is morning right away.' : 'Sleep in the bed in your ' + Realms.HALL[me] + ' to make it morning.')); } } else if (asleep > 0 || rest?.k == 'bed') wake(); else toast('The sun comes up.'); } acts(); }
    k += ((dark ? 1 : 0) - k) * (view == 'start' && !my ? 1 : Math.min(1, dt * (veil > 0 ? 9 : .12))); if (Math.abs((dark ? 1 : 0) - k) < .004) k = dark ? 1 : 0;
    paint(pos.x > 500 && !far && view != 'start' && !roomNow?.yard, far || view == 'start'); veil -= dt; $('sleep').classList.toggle('on', veil > 0);
    if (rest?.k != 'bed') { asleep = 0; healed = false; return; }
    asleep += dt; if (!healed && asleep > 2) { healed = true; Foes.heal(); if (!dark) toast('That was a good rest. You are healthy again.'); }
    if ((tick -= dt) > 0) return; tick = .5; if (dark && asleep > 2.5 && !awake().length) { my.nt = hour(); say({ nt: my.nt }); save(); veil = 1.8; } else acts();
  }
  function wake() { Daily.did('sleep'); veil = Math.max(veil, 1.4); asleep = 0; Foes.heal(); setTimeout(() => { if (rest?.k == 'bed') getUp(); toast('Good morning! You slept well and are healthy again.'); }, 1300); }
  /* What the button says while you lie in bed */
  const note = () => { if (!dark) return 'Having a rest'; const w = awake(); return w.length ? 'Waiting for ' + w.map(p => nameOf(p.presence.r)).slice(0, 4).join(', ') + ' to go to bed' : 'Good night'; };
  document.addEventListener('visibilitychange', () => { if (my) say({ idle: document.hidden || null }); });
  return { frame, note, hour, number, get dark() { return dark; }, get k() { return k; }, /* for testing */ set k(v) { k = v; }, set clock(v) { clock = v; } };
})();
/* Sitting on a throne or lying in a bed. `rest` says where, and where you stood before. */
let rest = null;
function settle(k) {
  const q = roomNow; if (!q || baseOf(pos.x) !== me) return; /* only in your own hall */ const back = [pos.x, pos.z];
  if (k == 'sit') { rest = { k, back, x: q.x, z: q.throne.z, y: q.throne.y, a: 0 }; if (!(my.met & 1024)) { my.met |= 1024; save(); } }
  else { const b = q.bed; rest = { k, back, x: q.x + b.x + Math.sin(b.a) * .22, z: b.z + Math.cos(b.a) * .22, y: .33, a: b.a }; if (Day.dark) say({ bed: Day.hour() }); }
  target.on = false; pos.x = rest.x; pos.z = rest.z; pos.a = rest.a; pos.moving = false; /* look at yourself from the front */eye.yaw = rest.a + .25; eye.pitch = k == 'sit' ? .2 : .75; eye.touched = last; say({ ps: k == 'sit' ? 1 : 2, py: +rest.y.toFixed(2) }); tell(); acts();
}
function getUp() { if (!rest) return; const [x, z] = rest.back; rest = null; pos.x = x; pos.z = z; eyeBehind(); say({ ps: null, py: null, bed: null }); tell(); save(); acts(); }
