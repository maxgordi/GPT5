// node render.js cover.html cover.png [size]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, dst, size = '3000'] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 3000, height: 3000 } });
  await page.goto('file://' + path.resolve(src));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(500);
  await page.screenshot({ path: dst, clip: { x: 0, y: 0, width: 3000, height: 3000 } });
  await browser.close();
})();
