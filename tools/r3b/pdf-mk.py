#!/usr/bin/env python3
"""合成 design/r3/r3b2-marker.pdf：C 方向展开标记五种做法（先运行 node tools/r3b/build-mk.js）。"""
import os, base64, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(ROOT, "design/r3")
img = lambda p: "data:image/png;base64," + base64.b64encode(open(p, "rb").read()).decode()
K = [("0", "现行：1.5pt 竖线贯穿全条"), ("1", "① 发丝竖线（0.75pt、分隔线色）"), ("2", "② 只在标题旁的短标记（2pt × 48pt）"), ("3", "③ 不要竖线：上下边线加粗加深"), ("4", "④ 竖线从标题处向下渐隐")]
def page(m, t): return f"<section><h2>{t}</h2><div class=row>" + "".join(f"<figure><img src='{img(os.path.join(D, f'r3b2-mk{k}-{m}.png'))}'><figcaption>{c}</figcaption></figure>" for k, c in K) + "</div></section>"
css = """@page{size:A4 landscape;margin:8mm}body{margin:0;font:9pt Inter,sans-serif;color:#26251F}h2{font:600 13pt Georgia,serif;margin:0 0 3mm}
section{page-break-after:always}section:last-child{page-break-after:auto}.row{display:flex;gap:4mm;justify-content:center}figure{margin:0;width:52mm}
figure img{width:52mm;display:block;border:.3mm solid #DDD6C8;border-radius:2mm}figcaption{font:600 8.5pt/1.3 Inter,sans-serif;margin-top:1.5mm}"""
html = f"<!DOCTYPE html><html><head><meta charset=utf-8><style>{css}</style></head><body>{page('light','C 方向展开标记：五种做法（浅色，gl-04 展开）')}{page('dark','同上（深色）')}</body></html>"
tmp = "/tmp/mk.html"; open(tmp, "w").write(html); out = os.path.join(D, "r3b2-marker.pdf")
open("/tmp/mk.js", "w").write(f"const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.pdf({{path:'{out}',format:'A4',landscape:true,printBackground:true}});await b.close();}})();")
subprocess.run(["node", "/tmp/mk.js"], check=True, cwd="/tmp"); print(out)
