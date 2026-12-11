# 设计

| 目录 | 内容 | 状态 |
| --- | --- | --- |
| `prototypes/` | 可交互原型（规格书 v1.4 + 样本 v2）：`index.html` 由 `tools/build-prototype.py` 从 `src/index.template.html` 和 `docs/samples/*.json` 生成，勿直接编辑 | v2，待真机验证 |
| `mockups/` | 原型截图。`v2/` 为当前版本（浅色 + 深色各 9 张，`tools/shoot-mockups.js` 生成，含单条展开补偿检查 `check.json`）；根目录为 v1 | v2 |
| `r3/` | 视觉方向研究的 R3 样张（字体对比、方向样张、展开标记） | 完成 |
| `color/` | 配色研究（双方方案并排） | 完成，选定 G1 |
| `fonts/` | 开源字体文件与 SIL OFL 授权 | 选定 Source Serif 4；原型用其拉丁子集 `prototypes/src/fonts/SourceSerif4-subset.woff2` |
| `tokens/` | 验证后定稿的 Design Tokens | 未开始 |

## 原型说明

- 评审用 PDF：`review/REVIEW-MOCKUPS.pdf`（由截图生成，`tools/build-review-mockups.py`）。
- 打开方式：Claude 上的私有链接（见决策日志 D-18），或下载 `prototypes/index.html` 用 iPhone Safari 打开。
- 三套版别对应三份样本；每套版别使用样本里的模拟设备时间（North America / Global 为 Dec 9 18:30，Europe 为 Dec 13 10:00）。
- 已实现（v2）：方向 C 居中报头与双线，随滚动收缩为居中单行；大字号下版别与日期自动分两行；G1 配色；Source Serif 4 内嵌；正文两端对齐 + 浏览器断词、导语小型大写、旧式数字，AX 字号回退左对齐；单条展开与上方补偿（实测被点击标题位移 0 像素），展开时左侧发丝竖线；EARLIER UPDATES 短线与 64pt 悬挂时间；其余同 v1（版别菜单、按压反馈、视口规则、日期分隔、72 小时补足、■、设置面板、深浅模式、xSmall–AX5、减弱动态效果、VoiceOver 标签）。
- 隐藏调参面板：在 iPhone 上长按字标 `VERSO`，宽屏上点画面左侧按钮。可调弹簧时长、正文淡入延迟、版别行封顶字号、设置图标、`■` 对齐、12/24 小时制、首次离线状态。
- 字体：衬线字体为真实的 Source Serif 4；界面文字在 Apple 设备上是 SF Pro，其他设备用系统无衬线体代替。更正说明的斜体在原型中由浏览器合成，App 会内嵌 Source Serif 4 Italic。
- 与原生 App 的差异：字号缩放按正文比例近似，不是逐级的系统 Dynamic Type 表；版别菜单与设置面板是网页仿制；无“增强对比度”变体（色值未定）；新条目淡入（第 9 节）未模拟。
