// node render_frames.js <size> <count>  — frames/fNNN.html -> frames/fNNN.png
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const size = +process.argv[2], n = +process.argv[3];
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: size, height: size } });
  for (let i = 0; i < n; i++) {
    const f = path.resolve(`frames/f${String(i).padStart(3, '0')}`);
    await page.goto('file://' + f + '.html');
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: f + '.png', clip: { x: 0, y: 0, width: size, height: size } });
  }
  await browser.close();
})();
