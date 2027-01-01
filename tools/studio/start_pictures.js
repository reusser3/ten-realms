/* Makes the ten pictures of the start page (assets/start) from the live scene in js/front.js. They stand in until that scene is ready, and are the ten small buttons.
     node tools/studio/start_pictures.js <port of a server for this folder> <out folder> [realms, like 0,1,2]     needs Playwright */
const { chromium } = require('playwright'), fs = require('fs'), [, , port, out, which] = process.argv, NAMES = ['mushroom', 'greek', 'china', 'jungle', 'desert', 'viking', 'pirate', 'volcano', 'sky', 'sea'];
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] }), p = await b.newPage({ viewport: { width: 1100, height: 620 }, deviceScaleFactor: 2 }); p.on('pageerror', e => console.log('error', e.message));
  await p.route(/firebaseio\.com/, q => q.abort()); await p.route(/config\.js/, r => r.fulfill({ contentType: 'text/javascript', body: 'const CONFIG={databaseURL:""};' })); await p.goto('http://localhost:' + port + '/'); await p.waitForFunction(() => typeof Front != 'undefined' && typeof offline != 'undefined' && offline && !document.getElementById('load'), 0, { timeout: 60000 });
  await p.evaluate(() => { document.getElementById('spic').style.cssText = 'width:500px;height:500px'; Day.clock = 600000; Day.k = 0; });
  for (const r of which ? which.split(',').map(Number) : NAMES.keys()) { await p.evaluate(r => { dpr = 1; size(); choose(r); }, r); await p.waitForTimeout(1500); await p.waitForFunction(() => Front.ready && Front.sharp, 0, { timeout: 120000 }); await p.waitForTimeout(6000); await p.evaluate(() => { dpr = 2; size(); }); await p.waitForTimeout(5000); const u = await p.evaluate(() => document.getElementById('slive').toDataURL('image/jpeg', .86)); fs.writeFileSync(out + '/' + NAMES[r] + '.jpg', Buffer.from(u.split(',')[1], 'base64')); console.log(NAMES[r]); }
  await b.close();
})();
