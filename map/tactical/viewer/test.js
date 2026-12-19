const { chromium } = require('playwright');
const path = require('path');
const SITE = '/tmp/claude-0/s/117239895164/scratchpad/sungkai_art2';
const DIST = '/tmp/claude-0/s/117239895164/scratchpad/lf/package/dist';
const PAGE = 'http://127.0.0.1:8765/index.html';
const D = require(SITE + '/data.json');
const fails = []; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fails.push(m); };

async function setup(ctx) {
  await ctx.route('https://cdnjs.cloudflare.com/**', r => {
    const f = r.request().url().split('/').pop().replace('.min.', '.');
    r.fulfill({ path: path.join(DIST, f), contentType: f.endsWith('.css') ? 'text/css' : 'application/javascript' });
  });
  await ctx.route('https://fonts.googleapis.com/**', r => r.fulfill({ body: '', contentType: 'text/css' }));
  await ctx.route('https://fonts.gstatic.com/**', r => r.abort());
}
async function scr(page, x, y) { // sheet px -> page coords
  return page.evaluate(([x, y]) => { const m = APP.map, p = m.latLngToContainerPoint([y, x]), o = m.getContainer().getBoundingClientRect(); return [o.left + p.x, o.top + p.y]; }, [x, y]);
}
async function hover(page, x, y) { const [a, b] = await scr(page, x, y); await page.mouse.move(a - 3, b - 3); await page.mouse.move(a, b); await page.waitForTimeout(150); return page.evaluate(() => { const t = document.getElementById('tip'); return t.style.display === 'block' ? t.innerText : ''; }); }
async function view(page, x, y, z) { await page.evaluate(([x, y, z]) => new Promise(res => { APP.map.once('moveend', () => setTimeout(res, 50)); APP.map.setView([y, x], z, { animate: false }); }), [x, y, z]); }
async function imgsLoaded(page) { await page.waitForFunction(() => [...document.querySelectorAll('.leaflet-chunk-pane img')].every(i => i.complete && i.naturalWidth > 0), null, { timeout: 30000 }); }

(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1300, height: 860 }, deviceScaleFactor: 2 });
  await setup(ctx);
  const page = await ctx.newPage();
  const errors = []; page.on('pageerror', e => errors.push(String(e))); page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
  const external = []; page.on('request', r => { const u = r.url(); if (!u.startsWith('http://127.0.0.1') && !u.startsWith('data:')) external.push(u); });
  await page.goto(PAGE); await page.waitForFunction(() => APP.ready, null, { timeout: 30000 });
  await page.waitForTimeout(800);
  ok(await page.evaluate(() => APP.chunksOn()) === 0, 'no chunks at overview zoom');
  const nLayers = await page.locator('#layers input[data-k]').count(); ok(nLayers >= 18, `layer toggles ${nLayers}`);
  await page.screenshot({ path: SITE + '/shot_overview.png' });

  // road hover: middle vertex of a trunk segment between MS 66 and MS 70
  const seg = D.layers.roads.find(f => f.p.route === 'trunk' && f.p.ms_from === 'MS 56');
  const rp = seg.g.coordinates[Math.floor(seg.g.coordinates.length / 2)];
  await view(page, rp[0], rp[1], 4.5); await imgsLoaded(page);
  const nCh = await page.evaluate(() => APP.chunksOn()); ok(nCh > 0, `detail chunks loaded on zoom: ${nCh}`);
  let t = await hover(page, rp[0], rp[1]); ok(/Roads/.test(t) && /aw_2/.test(t) && /conf/.test(t), 'road hover card: ' + t.split('\n')[0]);
  // area hover: a hand-check point inside a rubber polygon
  const hp = D.handcheck.points.find(p => p.in_poly && p.pred === 'jungle' && p.truth === 'jungle' && p.sample === 'random');
  await view(page, hp.xy[0], hp.xy[1], 4.5);
  t = await hover(page, hp.xy[0], hp.xy[1]); ok(/Areas/.test(t) && /area_ha/.test(t) && /hand-check/.test(t), 'area hover card: ' + t.split('\n')[0]);
  // layer toggle off removes the area card
  await page.locator('#layers input[data-g="areas"]').click(); t = await hover(page, hp.xy[0] + 5, hp.xy[1] + 5);
  ok(!/Areas/.test(t), 'areas toggle off'); await page.locator('#layers input[data-g="areas"]').click();

  // grid
  await page.locator('#gridseg button[data-m="foot"]').click(); await page.waitForFunction(() => APP.cells, null, { timeout: 15000 });
  t = await hover(page, hp.xy[0], hp.xy[1]); ok(/Grid cell/.test(t) && /foot/.test(t), 'grid cell card: ' + (t.split('\n').find(l => /Grid cell/.test(l)) || ''));
  const src1 = await page.evaluate(() => document.querySelector('.leaflet-grid-pane img')?.src);
  await page.locator('#gridseg button[data-m="los"]').click();
  const src2 = await page.evaluate(() => document.querySelector('.leaflet-grid-pane img')?.src);
  const leg = await page.locator('#glegend').innerText();
  ok(/foot\.png/.test(src1) && /los\.png/.test(src2) && /L1r/.test(leg), 'grid metric selector switches raster + legend');
  // cross-check a cell against the CSV-derived bin: cellAt for hp
  const c = await page.evaluate(([x, y]) => APP.cellAt(x, y), hp.xy); ok(c && c.cls, `cellAt -> ${c.gr} ${c.cls} foot ${c.foot}`);
  await page.locator('#gridseg button[data-m="foot"]').click();
  const sb = D.history.marks.find(m => m.id === 'slim').xy;
  await view(page, sb[0] - 2200, sb[1] - 300, 3); await page.waitForTimeout(500);
  await hover(page, sb[0] - 3200, sb[1] + 250);
  await page.screenshot({ path: SITE + '/shot_grid.png' });
  await page.locator('#gridseg button:not([data-m])').click(); await page.mouse.move(5, 5);

  // Slim River bridge zoomed in with a card
  await view(page, sb[0] + 150, sb[1] + 120, 5.5); await imgsLoaded(page); await page.waitForTimeout(300);
  t = await hover(page, sb[0], sb[1]); ok(/Slim River road bridge/.test(t) && /measured/.test(t), 'Slim bridge history card');
  await page.screenshot({ path: SITE + '/shot_slim_bridge.png' });
  // history list click flies + pins
  await page.locator('.hist[data-i="3"]').click(); await page.waitForTimeout(1200);
  t = await page.evaluate(() => document.getElementById('tip').innerText); ok(/MS 79/.test(t), 'history list click pins card');
  // hand-check toggle
  await page.locator('#hc').check(); ok(/✓/.test(await page.locator('#hcn').innerText()), 'hand-check points: ' + await page.locator('#hcn').innerText());
  const ro = await page.locator('#xy').innerText(); ok(/°N/.test(ro) && /nearest MS/.test(ro), 'readout: ' + ro);

  // mobile
  const m = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await setup(m); const mp = await m.newPage(); mp.on('pageerror', e => errors.push('mobile: ' + e));
  await mp.goto(PAGE); await mp.waitForFunction(() => APP.ready, null, { timeout: 30000 }); await mp.waitForTimeout(500);
  const lay = await mp.evaluate(() => ({ sw: document.documentElement.scrollWidth, map: document.getElementById('map').getBoundingClientRect(), aside: document.querySelector('aside').getBoundingClientRect() }));
  ok(lay.sw <= 390 && lay.map.height > 300 && lay.aside.top >= lay.map.bottom - 1 && lay.aside.width <= 390, `mobile layout map ${Math.round(lay.map.height)} px, aside at ${Math.round(lay.aside.top)}`);
  await view(mp, rp[0], rp[1], 4.5);
  const [ta, tb] = await scr(mp, rp[0], rp[1]); await mp.touchscreen.tap(ta, tb); await mp.waitForTimeout(300);
  const mt = await mp.evaluate(() => { const t = document.getElementById('tip'), r = t.getBoundingClientRect(); return { on: t.style.display === 'block', txt: t.innerText, r: [r.left, r.right] }; });
  ok(mt.on && /Roads/.test(mt.txt) && mt.r[0] >= 0 && mt.r[1] <= 390, 'tap card on mobile, on screen');
  await mp.screenshot({ path: SITE + '/shot_mobile.png' });

  ok(errors.length === 0, 'no page errors ' + JSON.stringify(errors));
  ok(external.every(u => /cdnjs\.cloudflare\.com|fonts\.(googleapis|gstatic)\.com/.test(u)), 'only cdnjs/fonts external: ' + [...new Set(external.map(u => new URL(u).host))]);
  await browser.close();
  console.log(fails.length ? `FAILED ${fails.length}` : 'ALL PASS'); process.exit(fails.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
