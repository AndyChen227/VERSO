// 原型 v2 截图：design/mockups/v2/*.png（浅色 + 深色），并自动检查单条展开的上方补偿。用法：cd tools && node shoot-mockups.js
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..'), OUT = path.join(ROOT, 'design/mockups/v2'); fs.mkdirSync(OUT, { recursive: true });
const URL = 'file://' + path.join(ROOT, 'design/prototypes/index.html');
const wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await chromium.launch(); const report = {};
  for (const mode of ['light', 'dark']) {
    const ctx = await b.newContext({ viewport: { width: 1000, height: 960 }, deviceScaleFactor: 2, colorScheme: mode, reducedMotion: 'reduce' });
    await ctx.addInitScript(() => { localStorage.clear(); localStorage.setItem('verso.clk', '"12"'); localStorage.setItem('verso.edition', '"Global"'); });
    const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    const go = async (ed, ts) => { await p.goto(URL); await p.evaluate(() => document.fonts.ready); await wait(150);
      await p.evaluate(([ed, ts]) => { VERSO.st.ed = ed; VERSO.st.ts = ts; VERSO.open.clear(); VERSO.render(); VERSO.applySize(); document.getElementById('sc').scrollTop = 0; }, [ed, ts ?? null]); await wait(150); };
    const shot = async name => { await wait(120); await p.locator('#ph').screenshot({ path: path.join(OUT, `${name}-${mode}.png`) }); };
    const scrollTo = async (id, off) => p.evaluate(([id, off]) => { const sc = document.getElementById('sc'), el = document.querySelector(`[data-id="${id}"]`); sc.scrollTop += el.getBoundingClientRect().top - sc.getBoundingClientRect().top - off; }, [id, off]);
    await go('Global'); await shot('01-home-global');
    report.firstScreen = await p.evaluate(() => { const sb = document.getElementById('sc').getBoundingClientRect().bottom - 34; return [...document.querySelectorAll('.card')].filter(c => c.getBoundingClientRect().bottom <= sb).length; });
    await p.evaluate(() => VERSO.toggleCard('gl-04')); await wait(100); await scrollTo('gl-04', 60); await shot('02-expanded');
    await p.evaluate(() => document.querySelector('[data-id="gl-04"] .eu').click()); await wait(100);
    await p.evaluate(() => { const sc = document.getElementById('sc'), e = document.querySelector('[data-id="gl-04"] .eu'); sc.scrollTop += e.getBoundingClientRect().top - sc.getBoundingClientRect().top - 160; }); await shot('03-earlier-updates');
    // single-open: gl-04 open above, tap a card below; its headline must not move
    if (mode === 'light') {
      await go('Global'); await p.evaluate(() => VERSO.toggleCard('gl-04')); await wait(100);
      const ids = await p.evaluate(() => [...document.querySelectorAll('.card')].map(c => c.dataset.id)); const below = ids[ids.indexOf('gl-04') + 1];
      await scrollTo(below, 300);
      const y0 = await p.evaluate(id => document.querySelector(`[data-id="${id}"] .hl`).getBoundingClientRect().top, below);
      await p.evaluate(id => VERSO.toggleCard(id), below); await wait(100);
      const y1 = await p.evaluate(id => document.querySelector(`[data-id="${id}"] .hl`).getBoundingClientRect().top, below);
      const last = await p.evaluate(() => VERSO.last);
      report.singleOpen = { tapped: below, headlineMovedPx: Math.round((y1 - y0) * 10) / 10, revealShiftPx: Math.round(last.shift * 10) / 10, previousWasAbove: last.above, compensationPx: last.comp, headlineMovedApartFromRevealPx: Math.round((y1 - y0 + last.shift) * 10) / 10, openCount: await p.evaluate(() => document.querySelectorAll('.card.open').length) };
    }
    await go('North America'); await scrollTo('na-08', 140); await shot('04-collapsed-header-yesterday');
    await go('Europe'); await p.evaluate(() => VERSO.toggleCard(document.querySelector('.card').dataset.id)); await p.evaluate(() => { const sc = document.getElementById('sc'); sc.scrollTop = sc.scrollHeight; }); await shot('05-quiet-day-end');
    await go('North America'); await p.evaluate(() => VERSO.openMenu()); await shot('06-edition-menu');
    await go('Global'); await p.evaluate(() => VERSO.sheet('setwrap')); await wait(300); await shot('07-settings');
    await go('North America', 9); await shot('08-text-size-ax3');
    await go('North America', 6); await shot('09-text-size-xxxl');
    report['errors_' + mode] = errs; await ctx.close();
  }
  fs.writeFileSync(path.join(OUT, 'check.json'), JSON.stringify(report, null, 1)); console.log(JSON.stringify(report)); await b.close();
})();
