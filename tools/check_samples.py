#!/usr/bin/env python3
"""校验 docs/samples/*.json 的字段长度是否符合规格书 v1.2 第 3、4、8 节，并生成 docs/samples/SAMPLES.md。
用法：python3 tools/check_samples.py   （有硬错误时退出码为 1）"""
import json, re, sys, glob, os
from datetime import datetime, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def words(s): return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-%$,/]*", s))
LIMITS = {  # (软下限, 软上限, 硬上限)
    "headline": (45, 65, 70, "chars"),
    "facts": (60, 100, 120, "words"),
    "context": (25, 45, 45, "words"),
    "node": (25, 50, 50, "words"),
}
def measure(kind, text):
    lo, soft, hard, unit = LIMITS[kind]
    n = len(text) if unit == "chars" else words(text)
    if n > hard: return n, "ERROR"
    if n < lo or n > soft: return n, "warn"
    return n, "ok"

def fmt_time(dt): return dt.strftime("%H:%M")
def divider(dt, now):
    d = (now.date() - dt.date()).days
    if d == 0: return None
    if d == 1: return "Yesterday"
    return dt.strftime("%b ") + str(dt.day)

errors = 0
out = ["# VERSO 样本合集（自动生成，勿直接编辑）", "",
       "> **FICTIONAL SAMPLE CONTENT — NOT REAL NEWS.** 以下全部为虚构的排版测试样本，事件、数字与引述均为编造，仅用于验证规格书 v1.3 的排版与交互。", "",
       "源文件：`docs/samples/*.json`；校验脚本：`tools/check_samples.py`。长度单位：标题按字符，正文按英文词。", ""]
for path in sorted(glob.glob(os.path.join(ROOT, "docs/samples/*.json"))):
    data = json.load(open(path))
    now = datetime.fromisoformat(data["now"])
    items = sorted(data["items"], key=lambda x: x["published_at"], reverse=True)
    window_start = now - timedelta(hours=24)
    in_window = [i for i in items if datetime.fromisoformat(i["published_at"]) > window_start]
    # 规格书 v1.3 §2：不足 5 条时向前补足，但最多回溯 72 小时；72 小时内一条都没有时只显示最近 1 条
    lookback = [i for i in items if datetime.fromisoformat(i["published_at"]) > now - timedelta(hours=72)]
    shown = in_window if len(in_window) >= 5 else (lookback[:5] if lookback else items[:1])
    later_event = {}
    for i in items:
        if i.get("event_id"):
            later_event.setdefault(i["event_id"], []).append(i["published_at"])
    out += [f"## {data['title']}", "", f"版别：`{data['edition']}` · 设备当前时间：{now.strftime('%a %b %d, %Y %H:%M')} · 首页显示 {len(shown)} 条（24 小时内 {len(in_window)} 条）", "", data.get("covers", ""), ""]
    last_div = "__start__"
    for it in shown:
        dt = datetime.fromisoformat(it["published_at"])
        div = divider(dt, now)
        if div != last_div and div:
            out += [f"**—— {div.upper()} ——**", ""]
        last_div = div
        labels = []
        if it.get("corrected"): labels.append("Corrected")
        if it.get("correction"): labels.append("Correction")
        if it.get("event_id") and any(t > it["published_at"] for t in later_event[it["event_id"]]): labels.append("Follow-up")
        meta = " · ".join([fmt_time(dt)] + labels)
        checks = []
        for kind, text in [("headline", it["headline"]), ("facts", it["facts"])] + ([("context", it["context"])] if it.get("context") else []):
            n, st = measure(kind, text); checks.append(f"{kind} {n} {st}")
            if st == "ERROR": errors += 1; print(f"ERROR {os.path.basename(path)} {it['id']} {kind} {n}")
            elif st == "warn" and it.get("test_note"): checks[-1] += "（故意）"
            elif st == "warn": print(f"warn  {os.path.basename(path)} {it['id']} {kind} {n}")
        out += [f"### `{it['id']}` {it['headline']}", "", f"`{meta}`", "", it["facts"], ""]
        if it.get("context"): out += [f"*{it['context']}*", ""]
        if it.get("correction_note"): out += [it["correction_note"], ""]
        out += [f"<sub>{' · '.join(it['sources'])}</sub>", ""]
        if it.get("earlier_updates"):
            out += ["**Earlier updates**", ""]
            for node in sorted(it["earlier_updates"], key=lambda x: x["at"], reverse=True):
                ndt = datetime.fromisoformat(node["at"])
                stamp = fmt_time(ndt) if ndt.date() == dt.date() else ndt.strftime("%b ") + str(ndt.day) + ", " + fmt_time(ndt)
                n, st = measure("node", node["text"]); checks.append(f"node {n} {st}")
                if st == "ERROR": errors += 1; print(f"ERROR {os.path.basename(path)} {it['id']} node {n}")
                elif st == "warn": print(f"warn  {os.path.basename(path)} {it['id']} node {n}")
                out += [f"- `{stamp}` {node['text']}"]
            out += [""]
        if it.get("test_note"): out += [f"<sub>测试意图：{it['test_note']}</sub>", ""]
        out += [f"<sub>校验：{'；'.join(checks)}</sub>", ""]
    out += ["■", "", "---", ""]
open(os.path.join(ROOT, "docs/samples/SAMPLES.md"), "w").write("\n".join(out))
print(f"{errors} hard errors")
sys.exit(1 if errors else 0)
