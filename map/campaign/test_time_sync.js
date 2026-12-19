// Playwright check: the header (coverage readout), the slider clock and the drawn units agree in time.
// Steps 3 h at a time and asserts, at each step:
//   1. the header time equals the slider time, and each step advances exactly 3 h;
//   2. the header unit counts (all classes, both sides) equal the unit symbols drawn (at zoom >= 8 nothing is rank-filtered);
//   3. the force table names the latest 18:00 at or before the slider time.
// usage: node map/campaign/test_time_sync.js [root=map/campaign/dist] [start=1942-01-07T00:00] [steps=10]
//   LEAFLET_DIR=<dir with leaflet.js / leaflet.css> serves Leaflet locally when cdnjs is not reachable.
const {chromium} = require('playwright'); const path = require('path'); const fs = require('fs');
const root = path.resolve(process.argv[2] || path.join(__dirname, 'dist'));
const start = process.argv[3] || '1942-01-07T00:00', steps = +(process.argv[4] || 10);
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1200, height: 800}});
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.route('**/*', r => {
    const u = new URL(r.request().url());
    if (u.hostname === 'cdnjs.cloudflare.com' && process.env.LEAFLET_DIR) {
      const m = u.pathname.match(/libs\/leaflet\/[\d.]+\/(.*)$/);
      return m ? r.fulfill({path: path.join(process.env.LEAFLET_DIR, m[1].replace('.min', ''))}) : r.abort();
    }
    if (u.hostname === 'local') {
      let f = path.join(root, decodeURIComponent(u.pathname));
      if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
      return fs.existsSync(f) ? r.fulfill({path: f}) : r.fulfill({status: 404, body: 'nf'});
    }
    return u.hostname === 'cdnjs.cloudflare.com' ? r.continue() : r.abort();
  });
  await p.goto(`http://local/index.html?t=${start}&view=3.0,102.0,8&key=closed`);
  await p.waitForSelector('body[data-ready="1"]', {timeout: 60000});
  await p.selectOption('#stepH', '3');
  const read = () => p.evaluate(() => {
    const n = s => (document.getElementById(s).textContent.match(/\d+/g) || []).map(Number).reduce((a, b) => a + b, 0);
    return {when: document.getElementById('when').textContent, cov: document.getElementById('covwhen').textContent,
      placed: ['covC', 'covJ', 'covIEJ', 'covIEC', 'covSJ'].map(n).reduce((a, b) => a + b, 0), drawn: document.querySelectorAll('.leaflet-units-pane .leaflet-marker-icon').length,
      fday: document.getElementById('fday').textContent};
  });
  let prev = null, fail = 0;
  const MON = {Jan: 0, Feb: 1, Dec: 11};
  const ms = s => { const m = s.match(/(\d+) (\w{3}) (\d\d):(\d\d)/); const y = m[2] === 'Dec' ? 1941 : 1942; return Date.UTC(y, MON[m[2]], +m[1], +m[3], +m[4]); };
  for (let i = 0; i <= steps; i++) {
    if (i) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(250); }
    const r = await read(), t = ms(r.when);
    const sd = new Date(new Date(t).getUTCHours() >= 18 ? t : t - 864e5);
    const want18 = `${sd.getUTCDate()} ${['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][sd.getUTCMonth()]}`;
    const ok = [r.when === r.cov, prev == null || t - prev === 3 * 3600e3, r.placed === r.drawn, !r.fday || r.fday.includes(want18)];
    console.log(`${ok.every(Boolean) ? 'ok  ' : 'FAIL'} slider "${r.when}" header "${r.cov}" placed ${r.placed} drawn ${r.drawn} force "${r.fday}"`);
    if (!ok.every(Boolean)) fail++;
    prev = t;
  }
  if (errs.length) { console.log('page errors:', errs); fail++; }
  await b.close();
  console.log(fail ? `${fail} FAILED` : 'all steps agree'); process.exit(fail ? 1 : 0);
})();
