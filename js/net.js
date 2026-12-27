/* The link to the shared world. This is the only file that talks to Firebase.
   Net.use('room') = who is here right now (positions, live scores).
   Net.use('db')   = saved realms. */
const Net = (() => {
  const KEY = 'tr-code';
  const clean = c => String(c || '').trim().toLowerCase().replace(/[^a-z0-9-]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60);
  let code = '', link = clean(decodeURIComponent(location.hash.slice(1)));
  // The owner link carries a key instead of the family code.
  const owner = link.startsWith('owner-') ? link : '';
  try { if (owner) localStorage.setItem('tr-owner', owner); } catch (e) {}
  const fromLink = owner ? '' : link;
  try { if (fromLink) localStorage.setItem(KEY, fromLink); code = localStorage.getItem(KEY) || ''; } catch (e) { code = fromLink; }
  // Keep the code out of the address bar so it does not end up in screenshots.
  if (link) history.replaceState(null, '', location.pathname + location.search);

  const configured = () => !!CONFIG.databaseURL && !!window.firebase;
  const ready = () => configured() && !!code;
  const why = () => configured() ? 'Enter the family code to play together.' : 'Practice mode: the shared world is not set up yet.';

  // Firebase drops empty lists and turns numbered objects into lists, so objects travel as text.
  const pack = v => v && typeof v === 'object' || typeof v === 'string' && v.startsWith('~j') ? '~j' + JSON.stringify(v) : v;
  const unpack = v => { if (typeof v === 'string' && v.startsWith('~j')) try { return JSON.parse(v.slice(2)); } catch (e) { return null; } return v; };
  const map = (o, f) => Object.fromEntries(Object.entries(o || {}).map(([k, v]) => [k, f(v)]));

  /* The same clock for everyone. A device can be seconds or minutes off, so the shared world works with the time of the server. */
  let offset = 0, trip = 1e9;

  let base;
  function world() {
    if (!base) {
      const db = firebase.initializeApp(CONFIG).database();
      if (CONFIG.emulator) db.useEmulator(...CONFIG.emulator);
      base = db.ref('worlds/' + code); db.ref('.info/serverTimeOffset').on('value', s => { if (trip > 1e8) offset = Number(s.val()) || 0; });
    }
    return base;
  }

  function makeRoom() {
    const live = world().child('live'), mine = live.push(), id = mine.key, all = {}, handlers = [];
    let me = {}, wait = {}, timer = null, online = false;
    const peer = k => ({ peer: k, kind: 'viewer', isMe: k === id, sameTab: k === id, presence: k === id ? me : all[k] });
    const list = () => [peer(id), ...Object.keys(all).filter(k => k !== id).map(peer)];
    const tell = joined => { const peers = list(); for (const h of handlers) h({ peers, joined: joined || [], left: [], updated: [] }); };
    const send = () => { timer = null; if (!online || !Object.keys(wait).length) return; const w = wait; wait = {}; mine.update(w).catch(() => {}); };
    world().root.child('.info/connected').on('value', s => {
      online = !!s.val(); if (!online) return;
      mine.onDisconnect().remove();
      mine.set({ on: true, ...map(me, pack) }).catch(() => {}); wait = {};
    });
    /* Ask the server for its time a few times. The quickest answer is the most exact. */
    const sync = async () => { for (let i = 0; i < 5; i++) { await new Promise(r => setTimeout(r, 1500)); if (!online) continue; try { const a = Date.now(); await mine.child('ts').set(firebase.database.ServerValue.TIMESTAMP); const b = Date.now(), v = Number((await mine.child('ts').get()).val()); if (v && b - a < trip) { trip = b - a; offset = v - (a + b) / 2; } } catch (e) {} } };
    sync();
    live.on('child_added', s => { if (s.key === id) return; all[s.key] = map(s.val(), unpack); tell([peer(s.key)]); });
    live.on('child_changed', s => { if (s.key === id) return; all[s.key] = map(s.val(), unpack); tell(); });
    live.on('child_removed', s => { if (s.key === id) return; delete all[s.key]; tell(); });
    return {
      // Changes are grouped and sent about 8 times a second. `quick` is for the buttons in a mini game: those go out right away.
      presence: async (patch, quick) => {
        me = { ...me };
        for (const k in patch) { if (patch[k] === null) delete me[k]; else me[k] = patch[k]; wait[k] = pack(patch[k]); }
        tell(); if (quick) { clearTimeout(timer); send(); } else if (!timer) timer = setTimeout(send, 120);
      },
      onPeers: h => { handlers.push(h); setTimeout(() => tell(list()), 0); }
    };
  }

  const snap = (id, v) => ({ id, exists: v != null, data: () => unpack(v) });
  const makeDb = () => ({
    doc: path => {
      const ref = world().child(path);
      return {
        // Never replaces a newer save with an older one, or brings back progress from before a reset (`rs`). Gives false when that would have happened.
        set: async v => (await ref.transaction(c => { const o = unpack(c); const d = o ? (v.rs || 0) - (o.rs || 0) : 1; return d < 0 || !d && o.t > v.t ? undefined : pack(v); }, undefined, false)).committed,
        get: async () => snap(ref.key, (await ref.get()).val()),
        // A short hold, so two people cannot claim one realm at the same moment.
        acquire: async ({ holder, ttlMs }) => {
          const r = await world().child('locks/' + ref.key).transaction(l => l && l.until > Date.now() + offset && l.holder !== holder ? undefined : { holder, until: Date.now() + offset + ttlMs });
          return { acquired: r.committed };
        },
        // Lets go of it early. Only the one who holds it can.
        release: holder => world().child('locks/' + ref.key).transaction(l => !l ? l : l.holder === holder ? { holder, until: 0 } : undefined).catch(() => {})
      };
    },
    collection: path => ({
      onSnapshot: (next, error) => world().child(path).on('value',
        s => next({ docs: Object.entries(s.val() || {}).map(([k, v]) => snap(k, v)), metadata: { fromCache: false } }), error)
    })
  });

  return { now: () => Date.now() + offset, ready, why, configured, code: () => code, ownerKey: () => { try { return localStorage.getItem('tr-owner') || owner; } catch (e) { return owner; } }, setCode: c => { code = clean(c); try { localStorage.setItem(KEY, code); } catch (e) {} },
    use: async what => ready() ? what === 'room' ? makeRoom() : makeDb() : null };
})();
