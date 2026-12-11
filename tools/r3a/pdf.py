#!/usr/bin/env python3
"""把 R3a 截图与实测数据合成 design/r3/r3a-fonts.pdf（先运行 node tools/r3a/build.js）。"""
import os, json, base64, subprocess, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, "design/r3")
S = json.load(open(os.path.join(D, "r3a-stats.json")))
img = lambda n: "data:image/png;base64," + base64.b64encode(open(os.path.join(D, n), "rb").read()).decode()
K = [("newsreader", "Newsreader", "Production Type", "无（左图导语为浏览器合成的假小型大写）", "无"),
     ("sourceserif4", "Source Serif 4", "Adobe", "有", "有"),
     ("literata", "Literata", "TypeTogether", "有", "有")]
def three(kind, h):
    return "<div class=row>" + "".join(f"<figure><img src='{img(f'r3a-{k}-{kind}.png')}' style='height:{h}mm'><figcaption>{n}</figcaption></figure>" for k, n, *_ in K) + "</div>"
rows = ""
for (k, n, by, smcp, onum), s in zip(K, S):
    l = s["lines"]; h = s["hyph"]
    tl = lambda key: l[key].get("3", 0)
    rows += f"<tr><td><b>{n}</b><br><small>{by} · SIL OFL</small></td><td>{smcp}</td><td>{onum}</td><td>{tl('353/18.5')} / {tl('353/20')}</td><td>{tl('301/18.5')} / {tl('301/20')}</td><td>{s['firstScreen']}</td><td>{h['lines']}</td><td>{h['pct']}%（最多连续 {h['maxRun']} 行）</td><td>{h['gapMedian']}× / {h['gap90']}×</td></tr>"
commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
css = """@page{size:A4 landscape;margin:10mm}body{margin:0;font:10pt/1.45 Inter,Helvetica,Arial,sans-serif;color:#26251F}
h1{font:600 22pt/1.15 Georgia,serif;margin:0 0 3mm}h2{font:600 15pt/1.2 Georgia,serif;margin:0 0 3mm}
section{page-break-after:always}section:last-child{page-break-after:auto}
.row{display:flex;gap:8mm;justify-content:center}figure{margin:0;text-align:center}figure img{display:block;border:.3mm solid #DDD6C8;border-radius:3mm}
figcaption{font:600 11pt/1.3 Inter,sans-serif;margin-top:2mm}table{border-collapse:collapse;width:100%;margin:3mm 0}
th,td{border-top:.3mm solid #DDD6C8;padding:1.6mm 2.5mm;text-align:left;vertical-align:top;font-size:9.5pt}th{font-weight:600;color:#5A564D}
.note{color:#5A564D;font-size:9.5pt;margin:1.5mm 0}.sw{display:inline-block;width:70mm;height:16mm;border:.3mm solid #DDD6C8;margin-right:6mm;vertical-align:middle}
ul{margin:2mm 0;padding-left:5mm}li{margin:1mm 0}"""
html = f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<section><h1>VERSO · R3a 字体对比样张</h1>
<p class=note>{datetime.date.today().isoformat()} · 仓库提交 {commit} · 样本 v2（全部虚构）· 生成脚本 tools/r3a/。三款字体都是 SIL OFL 开源授权，可免费内嵌进 App。</p>
<p><b>控制变量：</b>版式、颜色、样本全部相同，只换衬线字体。共同参数：标题 Semibold 18.5/24pt，正文 16/24pt，背景 14.5/22pt；正文两端对齐 + 自动断词；导语前四个词为小型大写；正文用旧式数字。时间、标签、按钮等界面文字是 SF Pro 的位置，这里用 Inter 代替（云端没有 SF Pro）。颜色沿用规格书 v1.3。</p>
<table><tr><th>字体</th><th>小型大写</th><th>旧式数字</th><th>标题三行数<br>353pt：18.5 / 20pt</th><th>标题三行数<br>301pt：18.5 / 20pt</th><th>首屏完整条数</th><th>46 段正文总行数</th><th>断词行占比</th><th>两端对齐词距<br>中位 / 90%（倍于正常空格）</th></tr>{rows}</table>
<p class=note>标题共 46 条。301pt 是方向 B（左侧时间栏）的标题栏宽。词距倍数越大，行内单词间的空隙越大，越容易出现“河流”。</p>
<h2>Claude 的读数与倾向</h2><ul>
<li><b>三行问题：</b>在 353pt 全宽栏下三款都解决了：默认 18.5pt 下都是 0 条三行。301pt 窄栏下差别明显（见上表），Literata 最宽、三行最多。<br><small>更正（2026-12-11）：本页第一版写的“301pt 下三款都是 0 条三行”有误。当时测量脚本在字体加载完成前就开始量，量到的是替代字体；353pt 的结论不受影响，已修正脚本并重新生成本表。</small></li>
<li><b>Newsreader：</b>没有小型大写和旧式数字，导语只能用浏览器合成的假小型大写（见第 3 页左图，笔画明显偏细）。字面偏小，同样 16pt 读起来比另两款小一号。</li>
<li><b>Source Serif 4：</b>功能齐全；两端对齐后词距最紧（中位 1.59×），三款中最不容易出现“河流”。气质偏理性、利落，更像报纸。</li>
<li><b>Literata：</b>功能齐全，字面最大、最温和，更像电子书；两端对齐后词距最松（中位 1.95×，90% 分位 3.1×）。</li>
<li><b>我的倾向：Source Serif 4。</b>它是唯一同时满足“有报刊导语功能”和“两端对齐最紧”的一款。请 Andy爸爸 主要凭第 2–4 页的观感判断。</li></ul></section>
<section><h2>1 · 首页（Global，默认字号，浅色）</h2>{three('home', 150)}</section>
<section><h2>2 · gl-04 展开（导语小型大写、两端对齐、旧式数字）</h2>{three('gl04', 150)}</section>
<section><h2>3 · 字形近观（44pt 标题 / 20pt 正文带小型大写导语 / 报头）</h2>""" + "".join(f"<div style='break-inside:avoid;display:inline-block;vertical-align:top;margin:0 4mm 3mm 0'><p style='margin:0 0 1mm'><b>{n}</b></p><img src='{img(f'r3a-{k}-glyphs.png')}' style='width:130mm;border:.3mm solid #DDD6C8'></div>" for k, n, *_ in K) + f"""</section>
<section><h2>4 · 行尾对齐的三种做法（对应反馈第 3 条，Source Serif 4，353pt 栏宽）</h2>
<img src='{img('r3a-justify-compare.png')}' style='width:265mm;border:.3mm solid #DDD6C8'>
<ul><li><b>A 左对齐、不断词</b>（原型 v1）：行尾参差最大，这就是你看到的“一行最后空了很多”。</li>
<li><b>B 左对齐 + 自动断词：</b>行尾仍有轻微参差，但空白大幅减少，单词间距保持正常。</li>
<li><b>C 两端对齐 + 自动断词：</b>左右两边完全齐平，像微信；代价是部分行的单词间距被拉大（例如“least a week. The meteorological agency”这一行）。</li></ul>
<p class=note>英文和中文不同：中文每个字等宽，两端对齐几乎没有代价；英文单词长短不一，两端对齐只能靠拉大词距来凑齐。R3b 会用选定字体再比较 B 和 C，最终以 iPhone 真机效果为准。</p>
<h2 style='margin-top:5mm'>5 · 纸色对比（不作为本轮变量，仅供参考）</h2>
<p><span class=sw style='background:#F5F1E8'></span><span class=sw style='background:#F6F4EE'></span></p>
<p class=note>左：规格书 v1.3 暖纸 #F5F1E8（本轮全部样张使用）。右：Gemini 提议的矿物棉纸 #F6F4EE。</p></section></body></html>"""
tmp = "/tmp/r3a.html"; open(tmp, "w").write(html); out = os.path.join(D, "r3a-fonts.pdf")
js = f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.waitForTimeout(400);await p.pdf({{path:'{out}',format:'A4',landscape:true,printBackground:true,margin:{{top:'10mm',bottom:'10mm',left:'10mm',right:'10mm'}}}});await b.close();}})();"
open("/tmp/r3a-pdf.js", "w").write(js); subprocess.run(["node", "/tmp/r3a-pdf.js"], check=True, cwd="/tmp")
print(out, os.path.getsize(out) // 1024, "KB")
