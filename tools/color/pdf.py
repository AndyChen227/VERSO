#!/usr/bin/env python3
"""合成 design/color/color-study.pdf（先运行 node tools/color/build.js）。"""
import os, io, json, base64, subprocess, datetime
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, "design/color")
P = json.load(open(os.path.join(ROOT, "tools/color/palettes.json"))); C = json.load(open(os.path.join(D, "contrast.json")))
def b64(im): bio = io.BytesIO(); im.save(bio, "PNG"); return "data:image/png;base64," + base64.b64encode(bio.getvalue()).decode()
def img(k, shot, warm=False):
  im = Image.open(os.path.join(D, f"{k}-{shot}.png")).convert("RGB")
  if warm:  # True Tone / 夜览的粗略模拟：整体偏暖（约 5000K）
    r, g, b = im.split(); im = Image.merge("RGB", (r, g.point(lambda v: v * .955), b.point(lambda v: v * .84)))
  return b64(im)
K = list(P)
def row(shot, warm=False): return "<div class=row>" + "".join(f"<figure><img src='{img(k, shot, warm)}'><figcaption>{k} · {P[k]['name']}</figcaption></figure>" for k in K) + "</div>"
sw = lambda h: f"<span class=sw style='background:{h}'></span>{h}"
def ptable():
  r = "<table><tr><th>方案</th><th>浅色：纸 / 一级 / 二级 / 三级 / 线 / 点缀</th><th>对比度（一级 / 二级 / 三级 / 点缀）</th><th>深色：纸 / 一级 / 二级 / 三级 / 线 / 点缀</th><th>对比度</th></tr>"
  for k in K:
    cells = []
    for m in ("light", "dark"):
      c = P[k][m]; x = C[k][m]
      cells.append(" ".join(sw(c[n]) for n in ("bg", "p", "s", "t", "line", "acc"))); cells.append(f"{x['p']} / {x['s']} / {x['t']} / {x['acc']}")
    r += f"<tr><td><b>{k}</b><br>{P[k]['name']}<br><small>{P[k]['by']}</small></td>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"
  return r + "</table>"
commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
css = """@page{size:A4 landscape;margin:8mm}body{margin:0;font:9pt/1.42 Inter,sans-serif;color:#26251F}h1{font:600 19pt Georgia,serif;margin:0 0 2mm}h2{font:600 13pt Georgia,serif;margin:0 0 3mm}
section{page-break-after:always}section:last-child{page-break-after:auto}.row{display:flex;gap:3.5mm;justify-content:center}figure{margin:0;width:52mm}
figure img{width:52mm;display:block;border:.3mm solid #DDD6C8;border-radius:2mm}figcaption{font:600 8pt/1.3 Inter,sans-serif;margin-top:1.5mm}
table{border-collapse:collapse;width:100%}th,td{border-top:.3mm solid #DDD6C8;padding:1.2mm 1.8mm;text-align:left;vertical-align:top;font-size:7.8pt}th{color:#5A564D}
.sw{display:inline-block;width:3.2mm;height:3.2mm;border:.2mm solid #999;vertical-align:-.6mm;margin:0 .6mm 0 1.2mm}ul{margin:1.5mm 0;padding-left:5mm}li{margin:.8mm 0}.note{color:#5A564D}"""
html = f"""<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body>
<section><h1>VERSO · 配色研究（Claude 独立方案）</h1>
<p class=note>{datetime.date.today().isoformat()} · 仓库提交 {commit} · 版式为已定的方向 C + 展开标记 ①（D-27）· Source Serif 4 · 样本 v2（虚构）· 色值在 tools/color/palettes.json，Gemini 的方案会用同一脚本原样加入</p>
{ptable()}
<ul><li><b>诊断：</b>现行 K0 的米黄纸 + 砖红偏“复古怀旧”，在 iPhone 的 True Tone 和夜览下会更黄（最后一页模拟），读起来像旧书而不是当天的报纸；文字墨色偏灰，标题力度不够。深色 #1B1B1A 在 OLED 上发灰，不够沉。</li>
<li><b>K1 新闻纸：</b>纸去掉一半黄味，墨色更黑，砖红更正；变化最小、风险最低。</li>
<li><b>K2 骨白与牛血红：</b>纸更白更干净，墨色接近纯黑，点缀改为更深的牛血红；深色用近黑 #111110，适合 OLED。对比度最高（一级 16:1）。</li>
<li><b>K3 冷墨：</b>中性偏冷的纸 + 蓝黑墨，深色带一点蓝。更现代、更“科技”，但离“报纸”的温度最远。</li>
<li><b>K4 刊头红：</b>K2 + 字标 VERSO 改用点缀色。这是唯一能让首屏“一眼认出”的颜色动作，像 FT、经济学人的刊头。代价是突破“点缀色只用于勘误和 ⌄”的规则，需要 Andy爸爸 同意修改规格。</li>
<li><b>Claude 的倾向：K4（其次 K2）。</b>只调纸色和墨色，变化都很细微（见第 2–6 页）；真正能带来“眼前一亮”的，是让品牌字标带颜色。</li></ul></section>
<section><h2>1 · 首页（浅色）</h2>{row('home-light')}</section>
<section><h2>2 · gl-04 展开（浅色）</h2>{row('gl04-light')}</section>
<section><h2>3 · 标签：Correction / Corrected 的点缀色（浅色）</h2>{row('labels-light')}</section>
<section><h2>4 · 首页（深色）</h2>{row('home-dark')}</section>
<section><h2>5 · gl-04 展开（深色）</h2>{row('gl04-dark')}</section>
<section><h2>6 · True Tone / 夜览粗略模拟（整体偏暖约 5000K，仅示意，以真机为准）</h2>{row('home-light', True)}</section>
</body></html>"""
tmp = "/tmp/color.pdf.html"; open(tmp, "w").write(html); out = os.path.join(D, "color-study.pdf")
open("/tmp/colorpdf.js", "w").write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.pdf({{path:'{out}',format:'A4',landscape:true,printBackground:true}});await b.close();}})();")
subprocess.run(["node", "/tmp/colorpdf.js"], check=True, cwd="/tmp"); print(out, os.path.getsize(out)//1024, "KB")
