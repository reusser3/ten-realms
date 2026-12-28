/* Talking. Text from other players is untrusted: it is only ever shown with textContent, and cut to 140 letters.
     Near you     a round bubble over your head, with Pip's voice. Only players close by see and hear it. Others get `bb`: [when, text]
     Everyone     the community chat. The last 8 messages of each player travel with their save (`my.ch`), so you can read what was said while you were away. */
const Chat = (() => {
  const MAX = 140, KEEP = 8, QUICK = ['Follow me!', 'Help!', 'Wait for me', 'Want to trade?', 'Want to play a game?', 'Come to my island', 'The Leviathan is up!', 'Good game!', 'Thank you!', 'Nice one!', 'Sorry!', 'Going to bed'];
  const tidy = t => String(t ?? '').replace(/\s+/g, ' ').trim().slice(0, MAX), clean = a => (Array.isArray(a) ? a : []).filter(m => Array.isArray(m) && num(m[0]) > 0 && typeof m[1] == 'string' && tidy(m[1])).map(m => [num(m[0]), tidy(m[1])]).slice(-KEEP);
  let all = false, bubble = null, begun = 0, draft = '', shown = null, tick = -9, readAt = 0, sentAt = -9; const heard = {}, KEYR = 'ten-read';
  const wait = (t, d = 0) => Math.max(3.4 + t.length * .035, d + 1.4);

  /* ---------- Close by ---------- */
  const near = q => { const x = num(q.x), z = num(q.z), d = Math.hypot(x - pos.x, z - pos.z); return (x > 500) == (pos.x > 500) && d < (x > 500 ? 8 : aboard || q.ab === true ? 30 : 14); };
  function sayNear(t) { const n = Net.now(); bubble = { t, to: last + wait(t) }; say({ bb: [n, t] }); setTimeout(() => { if (bubble?.t === t && last >= bubble.to - .5) say({ bb: null }); }, 9000); Pet.hears(t); Sound.speak(t, .9).then(d => { if (bubble?.t === t) bubble.to = Math.max(bubble.to, last + wait('', d)); }); }
  function mouth(id, t, x, y, z) { label('say' + id, t, x, y, z, 'say'); }
  function drawMe(x, y, z) { if (bubble && last > bubble.to) bubble = null; if (bubble && !far) mouth('me', bubble.t, x, y, z); }
  function drawOther(p, x, y, z) {
    const b = p.presence.bb, h = heard[p.peer] = heard[p.peer] || { n: 0 }; if (Array.isArray(b) && typeof b[0] == 'number' && b[0] !== h.n) { h.n = b[0]; const t = tidy(b[1]); if (t && Math.abs(Net.now() - b[0]) < 9000 && near(p.presence)) { h.t = t; h.to = last + wait(t); const d = Math.hypot(num(p.presence.x) - pos.x, num(p.presence.z) - pos.z); Sound.speak(t, Math.max(.35, 1 - d / 34)).then(s => { if (h.t === t) h.to = Math.max(h.to, last + wait('', s)); }); } }
    if (h.t && last < h.to && !far) mouth(p.peer, h.t, x, y, z); else h.t = '';
  }

  /* ---------- Everyone ---------- */
  function list() { const L = []; REALMS.forEach((_, r) => { for (const [t, m] of clean((r === me ? my : players[r])?.ch)) L.push({ r, t, m }); }); return L.sort((a, b) => a.t - b.t).slice(-40); }
  function sayAll(t) { my.ch = clean([...(my.ch || []), [Net.now(), t]]); save(); Sound.play('message', .6); }
  const ago = t => { const m = Math.max(0, Math.round((Net.now() - t) / 60000)); return m < 1 ? 'now' : m < 60 ? m + ' min ago' : m < 1440 ? Math.round(m / 60) + ' h ago' : Math.round(m / 1440) + ' d ago'; };
  const isOpen = () => !$('panel').hidden && $('panel').dataset.t == 'Chat';
  function badge(L) { const n = L.filter(m => m.r !== me && m.t > readAt).length; $('bchat').dataset.n = n ? Math.min(9, n) + (n > 9 ? '+' : '') : ''; }
  function frame() {
    if (!my || last - tick < .4) return; tick = last; if (!begun) { begun = Net.now(); try { readAt = num(+localStorage.getItem(KEYR + me)); } catch (e) {} } const L = list(), key = L.map(m => m.r + ':' + m.t).join(); if (key === shown) return; const old = shown; shown = key;
    if (isOpen() && all) { read(L); rows(); } else if (old !== null) { const m = L.filter(m => m.r !== me && m.t > Math.max(begun, readAt) && !old.includes(m.r + ':' + m.t)).pop(); if (m && view != 'game') { toast(nameOf(m.r) + ': ' + m.m); Sound.play('message', .8); } } badge(L);
  }
  function read(L) { const t = Math.max(0, ...L.map(m => m.t)); if (t > readAt) { readAt = t; try { localStorage.setItem(KEYR + me, t); } catch (e) {} } badge(L); }
  function rows() { const b = $('chatlog'); if (!b) return; const L = list(); b.textContent = ''; if (!L.length) b.append(el('p', 'Nobody has said anything yet.')); for (const m of L) { const p = el('p', '', m.r === me ? 'me' : ''), n = el('b', m.r === me ? 'You' : nameOf(m.r)); p.append(n, document.createTextNode(' ' + m.m + ' '), el('small', ago(m.t))); b.append(p); } b.scrollTop = b.scrollHeight; }

  /* ---------- The panel ---------- */
  function send(t) { t = tidy(t); if (!t || last - sentAt < .7) return; sentAt = last; draft = ''; if (all) { sayAll(t); const i = $('chattext'); if (i) i.value = ''; shown = null; read(list()); rows(); } else { close(); sayNear(t); } }
  function open() {
    if (!my || !['play', 'panel'].includes(view)) return; const some = others().filter(p => near(p.presence)).map(p => nameOf(p.presence.r));
    panel('Chat', p => {
      chips(p, 'Who hears it', ['Near me', 'Everyone'], i => all == !!i, i => { all = !!i; open(); }); if (all) { const b = el('div'); b.id = 'chatlog'; p.append(b); } else p.append(el('p', some.length ? 'Close enough to hear you: ' + some.join(', ') + '.' : 'Nobody is close enough to hear you now.'));
      const f = el('form', '', 'row'), i = el('input'), s = el('button', 'Send', 'go'); i.id = 'chattext'; i.maxLength = MAX; i.placeholder = 'Say something'; i.autocomplete = 'off'; i.setAttribute('aria-label', 'Message'); i.value = draft; i.oninput = () => draft = i.value; f.onsubmit = e => { e.preventDefault(); send(i.value); }; f.append(i, s); p.append(f);
      const q = el('div', '', 'opts quick'); for (const t of QUICK) { const b = el('button', t); b.onclick = () => send(t); q.append(b); } p.append(q);
    }, [], ['chat', all]); if (all) { read(list()); rows(); } if (!thumbs) $('chattext').focus();
  }
  $('bchat').onclick = () => $('panel').hidden ? open() : close(); addEventListener('keydown', e => { if (e.target.tagName != 'INPUT' && view == 'play' && my && !e.repeat && e.key.toLowerCase() == 't') { e.preventDefault(); open(); } });
  return { open, clean, frame, drawMe, drawOther, sayNear, sayAll, list, get bubble() { return bubble?.t; } };
})();
