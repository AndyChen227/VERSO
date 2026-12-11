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
K = list(P); MAIN = ["K0", "K2", "G1", "G2", "K4"]
def row(shot, warm=False, ks=MAIN): return "<div class=row>" + "".join(f"<figure><img src='{img(k, shot, warm)}'><figcaption>{k} · {P[k]['name']}</figcaption></figure>" for k in ks) + "</div>"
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
<section><h1>VERSO · 配色研究：Claude 与 Gemini 方案并排</h1>
<p class=note>{datetime.date.today().isoformat()} · 仓库提交 {commit} · 版式为已定的方向 C + 展开标记 ①（D-27）· Source Serif 4 · 样本 v2（虚构）· 色值在 tools/color/palettes.json，Gemini 的 G1、G2 按其原话色值原样渲染</p>
{ptable()}
<ul><li><b>双方独立诊断一致：</b>现行 K0 的纸偏黄，墨色偏暖偏灰，True Tone / 夜览下会更黄。</li>
<li><b>双方独立方案高度趋同：</b>Claude 的 K2（纸 #F8F6F1、墨 #1A1917、牛血红）与 Gemini 的 G1（纸 #F7F5F0、墨 #191918、朱砂红）几乎相同。主要差别在深色纸：K2 用近黑 #111110 适配 OLED，G1 用 #181817 更柔和。</li>
<li><b>G2 普鲁士蓝：</b>点缀改为蓝色，“钢笔批注”感有辨识度；但勘误用蓝色违背读者“红色 = 更正”的习惯，浅色三级文字对比度实测 4.61（Gemini 写 4.9，仍达标）。</li>
<li><b>K4 刊头红：</b>K2 + 字标 VERSO 用点缀色，是唯一能让首屏一眼认出的颜色动作，但需要放宽“点缀色只用于勘误和 ⌄”的规则。</li>
<li><b>对比度核对：</b>Gemini 给的数值与实测基本一致（差 0.3 以内），全部达标。K1 新闻纸、K3 冷墨见最后一页附录。</li></ul></ul></section>
<section><h2>1 · 首页（浅色）</h2>{row('home-light')}</section>
<section><h2>2 · gl-04 展开（浅色）</h2>{row('gl04-light')}</section>
<section><h2>3 · 标签：Correction / Corrected 的点缀色（浅色）</h2>{row('labels-light')}</section>
<section><h2>4 · 首页（深色）</h2>{row('home-dark')}</section>
<section><h2>5 · gl-04 展开（深色）</h2>{row('gl04-dark')}</section>
<section><h2>6 · True Tone / 夜览粗略模拟（整体偏暖约 5000K，仅示意，以真机为准）</h2>{row('home-light', True)}</section>\n<section><h2>附录 · Claude 的另两套：K1 新闻纸、K3 冷墨（浅色 / 深色）</h2><div class=row>{''.join(f"<figure><img src='{img(k, sh)}'><figcaption>{k} · {sh}</figcaption></figure>" for k in ('K1','K3') for sh in ('home-light','home-dark'))}</div></section>
</body></html>"""
tmp = "/tmp/color.pdf.html"; open(tmp, "w").write(html); out = os.path.join(D, "color-study.pdf")
open("/tmp/colorpdf.js", "w").write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.pdf({{path:'{out}',format:'A4',landscape:true,printBackground:true}});await b.close();}})();")
subprocess.run(["node", "/tmp/colorpdf.js"], check=True, cwd="/tmp"); print(out, os.path.getsize(out)//1024, "KB")
