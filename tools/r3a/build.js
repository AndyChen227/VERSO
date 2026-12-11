// R3a 字体对比样张：同一版式、同一组样本，用三款 OFL 字体排出首页与 gl-04 展开态，并实测行数、首屏条数、断词情况。
// 用法：cd tools && npm i && node r3a/build.js   输出：design/r3/r3a-fonts.pdf 与 design/r3/r3a-*.png
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const hy = require('hyphen/en-us');
const ROOT = path.resolve(__dirname, '../..');
const OUT = path.join(ROOT, 'design/r3'); fs.mkdirSync(OUT, { recursive: true });
const FONTS = [
  { key: 'newsreader', name: 'Newsreader', file: 'Newsreader-opsz-wght.ttf', by: 'Production Type', smcp: false },
  { key: 'sourceserif4', name: 'Source Serif 4', file: 'SourceSerif4-opsz-wght.ttf', by: 'Adobe', smcp: true },
  { key: 'literata', name: 'Literata', file: 'Literata-opsz-wght.ttf', by: 'TypeTogether', smcp: true },
];
const T = { hl: 18.5, hlLh: 24, body: 16, bodyLh: 24, ctx: 14.5, ctxLh: 22 };   // 共同版式参数（R2 共识区间内）
const b64 = f => fs.readFileSync(f).toString('base64');
const soft = s => hy.hyphenateSync(s, { hyphenChar: '­', minWordLength: 7 });

// 原型模板 + 加了软连字符的样本数据
const tpl = fs.readFileSync(path.join(ROOT, 'design/prototypes/src/index.template.html'), 'utf8');
const data = {};
for (const f of fs.readdirSync(path.join(ROOT, 'docs/samples')).filter(f => f.endsWith('.json'))) {
  const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/samples', f)));
  for (const it of d.items) { it.facts = soft(it.facts); if (it.context) it.context = soft(it.context); for (const n of it.earlier_updates || []) n.text = soft(n.text); }
  data[d.edition] = { now: d.now, items: d.items };
}
const serif600 = b64(path.join(ROOT, 'design/prototypes/src/fonts/source-serif-4-latin-600-normal.woff2'));
const html = tpl.replace('__DATA__', JSON.stringify(data).replace(/<\//g, '<\\/')).replace('__SERIF600__', serif600).replace('<html lang="en">', '<html lang="en">');
const protoFile = '/tmp/r3a-proto.html'; fs.writeFileSync(protoFile, html);

const css = f => `@font-face{font-family:Cand;src:url(data:font/ttf;base64,${b64(path.join(ROOT, 'design/fonts', f.file))}) format("truetype");font-weight:200 900}
.phone{--serif:Cand,serif}
.hl{font-size:calc(${T.hl}px * var(--r));line-height:calc(${T.hlLh}px * var(--r));font-optical-sizing:auto}
.facts,.ctx,.note,.tl li{font-family:Cand,serif;text-align:justify;hyphens:manual;font-variant-numeric:oldstyle-nums proportional-nums;font-optical-sizing:auto}
.facts{font-size:${T.body}px;line-height:${T.bodyLh}px}
.ctx,.note,.tl li{font-size:${T.ctx}px;line-height:${T.ctxLh}px}
.lede{font-variant-caps:all-small-caps;letter-spacing:.04em;font-synthesis:small-caps}
.mast .ed{font-variation-settings:normal}`;

(async () => {
  const b = await chromium.launch(); const stats = [];
  for (const f of FONTS) {
    const c = await b.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2, locale: 'en-US', colorScheme: 'light' });
    const p = await c.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e)));
    await p.goto('file://' + protoFile);
    await p.evaluate(() => { localStorage.clear(); localStorage.setItem('verso.edition', JSON.stringify('Global')); });
    await p.reload(); await p.addStyleTag({ content: css(f) });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await p.evaluate(() => window.dispatchEvent(new Event('resize')));
    const lede = () => p.evaluate(() => { for (const el of document.querySelectorAll('.facts')) { if (el.querySelector('.lede')) continue; const m = el.innerHTML.match(/^((?:\S+\s){4})/); if (m) el.innerHTML = '<span class="lede">' + m[1].trimEnd().replace(/\u00AD|&shy;/g, '') + '</span> ' + el.innerHTML.slice(m[1].length); } });
    // 首屏完整可见条数
    const firstScreen = await p.evaluate(() => { const H = document.getElementById('sc').clientHeight; return [...document.querySelectorAll('.card')].filter(c => c.getBoundingClientRect().bottom <= H).length; });
    await p.screenshot({ path: path.join(OUT, `r3a-${f.key}-home.png`) });
    await p.click('[data-id="gl-04"] .head'); await p.waitForTimeout(900); await lede(); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(OUT, `r3a-${f.key}-gl04.png`) });
    await c.close();
    stats.push({ f, firstScreen, errs });
  }
  // 独立测量：标题在 353/301pt、18/18.5/19/20pt 下的行数；正文 353pt 两端对齐下的断词
  const H = [], P = [];
  for (const ed of Object.values(data)) for (const it of ed.items) { H.push(it.headline); P.push(it.facts); }
  const mp = await b.newPage();
  for (const s of stats) {
    await mp.setContent(`<html lang="en"><style>@font-face{font-family:Cand;src:url(data:font/ttf;base64,${b64(path.join(ROOT, 'design/fonts', s.f.file))});font-weight:200 900}
      #h{font-family:Cand;font-weight:600;text-wrap:balance}#p{font-family:Cand;font-size:${T.body}px;line-height:${T.bodyLh}px;width:353px;text-align:justify;hyphens:manual}</style><div id=h></div><p id=p></p>`);
    await mp.evaluate(() => Promise.all(["400 16px Cand", "600 18px Cand"].map(f => document.fonts.load(f))));
    s.lines = await mp.evaluate(({ H }) => { const d = document.getElementById('h'), out = {};
      for (const w of [353, 301]) for (const sz of [18, 18.5, 19, 20]) { const lh = Math.round(sz * 1.3); d.style.cssText = `font-size:${sz}px;line-height:${lh}px;width:${w}px`; const c = {}; for (const h of H) { d.textContent = h; const n = Math.round(d.offsetHeight / lh); c[n] = (c[n] || 0) + 1; } out[w + '/' + sz] = c; }
      return out; }, { H });
    s.hyph = await mp.evaluate(({ P }) => { const p = document.getElementById('p'); let lines = 0, hyphLines = 0, maxRun = 0, gaps = [];
      for (const t of P) { p.textContent = t; const tn = p.firstChild, txt = tn.data; const r = document.createRange(); const tops = [];
        for (let i = 0; i < txt.length; i++) { r.setStart(tn, i); r.setEnd(tn, i + 1); const rc = r.getClientRects()[0]; tops.push(rc ? Math.round(rc.top) : null); }
        const L = new Set(tops.filter(x => x !== null)); lines += L.size; let run = 0, prev = null;
        const ends = []; for (let i = 0; i < txt.length - 1; i++) if (tops[i] !== null && tops[i + 1] !== null && tops[i + 1] > tops[i]) ends.push(i);
        for (const i of ends) { const isH = txt[i] === '­' || (txt[i + 1] !== ' ' && txt[i] !== ' ' && txt[i] !== '-'); if (isH) { hyphLines++; run++; maxRun = Math.max(maxRun, run); } else run = 0; }
        // 词间距：每个两端对齐行的平均空格宽度 / 正常空格宽度
        const spaceW = (() => { const s = document.createElement('span'); s.style.font = getComputedStyle(p).font; s.textContent = 'a a'; document.body.appendChild(s); const w1 = s.offsetWidth; s.textContent = 'aa'; const w2 = s.offsetWidth; s.remove(); return w1 - w2; })();
        let start = 0; for (const e of ends) { const sp = []; for (let i = start; i < e; i++) if (txt[i] === ' ') { r.setStart(tn, i); r.setEnd(tn, i + 1); const rc = r.getClientRects()[0]; if (rc) sp.push(rc.width); } if (sp.length) gaps.push(sp.reduce((a, b) => a + b, 0) / sp.length / spaceW); start = e + 1; }
      }
      gaps.sort((a, b) => a - b); const q = x => gaps[Math.min(gaps.length - 1, Math.floor(x * gaps.length))];
      return { paragraphs: P.length, lines, hyphLines, pct: Math.round(hyphLines / lines * 100), maxRun, gapMedian: +q(.5).toFixed(2), gap90: +q(.9).toFixed(2), gapMax: +gaps[gaps.length - 1].toFixed(2) }; }, { P });
  }
  fs.writeFileSync(path.join(OUT, 'r3a-stats.json'), JSON.stringify(stats.map(s => ({ font: s.f.name, firstScreen: s.firstScreen, lines: s.lines, hyph: s.hyph, errors: s.errs })), null, 1));
  // 字形近观
  const spec = async f => { await mp.setContent(`<html lang="en"><style>@font-face{font-family:Cand;src:url(data:font/ttf;base64,${b64(path.join(ROOT, 'design/fonts', f.file))});font-weight:200 900}
    body{margin:0;background:#F5F1E8;color:#26251F;padding:18px 20px;width:760px;font-family:Cand}
    .a{font-weight:600;font-size:44px;line-height:52px;letter-spacing:-.005em}
    .b{font-size:20px;line-height:30px;margin-top:14px;font-variant-numeric:oldstyle-nums}
    .b span{font-variant-caps:all-small-caps;letter-spacing:.04em;font-synthesis:small-caps}
    .c{font-weight:600;font-size:34px;margin-top:10px}</style>
    <div class=a>Japan raises quake death toll to 14 as bullet trains resume</div>
    <div class=b><span>After a magnitude</span> 7.1 earthquake hit northeastern Japan, about 9,000 people remain in evacuation centers and 31,000 homes are without water.</div>
    <div class=c>VERSO · North America</div>`); await mp.evaluate(() => document.fonts.ready); await mp.screenshot({ path: path.join(OUT, `r3a-${f.key}-glyphs.png`), fullPage: true }); };
  await mp.setViewportSize({ width: 800, height: 120 });
  for (const f of FONTS) await spec(f);
  await mp.setViewportSize({ width: 1150, height: 120 });
  { const f = FONTS[1], it = data['Global'].items.find(i => i.id === 'gl-04'); const plain = it.facts.replace(/\u00AD/g, '');
    await mp.setContent(`<html lang="en"><style>@font-face{font-family:Cand;src:url(data:font/ttf;base64,${b64(path.join(ROOT, 'design/fonts', f.file))});font-weight:200 900}
      body{margin:0;background:#F5F1E8;color:#26251F;padding:16px;display:flex;gap:24px;font-family:Inter,sans-serif}
      .c{width:353px}.c h4{font:600 13px/18px Inter,sans-serif;color:#6F695E;margin:0 0 8px}
      p{font-family:Cand;font-size:${T.body}px;line-height:${T.bodyLh}px;margin:0;font-variant-numeric:oldstyle-nums proportional-nums;hyphens:manual}</style>
      <div class=c><h4>A · Left aligned, no hyphenation (prototype v1)</h4><p>${plain}</p></div>
      <div class=c><h4>B · Left aligned + hyphenation</h4><p>${it.facts}</p></div>
      <div class=c><h4>C · Justified + hyphenation</h4><p style="text-align:justify">${it.facts}</p></div>`);
    await mp.evaluate(() => document.fonts.ready); await mp.screenshot({ path: path.join(OUT, 'r3a-justify-compare.png'), fullPage: true }); }
  await b.close();
  console.log(JSON.stringify(stats.map(s => [s.f.name, s.firstScreen, s.hyph, s.errs.length])));
})();
