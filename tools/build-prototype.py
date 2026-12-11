#!/usr/bin/env python3
"""把 docs/samples/*.json 与内嵌字体 Source Serif 4（拉丁子集）注入原型模板，生成 design/prototypes/index.html。
用法：python3 tools/build-prototype.py"""
import json, glob, os, base64
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = {}
for p in sorted(glob.glob(os.path.join(ROOT, "docs/samples/*.json"))):
    d = json.load(open(p)); data[d["edition"]] = {"now": d["now"], "items": d["items"]}
src = os.path.join(ROOT, "design/prototypes/src")
html = open(os.path.join(src, "index.template.html")).read()
font = base64.b64encode(open(os.path.join(src, "fonts/SourceSerif4-subset.woff2"), "rb").read()).decode()
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("__SERIF__", font)
open(os.path.join(ROOT, "design/prototypes/index.html"), "w").write(html)
print("design/prototypes/index.html", len(html) // 1024, "KB")
