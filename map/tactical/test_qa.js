// Playwright smoke test of map/tactical/sungkai/qa.html. cdnjs is routed to a local `npm pack leaflet@1.9.4`.
// Usage: LEAFLET_DIR=/path/to/package/dist node map/tactical/test_qa.js [screenshot.png]
//   (get it with: npm pack leaflet@1.9.4 && tar xzf leaflet-1.9.4.tgz -> package/dist)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const dist = process.env.LEAFLET_DIR;
  if (!dist) throw new Error('set LEAFLET_DIR to the dist/ folder of the packed leaflet@1.9.4');
  const page_ = path.resolve(__dirname, 'sungkai/qa.html');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.route('https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/**', route => {
    const f = route.request().url().split('/').pop().replace('.min.', '.');
    route.fulfill({ path: path.join(dist, f), contentType: f.endsWith('.css') ? 'text/css' : 'application/javascript' });
  });
  await page.goto('file://' + page_);
  await page.waitForFunction(() => window.QA_READY > 0, null, { timeout: 30000 });
  const n = await page.evaluate(() => window.QA_READY);
  const toggles = await page.locator('.leaflet-control-layers-overlays input').count();
  const paths = await page.locator('path.leaflet-interactive').count();
  // toggle a layer off and on
  await page.locator('.leaflet-control-layers-overlays label', { hasText: 'roads' }).click();
  const after = await page.locator('path.leaflet-interactive').count();
  if (process.argv[2]) await page.screenshot({ path: process.argv[2] });
  await browser.close();
  const ok = n >= 8 && toggles === n && paths > 500 && after < paths && errors.length === 0;
  console.log(JSON.stringify({ layers: n, toggles, paths, after_roads_off: after, errors, ok }));
  process.exit(ok ? 0 : 1);
})();
