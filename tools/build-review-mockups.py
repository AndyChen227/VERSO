#!/usr/bin/env python3
"""把 design/mockups/ 的高保真截图合成一份带说明的 PDF（review/REVIEW-MOCKUPS.pdf），供 Gemini 在 NotebookLM 阅读。
临时评审文件，正式图片以 design/mockups/ 为准。用法：python3 tools/build-review-mockups.py（需要 Playwright）"""
import os, subprocess, json, base64, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(ROOT, "design/mockups/v2")
PAGES = [
 ("01", "home-global", "Home · Global edition", "Direction C masthead: centred VERSO wordmark (fixed size), centred edition + date row in small caps, 1.5 + 0.5 pt double rule. G1 palette. Headlines Source Serif 4 Semibold 18.5/24, meta SF Pro 12.5/17.", "§6 masthead · §7 colour · §8 type scale · §12 first screen"),
 ("02", "expanded", "gl-04 expanded (single-open)", "Lede in small caps (up to 3 words), justified body with hyphenation and old-style figures, context with 28 pt short rule, sources, EARLIER UPDATES with short rule. 0.75 pt hairline marker in the left margin while open.", "§3 single-open and expanded marker · §8 text rules"),
 ("03", "earlier-updates", "gl-04 · Earlier updates opened", "Timeline with node times hung in a 64 pt column; cross-day times would split into two lines.", "§4 Earlier updates · §8"),
 ("04", "collapsed-header-yesterday", "Collapsed masthead + Yesterday (North America)", "After scrolling, the masthead collapses to one centred edition line with a 0.5 pt rule; settings icon stays right. Correction / Corrected in accent; Follow-up in meta colour. Divider with 0.75 pt rule above.", "§2 dividers · §5 corrections · §6 collapsed state · §7 accent whitelist"),
 ("05", "quiet-day-end", "Quiet day end (Europe)", "First item open: minor correction note in italic (synthesized italic in this prototype). 72-hour fallback adds the Dec 11 divider; list ends with ■.", "§2 fallback · §5 minor correction"),
 ("06", "edition-menu", "Edition pull-down menu", "Web imitation of the native iOS pull-down menu.", "§6 edition switching"),
 ("07", "settings", "Settings half sheet", "Unchanged from v1 apart from colours.", "§6 settings"),
 ("08", "text-size-ax3", "Text size AX3 (North America)", "Edition row capped (prototype control, default 26 pt); date moves to its own centred line; body falls back to left alignment at AX sizes.", "§6 large sizes · §8 AX fallback"),
 ("09", "text-size-xxxl", "Text size xxxLarge (North America)", "The first size where the masthead splits into two centred lines.", "§6 · §12"),
]
def b64(p): return base64.b64encode(open(p, "rb").read()).decode()
today = datetime.date.today().isoformat()
commit = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
css = """@page{size:A4 landscape;margin:12mm}
body{margin:0;font:11pt/1.45 Inter,Helvetica,Arial,sans-serif;color:#26251F}
h1{font:600 26pt/1.15 'Source Serif 4',Georgia,serif;margin:0 0 6mm}
h2{font:600 17pt/1.2 'Source Serif 4',Georgia,serif;margin:0 0 3mm}
.pg{page-break-after:always;height:184mm;display:grid;grid-template-columns:1fr 1fr 80mm;gap:6mm;align-items:start}
.pg:last-child{page-break-after:auto}
.shot{text-align:center;font-size:9pt;color:#6F695E}
.shot img{height:172mm;width:auto;display:block;margin:0 auto 2mm;border:0.3mm solid #DDD6C8;border-radius:5mm}
.num{font:600 34pt/1 'Source Serif 4',Georgia,serif;color:#9A4A36;margin-bottom:3mm}
.k{font-size:8.5pt;text-transform:uppercase;letter-spacing:.6pt;color:#6F695E;margin:4mm 0 1mm}
.cover{page-break-after:always}
.cover p{max-width:200mm;margin:0 0 3mm}
table{border-collapse:collapse;margin-top:4mm;font-size:10pt}td{border-top:0.3mm solid #DDD6C8;padding:1.5mm 4mm 1.5mm 0;vertical-align:top}
.warn{border-left:1mm solid #9A4A36;padding-left:4mm}"""
html = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>",
 "<section class='cover'><h1>VERSO · High-fidelity mockups for review</h1>",
 f"<p>Prototype v2 · Spec v1.4 draft · Sample set v2 · Generated {today} from repository commit {commit}.</p>",
 "<p>Temporary review file. The source images are in <b>design/mockups/v2/</b> of the VERSO repository; the interactive prototype source is in <b>design/prototypes/</b>. Each page shows one screen in light mode (left) and dark mode (right), at iPhone 393 × 852 pt.</p>",
 "<p class='warn'><b>Fonts:</b> Source Serif 4 is the real embedded font. Interface text (times, labels, sources) uses Inter as a stand-in for SF Pro. Hyphenation here comes from the browser; on iPhone it comes from TextKit and will differ slightly.</p>",
 "<p class='warn'><b>Content:</b> all news items are fictional sample content, not real news. Sources are placeholder names.</p>",
 "<table>" + "".join(f"<tr><td><b>{n}</b></td><td>{t}</td></tr>" for n, _, t, _, _ in PAGES) + "</table></section>"]
for n, slug, title, what, spec in PAGES:
    L = os.path.join(M, f"{n}-{slug}-light.png"); D = os.path.join(M, f"{n}-{slug}-dark.png")
    html.append(f"<section class='pg'><div class='shot'><img src='data:image/png;base64,{b64(L)}'>Light · {n}-{slug}-light.png</div>"
                f"<div class='shot'><img src='data:image/png;base64,{b64(D)}'>Dark · {n}-{slug}-dark.png</div>"
                f"<div><div class='num'>{n}</div><h2>{title}</h2><div class='k'>What it shows</div><div>{what}</div><div class='k'>Spec sections</div><div>{spec}</div></div></section>")
html.append("</body></html>")
tmp = "/tmp/review-mockups.html"; open(tmp, "w").write("".join(html))
out = os.path.join(ROOT, "review/REVIEW-MOCKUPS.pdf")
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{tmp}');await p.waitForTimeout(500);await p.pdf({{path:'{out}',format:'A4',landscape:true,printBackground:true,margin:{{top:'12mm',bottom:'12mm',left:'12mm',right:'12mm'}}}});await b.close();}})();"""
open("/tmp/pdf.js", "w").write(js)
subprocess.run(["node", "/tmp/pdf.js"], check=True, cwd="/tmp")
print(out, os.path.getsize(out) // 1024, "KB")
