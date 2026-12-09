# 文档索引

## 规格书（docs/specs/）

| 文档 | 版本 | 状态 | 日期 |
| --- | --- | --- | --- |
| [交互视觉需求规格书](specs/interaction-visual-spec-v1.3.md) | v1.3 | 待 Andy爸爸 确认（v1.2 + 两条细则） | 2026-12-09 |
| [交互视觉需求规格书](specs/interaction-visual-spec-v1.2.md) | v1.2 | 已确认定稿 | 2026-12-09 |
| [交互视觉需求规格书](specs/interaction-visual-spec-v1.1.md) | v1.1 | 已被 v1.2 替代 | 2026-12-09 |
| [交互视觉需求规格书](specs/interaction-visual-spec-v1.0.md) | v1.0 | 已被 v1.1 替代 | 2026-12-09 |

## 决策日志（docs/decisions/）

- [decision-log.md](decisions/decision-log.md)：全部关键决策，按时间正序排列，最新在最下。

## 评审记录（docs/reviews/）

- 命名：`YYYY-MM-DD-<文档>-<版本>-<评审人>.md`，如 `2026-12-09-spec-v1.0-gemini.md`。
- 每份记录写明：评审意见原文要点、Claude 的回应（接受 / 反驳及理由）、最终结论。

## 其他目录

- `docs/content/`：消息生成规则与简报体文风规范，当前冻结。
- `docs/samples/`：英文内容样本 v2（虚构），三份 JSON + 自动生成的 `SAMPLES.md`，已按 Gemini 破坏性检查修订。
- `design/`：高保真样稿、可交互原型、Design Tokens。
- `app/`：iOS 工程，尚未开始。

## 维护规则

1. 规格书每次修订另存新版本文件（如 `interaction-visual-spec-v1.1.md`），旧版本保留不删。
2. 任何经 Andy爸爸 确认的决定、或推翻旧决定的改动，当天写入决策日志，注明被替代的条目。
3. 每次更新规格书、决策日志或评审记录后，运行 `tools/build-review-bundle.sh` 重新生成根目录的 `REVIEW-BUNDLE.md`。
4. 冻结的议题（如消息生成规则）在日志中标注「冻结」，重启时新增条目，不改旧条目。
