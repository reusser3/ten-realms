/* Going through a menu with the keys: W A S D or the arrows move, E, Enter or Space chooses, Esc closes. Made to be copied into the game as it is.
     MenuKeys.on(box, { close, live })   call it every time a menu is drawn (also when it is drawn again after a choice: the place is kept)
     calm: true ignores the keys for a moment, for a card that comes right after a game
     MenuKeys.off()                      when the menu closes
     MenuKeys.key(e)                     from the keydown listener. Gives true when it used the key; the caller then does nothing else with it
   Buttons that can be used need nothing special. These make it nicer:
   - a group of choices is one parent with buttons that have aria-pressed. Coming in from above or below you land on the one that is chosen.
   - live(button) true: the choice happens as soon as you move onto it (pictures, tabs). Otherwise it waits for E.
   - [data-page="1"] and [data-page="-1"]: moving past the last or the first picture turns the page.
   In a box for a number the letters move too, because it only takes digits.
   The ring around the button (class "key-at") only shows while somebody uses the keys, never for a mouse or a finger. */
const MenuKeys = (() => {
  const WAY = { w: [0, -1], arrowup: [0, -1], s: [0, 1], arrowdown: [0, 1], a: [-1, 0], arrowleft: [-1, 0], d: [1, 0], arrowright: [1, 0] }, CAN = 'button,input,select,textarea,a[href]';
  let quiet = 0, latest = 0, box = null, how = {}, at = null, sig = '', shown = false;
  const seen = e => !e.disabled && !e.closest('[hidden]') && e.getClientRects().length > 0 && getComputedStyle(e).visibility != 'hidden', all = () => [...box.querySelectorAll(CAN)].filter(seen), typing = e => !!e && !/numeric/.test(e.inputMode) && e.type != 'number' && (e.tagName == 'TEXTAREA' || e.tagName == 'INPUT' && !/^(button|checkbox|radio|range|color)$/.test(e.type));
  const group = e => e.hasAttribute('aria-pressed') ? e.parentElement : null, inside = (e, L) => L.filter(q => group(q) == group(e)), page = d => { const b = box.querySelector(`[data-page="${d}"]`); return b && seen(b) ? b : null; };
  const sign = e => JSON.stringify([e.tagName, { ...e.dataset }, e.getAttribute('aria-label') || (Object.keys(e.dataset).length ? '' : e.textContent)]);
  /* Where you start: what is chosen now, else the green button, else the first one that is not the × */
  const first = L => L.find(e => e.getAttribute('aria-pressed') == 'true' && 'sel' in e.dataset) || L.find(e => e.classList.contains('yes') || e.classList.contains('go')) || L.find(e => e.getAttribute('aria-pressed') == 'true') || L.find(e => !e.dataset.x && !typing(e)) || L[0];
  function mark(e) { at?.classList.remove('key-at'); at = e || null; sig = e ? sign(e) : ''; if (!e) return; e.classList.toggle('key-at', shown); if (shown) e.focus({ preventScroll: true }); }
  function on(b, o = {}) { const same = box === b || box && o.keep; box = b; how = o; if (o.calm) { const t = performance.now(); quiet = t + 900; latest = t + 2500; } else if (!o.keep) quiet = 0; const L = all(), old = same && sig ? L.find(e => sign(e) == sig) : null; mark(old || first(L)); }
  function off() { at?.classList.remove('key-at'); box = at = null; sig = ''; }
  /* The nearest button that way. What lies straight ahead counts most */
  function near(e, L, [dx, dy]) {
    const a = e.getBoundingClientRect(), ax = (a.left + a.right) / 2, ay = (a.top + a.bottom) / 2; let best = null, B = 1e9;
    for (const q of L) { if (q === e) continue; const r = q.getBoundingClientRect(), x = (r.left + r.right) / 2, y = (r.top + r.bottom) / 2, ahead = dx ? (dx > 0 ? r.left - a.right : a.left - r.right) : dy > 0 ? r.top - a.bottom : a.top - r.bottom, mid = dx ? (x - ax) * dx : (y - ay) * dy; if (mid < 4 || ahead < -Math.min(dx ? a.width : a.height, dx ? r.width : r.height) * .45) continue;
      const gap = dx ? Math.max(0, r.top - a.bottom, a.top - r.bottom) : Math.max(0, r.left - a.right, a.left - r.right), off0 = dx ? Math.abs(y - ay) : Math.abs(x - ax), s = Math.max(0, ahead) + gap * 3 + off0 * .3; if (dx && gap > a.height * .6) continue; if (s < B) { B = s; best = q; } }
    return best;
  }
  function press(e) { const b = box; e.click(); if (box === b && b && !b.isConnected) box = null; }
  function go(e) { mark(e); if (e.getAttribute('aria-pressed') == 'false' && how.live?.(e)) press(e); return true; }
  function move(way) {
    const L = all(); if (!at || !at.isConnected || !L.includes(at)) return mark(first(L)), true; const [dx] = way, mine = group(at), G = mine ? inside(at, L) : []; let to = near(at, L, way);
    if (dx) {
      /* past the end of a row: the next row, and after the last one the next page */
      if (!to && G.length > 1) { const j = G.indexOf(at) + dx; to = G[j]; if (!to && 'sel' in at.dataset) { const p = page(dx); if (p) { press(p); if (!box) return true; const M = all().filter(e => 'sel' in e.dataset); if (M.length) go(dx > 0 ? M[0] : M[M.length - 1]); return true; } } to = to || G[dx > 0 ? 0 : G.length - 1]; }
      if (!to) { const j = L.indexOf(at) + dx; to = L[(j + L.length) % L.length]; }
    } else if (!to) { /* round to the other end, straight ahead */ const x = at.getBoundingClientRect(), c = (x.left + x.right) / 2, D = L.map(q => [q, q.getBoundingClientRect()]).sort((p, q) => way[1] > 0 ? p[1].top - q[1].top : q[1].bottom - p[1].bottom), row = D.filter(q => Math.abs(q[1].top - D[0][1].top) < 30); to = row.sort((p, q) => Math.abs((p[1].left + p[1].right) / 2 - c) - Math.abs((q[1].left + q[1].right) / 2 - c))[0][0]; }
    if (!to || to === at) return true; const g = group(to); if (!dx && g && g !== mine && how.live?.(to)) to = inside(to, L).find(e => e.getAttribute('aria-pressed') == 'true') || to; return go(to);
  }
  function key(e) {
    if (!box?.isConnected || e.ctrlKey || e.metaKey || e.altKey) return false; const k = e.key.toLowerCase(), f = document.activeElement, write = typing(f) && box.contains(f);
    if (k == 'escape') { e.preventDefault(); if (!e.repeat) how.close?.(); return true; }
    /* you may still be hitting the keys of the game that just ended */ if (performance.now() < quiet) { e.preventDefault(); quiet = Math.min(latest, Math.max(quiet, performance.now() + 400)); return true; }
    if (write && !/^arrow(up|down)$/.test(k)) return false; if (f?.tagName == 'SELECT' && box.contains(f) && k == ' ') return false;
    if (WAY[k]) { e.preventDefault(); if (!shown) { shown = true; if (write) at = f; if (at?.isConnected && !write) { if (box.contains(f) && f !== box && f.matches(CAN)) at = f; mark(at); } } else if (write) at = f; return move(WAY[k]); }
    if (k == 'e' || k == 'enter' || k == ' ') { if (box.contains(f) && f !== at && f.matches?.(CAN)) at = f; if (!at?.isConnected || at.disabled) return false; e.preventDefault(); if (e.repeat) return true; if (typing(at)) at.focus(); else press(at); return true; } return false;
  }
  addEventListener('pointerdown', () => { shown = false; at?.classList.remove('key-at'); }, true);
  return { on, off, key, get at() { return at; }, get box() { return box; } };
})();
