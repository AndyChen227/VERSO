// C 方向展开标记变体：mk0（现行 1.5pt 竖线）… mk4。输出 design/r3/r3b2-mk*-*.png
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const OUT = path.resolve(__dirname, '../../design/r3');
(async () => { const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 })).newPage();
  await p.goto('file:///tmp/r3b2.html'); await p.evaluate(() => document.fonts.load('600 18px SS4'));
  for (const mk of [0, 1, 2, 3, 4]) for (const dark of [false, true]) {
    await p.evaluate(o => render(o), { ed: 'Global', open: 'gl-04', dir: 'C', v2: true, h12: true, dark, mk });
    await p.evaluate(() => { const el = document.querySelector('[data-id="gl-04"]'); window.scrollTo(0, el.getBoundingClientRect().top + scrollY - 120); });
    await p.waitForTimeout(60); await p.screenshot({ path: path.join(OUT, `r3b2-mk${mk}-${dark ? 'dark' : 'light'}.png`) }); }
  await b.close(); })();
