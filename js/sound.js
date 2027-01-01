/* Music and sounds. Every file was picked by Ethan and lies in assets/audio (made by tools/studio/audio, all original).
     Sound.play('tap')          one sound; the second number is how loud, 1 is normal
   Most sounds need no call: `frame` sees that you got credits, food, health, resources or a building, and plays what belongs to it.
   Music follows the place (`want`). Files load when they are first needed. Nothing plays before the first tap, because phones do not allow it. */
const Sound = (() => {
  const DIR = 'assets/audio/', TUNE = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'], STEPS = ['Off', 'Soft', 'Normal', 'Loud'], MUS = [0, .16, .34, .6], FX = [0, .3, .65, 1];
  /* How long each tune is, in seconds, so it repeats without a gap on every device */
  const LEN = { arena: 13.7143, china: 25.2632, desert: 20.4255, greek: 20.8695, jungle: 16.8421, levi: 26.6667, mushroom: 19.2, night: 30.9677, pirate: 17.1429, sail: 20.8695, sea: 28.2353, sky: 22.3256, viking: 22.8571, volcano: 19.5918 };
  let ac = null, mGain, fGain, song = null, tune = '', asked = '', askT = 0, waves = null, old = null, tick = 0; const buf = {}, lastAt = {};
  const set = (() => { try { return { m: 2, s: 2, ...JSON.parse(localStorage.getItem('ten-sound') || '{}') }; } catch (e) { return { m: 2, s: 2 }; } })();
  const lvlOf = v => STEPS[v] ? v : 2; set.m = lvlOf(set.m); set.s = lvlOf(set.s);
  const get = f => buf[f] = buf[f] || fetch(DIR + f + '.mp3').then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(b => new Promise((ok, no) => ac.decodeAudioData(b, ok, no))).catch(() => { delete buf[f]; return null; });
  function wake() {
    if (!ac) { const A = window.AudioContext || window.webkitAudioContext; if (!A) return; ac = new A(); mGain = ac.createGain(); fGain = ac.createGain(); mGain.gain.value = MUS[set.m]; fGain.gain.value = FX[set.s]; mGain.connect(ac.destination); fGain.connect(ac.destination); for (const s of ['tap', 'credits', 'swing', 'hurt']) get('s-' + s); }
    if (ac.state != 'running' && !document.hidden) ac.resume().catch(() => {});
  }
  for (const e of ['pointerdown', 'touchend', 'click', 'keydown']) addEventListener(e, wake, { capture: true, passive: true });
  document.addEventListener('visibilitychange', () => { if (!ac) return; document.hidden ? ac.suspend() : ac.resume().catch(() => {}); });
  document.addEventListener('click', e => { const b = e.target.closest?.('button'); if (b && !b.disabled) play('tap', .7); }, true);

  async function play(id, g = 1, rate = 1) {
    if (!ac || !set.s || document.hidden || performance.now() - (lastAt[id] || -999) < 70) return; lastAt[id] = performance.now(); const b = await get('s-' + id); if (!b || ac.state != 'running') return;
    const s = ac.createBufferSource(), v = ac.createGain(); s.buffer = b; s.playbackRate.value = rate; v.gain.value = g; s.connect(v); v.connect(fGain); s.start();
  }
  /* A loop that fades in; `stop` fades it out */
  function loop0(b, out, len) { const s = ac.createBufferSource(), v = ac.createGain(); s.buffer = b; s.loop = true; if (len && b.duration - len > .002) { /* some browsers leave the padding of the mp3 in: .025 s in front */ s.loopStart = Math.min(.0251, b.duration - len); s.loopEnd = s.loopStart + len; } v.gain.value = 0; v.gain.setTargetAtTime(1, ac.currentTime, .8); s.connect(v); v.connect(out); s.start(); return { s, v, stop() { v.gain.setTargetAtTime(0, ac.currentTime, .5); s.stop(ac.currentTime + 3); } }; }
  async function music(t) { tune = t; song?.stop(); song = null; if (!t || !set.m) return; const b = await get('m-' + t); if (!b || tune != t || song || !set.m) return; song = loop0(b, mGain, LEN[t]); }

  /* Made-up talk: real human voices saying invented words (the voice is called Pip). The same message always sounds the same. Gives how long it takes. */
  let pip = null, talkId = 0, live = []; const words = {};
  async function speak(text, g = 1) {
    if (!ac || !set.s || document.hidden) return 0; const id = ++talkId; for (const s of live) try { s.stop(); } catch (e) {} live = []; pip = pip || fetch(DIR + 'voice-pip.json').then(r => { if (!r.ok) throw 0; return r.json(); }).catch(() => pip = null); const d = await pip; if (!d || id != talkId) return 0;
    let h = 7; for (const c of text) h = (h * 31 + c.charCodeAt(0)) >>> 0; const nx = n => { h = (h * 1103515245 + 12345) >>> 0; return (h >>> 8) % n; }, one = k => [k, nx(d[k].length)]; let left = Math.min(26, (text.toLowerCase().match(/[aeiouy]+|\d/g) || [1]).length); const end = /\?\s*$/.test(text) ? 'ask' : /!\s*$/.test(text) ? 'wow' : '', Q = [];
    while (left > 14) { Q.push(one('long')); left -= 10; } if (left > 9) { Q.push(end == 'ask' ? one('mid') : one('long')); left -= 9; } else if (left > 5) { Q.push(one('mid')); left -= 5; } if (end == 'ask') Q.push(['ask', left <= 2 ? 0 : left <= 5 ? 1 : 2]); else if (end == 'wow') Q.push(one('wow')); else if (left > 0 || !Q.length) Q.push(one(left < 3 ? 'short' : 'mid'));
    const B = await Promise.all(Q.map(([k, i]) => words[k + i] = words[k + i] || new Promise((ok, no) => { const s = atob(d[k][i][1]), u = new Uint8Array(s.length); for (let j = 0; j < s.length; j++) u[j] = s.charCodeAt(j); ac.decodeAudioData(u.buffer, ok, no); }))).catch(() => []); if (id != talkId || !B.length || ac.state != 'running') return 0;
    const v = ac.createGain(); v.gain.value = g * 1.15; v.connect(fGain); let t = ac.currentTime + .03; const t0 = t; for (const b of B) { const s = ac.createBufferSource(); s.buffer = b; s.connect(v); s.start(t); live.push(s); t += Math.max(.1, b.duration - .04); } return t - t0;
  }

  /* ---------- Where you are ---------- */
  function want() {
    if (!my) return pick >= 0 ? TUNE[pick] : 'sail'; if (Wreck.on) return 'sea'; if (BigGames.on || Games.live() || Lift.on || !$('rush').hidden) return 'arena'; if (Things.tune()) return Things.tune(); if (pos.x > 500) return TUNE[baseOf(pos.x)] || 'sail';
    const at = aboard ? boat : pos, n = nearLand(at.x, at.z); if (n.l.kind == 'arena' && n.d < (aboard ? 14 : 99)) return 'arena'; if (Foes.fight && Math.hypot(Foes.beast.x - at.x, Foes.beast.z - at.z) < 45) return 'levi'; if (Day.dark) return 'night';
    return n.l.kind == 'home' && n.d < (aboard ? 10 : 99) ? TUNE[n.l.i] : 'sail';
  }
  /* What changed since the last look, and the sound that goes with it */
  function notice() {
    const now = { me, c: my.credits, f: Object.values(my.food).reduce((a, b) => a + b, 0), hl: my.hl, d: num(my.dmg[my.ship]), ship: my.ship, h: [...my.hold], b: num(my.beat), a: my.arms.length, p: JSON.stringify(Object.values(my.plots).map(q => q.l)), n: Object.keys(my.plots).length, l: levels(my), war: !!Foes.fight, bh: BigGames.on ? BigGames.G.me.hearts : null, us: BigGames.on ? BigGames.G.me.used : null, go: my.own.length }, o = old; old = now; if (!o || o.me != me) return;
    if (now.hl < o.hl || now.ship == o.ship && now.d > o.d || o.bh != null && now.bh != null && now.bh < o.bh) play('hurt'); if (o.us != null && now.us != null && now.us > o.us) weapon(BigGames.G.me.arm?.[BigGames.G.me.far ? 1 : 0]); if (now.b > o.b) play('poof'); else if (now.f < o.f && now.hl > o.hl) play('eat'); const i = now.h.findIndex((v, k) => v > o.h[k]); if (i >= 0) play(['chop', 'mine', 'pick', 'mine', 'mine', 'pick'][i]); if (now.n > o.n) play('build'); else if (now.l > o.l || now.a > o.a) play('upgrade'); else if (now.c > o.c) play('credits', .7); if (now.war && !o.war) play('horn', .8);
  }
  /* The sound of a weapon: a swing, a bow shot or magic */
  function weapon(w) { play(!w || !w.far || w.hold == 'throw' && w.id != 'zeus' ? 'swing' : /staff|mouth|face|lamp|throw/.test(w.hold) ? 'magic' : 'bow', .8); }
  function frame(dt) {
    if (!ac || (tick -= dt) > 0) return; tick = .12; if (my) notice(); if (!set.m) { if (song) music(''); } else { const w = want(); if (w != asked) { asked = w; askT = 0; } else if ((askT += .12) > 1 && w != tune) music(w); }
    const wet = set.s && my && !BigGames.on && !Wreck.on && pos.x < 500 && (aboard || nearLand(pos.x, pos.z).d > -2.5) ? 1 : 0; if (wet && !waves) { waves = 1; get('s-waves').then(b => { waves = b ? loop0(b, fGain) : null; }); } else if (waves?.v) waves.v.gain.setTargetAtTime(wet * (aboard ? .5 : .28), ac.currentTime, .8);
  }
  function choose(k, v) { set[k] = v; try { localStorage.setItem('ten-sound', JSON.stringify(set)); } catch (e) {} wake(); if (ac) { mGain.gain.value = MUS[set.m]; fGain.gain.value = FX[set.s]; } if (k == 'm') tune = ''; }
  return { play, speak, weapon, frame, choose, STEPS, set, get tune() { return tune; }, get ready() { return !!ac; }, get song() { return !!song; } };
})();
