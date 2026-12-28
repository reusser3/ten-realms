/* Tools for the owner while testing: starting players over. The button only shows on devices that opened the owner link once.
   Only a fingerprint of the owner key is kept here. NEVER put the key itself in any file. */
const OWNER_PRINT = 'bd1e9d84f9f091b5f27333403546312ca3f1ef3389de42a9c4431cad2c44d2e7';
(async () => {
  try { const k = Net.ownerKey(); if (!k) return; const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(k)); if ([...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('') === OWNER_PRINT) $('breset').hidden = false; } catch (e) {}
})();
const saved = () => REALMS.map((_, i) => i).filter(i => i == me || players[i]?.name);
function resetPanel() {
  panel('Reset progress', p => {
    if (offline || guest || !db) return p.append(el('p', 'You are not connected to the shared world, so nothing can be reset right now.'));
    p.append(el('p', 'Only you can see this. The realm becomes free again and the player starts from the beginning.'));
    const all = saved(); item(p, 'You', REALMS[me].n, 'Reset', () => sure('Reset your progress?', [me]));
    for (const i of all) if (i != me) item(p, nameOf(i), REALMS[i].n + (others().some(o => o.presence.r == i) ? ', playing now' : ''), 'Reset', () => sure('Reset ' + nameOf(i) + '?', [i]));
    if (my.pet?.s != 2) item(p, 'Your pet', 'For testing: hatched, tame and full grown at once.', 'Hatch', () => { close(); Pet.hatchNow(true); });
    if (all.length > 1) item(p, 'Everyone', all.length + ' players', 'Reset all', () => sure('Reset all ' + all.length + ' players?', all));
  });
}
function sure(title, list) {
  panel(title, p => p.append(el('p', 'All credits, resources, buildings, ships, costumes and the character are lost. This cannot be undone.')), [['Yes, reset', async e => {
    e.target.disabled = true; const at = Date.now(), bad = []; /* your own realm goes last, because that reloads this page */
    for (const i of [...list].sort((a, b) => (a == me) - (b == me))) try { if (await db.doc('realms/r' + i).set({ rs: Math.max(at, num(resets[i]) + 1), t: 0 }) === false) bad.push(i); } catch (x) { bad.push(i); }
    if (!paused) { close(); toast(bad.length ? 'That did not work. Check the connection and try again.' : 'Done. ' + (list.length > 1 ? 'They all start over.' : 'That player starts over.')); }
  }, 'go'], ['Back', resetPanel]]);
}
$('breset').onclick = () => $('panel').hidden ? resetPanel() : close();
