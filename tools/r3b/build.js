// R3b 方向样张：Source Serif 4，方向 A（单栏）与方向 B（左时间栏）。输出 design/r3/r3b-*.png 与 r3b-stats.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const hy = require('hyphen/en-us');
const ROOT = path.resolve(__dirname, '../..'), OUT = path.join(ROOT, 'design/r3');
const data = {};
for (const f of fs.readdirSync(path.join(ROOT, 'docs/samples')).filter(f => f.endsWith('.json'))) {
  const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/samples', f)));
  for (const it of d.items) { const s = t => hy.hyphenateSync(t, { hyphenChar: '­', minWordLength: 7 }); it.facts = s(it.facts); if (it.context) it.context = s(it.context); if (it.correction_note) it.correction_note = s(it.correction_note); for (const n of it.earlier_updates || []) n.text = s(n.text); }
  data[d.edition] = { now: d.now, items: d.items };
}
const font = fs.readFileSync(path.join(ROOT, 'design/fonts/SourceSerif4-opsz-wght.ttf')).toString('base64');
const html = fs.readFileSync(path.join(ROOT, 'design/r3/src/r3b.template.html'), 'utf8').replace('__FONT__', font).replace('__DATA__', JSON.stringify(data));
const file = '/tmp/r3b.html'; fs.writeFileSync(file, html);
const SHOTS = [
  ['home', { ed: 'Global' }, null],
  ['gl04', { ed: 'Global', open: 'gl-04' }, 'gl-04'],
  ['labels', { ed: 'North America' }, 'na-08'],
  ['quiet', { ed: 'Europe', open: 'eu-01' }, 'end'],
];
(async () => {
  const b = await chromium.launch(); const stats = {}; const errs = [];
  const c = await b.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 });
  const p = await c.newPage(); p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + file); await p.evaluate(() => document.fonts.ready);
  for (const dir of ['A', 'B']) for (const dark of [false, true]) for (const [name, opt, scrollTo] of SHOTS) {
    await p.evaluate(o => render(o), { ...opt, dir, dark, h12: true });
    await p.evaluate(t => { window.scrollTo(0, 0); if (t === 'end') window.scrollTo(0, document.body.scrollHeight); else if (t) { const el = document.querySelector(`[data-id="${t}"]`); window.scrollTo(0, el.getBoundingClientRect().top + scrollY - 70); } }, scrollTo);
    await p.waitForTimeout(80);
    await p.screenshot({ path: path.join(OUT, `r3b-${dir}-${name}-${dark ? 'dark' : 'light'}.png`) });
    if (!dark && name === 'home') stats[dir] = await p.evaluate(() => {
      const fs = [...document.querySelectorAll('.item')].filter(e => e.getBoundingClientRect().bottom <= innerHeight).length;
      const hls = [...document.querySelectorAll('.hl')]; const w = hls[0].clientWidth; return { firstScreen: fs, headlineWidth: w };
    });
  }
  // 标题行数：两种栏宽 × 18 / 18.5 / 19pt；样本全部 46 条
  const H = []; for (const e of Object.values(data)) for (const it of e.items) H.push(it.headline);
  for (const dir of ['A', 'B']) {
    await p.evaluate(o => render(o), { ed: 'Global', dir, dark: false, h12: true });
    stats[dir].lines = await p.evaluate(H => { const hl = document.querySelector('.hl'), out = {};
      for (const sz of [18, 18.5, 19]) { const lh = Math.round(sz * 1.3); hl.style.fontSize = sz + 'px'; hl.style.lineHeight = lh + 'px'; const c = {}; const orig = hl.textContent; for (const h of H) { hl.textContent = h; const n = Math.round(hl.offsetHeight / lh); c[n] = (c[n] || 0) + 1; } hl.textContent = orig; out[sz] = c; }
      return out; }, H);
    // 12 小时制最宽时间是否放得进左栏
    stats[dir].railFits = await p.evaluate(() => { const r = document.querySelector('.rail'); if (getComputedStyle(r).display === 'none') return null; const o = r.textContent; r.textContent = '12:30 PM'; const ok = r.scrollWidth <= r.clientWidth; const w = r.scrollWidth; r.textContent = o; return { width: w, rail: r.clientWidth, ok }; });
  }
  fs.writeFileSync(path.join(OUT, 'r3b-stats.json'), JSON.stringify(stats, null, 1));
  console.log(JSON.stringify(stats), errs);
  await b.close();
})();
