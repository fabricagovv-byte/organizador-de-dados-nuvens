const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 3 });
  await p.goto('file://' + __dirname + '/timbrado.html', { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: __dirname + '/Timbrado-DigitalGov.pdf', format: 'A4', printBackground: true });
  const pgs = await p.$$('.pg');
  await pgs[0].screenshot({ path: __dirname + '/Timbrado-DigitalGov.png' });
  await pgs[1].screenshot({ path: __dirname + '/Timbrado-exemplo.png' });
  const h = await p.$$('.hd');
  await h[0].screenshot({ path: __dirname + '/hd.png' });
  await p.evaluate(() => document.querySelectorAll('.ft p').forEach(e => (e.style.display = 'none')));
  const f = await p.$$('.ft');
  await f[0].screenshot({ path: __dirname + '/ftbar.png' });
  await b.close();
})();
