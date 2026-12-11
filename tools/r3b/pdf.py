#!/usr/bin/env python3
"""合成 design/r3/r3b-directions.pdf（先运行 node tools/r3b/build.js）。"""
import os, json, base64, subprocess, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, "design/r3")
S = json.load(open(os.path.join(D, "r3b-stats.json")))
img = lambda p: "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()
def fig(p, cap, h=150): return f"<figure><img src='{img(p)}' style='height:{h}mm'><figcaption>{cap}</figcaption></figure>"
r = lambda n: os.path.join(D, f"r3b-{n}.png")
def three(dir): return {k: S[dir]["lines"][k].get("3", 0) for k in ("18", "18.5", "19")}
A3, B3 = three("A"), three("B"); rail = S["B"]["railFits"]
commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
css = """@page{size:A4 landscape;margin:9mm}body{margin:0;font:10pt/1.45 Inter,Helvetica,Arial,sans-serif;color:#26251F}
h1{font:600 22pt/1.15 Georgia,serif;margin:0 0 3mm}h2{font:600 14pt/1.2 Georgia,serif;margin:0 0 3mm}
section{page-break-after:always}section:last-child{page-break-after:auto}
.row{display:flex;gap:6mm;justify-content:center}figure{margin:0;text-align:center}figure img{display:block;border:.3mm solid #DDD6C8;border-radius:3mm}
figcaption{font:600 10pt/1.3 Inter,sans-serif;margin-top:1.5mm}table{border-collapse:collapse;width:100%;margin:2mm 0}
th,td{border-top:.3mm solid #DDD6C8;padding:1.5mm 2.5mm;text-align:left;vertical-align:top;font-size:9.5pt}th{font-weight:600;color:#5A564D}
.note{color:#5A564D;font-size:9.5pt;margin:1.5mm 0}ul{margin:2mm 0;padding-left:5mm}li{margin:1mm 0}"""
html = f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<section><h1>VERSO · R3b 方向样张：A 单栏 vs B 左时间栏</h1>
<p class=note>{datetime.date.today().isoformat()} · 仓库提交 {commit} · 样本 v2（全部虚构）· 字体 Source Serif 4（真实字体文件）· 界面文字的位置用 Inter 代替 SF Pro · 生成脚本 tools/r3b/</p>
<p><b>两个方向共用的新设计</b>（来自 R2 共识）：</p><ul>
<li><b>报头：</b>VERSO 字标（Source Serif 4，加宽字距）+ 版别小型大写 <i>GLOBAL ⌄</i> + 右侧日期，下方一粗一细双线。</li>
<li><b>分级线条：</b>报头双线 &gt; 日期分隔（深色细线 + 小号全大写）&gt; 条目之间发丝线。</li>
<li><b>字号：</b>标题 Semibold 18.5/24pt，正文 16/24pt，背景 14.5/22pt。</li>
<li><b>展开排印：</b>导语前四个词小型大写，正文两端对齐 + 自动断词（D-23），正文数字用旧式数字；背景段上方一条短线；“EARLIER UPDATES”小号全大写。</li>
<li><b>颜色：</b>不变，沿用规格书 v1.3。时间按美国默认的 12 小时制显示，作为压力测试。</li></ul>
<p><b>唯一区别：</b>A 的时间在标题下方，全宽 353pt；B 的时间放在左侧 58pt 的独立栏里，标题栏宽 283pt，展开后的时间线节点时间也挂在左栏。</p>
<table><tr><th>实测</th><th>方向 A 单栏</th><th>方向 B 左时间栏</th></tr>
<tr><td>首屏完整可见条数（Global，默认字号）</td><td>{S['A']['firstScreen']}</td><td>{S['B']['firstScreen']}</td></tr>
<tr><td>标题栏宽</td><td>{S['A']['headlineWidth']}pt</td><td>{S['B']['headlineWidth']}pt</td></tr>
<tr><td>46 条样本标题中占三行的条数（18 / 18.5 / 19pt）</td><td>{A3['18']} / {A3['18.5']} / {A3['19']}</td><td><b>{B3['18']} / {B3['18.5']} / {B3['19']}</b></td></tr>
<tr><td>最宽的 12 小时制时间“12:30 PM”能否放进左栏</td><td>不适用</td><td>{'能' if rail['ok'] else '放不下'}（需 {rail['width']}pt，栏宽 {rail['rail']}pt）</td></tr></table>
<h2>Claude 的读数</h2><ul>
<li><b>B 的视觉辨识度更高</b>：左侧时间排成一条笔直的竖列，标题左边缘也对齐成一条线，最像印刷版面。</li>
<li><b>但 B 的代价是实打实的</b>：标题栏窄了 70pt，46 条里有 {B3['18.5']} 条重新变成三行（A 是 {A3['18.5']} 条），而三行正是你最不满意的问题；展开后正文也更窄，两端对齐的词距被拉得更大（见第 3 页右侧）。另外“12:30 PM”放不进 58pt，要再加宽，三行只会更多；大字号下 B 还必须退回单栏。</li>
<li><b>我的倾向：A。</b>它保留了这一轮所有让版面“像报纸”的新设计，又守住了“标题不超过两行”。如果你更喜欢 B 的样子，可以考虑折中：只把时间放进左栏的做法用在展开后的时间线里（第 3 页 B 的节点那样）。</li>
<li>两个方向都已经和原型 v1 明显拉开差距。第 2 页最左侧放了 v1 作对照。注意：v1 截图用的是替代字体。</li></ul></section>
<section><h2>1 · 首页（Global，浅色）</h2><div class=row>{fig(os.path.join(ROOT,'design/mockups/01-home-global-light.png'),'对照：原型 v1',150)}{fig(r('A-home-light'),'A 单栏')}{fig(r('B-home-light'),'B 左时间栏')}</div></section>
<section><h2>2 · 首页（Global，深色）</h2><div class=row>{fig(r('A-home-dark'),'A 单栏')}{fig(r('B-home-dark'),'B 左时间栏')}</div></section>
<section><h2>3 · gl-04 展开（浅色）：小型大写导语、两端对齐、背景短线、EARLIER UPDATES</h2><div class=row>{fig(r('A-gl04-light'),'A 单栏')}{fig(r('B-gl04-light'),'B 左时间栏')}</div></section>
<section><h2>4 · gl-04 展开（深色）</h2><div class=row>{fig(r('A-gl04-dark'),'A 单栏')}{fig(r('B-gl04-dark'),'B 左时间栏')}</div></section>
<section><h2>5 · 标签与跨日（North America）：Correction、Corrected、Follow-up、Yesterday</h2><div class=row>{fig(r('A-labels-light'),'A 单栏',125)}{fig(r('B-labels-light'),'B 左时间栏',125)}{fig(r('A-labels-dark'),'A 深色',125)}{fig(r('B-labels-dark'),'B 深色',125)}</div></section>
<section><h2>6 · 平淡日结尾（Europe）：非数字类勘误、Dec 11 分隔、■</h2><div class=row>{fig(r('A-quiet-light'),'A 单栏',125)}{fig(r('B-quiet-light'),'B 左时间栏',125)}{fig(r('A-quiet-dark'),'A 深色',125)}{fig(r('B-quiet-dark'),'B 深色',125)}</div></section>
</body></html>"""
tmp = "/tmp/r3b.pdf.html"; open(tmp, "w").write(html); out = os.path.join(D, "r3b-directions.pdf")
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.waitForTimeout(400);await p.pdf({{path:'{out}',format:'A4',landscape:true,printBackground:true,margin:{{top:'9mm',bottom:'9mm',left:'9mm',right:'9mm'}}}});await b.close();}})();"
open("/tmp/r3b-pdf.js", "w").write(js); subprocess.run(["node", "/tmp/r3b-pdf.js"], check=True, cwd="/tmp")
print(out, os.path.getsize(out) // 1024, "KB")
