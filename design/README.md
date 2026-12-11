# 设计

| 目录 | 内容 | 状态 |
| --- | --- | --- |
| `prototypes/` | 可交互原型（规格书 v1.3 + 样本 v2）：`index.html` 由 `tools/build-prototype.py` 从 `src/index.template.html` 和 `docs/samples/*.json` 生成，勿直接编辑 | v1，待真机验证 |
| `mockups/` | 高保真首页样稿截图（浅色 + 深色各 8 张），由原型导出 | v1 |
| `r3/` | 视觉方向研究的 R3 样张（字体对比、方向样张） | R3a 已出 |
| `fonts/` | 候选开源字体文件与 SIL OFL 授权 | Newsreader、Source Serif 4、Literata |
| `tokens/` | 验证后定稿的 Design Tokens | 未开始 |

## 原型说明

- 评审用 PDF：`review/REVIEW-MOCKUPS.pdf`（由截图生成，`tools/build-review-mockups.py`）。
- 打开方式：Claude 上的私有链接（见决策日志 D-18），或下载 `prototypes/index.html` 用 iPhone Safari 打开。
- 三套版别对应三份样本；每套版别使用样本里的模拟设备时间（North America / Global 为 Dec 9 18:30，Europe 为 Dec 13 10:00）。
- 已实现：双层报头随滚动连续收缩；版别原生风格下拉菜单与 0.25s 交叉淡化；手风琴多开、临界阻尼弹簧、正文淡入延迟；以被点击行为锚点的视口规则；4% 按压反馈（滚动即取消）；`Earlier updates` 时间线；元信息折行时行首 `·` 隐藏；日期分隔与 72 小时补足规则；`■` 结束；设置半屏面板（Appearance / Text Size / Language + 页脚）；深浅模式；Text Size xSmall–AX5；减弱动态效果；VoiceOver 标签。
- 隐藏调参面板：在 iPhone 上长按眉标 `VERSO`，宽屏上点画面左侧按钮。可调展开 / 收起弹簧时长、正文淡入延迟、版别主行封顶字号、设置图标样式、`■` 对齐、12/24 小时制、首次离线 `No connection.` 状态。
- 字体：Apple 设备上标题为 New York、正文为 SF Pro（系统字体，不内嵌）。其他设备用 Source Serif 4（SIL OFL，见 `src/fonts/`）和系统无衬线体代替，所以 `mockups/` 截图里的字形不是最终效果，字形须在 iPhone 上看。
- 与原生 App 的差异：字号缩放按正文比例近似，不是逐级的系统 Dynamic Type 表；版别菜单与设置面板是网页仿制；无“增强对比度”变体（色值未定）；新条目淡入（第 9 节）未模拟。
