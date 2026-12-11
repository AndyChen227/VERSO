# VERSO 评审合集（自动生成，勿直接编辑）

包含：当前规格书 `docs/specs/interaction-visual-spec-v1.3.md`、决策日志、最新评审记录 `docs/reviews/2026-12-10-prototype-v1-andy.md`、进行中的研究（docs/research/）、设计与原型说明 `design/README.md`、内容样本 `docs/samples/SAMPLES.md`。源文件见仓库 docs/ 目录。

---

# VERSO · 交互视觉需求规格书 v1.3

状态：**v1.3 已确认定稿**（在 v1.2 上补两条细则，来自样本破坏性检查；Gemini 复核同意，Andy爸爸 2026-12-09 确认）· 起草：Claude · 评审：Gemini · 2026-12-09

修订记录见文末。标注「候选」的数值仍需高保真与真机验证，验证后以 Design Tokens 形式发布。

本规格书锁定 VERSO（项目早期工作名「静报 / BRIEF」）第一版 iPhone 竖屏端的交互与视觉规则，供高保真样稿与工程实现直接引用。文档用中文撰写，产品界面与全部 UI 文案为英文。标注「候选」的数值须在高保真与真机阶段验证后才能定稿。

## 1 设计原则与已否决设计

VERSO 是一个帮用户省时间的克制工具，界面要像一份印刷精良的现代新闻通讯，而不是一个互联网 App。

**设计原则**

1. **纸面静止**：用户阅读时，页面上任何已出现的内容都不移动、不跳动、不被新内容顶开。
2. **无用户状态**：不记录、不展示已读、未读、已扫过。所有用户在同一时刻看到的页面完全相同。
3. **不暴露更新逻辑**：界面不出现更新时间、更新批次、下次更新等任何信息。架构支持更新间隔缩短到 1 分钟，界面无需改动。
4. **靠排印建立层级**：层级来自字体、字号、留白和极细分割线，不来自色块、卡片边框、图标或颜色。
5. **点缀色极度稀缺**：只出现在白名单的 3 处（见第 7 节），用来标记需要注意的事实，从不用于装饰或吸引点击。
6. **边界感**：列表有明确的终点，读到底就结束，不提供无限下拉或历史归档。
7. **原生手感**：动效、手势、动态字体与无障碍遵循 iOS 原生行为，动效使用高阻尼、无回弹的曲线。

**反多巴胺铁律**：无图片、无广告、无评论区、无推送红点或未读数字、无下拉刷新。

**已否决设计**（任何阶段不得重新引入）

| 已否决设计 | 否决理由 |
| --- | --- |
| 「XX:00 已检查 · 过去 2 小时无重大更新」类空状态文案 | 空话，且暴露更新逻辑 |
| 「下次更新 15:00」「明早 08:00 见」等收尾文案 | 暴露更新逻辑，更新频率变化后会过时 |
| 「此刻已阅毕」「今日已阅毕」 | 依赖已读状态，系统并不知道用户是否读完 |
| 已读柔化、已扫过判定、上次阅读分割线 | 引入用户状态，违背纸面逻辑，误判难以避免 |
| 按更新批次或时段（上午/下午）分段 | 暴露更新逻辑；时段过大时无法定位新内容 |
| 列表折叠（只露最高分 5 条、超过 12 条折叠） | 算法替用户筛选；黑盒按钮制造焦虑 |
| 有新进展时卡片上浮到顶部（方案 A） | 等同变相红点，破坏纸面静止 |
| 新进展合并进较早的续报卡片 | 最新信息被埋在列表中部，用户看不到 |
| 手风琴互斥单开 | 收起上方卡片会让点击目标跳动；无法对照阅读 |
| 首次打开的一次性气泡提示 | 廉价 App 感，改用报头常驻的 `⌄` |
| 设置入口合并进版别面板 | 用户调字号时不会想到点版别；收缩后入口消失 |
| 第一版内置自动翻译 | 多语言排版与文风验证成本过高 |
| 按需下载字体 | 弱网首启会出现字体闪烁重排 |

## 2 信息结构

首页是一条按时间倒序排列的单列新闻流，覆盖过去 24 小时，全部平铺，以 `■` 结束。

**版别与语言**

- 三套版别：`North America`、`Europe`、`Global`。版别决定内容侧重，不是筛选器；版别间的区域比例属于消息生成规则，见第 13 节第二阶段备忘。
- 第一版只有英文。设置中保留语言项的位置，当前只显示 English（见第 6 节）。

**列表规则**

| 规则 | 规格 |
| --- | --- |
| 排序 | 按每条的发布时间倒序，最新在最上。续报条与勘误新条同样按自己的发布时间排序 |
| 时间窗口 | 滚动 24 小时：展示发布时间在过去 24 小时内的条目，超过 24 小时的条目自然从底部退场 |
| 日期分隔 | 只在列表跨越自然日零点处插入，按设备本地时间划分。昨天显示 `Yesterday`，更早显示 `Dec 7` 格式（月份缩写 + 日，不带年份）。今天的内容上方不加分隔 |
| 批次与时段 | 不做任何按更新批次或时段的分隔。每条只带自己的时间戳 |
| 折叠 | 不折叠。24 小时内的条目全部平铺 |
| 结束标记 | 列表末尾放一个排印符号 `■`，不配任何文字。实心方块约 8×8pt，`text.tertiary` 色，默认与版心左边线对齐（leading），水平居中作为样稿阶段的对比方案。上下留足空白（候选：上 48pt、下 64pt + 底部安全区），避免看起来像杂点或加载异常 |
| 下拉 | 无下拉刷新，无无限加载，无历史归档 |

**24 小时内条目过少的兜底**

- 不出现任何空状态文案。
- 当 24 小时窗口内不足 5 条时，窗口自动向前延伸，直到首页有最近的 5 条，但最多回溯到 72 小时前。72 小时内仍不足 5 条时，只显示这些条目，以 `■` 结束，不为凑数去取更旧的新闻。72 小时覆盖一个周末（周五晚到周一早约 60 小时）。
- 72 小时内一条都没有时（版别长期停更等极端情况），只显示最近的 1 条，上方照常显示日期分隔。
- 向前延伸出来的条目，上方照常显示对应的日期分隔（`Yesterday` 或 `Dec 7`），让用户知道这是较早的内容。
- 首次安装且离线、没有任何缓存时，见第 9 节。

## 3 单条卡片

每条新闻在列表中默认只显示标题和一行元信息；点击后原地展开正文，不跳转页面。卡片没有边框和底色，条目之间只用一条极细分割线区隔。

**字段与显示位置**

| 字段 | 收起态 | 展开态 | 内容边界（默认字号下的写作约束） |
| --- | --- | --- | --- |
| 标题 Headline | 显示 | 显示，位置不变 | 45–65 字符，硬上限 70；直给结论 |
| 元信息行 | 显示于标题下方 | 显示，位置不变 | 时间戳 + 标签（`Follow-up` / `Correction` / `Corrected`） |
| 核心事实 | 隐藏 | 显示 | 60–100 词，上限 120；单段 |
| 背景 / 影响 | 隐藏 | 显示于核心事实之后，次级颜色 | 25–45 词；可选，事实已自明时留空 |
| 信源 | 隐藏 | 显示于正文末尾 | 1–3 个媒体名，以 `·` 分隔，如 `Reuters · FT` |
| Earlier updates | 隐藏 | 仅续报条显示，见第 4 节 | 每个节点 25–50 词 + 时间 |

**元信息行**

- 时间戳显示设备本地时间，格式跟随系统 12/24 小时制（如 `14:20` 或 `2:20 PM`）。日期由列表中的日期分隔线表达，时间戳本身不带日期。
- 标签放在时间戳之后，用 `·` 分隔，如 `14:20 · Follow-up`。一条卡片最多同时出现两个标签，顺序为 `Corrected` 在前、`Follow-up` 在后。
- 元信息行不显示信源，信源只在展开后出现，保持收起态列表的节奏。
- 折行规则：分隔符 `·` 归属于它后面的标签，两者作为一个整体折行；折到新行行首时该 `·` 不显示。例如 AX5 下显示为第一行 `09:15 · Corrected`、第二行 `Follow-up`，任何一行都不出现孤立的 `·`。

**手风琴行为**

1. 点击标题或元信息行任意位置切换展开与收起，整张卡片的可点区域高度不小于 44pt。
2. **允许多条同时展开**。展开一条不影响其他卡片的状态。
3. 展开时，标题与元信息行在屏幕上的位置不动，正文从其下方展开，只推动下方内容；收起时同理。
4. **视口规则**：以「被点击的那一行」为锚点。展开后新出现的内容若底部超出屏幕可视区，视口柔和上推到恰好完整露出它的底部，不额外多滚；若新出现的内容连同锚点行高于一屏，则只上推到锚点行贴近顶栏下沿为止。点击卡片标题时，锚点是标题；点击 `Earlier updates` 时，锚点是 `Earlier updates` 这一行，新出现的内容是时间线。收起时视口不移动。
5. 冷启动时所有卡片恢复收起；App 从后台切回前台时保持原有展开状态。
6. 无已读态：展开、收起不改变卡片的任何视觉样式。
7. **按压反馈**：手指按下时整张卡片区域叠加一层 `text.primary` 4% 透明度的底色，松手后 0.15s 淡出。按下后若手指开始滚动，按压反馈立即取消，不触发展开。这是唯一允许的瞬时触摸反馈，不留下任何状态。

**展开动效（候选参数，须真机调参）**

| 参数 | 候选值 | 说明 |
| --- | --- | --- |
| 展开曲线 | 临界阻尼弹簧：`spring(duration: 0.42, bounce: 0)` | 无回弹、无过冲 |
| 收起曲线 | `spring(duration: 0.34, bounce: 0)` | 收起比展开略快 |
| 正文淡入 | 透明度 0→1，延迟 0.08s，时长 0.22s，ease-out | 不做位移、不做缩放 |
| 正文淡出 | 透明度 1→0，时长 0.12s，与高度收缩同时开始 | 避免文字在收缩中被裁切 |
| 视口上推 | 与展开同一弹簧曲线同步进行 | 不分两段动画 |
| 触感反馈 | 无 | 不使用 Haptic，避免成瘾式反馈 |
| 减弱动态效果 | 高度变化瞬时完成，正文以 0.2s 交叉淡化出现 | 系统开启 Reduce Motion 时生效 |

## 4 事件线

持续发酵的事件采用「静止的事件线」：每次实质拐点都在列表顶部发一条新的续报条，已有卡片不移动、不合并。

**续报条**

- 只在事件出现实质拐点时发布，按自己的发布时间进入列表顶部。小进展不发。是否构成实质拐点由内容侧判定，界面不设续报数量上限。
- 续报条与普通卡片结构相同，标题独立成立，不加 `Update:` 等前缀。
- 续报条标题必须写明「这是进展」：用表示推进的动作词（如 *agrees, rejects, escalates, responds, extends, ends*），并点名同一主体，让收起态的读者一眼看出它与此前报道的关系。不得写成像全新事件的标题。这是交给内容侧的写作约束，界面上不增加续报标签。
- 核心事实的第一句必须是一句话前情，让没读过此前报道的用户也能看懂（如 “After the Fed paused rate hikes on Tuesday, …”）。
- 续报条的元信息行只显示时间戳，不显示专门的“续报”标签。它与普通新闻的区别只在于展开后底部有 `Earlier updates`。

**Earlier updates（此前进展）**

- 位于续报条展开后的最底部、信源之下，是一行可点击的文字 `Earlier updates`，默认收起。
- 点击后原地展开该事件的完整时间线：按时间倒序，每个节点为时间 + 一句话（25–50 词）。跨天的节点时间带日期（如 `Dec 7, 09:40`）。
- 时间线始终包含该事件自首发以来的全部历史节点，包括已超过 24 小时、已从列表退场的首发与旧续报，按时间倒序排列；节点超过 6 个时依然全部平铺，不再二次折叠。
- 展开动效与视口规则同第 3 节。
- 时间线节点只是文字，不可点击跳转到旧卡片。

**Follow-up 标注**

- 一条卡片只要之后发生过续报，就在元信息行静态加上 `Follow-up`，如 `10:05 · Follow-up`。
- 这是对事实的描述，不是用户状态：所有用户看到的完全一样，也不会因用户点击而消失。
- `Follow-up` 使用元信息同级的颜色，不使用点缀色，不可点击。
- 一条续报条之后又有新的续报时，它同时是续报条和旧卡片：元信息行加 `Follow-up`，展开后底部仍保留自己的 `Earlier updates`，内容停留在它发布时的状态（只含它之前的节点），不随新续报补入新节点。工程实现须覆盖这一组合状态。
- 英文文案采用 `Follow-up`（已确认）。不用 `Updated`：它在英文新闻中常指本文被改写，与勘误语义冲突。

## 5 勘误

勘误分两级处理，列表始终静止，任何内容都不静默删除。

| 情形 | 处理方式 | 原卡片 | 新条 |
| --- | --- | --- | --- |
| 轻微事实修正（数字、名称、措辞，不改变结论） | 原卡片原地改写 | 元信息行加 `Correction`（点缀色）；正文末尾、信源之前加一句更正说明，如 “This story was corrected to fix the vote count.” | 不发 |
| 重大反转或撤回（结论改变或事件不成立） | 在列表顶部发一条新条 | 内容保留不改，元信息行静态加 `Corrected`（点缀色） | 元信息行加 `Correction`（点缀色）；核心事实首句交代更正内容与此前报道，如 “Earlier reports that … were incorrect.” |

- 原卡片在 24 小时窗口内自然停留并到期退场，不提前移除。
- 被更正的原卡片若同时有续报，元信息行显示为 `09:15 · Corrected · Follow-up`。
- `Correction` 和 `Corrected` 是点缀色的三处白名单用途中的两处，标签本身是文字，不依赖颜色传达含义。
- 撤回也走「重大反转」流程，标题直接说明报道不成立，不使用 `Retracted` 等第三种标签。

## 6 报头、版别与设置

顶栏左侧是双层报头，右侧是一个极轻的设置入口；页面下滚后报头收缩为一行，两者都保留且可点击。

**报头结构**

| 状态 | 左侧 | 右侧 |
| --- | --- | --- |
| 展开（列表在顶部） | 第一行：眉标 `VERSO`，全大写、宽字距、小号（字距由 tracking 实现，不在字母间插入空格）；第二行：版别主行 `North America ⌄`，New York 大标题字号 | 设置图标，与版别主行第一行的行高中心对齐 |
| 收缩（下滚后） | 一行 `North America ⌄`，导航栏标题字号，眉标 `VERSO` 隐藏 | 设置图标，与左侧同一行 |

- 收缩行为参照 iOS Large Title：随滚动连续过渡，不额外占用高度，展开态高度与系统大标题区域相当（候选约 52pt 加眉标行，真机实测）。
- 收缩后的 `North America ⌄` 仍可直接点击切换版别，无需滚回顶部。
- 顶栏背景与页面底色相同，不加毛玻璃、不加阴影；收缩态下方出现一条极细分割线，展开态不显示。
- `⌄` 是版别可切换的常驻暗示，使用点缀色，与版别名之间用不换行空格连接，任何字号下都不单独折到下一行。
- 超大字号下版别主行允许折成两行，不截断、不缩小字号；眉标始终一行。版别主行折行时，设置图标仍与第一行对齐，不随折行下移到两行的中间，保证图标位置稳定、与收缩态一致。

**版别切换**

- 点击版别主行任意位置，在 `⌄` 下方弹出系统原生下拉菜单（pull-down menu，已确认），列出 `North America`、`Europe`、`Global`，当前版别带勾选标记。不使用全屏弹窗或带标题的面板。
- 选定后，列表内容以 0.25s 交叉淡化切换到新版别，并回到列表顶部；报头文字同步淡化替换，不做横向滑动（候选，真机验证手感）。
- 版别选择保存在本机，下次打开保持。

**设置入口与设置页**

- 右侧入口为极细线条图标（候选：SF Symbols `slider.horizontal.3` 或 `ellipsis`，Ultralight / Light 字重），颜色与元信息同级，不使用点缀色，可点区域不小于 44×44pt。
- 点击后从底部弹出半屏面板（medium detent，可上拉全屏），只有 3 项：

| 设置项 | 选项 | 默认 |
| --- | --- | --- |
| Appearance | System / Light / Dark | System（跟随系统） |
| Text Size | 跟随系统动态字体；可在 App 内单独调整，范围与系统一致 | 跟随系统 |
| Language | English（第一版唯一选项，保留位置为多语言预留） | English |

- 面板最底部一行 `text.tertiary` 小字：App 名 + 版本号 + `Privacy Policy` 链接：`VERSO · Version 1.0 · Privacy Policy`。App Store 审核指南 5.1.1 要求 App 内可方便找到隐私政策，这一行同时满足该要求。
- 设置页不出现账号、通知、推送、评分引导等任何其他项目。

**首次打开**

- 零引导页，首屏直接显示内容。
- 按系统地区自动选择版别：北美地区进入 `North America`，欧洲地区进入 `Europe`，其余全部进入 `Global`。
- 不出现“可切换版别”等一次性提示，依靠常驻的 `⌄` 自明。

## 7 色彩系统与深浅模式

整个界面只有底色、三级文字灰度、分割线和一个点缀色。下表色值均为**候选值，待高保真与真机验证**；对比度按 WCAG 2.x 公式对应各自底色计算。

| Token | 浅色 | 对比度 | 深色 | 对比度 | 用途 |
| --- | --- | --- | --- | --- | --- |
| `bg.page` | `#F5F1E8` 暖调米纸 | — | `#1B1B1A` 哑光深灰 | — | 页面、顶栏、设置面板底色 |
| `text.primary` | `#26251F` 深炭灰 | 13.6:1 | `#DCD8CF` 柔和浅灰 | 12.1:1 | 标题、核心事实、版别名 |
| `text.secondary` | `#5A564D` | 6.5:1 | `#A8A398` | 6.9:1 | 背景 / 影响、Earlier updates 节点 |
| `text.tertiary` | `#6F695E` | 4.8:1 | `#8C867B` | 4.8:1 | 元信息、信源、日期分隔、`VERSO` 眉标、设置图标、`■` |
| `line.hairline` | `#DDD6C8` | — | `#33322E` | — | 条目间分割线、收缩态顶栏底线 |
| `accent` | `#9A4A36` 低饱和赭红 | 5.5:1 | `#C98C78` | 6.2:1 | 仅限下方白名单 |

- 所有文字色在对应底色上均达到 WCAG AA 正文标准（4.5:1）。
- 不使用纯白 `#FFFFFF` 和纯黑 `#000000`，避免刺眼。
- 层级只通过上述三级灰度实现，不使用透明度叠加（深色模式下透明度文字会发脏）。
- 分割线粗细为 1 物理像素（`1 / displayScale` pt，@3x 屏约 0.33pt）。
- 点缀色色相是否采用赭红，与暖纸底色的暖度一并在高保真阶段定稿。

**点缀色白名单**（白名单之外一律不得使用）

1. `Correction` 标签
2. `Corrected` 标签
3. 版别切换符 `⌄`

设置图标、`Follow-up`、`Earlier updates`、链接式文字、选中态、按压态均不使用点缀色。卡片按压态见第 3 节手风琴行为第 7 条。

**深浅模式**

- 默认跟随系统，设置中可手动覆盖为 Light 或 Dark。
- 切换时使用系统默认过渡，不加自定义动画。
- 系统开启“增强对比度”时，使用一组高对比变体（`text.secondary` 与 `text.tertiary` 向 `text.primary` 靠拢，分割线加深），具体色值在高保真阶段补全。

## 8 英文字体与排印

标题与报头用系统衬线体 New York，其余全部用 SF Pro。两者均为系统字体，不内嵌、不下载，原生支持动态字体。

**字号阶梯**（系统默认字号 Large 下的候选值；每级绑定一个 Dynamic Type 样式随系统缩放）

| 元素 | 字体 | 字号 / 行高 | 字重 | 字距 | 颜色 | 缩放参照 |
| --- | --- | --- | --- | --- | --- | --- |
| 眉标 `VERSO` | SF Pro | 11 / 13pt，全大写 | Semibold | +1.5pt | tertiary | caption2 |
| 版别主行（展开） | New York | 34 / 41pt | Semibold | 默认 | primary（`⌄` 为 accent） | largeTitle |
| 版别（收缩顶栏） | New York | 17 / 22pt | Semibold | 默认 | primary | headline |
| 日期分隔 `Yesterday` | SF Pro | 12 / 16pt，全大写 | Semibold | +1pt | tertiary | caption1 |
| 标题 | New York | 20 / 26pt | Semibold | 默认 | primary | title3 |
| 元信息行 | SF Pro，等宽数字 | 13 / 18pt | Regular（标签 Medium） | 默认 | tertiary（勘误标签为 accent） | footnote |
| 核心事实 | SF Pro | 17 / 26pt | Regular | 默认 | primary | body |
| 背景 / 影响 | SF Pro | 15 / 23pt | Regular | 默认 | secondary | subheadline |
| 信源 | SF Pro | 13 / 18pt | Regular | 默认 | tertiary | footnote |
| `Earlier updates` 及节点 | SF Pro | 15 / 22pt | Medium（节点 Regular） | 默认 | secondary | subheadline |

**版心与间距**（候选，4pt 基准）

- 左右页边距 20pt（leading / trailing），所有文字与分割线共用同一左边线。iPhone 393pt 宽屏幕下正文行宽 353pt，约 55–65 个字符一行。
- 卡片上下内边距各 16pt；标题与元信息行间距 6pt；元信息行与正文间距 12pt；正文段间距 10pt；信源与上方正文间距 12pt。
- 日期分隔上方留白 32pt、下方 8pt，与下方第一条卡片视觉上归为一组。
- 所有方向性数值均使用 leading / trailing 而非 left / right，为未来从右往左排版预留。

**文字排版规则**

- 左对齐（leading），不两端对齐，避免英文词间空隙不均。
- 标题和正文均不自动连字符断词；标题开启均衡换行（避免最后一行只剩一个词），若系统能力不支持则在真机验证后决定。
- 数字在元信息中使用等宽数字（tabular figures），保证时间戳纵向对齐。
- 英文引号使用弯引号 “ ” ’，范围使用 en dash（–）。

**字段边界与多行**

- 内容层：标题 45–65 字符（硬上限 70），核心事实 60–100 词（上限 120），背景 25–45 词（可选），追加节点 25–50 词。目标是默认字号下标题不超过 2–3 行。
- 排版层：不假设标题永远 2 行。标题在 3–4 行、甚至超大字号下 6 行以上时，行高、间距和元信息位置不变，不截断、不省略号、不缩小字号。
- 超大字号（AX1–AX5）下：元信息行按第 3 节折行规则整体折行，行首不出现孤立的 `·`；版别主行可折成两行；版别主行的字号上限在真机实测后封顶，避免占满首屏。
- 字段长度为未来多语言预留余量：西语、法语比英文长 20–30%，排版按这一膨胀率验证不崩。

## 9 内容加载、防跳动与离线态

用户阅读时，新内容绝不插入页面；新条目只在不会打扰阅读的时机安静出现。

**新条目何时出现**

| 时机 | 行为 |
| --- | --- |
| 冷启动 | 先显示本地缓存，后台拉取；拉取完成时若用户仍在列表顶部且未开始滚动，新条目以 0.3s 淡入出现；否则按下方「阅读中」处理 |
| 从后台切回前台 | 同冷启动，卡片展开状态保持 |
| 阅读中（已滚动离开顶部，或有卡片展开） | 新条目暂存不插入，页面完全静止；不显示“有新内容”提示条或数字 |
| 用户自己滚回列表最顶部并停留 | 暂存的新条目在报头下方以 0.3s 淡入出现；已有内容被顺势下推，但不在用户视线中的卡片上方插入 |
| 点击状态栏回顶部 | 系统默认回顶，到达后按上一行处理 |

- 已有卡片的内容更新（如轻微勘误原地改写、新增 `Follow-up` 标注）同样遵守阅读中不变的规则，等到下次安全时机再应用。
- 超过 24 小时的条目退场也只在安全时机发生，阅读中不从底部移除。
- 无任何加载菊花、骨架屏、进度条。拉取过程对用户不可见。

**离线态**

- 有缓存时：安静展示缓存内容，不弹断网提示、不显示横幅或图标。缓存内容同样按滚动 24 小时与「至少 5 条」规则展示。
- 首次安装且无缓存、无网络：报头照常显示，列表区域只显示一行 tertiary 色文字 `No connection.`，网络恢复后自动替换为内容，不需要用户操作。这是全产品唯一允许出现的状态文案。

## 10 无障碍

无障碍属于视觉规范的一部分，高保真与工程阶段按下表验收。

**VoiceOver 朗读**

| 元素 | 朗读内容与顺序 | 特性 |
| --- | --- | --- |
| 卡片（收起） | 标题 → 时间 → 标签（如 “Corrected, Follow-up”）→ “Collapsed” | 按钮；整张卡片为一个焦点 |
| 卡片（展开） | 同上，状态读作 “Expanded”；展开后焦点停在卡片标题，下一步依次进入核心事实、背景、信源 | 焦点不跳回页面顶部 |
| `Earlier updates` | “Earlier updates, collapsed / expanded”；每个节点读作时间 + 内容 | 按钮 |
| 版别主行 | “Edition: North America”，提示 “Double-tap to change edition” | 按钮，弹出菜单 |
| 眉标 `VERSO` | 读作 “Verso”，作为页面标题朗读一次（不逐字母拼读） | 标题 |
| 设置图标 | “Settings” | 按钮 |
| 日期分隔 | “Yesterday” 或完整日期 “December 7” | 标题，可用转子按标题跳转 |
| `■` | “End of list” | 静态文字 |

**其他要求**

- 动态字体支持到 AX5，全部文字不截断、不重叠（见第 8 节）。
- 支持系统“粗体文字”、“增强对比度”、“减弱动态效果”。
- 所有可点击区域不小于 44×44pt。
- 含义不只靠颜色传达：`Correction` 和 `Corrected` 以文字呈现，点缀色只是辅助。
- 新条目淡入时不发送 VoiceOver 公告，不打断用户当前朗读。

## 11 已知约束

| 约束 | 对设计的影响 |
| --- | --- |
| 不在中国大陆区 App Store 上架（新闻类 App 需要互联网新闻信息服务许可） | 无直接视觉影响；其他地区正式上架前仍需确认当地合规要求 |
| 界面不展示任何更新逻辑；架构支持更新间隔从 1 小时缩短到 1 分钟 | 不按批次分段；所有规则只依赖单条的发布时间；防跳动规则在高频更新下同样成立 |
| 第一版只有英文，不做自动翻译 | 字体只用系统 New York + SF Pro；设置中保留 Language 位置 |
| 架构预留多语言与从右往左排版 | 布局只用 leading / trailing；UI 文案全部走本地化资源，不写死；字段长度预留 20–30% 余量 |
| 无图片、无广告、无评论、无推送红点、无下拉刷新 | 见第 1 节，任何新功能不得破坏 |
| 消息生成规则当前冻结 | 样稿与测试用内容由人工撰写的真实样本提供，见第 13 节 |

## 12 待验证项

以下各项在高保真或可交互原型中用真实样本在 iPhone 真机上验证，验证后更新本规格书中的候选值。

| 待验证项 | 验证方式 | 通过标准 |
| --- | --- | --- |
| 报头高度与收缩 | 6.1 英寸与 6.7 英寸真机，默认字号与 AX5 | 首屏至少露出 5 条标题（默认字号）；收缩过程无跳帧 |
| `North America ⌄` 在超大字号下的折行 | AX1–AX5 逐档截图 | `⌄` 不单独成行；不截断 |
| 手风琴展开 / 收起曲线 | 可交互原型，参数可实时调节 | Andy爸爸 与 Gemini 真机确认手感 |
| 多条同时展开时的滚动稳定性 | 展开 3 条以上并快速滚动、快速连点 | 已在视线中的内容不跳动 |
| 底部展开的视口上推 | 展开列表底部卡片与高于一屏的卡片 | 恰好露出正文，无多滚、无二次动画 |
| 版别切换的动效与菜单形态 | 可交互原型 | 切换平静、无弹跳；菜单不显得像工具软件 |
| 浅 / 深色色值与点缀色色相 | 高保真稿真机查看，含室内、户外、夜间低亮度 | 暖纸不显旧、不发黄；深色不发灰 |
| 70 字符标题与 3–4 行标题 | 真实样本中的最长标题 | 长短标题混排时节奏不乱 |
| 设置图标的视觉权重 | 两个候选图标对比 | 一眼可找到，但不抢报头 |
| 结束标记 `■` | 少量（3 条）与大量（20+ 条）两种列表 | 看起来是有意的收尾，而不是异常 |

## 13 已确认事项、第二阶段备忘与后续

**已确认事项**（Andy爸爸，2026-12-09）

1. 原卡片的“有后续”标签采用 `Follow-up`（Claude 与 Gemini 一致）。
2. 第一版只做 iPhone 竖屏；iPad、横屏、桌面小组件放到第二版。
3. 版别切换使用系统原生下拉菜单。
4. 品牌名定为 `VERSO`。

**第二阶段备忘：三版别区域比例**（属于消息生成规则，当前冻结，不在本规格书正文展开）

- 总原则：只设上限，不设下限或目标区间，宁缺毋滥，不为凑比例放宽门槛。
- `Global`：北美 ≤ 20%，欧洲 ≤ 20%；非洲不设单独限制，按统一门槛入选；亚太、中东、拉美不设比例，自然占据剩余空间；纯美国内政不进入。
- `Europe`：北美 ≤ 25%。
- `North America`：美国内政是主体，不剥离；其他地区不设比例，只按全球外溢门槛入选。

**后续步骤**

1. 英文样本 v2 已锁定（`docs/samples/`）。
2. 用同一组样本出高保真首页样稿（浅色 + 深色），并做手风琴与版别切换的可交互原型，完成第 12 节验证。
3. 验证后将候选值定稿为 Design Tokens，发布规格书下一版。

## 修订记录

| 版本 | 日期 | 修改 |
| --- | --- | --- |
| v1.0 | 2026-12-09 | 初稿 |
| v1.1 | 2026-12-09 | 吸收 Gemini 第一轮评审：补齐第 13 节待确认项（版别切换形态、品牌名）；明确 Earlier updates 包含全部历史节点；续报条标题写作约束；视口规则改为以被点击行为锚点，覆盖 Earlier updates 展开；元信息折行规则；卡片按压反馈；设置图标对齐第一行；`■` 尺寸与对齐；设置页页脚含版本号与隐私政策链接 |
| v1.2 | 2026-12-09 | Andy爸爸 确认第 13 节 4 项：`Follow-up`、只做 iPhone 竖屏、原生下拉菜单、品牌名 `VERSO`；全文品牌名替换为 `VERSO`；状态改为已确认定稿 |
| v1.3 | 2026-12-09 | 吸收样本破坏性检查：第 2 节兜底补足最多回溯 72 小时，72 小时内为空时只显示最近 1 条；第 4 节明确中间续报条同时带 `Follow-up` 与自己的 `Earlier updates`；Gemini 复核同意，Andy爸爸 确认定稿 |

---

# VERSO · 决策日志

> 项目早期工作名为「静报 / BRIEF」，D-14 起正式定名 VERSO。历史条目保留当时的原文。

按时间正序记录关键决策。时间为 UTC。每条注明决策内容、理由、被否方案，以及后来被替代的情况（标注「已被 D-xx 替代」）。

状态说明：**生效** / **已替代** / **冻结**

---

## 2026-12-09

### D-01 协作方式（12:12，生效）
- 前期方案（产品规则、消息生成规则、交互视觉）由 Claude 与 Gemini 共同参与、充分讨论，不预先分工。
- 双方意见冲突时由 Andy爸爸 拍板；每个阶段结论列清楚，经 Andy爸爸 确认后才进入下一阶段。
- Andy爸爸 强调：双方要深入质疑、避免相互吹捧，以互联网顶级应用为目标打磨；问题收敛时必须明确说出来。

### D-02 区域视角先做三套（12:19，已被 D-09 替代）
- 美 / 中 / 欧三套版面，不加「全球中立」视角，后续需要再加。
- 前期讨论只聚焦两件事：交互视觉、消息产生策略规则。

### D-03 第一轮产品规则 8 条（12:26，部分已替代）
1. 弹性控量：单批下限 0 条，无新增不出提示；日间上限 6 条，晨间首更上限 10 条（按重要度排序）；扎堆只抬门槛，不破上限。
2. 入选门槛：四维打分（影响广度与深度、不可逆性、时间半衰期、信源权威度）+ 75 分及格线；超限先合并再截断。（打分方式后被 D-05 修订为 S/A/B/C，随后整体冻结）
3. 事件合并：同一主体 + 同一因果链 + 当日时间窗；质变另起新条；同日追加上限 4。（展示方式已被 D-08 替代）
4. 区域侧重而非筛选：本区 75 分、外区 88 分入选；跨区共享 Event ID。
5. 首页全天时间流 +「此刻已阅毕 / 今日已阅毕」收尾。（已被 D-07、D-08 替代）
6. 中文内容字段边界。（已被 D-09 替代）
7. 不设可信度徽章，白名单兜底；匿名信源须明确归因。
8. 已读事件上浮、晚间积压折叠、勘误原地更正。（已被 D-07、D-08 替代）

### D-04 更新频率与测试程序（12:26，频率生效，测试程序冻结）
- 更新改为每小时一次，系统需支持缩短到 30 分钟、10 分钟。
- 美/中/欧切换入口放在左上角。
- 先做一个后台测试程序跑 5–7 天，基于真实数据校准打分；当时约定按「时间预算」控量（日间每小时 ≤ 4 条、滚动 3 小时 ≤ 8 条、晨间 ≤ 10 条）。
- Andy爸爸 强调：交互视觉是项目成功的最关键要素。

### D-05 打分改为 S/A/B/C 离散分级（13:57，冻结）
- 取消百分制，改为 S（跨区必发）/ A（本区必发）/ B（临界，测试期进日报）/ C（丢弃）四档，每档配标尺案例与判级理由；测试期每条判级两次，记录一致率，单列「模型分歧区」。
- 被否：继续在 75/88 百分制上打补丁（模型连续打分不稳定）。

### D-06 中英双版（13:56，已被 D-09 替代）
- 第一版同时做中文与英文，语言与版别解耦；英文为原生撰写而非翻译。

### D-07 视觉先行、取消已读态（14:10，生效）
- 流程改为视觉先行：暂停并冻结消息生成机制（测试脚本、信源白名单、打分、日报）。
- 每个子项目收敛后先形成正式文档，交 Andy爸爸 Review 确认后再执行。
- 彻底取消「已读 / 已扫过」状态，按时间顺序展示即可。
- 被否：已读柔化、1.5 秒视野停留判定、上次阅读分割线、按时段分组、「挑前 5 条 + 盲盒折叠」。

### D-08 不展示更新逻辑；不在大陆区上架（14:12–14:15，生效）
- 界面不展示任何更新逻辑（无「下次更新」「明早见」等文案、无批次分隔），更新频率未来可能缩短到 1 分钟。
- 不在中国大陆区 App Store 上架（新闻类 App 需互联网新闻信息服务许可），其他地区正常上架。
- 列表底部只用排印符号 `■` 作结束标记。
- 首页改为滚动 24 小时窗口，跨日处插入日期分隔（被否：「只展示当日」，会造成凌晨断崖和跨时区歧义）。
- 事件线采用方案 D：列表静止，实质拐点时在顶部发续报条（首句带前情），展开可看此前进展（不受 24 小时限制），原卡静态标注「有后续」；不设续报上限。被否：方案 A 卡片上浮（变相红点）、方案 B 无上下文续报、方案 C 不做追加、第 3 次续报合并进旧卡片。
- 勘误：轻微修正原地改写并标注；重大反转或撤回在顶部发新条，原卡标注已更正。

### D-09 改为纯英文，版别 NA / Europe / Global，不做翻译（14:19–14:25，生效）
- 第一版纯英文，不做自动翻译；架构预留多语言与从右往左排版（leading / trailing）；第二版逐个语种上线，阿拉伯语最后。
- 版别改为 North America / Europe / Global；首次打开按系统地区兜底，北美进 NA、欧洲进 Europe、其余进 Global。
- 字体为系统 New York（标题）+ SF Pro（正文）；中文字体、繁中相关议题全部作废。
- 英文字段边界：标题 45–65 字符（硬上限 70）；核心事实 60–100 词（上限 120）；背景 25–45 词（可选）；追加 25–50 词。
- 三版别区域比例只设上限（写入第二阶段备忘，当前冻结）：Global 北美 ≤ 20%、欧洲 ≤ 20%；Europe 北美 ≤ 25%；NA 不剥离美国内政。被否：目标区间（会诱导凑数）。

### D-10 交互视觉规则收敛（14:25–14:27，生效）
1. 纯时间流、无已读态、不展示更新逻辑；滚动 24 小时 + `Yesterday` 日期分隔；不折叠；底部 `■`；24 小时内不足时窗口向前延伸保证至少 5 条，并保留日期分隔。
2. 手风琴允许多条同时展开；冷启动全部收起；底部展开时视口柔和上推。被否：互斥单开（会造成跳动）。
3. 报头双层：小号全大写宽字距 `BRIEF` 眉标 + 主行 `North America ⌄`；收缩后顶栏保留 `North America ⌄` 且可点击。
4. 设置入口在顶栏右侧，极细线条图标，颜色与元信息同级，收缩后保留。被否：合并进版别面板（可发现性差）。
5. 设置只含：外观（跟随系统 / 浅 / 深）、字号、语言（预留）。
6. 阅读中不插入新条目；离线安静展示缓存。
7. 点缀色白名单：`Correction`、`Corrected`、版别 `⌄`。
8. 英文 UI 文案：`Earlier updates`、`Correction`（新条）、`Corrected`（原卡）、`Yesterday` / `Dec 7`。原卡「有后续」标签 `Follow-up` vs `Updated` 待 Andy爸爸 确认。

### D-11 规格书 v1.0 初稿完成（14:30 前后，待 Review）
- 《交互视觉需求规格书 v1.0》见 [docs/specs/interaction-visual-spec-v1.0.md](../specs/interaction-visual-spec-v1.0.md)。
- 待 Andy爸爸 确认：`Follow-up` vs `Updated`；第一版是否只做 iPhone 竖屏；版别切换用原生下拉菜单还是底部面板。

### D-12 建立项目仓库（14:34–14:56，生效）
- 所有项目过程文档放入仓库 AndyChen227/VERSO 并持续维护：规格书放 `docs/specs/`，决策日志放 `docs/decisions/`，评审记录放 `docs/reviews/`。
- 为便于 Gemini 通过链接直接读取，仓库在项目进行期间设为公开，项目完成后改回私有。

### D-13 规格书 v1.1（15:10 前后，待 Review）
- Gemini 第一轮评审 v1.0，意见与回应见 [docs/reviews/2026-12-09-spec-v1.0-gemini.md](../reviews/2026-12-09-spec-v1.0-gemini.md)。修订后为 [v1.1](../specs/interaction-visual-spec-v1.1.md)。
- 双方一致并提交 Andy爸爸 确认：原卡标签 `Follow-up`；第一版只做 iPhone 竖屏；版别切换用系统原生下拉菜单。
- 新增待 Andy爸爸 决定：品牌名 `BRIEF` 还是 `VERSO`。
- 唯一分歧已按 Claude 方案落定（版别主行折行时设置图标对齐第一行），理由见评审记录；Andy爸爸 可推翻。

### D-14 规格书定稿 v1.2，品牌名定为 VERSO（15:10，生效）
- Gemini 复审 v1.1：无新的必改项。
- Andy爸爸 确认：原卡标签 `Follow-up`；第一版只做 iPhone 竖屏；版别切换用系统原生下拉菜单；品牌名定为 `VERSO`。
- 规格书全文品牌名替换为 `VERSO`（眉标、设置页页脚 `VERSO · Version 1.0 · Privacy Policy`、VoiceOver 文本），状态改为已确认定稿：[v1.2](../specs/interaction-visual-spec-v1.2.md)。
- 下一步：撰写英文样本，交 Gemini 破坏性检查。

### D-15 英文内容样本 v1（生效，待 Gemini 破坏性检查）
- 按规格书 v1.2 第 13 节写三份英文样本：普通日（North America）、大事扎堆日 23 条（Global）、平淡日 3 条补足到 5 条（Europe），覆盖续报 + `Earlier updates`、两级勘误、长短标题混排、`Yesterday` 与 `Dec 11` 分隔。见 [docs/samples/](../samples/README.md)。
- 样本全部虚构，信源用占位名，不挂真实媒体名（仓库公开）。
- 新增 `tools/check_samples.py` 校验长度并生成 `SAMPLES.md`；`REVIEW-BUNDLE.md` 起包含样本。

### D-16 样本破坏性检查与规格书 v1.3（生效）
- Gemini 检查样本 v1，意见与回应见 [docs/reviews/2026-12-09-samples-v1-gemini.md](../reviews/2026-12-09-samples-v1-gemini.md)。
- 规格书补两条细则成为 [v1.3](../specs/interaction-visual-spec-v1.3.md)：兜底补足最多回溯 72 小时（72 小时内为空时只显示最近 1 条）；中间续报条同时带 `Follow-up` 与自己的 `Earlier updates`，时间线停在它发布时的状态。
- 样本更新为 v2：满载长卡 gl-04、地震事件扩为首报 + 4 次续报、续报首句前情补强、非数字类轻微勘误、长短信源混排、`SAMPLES.md` 显示条目 id。
- 待内容阶段采纳：英文标题以主体（国家、机构）开头，便于扫读定位（Gemini 建议）。

### D-17 规格书 v1.3 定稿，样本 v2 锁定（15:24，生效）
- Gemini 复核同意三处与原建议不同的处理（巴西标题字符数、节点长度、地震事件 4 个节点），结论为“样本 v2 可锁定”。
- Andy爸爸 确认规格书 v1.3 定稿、样本 v2 锁定。
- 下一步：基于样本 v2 做高保真首页样稿（浅色 + 深色）与可交互原型，完成第 12 节验证。

### D-18 高保真样稿与可交互原型 v1（15:30，待真机验证）
- 基于规格书 v1.3 与样本 v2 做了可交互原型，并导出浅色 + 深色高保真样稿各 8 张，见 [design/](../../design/README.md)。原型的私有链接：https://claude.ai/artifact/FQR1JG8RDU2dW7Q5woAYv4 （只有 Andy爸爸 能打开，可在页面里分享）。
- 用于完成规格书第 12 节的真机验证：报头高度与收缩、超大字号折行、手风琴曲线、多条展开滚动稳定、视口上推、版别切换手感、浅 / 深色色值。

### D-19 原型 v1 第一轮评审修订（生效）
- Gemini 评审原型截图，Claude 逐条对照原图核对，见 [评审记录](../reviews/2026-12-10-prototype-v1-gemini.md)。3 个必改项里，1A、2B、3 与截图不符，没有改。
- 已改：设置面板分段控件选中块改为纸色 + 极细描边、去阴影；Text Size 滑块改为单色；眉标与版别主行间距 3pt → 5pt；版别主行封顶默认 48pt。
- 调参面板新增：版别主行封顶（34–60pt）、设置图标 Sliders / Ellipsis 切换，交给真机决定。

### D-20 原型复核通过，进入真机验证（生效）
- Gemini 复核修订后的截图，确认无新的必改项，可以进入真机验证。
- Andy爸爸 按 [design/DEVICE-TEST.md](../../design/DEVICE-TEST.md) 在 iPhone 上实测第 12 节各项，结果回来后定稿 Design Tokens，发布规格书下一版。

### D-21 原型 v1 真机反馈：先研究视觉方向（生效）
- Andy爸爸 反馈 5 条，见 [评审记录](../reviews/2026-12-10-prototype-v1-andy.md)。最优先：现有视觉作为功能性 App 尚可，但不足以“眼前一亮”、作为核心卖点。
- 决定：暂停出新版本，Claude 与 Gemini 先做视觉方向研究，步骤与分工见 [docs/research/visual-direction/](../research/visual-direction/README.md)。
- 交互改动（Andy爸爸 决定）：每次最多只有一条新闻展开；点击已展开的条目收回；展开另一条时前一条自动收回。推翻规格书第 3 节“允许多条同时展开”，在下一版规格书中修改。
- 待处理：标题过大常占三行；行尾参差不齐，希望每行长度接近；标题与正文字号重新商榷。

---

# 评审记录 · 原型 v1 · Andy爸爸 真机反馈

日期：2026-12-10（太平洋时间）· 对象：可交互原型 v1（D-18/D-19）

| # | 反馈（原话要点） | 性质 | 处理 |
| --- | --- | --- | --- |
| 1 | 整体视觉可用，作为功能性 App 还算凑合；但如果目标是让用户眼前一亮、以视觉风格为核心卖点，远远不够。先研究想要的视觉效果应具备哪些特征、如何实现，可以多花时间，不急于出版本 | 方向性，**最优先** | 启动视觉方向研究，见 [docs/research/visual-direction/](../research/visual-direction/README.md)；暂停出新版本 |
| 2 | 标题字体过大，很多标题占三行，体验非常不好 | 排版 | 待视觉方向确定后处理 |
| 3 | 行尾经常空出很多，应像微信等 App 一样让每行看起来长度差不多 | 排版 | 待处理；涉及规格书第 8 节“左对齐、不两端对齐、不断词”的规则，需要改 |
| 4 | 展开交互太粗糙。点击展开，再点收回；如果没收回就去展开另一条，前一条自动收回，**每次最多只有一条展开** | 交互，明确决定 | 推翻规格书第 3 节“允许多条同时展开”，下一版规格书修改 |
| 5 | 标题和正文的字号要再好好商榷 | 排版 | 与第 2 条一并处理 |

---

# 视觉方向研究（进行中）

起因：Andy爸爸 对原型 v1 的反馈第 1 条（见 [评审记录](../../reviews/2026-12-10-prototype-v1-andy.md)）：现有视觉“作为功能性 App 还算凑合”，但如果要让用户眼前一亮、把视觉风格当成核心卖点，远远不够。本研究先回答两个问题，不急于出版本：

1. 我们想要的“眼前一亮”，应具备哪些可描述、可检验的特征？
2. 每个特征在 iOS 上如何实现，代价和风险是什么？

## 研究前提（可在研究中被挑战）

- 产品仍是纯文字、反多巴胺、克制的新闻简报；“眼前一亮”不能靠图片、动效轰炸或游戏化。
- 规格书 v1.3 里与视觉相关的规则（系统字体 New York + SF Pro、左对齐不两端对齐、暖纸 + 赭红、三级灰度）都可以被推翻，但推翻要有理由。
- 已确定的交互调整：每次最多一条展开（反馈第 4 条）。
- 排版问题（反馈第 2、3、5 条）在方向确定后统一处理，但研究中要考虑进去。

## 步骤

| 阶段 | 内容 | 负责 | 产出 |
| --- | --- | --- | --- |
| R1 独立研究 | Claude 与 Gemini 各自独立研究，先不看对方结论，避免互相带偏 | 双方 | 各一份研究报告 |
| R2 交叉辩论 | 互相挑战对方报告，合并成一份“特征清单”，每条特征写明：是什么、为什么能让人眼前一亮、参照对象、如何检验、iOS 实现方式与代价 | 双方 | 特征清单 v1，标出共识与分歧 |
| R3 方向样张 | 按特征清单做 2–3 个明显不同的视觉方向，每个方向只做一张“样张”（同一组真实样本、浅深色），不做完整原型 | Claude 制作，Gemini 评审 | 方向样张 PDF |
| R4 拍板 | Andy爸爸 选方向或组合 | Andy爸爸 | 决策日志 |
| R5 落地 | 在选定方向上解决反馈第 2–5 条，更新规格书与原型 | Claude 主笔，Gemini 评审 | 规格书 v1.4 / 原型 v2 |

## 分工（R1）

- **Gemini：标杆与审美调研。** 广泛调研以视觉见长的出版物和 App（纸媒、数字杂志、新闻简报、文字类工具 App），找出它们让人眼前一亮的具体手法，给出参照链接或截图描述，并归纳成候选特征。
- **Claude：排印与实现调研。** 深挖字体（含授权内嵌字体与系统字体的取舍）、字号与行长、两端对齐与断词、英文微排印（悬挂标点、小型大写、数字样式、视觉边距）、版式网格与版面构成，以及每项在 iOS 上的实现方式、Dynamic Type 兼容性和成本。
- 双方都要独立回答：VERSO 的“一个记忆点”应该是什么（报头？字体？版面构成？节奏？）。

R1 报告存放：`claude-r1.md`、`gemini-r1.md`（本目录）。

---

# 设计

| 目录 | 内容 | 状态 |
| --- | --- | --- |
| `prototypes/` | 可交互原型（规格书 v1.3 + 样本 v2）：`index.html` 由 `tools/build-prototype.py` 从 `src/index.template.html` 和 `docs/samples/*.json` 生成，勿直接编辑 | v1，待真机验证 |
| `mockups/` | 高保真首页样稿截图（浅色 + 深色各 8 张），由原型导出 | v1 |
| `tokens/` | 验证后定稿的 Design Tokens | 未开始 |

## 原型说明

- 评审用 PDF：`review/REVIEW-MOCKUPS.pdf`（由截图生成，`tools/build-review-mockups.py`）。
- 打开方式：Claude 上的私有链接（见决策日志 D-18），或下载 `prototypes/index.html` 用 iPhone Safari 打开。
- 三套版别对应三份样本；每套版别使用样本里的模拟设备时间（North America / Global 为 Dec 9 18:30，Europe 为 Dec 13 10:00）。
- 已实现：双层报头随滚动连续收缩；版别原生风格下拉菜单与 0.25s 交叉淡化；手风琴多开、临界阻尼弹簧、正文淡入延迟；以被点击行为锚点的视口规则；4% 按压反馈（滚动即取消）；`Earlier updates` 时间线；元信息折行时行首 `·` 隐藏；日期分隔与 72 小时补足规则；`■` 结束；设置半屏面板（Appearance / Text Size / Language + 页脚）；深浅模式；Text Size xSmall–AX5；减弱动态效果；VoiceOver 标签。
- 隐藏调参面板：在 iPhone 上长按眉标 `VERSO`，宽屏上点画面左侧按钮。可调展开 / 收起弹簧时长、正文淡入延迟、版别主行封顶字号、设置图标样式、`■` 对齐、12/24 小时制、首次离线 `No connection.` 状态。
- 字体：Apple 设备上标题为 New York、正文为 SF Pro（系统字体，不内嵌）。其他设备用 Source Serif 4（SIL OFL，见 `src/fonts/`）和系统无衬线体代替，所以 `mockups/` 截图里的字形不是最终效果，字形须在 iPhone 上看。
- 与原生 App 的差异：字号缩放按正文比例近似，不是逐级的系统 Dynamic Type 表；版别菜单与设置面板是网页仿制；无“增强对比度”变体（色值未定）；新条目淡入（第 9 节）未模拟。

---

# VERSO 样本合集（自动生成，勿直接编辑）

> **FICTIONAL SAMPLE CONTENT — NOT REAL NEWS.** 以下全部为虚构的排版测试样本，事件、数字与引述均为编造，仅用于验证规格书 v1.3 的排版与交互。

源文件：`docs/samples/*.json`；校验脚本：`tools/check_samples.py`。长度单位：标题按字符，正文按英文词。

## 样本 1 · 普通日（North America）

版别：`North America` · 设备当前时间：Wed Dec 09, 2026 18:30 · 首页显示 13 条（24 小时内 13 条）

覆盖：普通条目、跨日续报条 + Earlier updates（含已退场的首发）、带 Follow-up 的旧续报、轻微勘误（原地）、重大反转勘误（新条 + 原卡 Corrected）、45 与 70 字符标题混排、Yesterday 分隔。

### `na-01` Senate passes bill requiring app stores to verify users’ ages

`17:45`

The Senate voted 61 to 38 on Wednesday to require Apple and Google to confirm the age of every new account on their app stores. Users under 16 would need a parent’s approval to download apps rated for older teens. Companies that fail to comply face fines of up to $50,000 per violation. The House passed a similar bill in October, but the two versions differ on how age data must be stored.

*If lawmakers reconcile the bills, the rules would take effect 18 months after signing. Several states already have their own age-check laws, which the federal bill would override.*

<sub>Wire Service A · Wire Service B</sub>

<sub>校验：headline 61 ok；facts 73 ok；context 28 ok</sub>

### `na-02` Rail unions ratify four-year contract, ending strike threat

`16:40`

After reaching a tentative deal hours before a national strike set for Wednesday, members of the 12 largest rail unions voted to ratify the contract with freight carriers, with 71% in favor. The agreement raises wages 22% over four years and guarantees seven paid sick days. Carriers had warned that a strike would halt about 40% of U.S. long-distance freight. Trains that were held back since Monday will resume full service by Friday.

<sub>Wire Service A · Business Daily</sub>

**Earlier updates**

- `Dec 8, 21:15` Unions and the six largest freight carriers reached a tentative agreement two hours before the strike deadline, after the Labor Department brought both sides back to the table.
- `Dec 7, 10:00` Twelve rail unions set a Dec. 9 strike date after contract talks collapsed over sick leave, raising the risk of the first national rail stoppage since 1992.

<sub>校验：headline 59 ok；facts 73 ok；node 28 ok；node 27 ok</sub>

### `na-03` Blizzard shuts I-90 across three Midwest states

`15:20`

A storm that dropped up to 26 inches of snow closed Interstate 90 from eastern South Dakota to western Wisconsin on Wednesday afternoon. State police reported more than 300 stranded vehicles and two deaths. About 180,000 homes and businesses lost power. Forecasters expect winds above 50 miles per hour to keep roads closed until at least Thursday evening. Schools in 40 districts will stay closed.

<sub>Weather Service · Wire Service B</sub>

<sub>校验：headline 47 ok；facts 65 ok</sub>

### `na-04` Canada has no plan to tax U.S. steel, contrary to earlier report

`14:10 · Correction`

Earlier reports that Canada would impose 25% tariffs on U.S. steel from January were incorrect. Canada’s finance ministry said on Wednesday that the measure, described in a leaked draft, had been rejected by cabinet last week and was never adopted. No new tariffs on U.S. steel are planned. Shares of Canadian steelmakers, which rose this morning on the report, gave back most of their gains.

<sub>Government Statement · Business Daily</sub>

<sub>校验：headline 64 ok；facts 65 ok</sub>

### `na-05` Mortgage rates fall to 5.9%, lowest since early 2023

`13:05`

The average 30-year fixed mortgage rate fell to 5.9% this week from 6.1% a week earlier, according to Freddie Mac. It is the first time rates have been below 6% in nearly four years. Applications to refinance rose 18% from the previous week. Home sales remain about 15% below their 2021 peak, as many owners are reluctant to give up older, cheaper loans.

<sub>Lender Survey · Industry Group</sub>

<sub>校验：headline 52 ok；facts 63 ok</sub>

### `na-06` FDA approves first once-a-year injection to prevent HIV infection

`12:30`

The Food and Drug Administration approved a yearly injection that prevents HIV infection in adults and teenagers who weigh at least 77 pounds. In two clinical trials with about 5,000 participants, the shot cut new infections by 96% compared with daily pills. The drugmaker set a list price of $28,000 per dose. Current preventive options require a pill every day or a shot every two months.

*Public health officials say missed doses are the main reason prevention fails. A once-a-year shot could reach people who struggle to visit a clinic often.*

<sub>Regulator Statement · Health Journal</sub>

<sub>校验：headline 65 ok；facts 66 ok；context 25 ok</sub>

### `na-07` House committee advances federal data privacy bill in 34–20 vote

`11:05 · Correction`

The House Energy and Commerce Committee voted 34 to 20 to send a national data privacy bill to the full House. The bill would let consumers see, correct and delete data that companies hold about them, and would ban the sale of location data without consent. It would replace most state privacy laws. A floor vote is not expected before February.

This story was corrected to fix the committee vote count, which was 34 to 20, not 32 to 22.

<sub>Policy Journal · Wire Service B</sub>

<sub>校验：headline 64 ok；facts 61 ok</sub>

### `na-08` Mexico’s central bank cuts its key rate to 6.25%

`09:50`

Banco de México lowered its benchmark interest rate by a quarter point to 6.25% on Wednesday, its sixth cut this year. The bank said inflation had slowed to 3.4% in November, close to its 3% target. Two of five board members voted to hold rates steady, citing the peso’s 6% fall against the dollar since September. The next decision is due in February.

<sub>Central Bank Statement · Wire Service A</sub>

<sub>校验：headline 48 ok；facts 64 ok</sub>

### `na-09` Canada to impose 25% tariffs on U.S. steel from January

`08:20 · Corrected`

Canada plans to impose a 25% tariff on steel imported from the United States starting Jan. 1, according to a draft government document seen by reporters. The measure would cover about $9 billion of annual imports and is described as a response to U.S. duties on Canadian aluminum. The finance ministry declined to comment on the document. Shares of Canadian steelmakers rose about 4% in early trading.

<sub>Business Daily</sub>

<sub>校验：headline 55 ok；facts 67 ok</sub>

### `na-10` NASA delays crewed lunar flyby to 2027 after heat shield tests

`07:15`

NASA pushed back its next crewed mission around the moon from September 2026 to the spring of 2027. Engineers found that the capsule’s heat shield lost more material than expected in recent tests that simulated re-entry. The agency said the four astronauts assigned to the mission will remain the same. The delay also moves the planned lunar landing to no earlier than 2029.

<sub>Agency Statement · Science Journal</sub>

<sub>校验：headline 62 ok；facts 63 ok</sub>

**—— YESTERDAY ——**

### `na-11` Toronto transit workers approve contract, averting Friday walkout

`22:40`

Members of the union representing about 10,000 Toronto transit workers voted 64% in favor of a three-year contract on Tuesday night. The deal includes raises of 3.5% a year and limits on the use of contractors for maintenance work. A strike would have shut down the city’s subways, buses and streetcars, which carry about 1.6 million riders on a typical weekday.

<sub>Public Broadcaster · Metro Daily</sub>

<sub>校验：headline 65 ok；facts 61 ok</sub>

### `na-12` Rail unions and carriers reach tentative deal hours before strike

`21:15 · Follow-up`

Two days after talks collapsed, the 12 largest rail unions and six freight carriers reached a tentative agreement about two hours before a midnight strike deadline. Labor Department mediators brought both sides back on Monday. The deal adds seven paid sick days, the main sticking point. Union members still must vote on it, and carriers said they would keep holding back hazardous cargo until the vote.

<sub>Wire Service A · Wire Service B</sub>

**Earlier updates**

- `Dec 7, 10:00` Twelve rail unions set a Dec. 9 strike date after contract talks collapsed over sick leave, raising the risk of the first national rail stoppage since 1992.

<sub>校验：headline 65 ok；facts 66 ok；node 27 ok</sub>

### `na-13` Los Angeles approves $2.1 billion to bury 400 miles of its power lines

`19:30`

The Los Angeles City Council voted 13 to 2 on Tuesday to move about 400 miles of overhead power lines underground in neighborhoods at high risk of wildfire. The work will take 12 years and will be paid for through a monthly charge of about $4 on household electricity bills. Officials said downed lines caused three of the city’s ten most destructive fires since 2000.

<sub>Regional Daily</sub>

<sub>测试意图：长标题（恰好 70 字符硬上限，故意）</sub>

<sub>校验：headline 70 warn（故意）；facts 65 ok</sub>

■

---

## 样本 02 · 大事扎堆日（Global）

版别：`Global` · 设备当前时间：Wed Dec 09, 2026 18:30 · 首页显示 25 条（24 小时内 25 条）

覆盖：20+ 条（窗口内 25 条）；同一事件首报 + 四次续报（中间续报同时带 Follow-up 与 Earlier updates）；一张满载长卡（gl-04）；轻微勘误原地改；40 字符短标题与 70 字符长标题混排；长短占位信源混排；跨日 Yesterday；窗口外条目被排除。

### `gl-01` EU leaders agree on €90 billion joint defense fund

`18:10`

Leaders of the 27 European Union countries agreed early on Wednesday evening to borrow €90 billion jointly to buy air defense systems, ammunition and drones over four years. Hungary and Slovakia abstained but did not block the deal. The money will be raised through bonds backed by the EU budget, the second time the bloc has borrowed together at this scale after the pandemic recovery fund.

*Joint borrowing has been resisted for years by the Netherlands and Austria, which dropped their objections in October after the fund was limited to purchases from European producers.*

<sub>Council Statement · Wire Service A</sub>

<sub>校验：headline 50 ok；facts 66 ok；context 28 ok</sub>

### `gl-02` Oil falls 4% after OPEC+ agrees to raise output in February

`17:45`

Brent crude fell 4% to $61.80 a barrel on Wednesday after the OPEC+ group of oil producers agreed to add 400,000 barrels a day to supply from February. Saudi Arabia and the United Arab Emirates will provide most of the increase. Analysts said the decision signals that the group is prioritizing market share over prices, which have fallen about 15% since September.

<sub>Wire Service A · Energy Journal</sub>

<sub>校验：headline 59 ok；facts 62 ok</sub>

### `gl-03` Brazil’s Senate exempts workers under 5,000 reais from income tax

`17:20`

Brazil’s Senate voted 61 to 12 on Wednesday to exempt workers earning up to 5,000 reais a month from income tax, about two thirds of the formal workforce. The lost revenue, estimated at 26 billion reais a year, will be offset by a minimum tax of 10% on people earning more than 600,000 reais a year. The changes take effect in January.

<sub>Senate Record · Business Daily</sub>

<sub>校验：headline 65 ok；facts 62 ok</sub>

### `gl-04` Japan raises quake death toll to 14 as bullet trains resume service

`16:05`

After a magnitude 7.1 earthquake and tsunami hit northeastern Japan on Wednesday and halted bullet trains north of Tokyo, the government raised the death toll to 14 and said service had resumed at reduced speed. Rescuers recovered three more bodies from collapsed houses in Iwate prefecture, and officials said 11 people are still missing. About 9,000 people remain in evacuation centers and 31,000 homes are without water, down from 48,000 at midday. Engineers found cracks in two highway bridges near Kamaishi, which will stay closed for at least a week. The meteorological agency warned of strong aftershocks for several days and urged residents not to return to damaged homes. Schools across Iwate will stay closed until Monday.

*The quake was the strongest to hit the region since 2011, when a magnitude 9.0 earthquake and tsunami killed more than 18,000 people. Stricter building codes and higher seawalls built since then are widely credited with limiting damage along the coast this time.*

<sub>Government Statement · Public Broadcaster</sub>

**Earlier updates**

- `12:40` The government raised the death toll to 11 after rescuers found five bodies in two collapsed wooden houses in Iwate. About 12,000 people were in evacuation centers, and 48,000 homes were without running water.
- `09:15` Japan lifted all tsunami warnings for Iwate and Miyagi after the sea level returned to normal. The death toll rose to six, most of the 87 injured were hurt by falling objects, and the Onagawa nuclear plant reported no abnormalities after inspections of its cooling systems and spent fuel pools.
- `06:10` Tsunami waves of up to 1.3 meters reached the Iwate coast about 40 minutes after the quake, flooding low-lying streets in three fishing towns. The government confirmed the first two deaths, both in the city of Kamaishi, and said 23 people had been injured.
- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>测试意图：满载长卡：核心事实近 120 词 + 背景近 45 词 + 4 个时间线节点（其中两个 45–50 词），用于测试超一屏展开与视口上推</sub>

<sub>校验：headline 67 warn（故意）；facts 117 warn（故意）；context 43 ok；node 34 ok；node 50 ok；node 44 ok；node 35 ok</sub>

### `gl-05` UN climate talks run into overtime over wording on coal phase-out

`15:50`

Negotiators at the UN climate conference in Belém failed to agree on a final text by Wednesday’s scheduled close, with talks expected to continue through Thursday. A group of 80 countries wants the agreement to set a date for ending new coal power plants. India, Indonesia and several Gulf states have rejected any fixed date, and the current draft refers only to a transition “in line with national circumstances.”

<sub>Wire Service B · Climate Journal</sub>

<sub>校验：headline 65 ok；facts 70 ok</sub>

### `gl-06` Taiwan’s central bank holds rates steady

`15:30`

Taiwan’s central bank kept its benchmark rate at 2% on Wednesday, the sixth consecutive meeting without a change. The bank raised its growth forecast for next year to 3.4%, citing strong exports of servers and chips, and said inflation of about 1.8% left no reason to cut. It also extended limits on mortgage lending for second homes for another six months.

<sub>Central Bank Statement</sub>

<sub>测试意图：短标题（40 字符，低于 45 软下限，故意）</sub>

<sub>校验：headline 40 warn（故意）；facts 61 ok</sub>

### `gl-07` India passes law capping airfares on its busiest domestic routes

`14:55`

India’s parliament approved a bill on Wednesday allowing the aviation ministry to cap ticket prices on the 30 busiest domestic routes during festivals and emergencies. Airlines would have to keep at least half of seats on those routes below the cap. Carriers said the rule would reduce flights at peak times. Fares between Delhi and Mumbai tripled during October’s Diwali season.

<sub>Parliament Record · Business Daily</sub>

<sub>校验：headline 64 ok；facts 61 ok</sub>

### `gl-08` Kenya and Ethiopia sign deal to share power from new Nile dam

`14:20`

Kenya will buy up to 400 megawatts of electricity from Ethiopia’s Grand Renaissance Dam for 25 years under an agreement signed in Addis Ababa on Wednesday. Power will flow over a high-voltage line that opened in 2022 and is currently used at about half its capacity. Kenya said the deal would let it close two diesel plants and cut its electricity costs by about 8%.

<sub>Government Statement · Wire Service A</sub>

<sub>校验：headline 61 ok；facts 65 ok</sub>

### `gl-09` Global chip sales rise 18% in November, led by AI servers

`13:40`

Worldwide semiconductor sales reached $68 billion in November, 18% more than a year earlier, according to an industry association. Sales of memory chips used in AI data centers grew 41%, while chips for phones and personal computers rose 3%. The association raised its forecast for the full year to $760 billion and said demand from carmakers remained weak for a second year.

<sub>Industry Group · Business Daily</sub>

<sub>校验：headline 57 ok；facts 62 ok</sub>

### `gl-10` Spain’s government survives confidence vote by four seats

`13:05`

Spain’s minority government won a confidence vote 178 to 172 on Wednesday, with the support of Basque and Catalan regional parties. The prime minister called the vote after parliament rejected next year’s budget in November. The government will now extend this year’s budget into 2027. Opposition parties said they would file a censure motion in the spring if the budget is not passed by then.

<sub>Wire Service B · Policy Journal</sub>

<sub>校验：headline 57 ok；facts 65 ok</sub>

### `gl-25` Japan raises quake death toll to 11 as rescue work continues

`12:40 · Follow-up`

After Wednesday’s magnitude 7.1 earthquake off northeastern Japan, the government raised the death toll to 11 when rescuers found five bodies in two collapsed wooden houses in Iwate prefecture. About 12,000 people were in evacuation centers, and 48,000 homes were without running water. The defense ministry sent 3,000 troops to help with the search, and bullet trains north of Tokyo remained halted.

<sub>Government Statement · Wire A</sub>

**Earlier updates**

- `09:15` Japan lifted all tsunami warnings for Iwate and Miyagi after the sea level returned to normal. The death toll rose to six, most of the 87 injured were hurt by falling objects, and the Onagawa nuclear plant reported no abnormalities after inspections of its cooling systems and spent fuel pools.
- `06:10` Tsunami waves of up to 1.3 meters reached the Iwate coast about 40 minutes after the quake, flooding low-lying streets in three fishing towns. The government confirmed the first two deaths, both in the city of Kamaishi, and said 23 people had been injured.
- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>校验：headline 60 ok；facts 62 ok；node 50 ok；node 44 ok；node 35 ok</sub>

### `gl-11` South Korea’s exports grow for a 14th straight month

`12:30`

South Korea’s exports rose 9.6% in November from a year earlier to $63 billion, the trade ministry said, driven by semiconductors and ships. Chip exports alone grew 32%. Exports to the United States fell 4% as a 15% tariff on cars took effect, while shipments to Southeast Asia rose 12%. The trade surplus was $8.1 billion, the largest for November on record.

<sub>Trade Ministry Data · Wire A</sub>

<sub>校验：headline 52 ok；facts 62 ok</sub>

### `gl-12` Australia bans single-use plastic cutlery and bags from July

`11:50`

Australia will ban single-use plastic cutlery, plates, straws and lightweight shopping bags nationwide from July 1, the environment minister said on Wednesday. Most states already have partial bans, but rules differ and enforcement is uneven. Businesses that break the rules will face fines of up to A$50,000. Hospitals and care homes will be exempt from the ban on straws. Shops have until July to use up existing stock.

<sub>Wire A</sub>

<sub>校验：headline 60 ok；facts 68 ok</sub>

### `gl-13` Argentina’s monthly inflation slows to 1.9%, lowest in six years

`11:10 · Correction`

Consumer prices in Argentina rose 1.9% in November from October, the statistics agency said on Wednesday, the slowest monthly pace since 2020. Annual inflation fell to 27%, from 211% two years ago. Food prices rose 1.2%, while regulated prices for electricity and gas rose 4.5% as subsidies were reduced. The central bank kept its key rate unchanged at 29%. The figure was below the 2.2% forecast by economists.

This story was corrected to fix the monthly inflation figure, which was 1.9%, not 2.1%.

<sub>Statistics Agency · Wire Service A</sub>

<sub>校验：headline 64 ok；facts 68 ok</sub>

### `gl-14` Chile opens the world’s largest lithium refinery in Antofagasta

`10:20`

Chile’s state copper company and a South Korean battery maker opened a lithium refinery in the northern city of Antofagasta on Wednesday that can produce 120,000 tons of lithium carbonate a year, the largest such plant in operation. The $3.2 billion project gives Chile control of more of the processing that is now done mostly in China. Full production is expected by 2028.

<sub>Company Statement · Business Daily</sub>

<sub>校验：headline 63 ok；facts 63 ok</sub>

### `gl-15` Japan lifts tsunami warnings after quake off northeastern coast

`09:15 · Follow-up`

After Wednesday’s magnitude 7.1 earthquake sent tsunami waves onto the Iwate coast, Japan lifted all tsunami warnings in the morning as sea levels returned to normal. The government said six people had died and 87 were injured, most of them by falling objects. The Onagawa nuclear plant showed no abnormalities. Bullet trains north of Tokyo remain suspended while engineers inspect tracks and bridges. Around 40,000 people spent the night in evacuation centers.

<sub>Government Statement · Public Broadcaster</sub>

**Earlier updates**

- `06:10` Tsunami waves of up to 1.3 meters reached the Iwate coast about 40 minutes after the quake, flooding low-lying streets in three fishing towns. The government confirmed the first two deaths, both in the city of Kamaishi, and said 23 people had been injured.
- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>校验：headline 63 ok；facts 72 ok；node 44 ok；node 35 ok</sub>

### `gl-16` China’s factory prices fall for a 27th month as demand stays weak

`08:00`

Prices charged by Chinese factories fell 2.3% in November from a year earlier, the statistics bureau said, the 27th consecutive monthly decline. Consumer prices rose 0.2%. Economists said intense competition in cars, solar panels and steel continued to push prices down despite government calls to end price wars. The figures increase pressure on Beijing to announce more stimulus at its economic planning meeting next week.

<sub>Statistics Bureau · Wire Service A</sub>

<sub>校验：headline 65 ok；facts 65 ok</sub>

### `gl-17` Nigeria’s naira steadies after central bank sells $2 billion

`06:30`

Nigeria’s currency rose 3% against the dollar on Wednesday after the central bank sold $2 billion to banks in a special auction, its largest intervention this year. The naira had lost 11% since October as oil output fell and foreign investors withdrew. The bank said its reserves of $38 billion were sufficient and that it would hold further auctions if needed.

<sub>Central Bank Statement · Business Daily</sub>

<sub>校验：headline 60 ok；facts 61 ok</sub>

### `gl-26` Japan confirms first quake deaths as tsunami floods coastal towns

`06:10 · Follow-up`

Tsunami waves of up to 1.3 meters reached the coast of Iwate prefecture about 40 minutes after a magnitude 7.1 earthquake struck offshore on Wednesday, flooding low-lying streets in three fishing towns. The government confirmed two deaths in the city of Kamaishi and said 23 people had been injured. Tsunami warnings remain in place for Iwate and Miyagi, and bullet trains are still halted.

<sub>Government Statement · Public Broadcaster</sub>

**Earlier updates**

- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>校验：headline 65 ok；facts 64 ok；node 35 ok</sub>

### `gl-18` Magnitude 7.1 earthquake strikes off northeastern Japan

`03:40 · Follow-up`

A magnitude 7.1 earthquake struck off the coast of northeastern Japan at 12:20 local time on Wednesday, the Japan Meteorological Agency said. A tsunami warning was issued for Iwate and Miyagi prefectures, with waves of up to three meters expected. Bullet train service north of Tokyo was halted. There were no immediate reports of deaths or serious damage. The agency warned of strong aftershocks for a week.

<sub>Meteorological Agency · Public Broadcaster</sub>

<sub>校验：headline 55 ok；facts 68 ok</sub>

### `gl-19` Philippines evacuates 200,000 as typhoon nears Luzon

`01:30`

Authorities in the Philippines moved more than 200,000 people to evacuation centers on Wednesday as a typhoon with winds of 185 kilometers an hour approached the northern island of Luzon. The storm is expected to make landfall early Thursday. Schools and government offices in 14 provinces were closed, and 120 domestic flights were canceled. It is the 21st storm to hit the country this year.

<sub>Disaster Agency · Wire Service B</sub>

<sub>校验：headline 52 ok；facts 65 ok</sub>

### `gl-20` New Zealand will raise the pension age to 67 by 2040

`00:20`

New Zealand will gradually raise the age at which people can receive the state pension from 65 to 67, starting in 2032 and finishing in 2040, the finance minister said. The change will save about NZ$2.5 billion a year once complete. People born before 1967 will not be affected. The pension, paid to everyone regardless of income, costs about 5% of national output.

<sub>Government Statement</sub>

<sub>校验：headline 52 ok；facts 63 ok</sub>

**—— YESTERDAY ——**

### `gl-21` U.S. Supreme Court agrees to hear challenge to emergency tariff powers

`22:45`

The U.S. Supreme Court said on Tuesday it would decide whether a 1977 emergency powers law allows the president to impose tariffs without a vote in Congress. Lower courts have split on the question. Arguments will be heard in March, with a decision expected by the end of June. Tariffs imposed under the law currently cover about $900 billion of annual imports.

<sub>Court Order · Wire Service A</sub>

<sub>测试意图：长标题（恰好 70 字符硬上限，故意）</sub>

<sub>校验：headline 70 warn（故意）；facts 62 ok</sub>

### `gl-22` Mexico City water reserves fall to their lowest level on record

`21:00`

The reservoirs that supply about a quarter of Mexico City’s water fell to 27% of capacity on Tuesday, the lowest level since records began in 1994, the national water agency said. The agency will reduce pressure in 300 neighborhoods at night from next week. Rainfall in the region this year was 40% below average, the third dry year in a row.

<sub>Water Agency · Metro Daily</sub>

<sub>校验：headline 63 ok；facts 61 ok</sub>

### `gl-23` Germany approves €100 billion plan to renew its rail network

`19:20`

Germany’s parliament approved a plan on Tuesday to spend €100 billion over ten years repairing tracks, bridges and signals, funded by borrowing exempt from the country’s debt limit. The state railway says a third of its network is in poor condition, and only 62% of long-distance trains ran on time this year. Major lines will close for months at a time during repairs.

<sub>Parliament Record · Wire Service B</sub>

<sub>校验：headline 60 ok；facts 63 ok</sub>

■

---

## 样本 03 · 平淡日（Europe）

版别：`Europe` · 设备当前时间：Sun Dec 13, 2026 10:00 · 首页显示 5 条（24 小时内 3 条）

覆盖：24 小时内仅 3 条（周日上午，1 条今天 + 2 条 Yesterday）→ 在 72 小时回溯上限内补足到 5 条，出现第二个日期分隔 `Dec 11`；第 6 条不应出现；非数字类轻微勘误（名称写错，eu-01）；列表在 ■ 处安静结束。

### `eu-01` Swiss voters back plan to extend rail tunnel under the Alps

`08:20 · Correction`

Swiss voters approved a 4.6 billion franc expansion of the Lötschberg rail tunnel in a national referendum on Sunday, with 58% voting in favor according to early projections. The project will add a second track to a 14-kilometer section that is currently single-track, allowing twice as many trains between Bern and Milan. Construction is expected to start in 2028 and take nine years.

This story was corrected to fix the name of the tunnel, which is the Lötschberg, not the Gotthard.

<sub>Public Broadcaster</sub>

<sub>校验：headline 59 ok；facts 64 ok</sub>

**—— YESTERDAY ——**

### `eu-02` Portugal’s parliament approves 2027 budget with a small surplus

`21:40`

Portugal’s parliament passed next year’s budget on Saturday, with the main opposition party abstaining. The government forecasts a surplus of 0.3% of national output, the fourth in a row, and debt falling below 90% of output for the first time since 2009. The budget lowers income tax for people under 35 and raises the minimum pension by 3.2% from January.

<sub>Parliament Record · Wire Service A</sub>

<sub>校验：headline 63 ok；facts 60 ok</sub>

### `eu-03` Norway sets record for electric cars at 97% of November sales

`14:10`

Electric cars made up 97% of new passenger cars sold in Norway in November, a record, the road traffic information council said on Saturday. Only 214 new petrol or diesel cars were registered in the month. Norway aims to sell only zero-emission new cars from 2025 and has nearly reached that goal through tax exemptions that will be phased out gradually from next year.

<sub>Industry Data</sub>

<sub>校验：headline 61 ok；facts 64 ok</sub>

**—— DEC 11 ——**

### `eu-04` ECB keeps rates unchanged and signals no cut before spring

`18:00`

The European Central Bank kept its deposit rate at 2% on Thursday, the fifth meeting in a row without a change. The bank said inflation in the euro area, at 2.1% in November, was close to its target and that growth of about 1.2% next year did not call for lower rates. Its president said a cut before the spring was unlikely.

<sub>Central Bank Statement · Business Daily</sub>

<sub>校验：headline 58 ok；facts 62 ok</sub>

### `eu-05` Poland opens its first offshore wind farm in the Baltic Sea

`09:30`

Poland’s first offshore wind farm began supplying electricity on Thursday from 76 turbines about 23 kilometers off the coast near Łeba. At full output, the 1.1 gigawatt farm can supply about 1.5 million homes. Poland generates about 55% of its power from coal and plans to build 18 gigawatts of offshore wind by 2040 to cut its emissions and its reliance on imported gas.

<sub>Company Statement · Wire Service B</sub>

<sub>校验：headline 59 ok；facts 64 ok</sub>

■

---
