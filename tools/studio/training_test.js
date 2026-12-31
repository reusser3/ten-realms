/* Tests the sixty training games (js/yard) in the real game, in a realm that is only on this computer.
     node tools/studio/training_test.js                    a computer player must get three stars in every game, and somebody who does nothing must not get two
     node tools/studio/training_test.js all 390x700        the same at the size of a phone
     node tools/studio/training_test.js bell,golf          only these games
     node tools/studio/training_test.js pictures           makes the pictures for the menu, every game in another realm (assets/training)
   Needs playwright. */
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'), ROOT = path.resolve(__dirname, '../..');
const TYPE = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png' };
/* Opens the game without the shared world, as a new player of realm r with a training yard of level l, standing in it */
async function open(r = 2, l = 3, w = 960, h = 540, o = {}) {
  const srv = http.createServer((q, a) => { const u = decodeURIComponent(q.url.split('?')[0]), f = path.join(ROOT, u == '/' ? 'index.html' : u); if (!f.startsWith(ROOT + path.sep) || !fs.existsSync(f)) { a.writeHead(404); return a.end(); } a.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); a.end(u == '/js/config.js' ? 'const CONFIG={databaseURL:""};' : fs.readFileSync(f)); }); await new Promise(ok => srv.listen(0, ok));
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), c = await b.newContext({ viewport: { width: w, height: h }, ...o }), p = await c.newPage(), errors = []; p.on('pageerror', e => { errors.push(e.message); console.log('ERROR', e.message); }); await p.goto(`http://localhost:${srv.address().port}/`);
  const enterYard = async (r, l) => { await p.waitForFunction(() => (loaded || offline) && !$('start').hidden, 0, { timeout: 25000 }); await p.evaluate(r => { choose(r); $('nm').value = 'Test'; drawRealms(); $('enter').click(); }, r); await p.waitForFunction(() => my && view == 'panel', 0, { timeout: 25000 }); await p.evaluate(() => [...document.querySelectorAll('#panel .foot button')].find(b => b.textContent == 'Start playing').click()); await p.waitForFunction(() => view == 'play', 0, { timeout: 25000 }); await p.evaluate(l => { my.plots = { 0: { t: 'hall', l: 3 }, 1: { t: 'yard', l } }; jump(roomX(me, 1), .9); }, l); await p.waitForFunction(() => roomNow && Armory.inYard(), 0, { timeout: 25000 }); };
  await enterYard(r, l); return { p, errors, close: async () => { await b.close(); srv.close(); } };
}
module.exports = { open };
if (require.main === module) (async () => {
  const what = process.argv[2] || 'all', pics = what == 'pictures', [w, h] = (pics ? '480x300' : process.argv[3] || '960x540').split('x').map(Number);
  /* The test plays by itself: the game's own loop stands still meanwhile */
  const g = await open(2, 3, w, h), { p } = g; await p.addScriptTag({ path: path.join(__dirname, 'training_bots.js') }); await p.evaluate(() => { window.requestAnimationFrame = () => 0; });
  const use = (r, far) => p.evaluate(async ([r, far]) => { Yard.stop(); await Yard.use(r, 3, r, Folk.pack(Folk.clean({ ...my.look, o: 'starter' })), Arms.first(r, far)); Yard.size(innerWidth, innerHeight); Arms.stage = Yard.scene(); await new Promise(ok => setTimeout(ok, 1500)); }, [r, far]); const all = await p.evaluate(() => Yard.LIST.map(g => [g.id, g.side == 'F'])); let bad = 0;
  if (pics) { const dir = path.join(ROOT, 'assets/training'); fs.mkdirSync(dir, { recursive: true }); for (let r = 0; r < 10; r++) for (const far of [false, true]) { const L = all.filter(([, f], i) => f == far && i * 3 % 10 == r); if (!L.length) continue; await use(r, far); for (const [id] of L) fs.writeFileSync(path.join(dir, id + '.webp'), Buffer.from((await p.evaluate(id => Bots.picture(id), id)).split(',')[1], 'base64')); } }
  else { await p.evaluate(() => { Yard.quiet = true; }); await use(2, false); const ids = what == 'all' ? all.map(q => q[0]) : what.split(','); for (const id of ids) { const [a, i] = await p.evaluate(id => [Bots.run(id, true), Bots.run(id, false)], id), ok = !a.err && !i.err && a.over && a.r >= .88 && i.r < .65; bad += !ok; if (!ok || what != 'all') console.log(ok ? 'ok ' : 'BAD', id, a.err || `points ${a.r}, ${a.t} s`, 'doing nothing:', i.err || i.r); } console.log(ids.length - bad + ' of ' + ids.length + ' fine'); }
  bad += g.errors.length; await g.close(); process.exitCode = +!!bad;
})();
