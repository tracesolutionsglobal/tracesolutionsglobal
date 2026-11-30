const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  for (const v of ['christmas','cupcakes','cakes','order','findus','cover-christmas','cover-cupcakes','cover-cakes','cover-order','cover-findus']) {
    await p.goto('file://' + __dirname + '/slides.html?v=' + v); await p.waitForLoadState('networkidle'); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: __dirname + '/' + v + '.png' }); }
  await b.close();
})();
