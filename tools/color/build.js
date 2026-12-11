// 配色样张：用方向 C（展开标记 ①）渲染 tools/color/palettes.json 中每套配色。输出 design/color/*.png 与 contrast.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const hy = require('hyphen/en-us');
const ROOT = path.resolve(__dirname, '../..'), OUT = path.join(ROOT, 'design/color'); fs.mkdirSync(OUT, { recursive: true });
const P = JSON.parse(fs.readFileSync(path.join(__dirname, 'palettes.json')));
const data = {}; for (const f of fs.readdirSync(path.join(ROOT, 'docs/samples')).filter(f => f.endsWith('.json'))) { const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/samples', f)));
  const s = t => hy.hyphenateSync(t, { hyphenChar: '­', minWordLength: 5 }); for (const it of d.items) { it.facts = s(it.facts); if (it.context) it.context = s(it.context); if (it.correction_note) it.correction_note = s(it.correction_note); for (const n of it.earlier_updates || []) n.text = s(n.text); } data[d.edition] = { now: d.now, items: d.items }; }
const font = fs.readFileSync(path.join(ROOT, 'design/fonts/SourceSerif4-opsz-wght.ttf')).toString('base64');
fs.writeFileSync('/tmp/color.html', fs.readFileSync(path.join(ROOT, 'design/r3/src/r3b.template.html'), 'utf8').replace('__FONT__', font).replace('__DATA__', JSON.stringify(data)));
const L = h => { const c = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(x => x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; };
const cr = (a, b) => { const [x, y] = [L(a), L(b)].sort((m, n) => m - n); return +((y + .05) / (x + .05)).toFixed(2); };
const SHOTS = [['home', { ed: 'Global' }, null], ['gl04', { ed: 'Global', open: 'gl-04' }, 'gl-04'], ['labels', { ed: 'North America' }, 'na-08']];
(async () => { const b = await chromium.launch(); const p = await (await b.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 })).newPage();
  await p.goto('file:///tmp/color.html'); await p.evaluate(() => Promise.all(['600 18px SS4', '400 16px SS4'].map(f => document.fonts.load(f))));
  const contrast = {};
  for (const [k, pal] of Object.entries(P)) { contrast[k] = {};
    for (const mode of ['light', 'dark']) { const c = pal[mode]; contrast[k][mode] = Object.fromEntries(['p', 's', 't', 'line', 'acc'].map(x => [x, cr(c[x], c.bg)]));
      for (const [name, opt, t] of SHOTS) { await p.evaluate(o => render(o), { ...opt, dir: 'C', v2: true, mk: 1, h12: true, dark: mode === 'dark', pal: { ...c, brand: !!pal.brand } });
        await p.evaluate(t => { window.scrollTo(0, 0); if (t) { const el = document.querySelector(`[data-id="${t}"]`); window.scrollTo(0, el.getBoundingClientRect().top + scrollY - (t === 'gl-04' ? 120 : 70)); } }, t);
        await p.waitForTimeout(50); await p.screenshot({ path: path.join(OUT, `${k}-${name}-${mode}.png`) }); } } }
  fs.writeFileSync(path.join(OUT, 'contrast.json'), JSON.stringify(contrast, null, 1)); await b.close(); console.log('ok'); })();
