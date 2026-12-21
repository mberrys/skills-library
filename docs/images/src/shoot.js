// Screenshot each HTML source at 2x. Called by build.py.
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: 2 });
    await page.goto(j.html, { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    const fams = await page.evaluate(() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family));
    console.log(j.png.split('/').pop(), 'fonts:', [...new Set(fams)].join(', '));
    await page.screenshot({ path: j.png, clip: { x: 0, y: 0, width: j.w, height: j.h } });
    await page.close();
  }
  await browser.close();
})();
