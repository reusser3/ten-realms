/* Hands out the files that build.py packed. The last 16 packs stay in memory */
{
  const real = window.fetch.bind(window), kept = new Map(), TYPE = { json: 'application/json', mp3: 'audio/mpeg' };
  const pack = i => { let p = kept.get(i); kept.delete(i); p = p || real(TRY_PACKS[i]).then(r => { if (!r.ok) throw Error('pack ' + i); return r.arrayBuffer(); }); p.catch(() => kept.delete(i)); kept.set(i, p); if (kept.size > 16) kept.delete(kept.keys().next().value); return p; };
  window.fetch = async (u, o) => {
    if (typeof u == 'string' && u === location.pathname) throw Error('no updates here'); const k = typeof u == 'string' ? u.split('?')[0] : '', e = TRY_INDEX[k]; if (!e) return real(u, o);
    const b = new Uint8Array(await pack(e[0]), e[1], e[2]), s = new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip')); return new Response(s, { status: 200, headers: { 'content-type': TYPE[k.split('.').pop()] || 'application/octet-stream' } });
  };
}
