#!/usr/bin/env python3
"""合成 design/r3/r3b2-directions.pdf（先运行 node tools/r3b/build2.js）。"""
import os, json, base64, subprocess, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, "design/r3")
S = json.load(open(os.path.join(D, "r3b2-stats.json"))); J = S["justify"]
img = lambda p: "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()
def fig(p, cap, h=150, w=None): st = f"width:{w}mm" if w else f"height:{h}mm"; return f"<figure><img src='{img(p)}' style='{st}'><figcaption>{cap}</figcaption></figure>"
r = lambda n: os.path.join(D, f"r3b2-{n}.png")
def wrapat(d):
  for m in S[d]["mast"]:
    if m["dateOwnLine"]: return m["ts"]
def anyoverlap(d): return any(m["overlap"] or m["overflow"] for m in S[d]["mast"])
commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
css = """@page{size:A4 landscape;margin:9mm}body{margin:0;font:9.5pt/1.42 Inter,Helvetica,Arial,sans-serif;color:#26251F}
h1{font:600 20pt/1.15 Georgia,serif;margin:0 0 2mm}h2{font:600 14pt/1.2 Georgia,serif;margin:0 0 3mm}
section{page-break-after:always}section:last-child{page-break-after:auto}
.row{display:flex;gap:6mm;justify-content:center;flex-wrap:wrap}figure{margin:0;text-align:center}figure img{display:block;border:.3mm solid #DDD6C8;border-radius:3mm}
figcaption{font:600 9.5pt/1.3 Inter,sans-serif;margin-top:1.5mm}table{border-collapse:collapse;width:100%;margin:1.5mm 0}
th,td{border-top:.3mm solid #DDD6C8;padding:1.1mm 2mm;text-align:left;vertical-align:top;font-size:8.8pt}th{font-weight:600;color:#5A564D}
.note{color:#5A564D;font-size:9pt;margin:1mm 0}ul{margin:1.5mm 0;padding-left:5mm}li{margin:.8mm 0}.ok{color:#2E6B3A;font-weight:600}.no{color:#9A4A36;font-weight:600}"""
v = lambda k: J[k]
html = f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<section><h1>VERSO · R3b 第二轮：A′（单栏修订版）vs C（居中报头 + 展开专栏框）</h1>
<p class=note>{datetime.date.today().isoformat()} · 仓库提交 {commit} · 回应 Gemini 对 r3b-directions.pdf 的评审 · 样本 v2（虚构）· Source Serif 4 真实字体 · 界面文字用 Inter 代替 SF Pro · 颜色仍按 R2 约定不作变量 · 脚本 tools/r3b/build2.js、pdf2.py</p>
<table><tr><th style="width:23%">Gemini 的意见</th><th style="width:9%">核对</th><th>处理与实测</th></tr>
<tr><td>放弃 B，选 A</td><td class=ok>同意</td><td>B 已退出。</td></tr>
<tr><td>必改 1：报头第二行在大字号下碰撞</td><td class=ok>成立</td><td>Gemini 对原图的描述有误（并没有“Global ⌄ 24pt”和“WED, DEC 9 11pt”，实际是 17pt 小型大写版别 + 13pt “Wednesday, December 9” 同一行），但风险是真的。已用 North America 按 1×–2× 字号压力测试（第 4 页）：A′ 在 {wrapat('A')}× 起日期自动换到下一行，C 在 {wrapat('C')}× 起改为两行居中；两者 5 档里{'有' if anyoverlap('A') or anyoverlap('C') else '都没有'}重叠或溢出。版别本身始终一行，⌄ 不单独折行。</td></tr>
<tr><td>必改 2：两端对齐出现“河流”</td><td class=ok>成立</td><td>断词最短词长 7 → 5 字母。46 段正文中，词距 ≥ 正常空格 2 倍的“松行”从 {v('facts_old')['looseLines']}/{v('facts_old')['lines']} 降到 {v('facts_hyph5')['looseLines']}/{v('facts_hyph5')['lines']}，中位词距 {v('facts_old')['gapMedian']}× → {v('facts_hyph5')['gapMedian']}×。能减轻，不能消除：iOS 两端对齐只会拉宽、不会压缩词距，这是选两端对齐的固有代价，最终以真机 TextKit（hyphenationFactor 1.0、语言 en）为准。页面已标注 lang="en"。</td></tr>
<tr><td>必改 3：深色模式细线与背景短线几乎看不见</td><td>部分成立</td><td>条目间发丝线 #33322E → <b>#45433D</b>（对比度 1.34 → 1.74:1）。背景短线用的是三级文字色 #8C867B，对比度 4.77:1，并不暗，未改。</td></tr>
<tr><td>建议：时间线时间悬挂到左侧（≥64pt）</td><td class=ok>采纳</td><td>A′ 和 C 都用 64pt 悬挂栏。跨日的时间拆成两行（Dec 9 / 12:40 PM），因为一行写不下。节点正文变窄后松行 {v('nodes_353')['looseLines']}/{v('nodes_353')['lines']} → {v('nodes_277')['looseLines']}/{v('nodes_277')['lines']}，可以接受。</td></tr>
<tr><td>建议：单条展开要有更明确的边界</td><td class=ok>放进 C</td><td>C：展开时左侧页边出现 1.5pt 竖线，上下边线加深；竖线在页边距里，正文仍是全宽 353pt。A′ 不加，方便对比。两个选项可以单独挑。</td></tr>
<tr><td>建议：EARLIER UPDATES 改成短线</td><td class=ok>采纳</td><td>与背景段的 28pt 短线一致。</td></tr>
<tr><td>可选：导语小型大写只到 3 个词或第一个数字前</td><td class=ok>采纳</td><td>规则：最多 3 词；遇含数字的词停在它前面；遇标点停在其后。样本中 {S['ledeWords'].get('3',0)} 条 3 词、{S['ledeWords'].get('2',0)} 条 2 词。</td></tr>
<tr><td>可选：报头上方 ≥12pt 呼吸</td><td class=ok>采纳</td><td>4pt → 12pt。</td></tr>
<tr><td>建议：改用 Mineral #F6F4EE 纸色</td><td>暂不改</td><td>R2 约定颜色不作本轮变量，留到 R4 单独问 Andy爸爸。另外评审里说的“第 7 页 Current / Mineral / Cool 三色色条”在这份 PDF 里不存在：色条在 r3a-fonts.pdf 第 5 页，只有 #F5F1E8 和 #F6F4EE 两色。</td></tr>
<tr><td>提议方向 C</td><td class=ok>已做</td><td>居中字标 VERSO（27pt、宽字距）+ 居中第二行“版别 ⌄ · WED, DEC 9”（15pt 小型大写）+ 双线；下滚收缩为一行（第 7 页）；展开专栏框如上。</td></tr></table>
<p class=note><b>另一处更正（Claude 自查）：</b>r3a-fonts.pdf 表中“301pt 窄栏下三款都是 0 条三行”有误，当时测量在字体加载前进行。已修正脚本并重新生成 r3a。353pt 全宽的结论（三款 0 条三行）和选 Source Serif 4 的理由不受影响。</p>
<p><b>实测：</b>首屏完整条数 A′ {S['A']['firstScreen']}、C {S['C']['firstScreen']}；报头高度（到双线底）A′ {S['A']['mastHeight']}pt、C {S['C']['mastHeight']}pt。标题栏宽两者都是 353pt，三行标题仍是 0 条。</p>
<p><b>Claude 的倾向：C。</b>居中报头和双线让首屏第一眼就像一份出版物，这是 A′ 做不到的“眼前一亮”；展开时的页边竖线把单开的那一条稳稳框住，又不占正文宽度。代价是日期缩成“WED, DEC 9”、版别字号略小（仍是整行可点）。如果 Andy爸爸 更喜欢 A′ 的报头，也可以只取 C 的展开专栏框。</p></section>
<section><h2>1 · 首页（Global，浅色）</h2><div class=row>{fig(os.path.join(D,'r3b-A-home-light.png'),'对照：上一轮 A')}{fig(r('A-home-light'),'A′ 单栏修订版')}{fig(r('C-home-light'),'C 居中报头')}</div></section>
<section><h2>2 · 首页（Global，深色）：发丝线加亮</h2><div class=row>{fig(os.path.join(D,'r3b-A-home-dark.png'),'对照：上一轮 A')}{fig(r('A-home-dark'),'A′')}{fig(r('C-home-dark'),'C')}</div></section>
<section><h2>3 · 报头压力测试（North America，字号 1× / 1.35× / 2×）</h2><div class=row style="flex-wrap:nowrap;align-items:flex-start">{fig(r('A-nahome-light'),'A′ 默认字号',150)}{fig(r('C-nahome-light'),'C 默认字号',150)}
<div style="display:grid;grid-template-columns:repeat(2,62mm);gap:4mm">{''.join(fig(r(f'mast-{d}-{t}'), f"{'A′' if d=='A' else 'C'} · {t.replace('135','1.35')}×", w=62) for t in ['1','135','2'] for d in 'AC')}</div></div></section>
<section><h2>4 · gl-04 展开：导语 3 词、断词加密、短线 EARLIER UPDATES、时间悬挂；C 加页边竖线</h2><div class=row>{fig(r('A-gl04-light'),'A′',125)}{fig(r('C-gl04-light'),'C',125)}{fig(r('A-gl04-dark'),'A′ 深色',125)}{fig(r('C-gl04-dark'),'C 深色',125)}</div></section>
<section><h2>5 · 标签与跨日（North America）</h2><div class=row>{fig(r('A-labels-light'),'A′',125)}{fig(r('C-labels-light'),'C',125)}{fig(r('A-labels-dark'),'A′ 深色',125)}{fig(r('C-labels-dark'),'C 深色',125)}</div></section>
<section><h2>6 · 平淡日结尾（Europe，eu-01 展开）与下滚收缩态</h2><div class=row>{fig(r('A-quiet-light'),'A′ 平淡日',125)}{fig(r('C-quiet-light'),'C 平淡日',125)}{fig(r('A-mini-light'),'A′ 收缩态',125)}{fig(r('C-mini-dark'),'C 收缩态（深色）',125)}</div></section>
</body></html>"""
tmp = "/tmp/r3b2.pdf.html"; open(tmp, "w").write(html); out = os.path.join(D, "r3b2-directions.pdf")
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.waitForTimeout(400);await p.pdf({{path:'{out}',format:'A4',landscape:true,printBackground:true,margin:{{top:'9mm',bottom:'9mm',left:'9mm',right:'9mm'}}}});await b.close();}})();"
open("/tmp/r3b2-pdf.js", "w").write(js); subprocess.run(["node", "/tmp/r3b2-pdf.js"], check=True, cwd="/tmp")
print(out, os.path.getsize(out) // 1024, "KB")
