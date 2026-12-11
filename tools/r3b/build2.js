// R3b 第二轮：A′（单栏修订版）与 C（居中报头 + 展开态专栏框）。输出 design/r3/r3b2-*.png 与 r3b2-stats.json
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'); const hy = require('hyphen/en-us');
const ROOT = path.resolve(__dirname, '../..'), OUT = path.join(ROOT, 'design/r3');
const raw = {};
for (const f of fs.readdirSync(path.join(ROOT, 'docs/samples')).filter(f => f.endsWith('.json'))) { const d = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/samples', f))); raw[d.edition] = d; }
const hyph = min => { const data = {}; for (const [ed, d0] of Object.entries(raw)) { const d = JSON.parse(JSON.stringify(d0)); const s = t => hy.hyphenateSync(t, { hyphenChar: '­', minWordLength: min });
  for (const it of d.items) { it.facts = s(it.facts); if (it.context) it.context = s(it.context); if (it.correction_note) it.correction_note = s(it.correction_note); for (const n of it.earlier_updates || []) n.text = s(n.text); }
  data[ed] = { now: d.now, items: d.items }; } return data; };
const MIN = 5, data = hyph(MIN);
const font = fs.readFileSync(path.join(ROOT, 'design/fonts/SourceSerif4-opsz-wght.ttf')).toString('base64');
const html = fs.readFileSync(path.join(ROOT, 'design/r3/src/r3b.template.html'), 'utf8').replace('__FONT__', font).replace('__DATA__', JSON.stringify(data));
const file = '/tmp/r3b2.html'; fs.writeFileSync(file, html);
const SHOTS = [
  ['home', { ed: 'Global' }, null], ['gl04', { ed: 'Global', open: 'gl-04' }, 'gl-04'],
  ['nahome', { ed: 'North America' }, null], ['labels', { ed: 'North America' }, 'na-08'],
  ['quiet', { ed: 'Europe', open: 'eu-01' }, 'end'], ['mini', { ed: 'North America', mini: true }, 'mini'],
];
(async () => {
  const b = await chromium.launch(); const stats = { hyphenMinWordLength: MIN }; const errs = [];
  const c = await b.newContext({ viewport: { width: 393, height: 852 }, deviceScaleFactor: 2 });
  const p = await c.newPage(); p.on('pageerror', e => errs.push(String(e)));
  await p.goto('file://' + file); await p.evaluate(() => document.fonts.ready);
  const go = async (o, t) => { await p.evaluate(o => render(o), o); await p.evaluate(t => { window.scrollTo(0, 0);
      if (t === 'mini') { [...document.querySelectorAll('.item')].slice(0, 3).forEach(e => e.remove()); document.querySelector('.item').classList.add('first'); }
      else if (t === 'end') window.scrollTo(0, document.body.scrollHeight); else if (t) { const el = document.querySelector(`[data-id="${t}"]`); window.scrollTo(0, el.getBoundingClientRect().top + scrollY - 70); } }, t);
    await p.waitForTimeout(60); };
  for (const dir of ['A', 'C']) for (const dark of [false, true]) for (const [name, opt, t] of SHOTS) {
    await go({ ...opt, dir, dark, v2: true, h12: true }, t);
    await p.screenshot({ path: path.join(OUT, `r3b2-${dir}-${name}-${dark ? 'dark' : 'light'}.png`) });
    if (!dark && name === 'home') stats[dir] = await p.evaluate(() => ({ firstScreen: [...document.querySelectorAll('.item')].filter(e => e.getBoundingClientRect().bottom <= innerHeight).length,
      mastHeight: Math.round(document.querySelector('.rule2').getBoundingClientRect().bottom) }));
  }
  // 报头压力测试：North America，版别行与日期随动态字体放大
  const TS = [1, 1.18, 1.35, 1.65, 2];
  for (const dir of ['A', 'C']) { stats[dir].mast = [];
    for (const ts of TS) { await go({ ed: 'North America', dir, v2: true, h12: true, ts }, null);
      stats[dir].mast.push(await p.evaluate(ts => { const ed = document.getElementById('ed').getBoundingClientRect(), dt = document.getElementById('date').getBoundingClientRect(), er = document.getElementById('erow');
        const overlap = !(ed.right <= dt.left || dt.right <= ed.left || ed.bottom <= dt.top || dt.bottom <= ed.top);
        return { ts, dateOwnLine: dt.top >= ed.bottom - 1, edLines: Math.round(ed.height / parseFloat(getComputedStyle(document.getElementById('ed')).lineHeight)), overlap, overflow: er.scrollWidth > er.clientWidth, mastHeight: Math.round(document.querySelector('.rule2').getBoundingClientRect().bottom) }; }, ts));
      await p.screenshot({ path: path.join(OUT, `r3b2-mast-${dir}-${String(ts).replace('.', '')}.png`), clip: { x: 0, y: 0, width: 393, height: 200 } });
    } }
  // 两端对齐词距：旧（断词最短 7 字母、导语 4 词）vs 新（最短 5 字母、导语规则）
  const mp = await b.newPage();
  await mp.setContent(`<html lang="en"><style>@font-face{font-family:SS4;src:url(data:font/ttf;base64,${font});font-weight:200 900}
    p{font-family:SS4;text-align:justify;hyphens:manual;font-variant-numeric:oldstyle-nums proportional-nums;margin:0}.lede{font-variant-caps:all-small-caps;letter-spacing:.05em}</style><p id=p></p>`);
  await mp.evaluate(() => Promise.all(["400 16px SS4", "400 14.5px SS4"].map(f => document.fonts.load(f))));
  const ledeN = w => { let n = 0; for (const x of w) { if (n >= 3) break; if (/\d/.test(x) && n > 0) break; n++; if (/[,;:.]$/.test(x)) break; } return n; };
  const measure = (paras, css) => mp.evaluate(({ paras, css }) => { const p = document.getElementById('p'); p.style.cssText = css; const gaps = []; let lines = 0, hyphLines = 0, hl = 0;
      const sp0 = (() => { const s = document.createElement('span'); s.style.font = getComputedStyle(p).font; s.textContent = 'a a'; document.body.appendChild(s); const w1 = s.offsetWidth; s.textContent = 'aa'; const w2 = s.offsetWidth; s.remove(); return w1 - w2; })();
      for (const h of paras) { p.innerHTML = h; hl += Math.round(p.offsetHeight / parseFloat(getComputedStyle(p).lineHeight)); const chars = []; const tw = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); let tn; const r = document.createRange();
        while ((tn = tw.nextNode())) { const inLede = !!tn.parentElement.closest('.lede'); for (let i = 0; i < tn.data.length; i++) { r.setStart(tn, i); r.setEnd(tn, i + 1); const rc = r.getClientRects()[0]; chars.push({ c: tn.data[i], top: rc ? Math.round(rc.top) : null, w: rc ? rc.width : 0, lede: inLede }); } }
        const L = []; let cur = null, ct = -99; for (const ch of chars) { if (ch.top === null || ch.w === 0) continue; if (Math.abs(ch.top - ct) > 8) { cur = []; L.push(cur); ct = ch.top; } cur.push(ch); } lines += L.length;
        L.slice(0, -1).forEach(line => { const last = line[line.length - 1]; if (last.c === '­') hyphLines++;
          const sp = line.filter(ch => ch.c === ' ' && !ch.lede && ch.w > 0); if (sp.length) gaps.push(sp.reduce((a, b) => a + b.w, 0) / sp.length / sp0); }); }
      gaps.sort((a, b) => a - b); const q = x => +gaps[Math.min(gaps.length - 1, Math.floor(x * gaps.length))].toFixed(2);
      return { lines, gapMedian: q(.5), gap90: q(.9), gapMax: q(1), looseLines: gaps.filter(g => g >= 2).length }; }, { paras, css });
  const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const facts = (d, rule) => Object.values(d).flatMap(e => e.items).map(it => { const w = it.facts.split(' '), n = rule ? ledeN(w) : 4; return `<span class=lede>${esc(w.slice(0, n).join(' ').replace(/­/g, ''))}</span> ${esc(w.slice(n).join(' '))}`; });
  const nodes = d => Object.values(d).flatMap(e => e.items).flatMap(it => (it.earlier_updates || []).map(n => esc(n.text)));
  const old = hyph(7), BODY = 'width:353px;font-size:16px;line-height:24px', NODE = 'font-size:14.5px;line-height:22px';
  stats.justify = {
    facts_old: await measure(facts(old, false), BODY), facts_hyph5: await measure(facts(data, false), BODY), facts_new: await measure(facts(data, true), BODY),
    nodes_353: await measure(nodes(data), NODE + ';width:353px'), nodes_277: await measure(nodes(data), NODE + ';width:277px'),
  };
  stats.ledeWords = Object.values(raw).flatMap(e => e.items).map(it => ledeN(it.facts.split(' '))).reduce((a, n) => (a[n] = (a[n] || 0) + 1, a), {});
  fs.writeFileSync(path.join(OUT, 'r3b2-stats.json'), JSON.stringify(stats, null, 1));
  console.log(JSON.stringify(stats, null, 1), errs);
  await b.close();
})();
