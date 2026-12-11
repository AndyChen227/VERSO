# VERSO · Claude 工作规范

> 本文件给 Claude Code 读。仓库公开，**不得写入任何密钥、账号、Token 或个人信息**。

## 协作分工（沿用项目原有方式，见决策日志 D-01）

- **前期方案共同参与**：产品规则、交互视觉等方案由 Claude 与 Gemini 共同讨论，不预先分工。
- **Claude**：主导视觉交互方案、文档与原型制作、文案定调；负责落地修改、维护决策日志。
- **Gemini**：审美评审与挑刺、信源与打分方面的意见。
- **Andy爸爸 拍板**：双方意见冲突时由 Andy爸爸 决定。
- **阶段确认**：每个阶段的结论明确列出，经 Andy爸爸 确认后才进入下一部分。Claude 与 Gemini 可以自动来回讨论，但不能替 Andy爸爸 确认阶段结论。
- 双方要深入质疑、避免相互吹捧；问题收敛时必须明确说出来。
- 重要决策写入 [`docs/decisions/decision-log.md`](docs/decisions/decision-log.md)。

## 直接调用 Gemini（本机 Gemini CLI）

Gemini CLI 装在 Andy爸爸 的 Mac 上，已登录。在仓库根目录运行，Gemini 可以直接读仓库里的文件，不再需要 NotebookLM 或人工转话。

> **只在 Mac 上调用**：仅当工作目录是 Andy爸爸 Mac 上的 `~/Desktop/Andy-AA/VERSO` 时才调用 `gemini`。云端或其他电脑上的线程没有 Gemini CLI，不要调用；需要 Gemini 评审时，请交给 Mac 上的线程。

```bash
# 深度评审（默认模型）
gemini -p "你是 VERSO 项目的审美评审。请读 docs/specs/xxx.md 和 design/xxx.pdf，按 必改 / 建议 / 认可 三类给出意见，每条注明文件与位置。"

# 快速确认、小问题
gemini -m gemini-3.5-flash-lite -p "……"
```

调用要点：

- 提示里写清评审对象的**文件路径**，让 Gemini 自己读，不要把大段内容粘进提示。
- 要求 Gemini 只读不改：评审不修改仓库文件。
- 一次评审一个主题，便于逐条核对。

## 对话过程要公开给 Andy爸爸

- 每次调用 Gemini，都在线程里把**发给 Gemini 的提示原文**和 **Gemini 的回复原文**展示给 Andy爸爸，不能只给总结。
- 同时存档到仓库：`docs/reviews/YYYY-MM-DD-<主题>-gemini.md` 里保留每一轮的提示原文与回复原文（多轮按顺序记录），之后再附 Claude 的逐条核对表。

## 处理 Gemini 的意见

1. **逐条核实**：Gemini 常误读事实、页码、字号等细节，每条意见先对照原文件核实，标注「成立 / 部分成立 / 不成立」及依据。
2. 成立的意见由 Claude 修改落地；有分歧的点可以再问 Gemini 一轮，仍不一致就列给 Andy爸爸 拍板。
3. **评审存档**：每次评审存为 `docs/reviews/YYYY-MM-DD-<主题>-gemini.md`，包含每轮提示与回复原文和逐条核对表，格式参照已有评审记录。
4. 向 Andy爸爸 汇报时，列出最终方案、Gemini 提了什么、改了什么、哪些没采纳及原因。

## 其他约定

- 与 Andy爸爸 沟通用中文。
- 更新文档后用 `tools/build-review-bundle.sh` 重新生成 `REVIEW-BUNDLE.md`。
