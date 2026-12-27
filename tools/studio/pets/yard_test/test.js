/* Tests the sixty training games of the ideas page.
     node test.js                    a computer player must get three stars in every game, and somebody who does nothing must not get two
     node test.js all 390x560        the same at the size of a phone
     node test.js bell,golf          only these games
     node test.js pictures           makes the small pictures of the list, every game in another realm (page/data/tg-<id>.webp)
   Run ../pack_shop.py first. Needs playwright. */
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'), ROOT = path.resolve(__dirname, '..'), THREE = path.resolve(ROOT, '../../../vendor/three.min.js');
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' }, what = process.argv[2] || 'all', pics = what == 'pictures', [w, h] = (pics ? '480x300' : process.argv[3] || '960x540').split('x').map(Number);
(async () => {
  const srv = http.createServer((q, a) => { const u = q.url.split('?')[0], f = u == '/three.js' ? THREE : path.join(ROOT, u); if (f != THREE && !f.startsWith(ROOT + path.sep) || !fs.existsSync(f)) { a.writeHead(404); return a.end(); } a.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(a); }); await new Promise(ok => srv.listen(0, ok));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: w, height: h } }); p.on('pageerror', e => console.log('ERROR', e.message)); await p.goto(`http://localhost:${srv.address().port}/yard_test/page.html`);
  const use = r => p.evaluate(r => Yard.use(r, u => fetch('/page/' + u).then(q => q.json())), r); await p.evaluate(([w, h, k]) => { Yard.keep = k; Yard.quiet = true; Yard.open(document.getElementById('c')); Yard.size(w, h, 1); }, [w, h, pics]); const all = await p.evaluate(() => Yard.LIST.map(g => g.id));
  if (pics) for (let r = 0; r < 10; r++) { await use(r); for (const [i, id] of all.entries()) if (i * 3 % 10 == r) fs.writeFileSync(path.join(ROOT, 'page/data/tg-' + id + '.webp'), Buffer.from((await p.evaluate(id => Bots.picture(id), id)).split(',')[1], 'base64')); }
  else { await use(2); let bad = 0; const ids = what == 'all' ? all : what.split(','); for (const id of ids) { const [a, i] = await p.evaluate(id => [Bots.run(id, true), Bots.run(id, false)], id), ok = !a.err && !i.err && a.over && a.r >= .88 && i.r < .65; bad += !ok; if (!ok || what != 'all') console.log(ok ? 'ok ' : 'BAD', id, a.err || `points ${a.r}, ${a.t} s`, 'doing nothing:', i.err || i.r); } console.log(ids.length - bad + ' of ' + ids.length + ' fine'); process.exitCode = +!!bad; }
  await b.close(); srv.close();
})();
