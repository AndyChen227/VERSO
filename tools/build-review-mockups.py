#!/usr/bin/env python3
"""把 design/mockups/ 的高保真截图合成一份带说明的 PDF（review/REVIEW-MOCKUPS.pdf），供 Gemini 在 NotebookLM 阅读。
临时评审文件，正式图片以 design/mockups/ 为准。用法：python3 tools/build-review-mockups.py（需要 Playwright）"""
import os, subprocess, json, base64, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = os.path.join(ROOT, "design/mockups")
PAGES = [
 ("01", "home-global", "Home · Global edition, busy day", "First screen at default text size (Large). Expanded two-layer masthead: VERSO eyebrow + “Global ⌄”; settings icon aligned with the edition line. Collapsed cards show headline + meta line only.", "§2 list rules · §3 card · §6 masthead · §8 type scale · §12 “at least 5 headlines on first screen”"),
 ("02", "expanded-full-card", "Full-load card gl-04 expanded", "Facts 117 words + context 43 words + sources + “Earlier updates” row. The card is taller than one screen, so the viewport moved only until the tapped headline sits just under the collapsed bar (anchor rule).", "§3 fields and spacing · §3.4 viewport rule · §4 follow-up first-sentence recap"),
 ("03", "earlier-updates", "gl-04 · Earlier updates opened", "Timeline of 4 earlier nodes, newest first, each with time (Medium, tertiary) + one paragraph (secondary). Same-day nodes show time only.", "§4 Earlier updates · §8 type for timeline"),
 ("04", "collapsed-header-yesterday", "Collapsed masthead + Yesterday divider (North America)", "After scrolling, the masthead collapses to one line “North America ⌄” with a hairline below; settings icon stays on the same line. Shows Corrected label (accent) and a Follow-up label (meta colour) on the original rail-strike card.", "§2 date dividers · §5 corrections · §6 collapsed state · §7 accent whitelist"),
 ("05", "quiet-day-end", "Quiet day end of list (Europe, Sun Dec 13 10:00)", "Only 3 items within 24 hours, so the list extends to 5 within the 72-hour limit, adding a “Dec 11” divider. The list ends with the ■ mark (leading). Top item shows a non-numeric minor Correction.", "§2 fallback (72 h, v1.3) · §2 end mark · §5 minor correction"),
 ("06", "edition-menu", "Edition pull-down menu", "Web imitation of the native iOS pull-down menu, opened under ⌄. Current edition carries a check mark. No accent colour inside the menu. On device, the native UIMenu will be used.", "§6 edition switching · §7 accent whitelist"),
 ("07", "settings", "Settings half sheet", "Medium-detent sheet with grabber, three items only: Appearance (System / Light / Dark), Text Size (single-colour slider, follows system by default), Language (English). Footer: “VERSO · Version 1.0 · Privacy Policy”.", "§6 settings · §7 colour"),
 ("08", "text-size-ax5", "Largest text size AX5 (Global)", "All text scaled to AX5 by body ratio (approximation of Dynamic Type). Edition line capped at 48 pt; no truncation; meta line stays readable.", "§8 large sizes · §10 accessibility · §12 AX1–AX5 wrapping"),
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
 f"<p>Prototype v1 (after review round 1, decision D-19) · Spec v1.3 · Sample set v2 · Generated {today} from repository commit {commit}.</p>",
 "<p>Temporary review file. The source images are in <b>design/mockups/</b> of the VERSO repository; the interactive prototype source is in <b>design/prototypes/</b>. Each page shows one screen in light mode (left) and dark mode (right), at iPhone 393 × 852 pt.</p>",
 "<p class='warn'><b>Fonts:</b> these screenshots were rendered without Apple’s New York and SF Pro. Headlines use Source Serif 4 and text uses Inter as stand-ins. Do not review letterforms; they are verified on iPhone.</p>",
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
