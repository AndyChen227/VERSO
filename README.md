# VERSO

（项目早期工作名：静报 / BRIEF）

面向希望摆脱手机依赖、但仍需获取信息的用户的极简纯文字新闻 iOS App。核心理念：Save Time，反多巴胺（无图片、无广告、无评论、无推送红点、无下拉刷新）。

## 当前阶段

视觉先行：先锁定交互视觉规范，再做真实样本与高保真稿。消息生成规则（信源、打分、聚类、测试脚本）暂时冻结。

## 文档

| 目录 | 内容 |
| --- | --- |
| [`docs/specs/`](docs/specs/) | 正式需求规格书，每次修订保留版本号 |
| [`docs/decisions/`](docs/decisions/) | 决策日志：按时间记录每项关键决定、理由与被否方案 |
| [`docs/reviews/`](docs/reviews/) | 评审记录：Gemini 审阅意见、Andy爸爸 Review 结论 |
| [`docs/content/`](docs/content/) | 内容规则：消息生成规则、简报体文风规范（当前冻结） |
| [`review/`](review/) | 临时评审文件：给 Gemini 阅读的截图 PDF |
| [`docs/samples/`](docs/samples/) | 英文内容样本（虚构）：用于高保真稿与排版压力测试，`SAMPLES.md` 为排好的阅读版 |
| [`design/`](design/) | 高保真样稿、可交互原型、Design Tokens |
| [`app/`](app/) | iOS 工程（尚未开始） |

## 协作方式

- Claude 与 Gemini 共同参与全部前期方案，不预先分工；意见冲突时由 Andy爸爸 拍板。
- 每个子项目收敛后先形成正式文档，交 Andy爸爸 Review 确认，再进入下一步。
- 所有过程文档都放在本仓库，并持续维护决策日志。

## 给 Gemini 的直读链接

- **一个链接读全部（推荐）**：https://raw.githubusercontent.com/AndyChen227/VERSO/main/REVIEW-BUNDLE.md  合并了当前规格书、决策日志、最新评审记录和内容样本，每次更新文档后由 `tools/build-review-bundle.sh` 重新生成。
- **高保真截图（PDF）**：`review/REVIEW-MOCKUPS.pdf`，全部截图加说明，下载后作为来源上传；由 `tools/build-review-mockups.py` 生成。

- 规格书（当前 v1.3 定稿）：https://raw.githubusercontent.com/AndyChen227/VERSO/main/docs/specs/interaction-visual-spec-v1.3.md
- 最新评审记录：https://raw.githubusercontent.com/AndyChen227/VERSO/main/docs/reviews/2026-12-10-prototype-v1-gemini.md
- 决策日志：https://raw.githubusercontent.com/AndyChen227/VERSO/main/docs/decisions/decision-log.md

> 仓库在项目进行期间公开，以便 Gemini 读取；项目完成后改回私有。不要在仓库中存放任何密钥、账号或个人信息。
