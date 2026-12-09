# 真实内容样本

用于高保真样稿与排版压力测试的英文样本。规格书 v1.2 定稿后由 Claude 撰写，v2 已按 Gemini 破坏性检查修订。

> **全部为虚构内容，不是真实新闻。** 仓库在项目期间公开，所以事件、数字、引述均为编造，不出现真实人名；信源用 `Wire Service A`、`Business Daily` 这类占位名，不把编造内容挂到真实媒体名下。占位名比真实媒体名（如 `Reuters · FT`）略长，信源行的排版因此偏保守。

## 文件

| 文件 | 场景 | 覆盖 |
| --- | --- | --- |
| `01-normal-day-north-america.json` | 普通日，North America，Wed Dec 9 18:30 | 普通条目；带背景的条目；跨两天的续报 + `Earlier updates`（首报 Dec 7 已出窗口，仍在时间线里）；轻微勘误原地改；重大反转勘误新条 + 原卡 `Corrected`；70 字符长标题；`Yesterday` 分隔 |
| `02-busy-day-global.json` | 大事扎堆日，Global，Wed Dec 9 18:30 | 窗口内 25 条；同一事件首报 + 四次续报（中间续报同时带 `Follow-up` 与 `Earlier updates`）；满载长卡 gl-04（117 词事实 + 43 词背景 + 4 个节点）；轻微勘误；40 字符短标题与 70 字符长标题混排；长短信源混排；`Yesterday` 分隔；窗口外 1 条被排除 |
| `03-quiet-day-europe.json` | 平淡日，Europe，Sun Dec 13 10:00 | 24 小时内仅 3 条 → 在 72 小时上限内补足到 5 条，出现 `Dec 11` 分隔；第 6 条不应出现；非数字类轻微勘误 |
| `SAMPLES.md` | 自动生成 | 三份样本按首页顺序排好，含分隔、标签、长度校验，供阅读与评审 |

## 字段

`id`、`event_id`（同一事件的条目共用）、`published_at`（设备本地时间）、`headline`、`facts`、`context`（可选）、`sources`、`earlier_updates`（续报条的完整时间线）、`correction`（本条带 `Correction` 标签）、`corrected`（原卡带 `Corrected` 标签）、`correction_note`（轻微勘误的更正说明）、`test_note`（故意越过软限的测试意图）。`Follow-up` 标签不写在数据里，由脚本按"同一事件有更晚条目"推导，和 App 的逻辑一致。

## 校验

```
python3 tools/check_samples.py
```

按规格书第 3、4 节的长度规则检查（标题 45–65 字符、硬上限 70；核心事实 60–100 词、硬上限 120；背景 25–45 词；时间线节点 25–50 词），超硬上限报错退出；同时计算 24 小时窗口、补足规则、日期分隔和标签，生成 `SAMPLES.md`。改完样本后再运行 `tools/build-review-bundle.sh`，样本会一起进入 `REVIEW-BUNDLE.md`。
