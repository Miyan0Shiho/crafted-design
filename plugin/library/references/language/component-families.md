# 容易叫混的组件家族

“弹窗”“切换条”“右侧栏”通常只说出了外形或位置。先用名称找参考，再把能改变体验的几件事写进简报：它围绕谁展开，用户要选一个值、进入一个区域、执行命令还是调整当前对象，外面的内容是否还能操作，以及确认后发生什么。下文的引文均为可按任务改写的简报示例。

## 锚定浮层、对话框、抽屉与片层

对照时分别看**依附点**（触发器、窗口边缘、父窗口）、**布局**（并排、覆盖或独立窗口）、**模态**（活动期间，底层是否可操作）和**收起方式**（点外部、Esc、明确完成或取消）。覆盖、遮罩和入场方向各有用处，单凭画面无法判断焦点与输入契约。

| 名称 | 结构与用途 | 容易混淆的地方 |
|---|---|---|
| 锚定浮层 popover | 触发控件、相邻内容面和可选指向；适合围绕当前对象补少量信息或操作。写清边缘空间不足时的摆位、点外部的行为和未提交内容如何处理 | 纯说明可用 tooltip；一组动作可用 menu 的输入方式。HTML `popover` 管理浮层显示等行为，内容本身仍需采用适合的语义 |
| 对话框 dialog | 对话任务的可访问名称、正文、动作和退出路径。若是模态对话框，打开后焦点进入，Tab 序列留在里面，底层暂停交互；关闭后返回合理的继续位置 | “居中卡片”只描述布局，dialog 可以借不同表面呈现。关闭后若原入口消失，焦点应回到工作流程中仍存在的位置 |
| 抽屉 drawer | 依附布局边缘，常有标题、正文和关闭入口，也可加页脚动作。并排式留出宽度并允许两边操作；覆盖式占用前景，是否模态单独指定 | “侧栏”描述区域也可能承担导航。“从右边滑入”仍需交代背景输入、独立滚动以及实际关闭入口 |
| 片层 sheet，底部片层 bottom sheet | 用依附父视图的表面承载范围明确的任务。底部片层还可有把手和可停驻高度 detents；分别交代调整高度、内部滚动、退出及完成 | Apple 的 sheet 随平台而异，具有非模态形态，也可能居中、全屏或依附窗口上缘。“底部”指定呈现位置；高度变化和关闭是两个动作 |

[Apple HIG · Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers.md) · [Apple HIG · Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets.md) · [WHATWG HTML · The popover attribute](https://html.spec.whatwg.org/multipage/popover.html) · [W3C APG · Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [Fluent 2 · React Drawer](https://fluent2.microsoft.design/components/web/react/core/drawer/usage)

> 从日期旁的按钮打开锚定浮层，边缘放不下时优先移到按钮另一侧。点外部收起时保留草稿，再次打开可继续，点“取消”明确丢弃。键盘关闭后焦点回到日期按钮。触屏空间不足时呈现底部片层，保留对应的确认、取消与草稿规则。

## 菜单、组合框与命令面板

| 名称 | 结构与输入 | 结果指向哪里 |
|---|---|---|
| 菜单 menu，菜单按钮 menu button，上下文菜单 context menu | 入口和菜单表面，内部是菜单项，可按动作分组，适用时加入子菜单或有勾选状态的项。应用式菜单可由按钮或对象上下文打开，箭头在项间移动，激活后通常关闭 | 执行某个动作或改变命令的勾选状态。普通网页导航链接通常沿用链接与披露的输入方式；“导航菜单”这个称呼本身无须换用 ARIA menu |
| 组合框 combobox，可编辑组合框 editable combobox | 一个有明确含义的值入口和关联的建议弹出区。区分键入文字、箭头移动后高亮的建议、已确认值；说清能否提交自由文本、何时匹配、无结果和退出时怎样保留值 | 为字段选择或输入一个值。editable 指用户可编辑文本，并不保证允许提交任意自由值；它也可要求值必须匹配预定义候选。select-only 形态不提供文本编辑。若可见列表只有选项，通常可继续查选择列表 listbox；若只提供自由检索，也可采用搜索框与普通结果区 |
| 命令面板 command palette，快速选择 Quick Pick | 常由快捷键和可见入口唤起，可有搜索输入、分组结果、当前高亮、快捷键或作用对象提示。写清查询覆盖哪些类别、Enter 的效果，以及 Esc 在多步流程中是后退还是退出 | 搜索并执行命令，也可跳转到资源。它是产品模式，外层呈现、搜索输入和结果集合分别采用匹配的语义 |

[W3C APG · Menu and Menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/) · [W3C APG · Disclosure Navigation](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) · [W3C APG · Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) · [VS Code · Command Palette and Quick Picks](https://code.visualstudio.com/docs/editing/getting-started/userinterface#_command-palette) · [VS Code · Quick Picks](https://code.visualstudio.com/api/ux-guidelines/quick-picks)

> 用命令面板找“导出报告”或跳转到已有报告，结果分为“操作”和“打开报告”。输入过滤标题，方向键移动高亮，Enter 执行明确标出的结果。需要格式时切到下一步选择，取消回到上一步查询；退出后回到调出面板前的工作位置。

## 选项卡与分段控件

**选项卡 tabs** 由标签列表、当前标签与对应内容面板组成，标签标记“现在展示哪块内容”。方向键先移动焦点，当面板能及时显示时可跟随焦点激活，加载有明显延迟时可让 Enter 或 Space 确认。应用级目的地按钮或链接需要明确导航后路由与返回行为；胶囊视觉或下划线均不能替代这项判断。 [W3C APG · Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/)

**分段控件 segmented control** 把少量紧密相关的选择或操作放在同一条控制上。写出各分段、当前选中标记、适用对象和选择方式。它可以决定一个时间范围、视图模式或对象属性。Apple 的实例包括单选，也包括 macOS 的多选与瞬时动作。Web 上根据实际契约分别检查单选组、切换按钮、工具栏或选项卡模式。 [Apple HIG · Segmented Controls](https://developer.apple.com/design/human-interface-guidelines/segmented-controls.md) · [W3C APG · Patterns](https://www.w3.org/WAI/ARIA/apg/patterns/)

> 用四段单选切换同一张图的日、周、月、年时间范围。切换后更新图的横轴与数据，保留详情页位置；短期加载时用范围标签和状态说明明确展示的是哪一段。

## 侧栏、检查器、属性编辑器与工具栏

| 名称 | 解剖与控制对象 | 需要说清的状态 |
|---|---|---|
| 导航侧栏 navigation sidebar | 常设窗格，含区域或内容集合、分组标题、当前项；宽屏时可与内容并排，窄时可换为收起入口 | 点击改变浏览范围或目的地。当前区域、展开的分组和所在窗格的焦点可以同时存在 |
| 检查器 inspector | 当前对象名称、信息与属性组，可嵌入侧边窗格，也可用浮动面板。内容通常随工作区选中对象改变 | 定义无选中、多选与对象消失的状态。若提供固定对象功能，让固定状态和对象身份可见；固定详情窗是另一种可能的契约 |
| 属性编辑器 property editor | 面向具体属性的字段，如标签、数值输入、单位、滑块、恢复默认、局部错误。可作为检查器中的一组或独立表单 | 说明何时应用（输入、离开字段、Enter 或保存），跨对象的混合值如何显示、确认为哪些对象修改，以及是否可撤销 |
| 工具栏 toolbar，上下文工具栏 contextual toolbar | 组织命令、状态开关和相关控件的区域，可有组间分隔及溢出入口。上下文工具栏随画布、对象或选择内容获得相应操作 | 写清命令作用对象、可用条件以及用键盘如何进入、移动与离开。Web 的 APG toolbar 可把一组控件组织为一个 Tab 停靠点，方向键在组内移动；嵌入输入控件时需考虑方向键的冲突 |

[Apple HIG · Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars.md) · [Apple HIG · Panels](https://developer.apple.com/design/human-interface-guidelines/panels) · [Godot · Inspector Dock](https://docs.godotengine.org/en/stable/tutorials/editor/inspector_dock.html) · [Godot · Inspector plugins](https://docs.godotengine.org/en/stable/tutorials/plugins/editor/inspector_plugins.html) · [W3C APG · Toolbar](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/)

> 左侧导航用于切换场景，右侧检查器跟随画布选中项。检查器标题显示对象名称，属性区按位置和外观分组。多选时，属性同时具备且数值不同就标为“混合值”，输入新值并确认才应用给所有这些对象。上方工具栏的操作作用于当前画布或选区，文字标签与可用状态清楚区分。

## 树视图、大纲与披露列表

**树视图 tree view** 表达对象的父子关系。节点行可由展开控制、缩进、标签和状态组成，区分分支和叶节点。采用 Web APG 的树交互时，上、下在可见节点间移动，向右可展开或进入子节点，向左可折叠或回到父节点。展开、自身选中、焦点和实际打开的文档可以处于不同对象上，批量选择场景尤其需要可见差别。若任务是分组展开后点击普通导航链接，可查披露导航 disclosure navigation，以适应更简单的操作。 [W3C APG · Tree View](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/) · [W3C APG · Disclosure Navigation](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/)

**大纲 outline** 表达当前文档、页面或场景的结构。可用标题列表，也可采用树视图。给出数据来自标题、符号还是编辑对象，目录是否跟随当前阅读位置，点击节点是否跳转，以及节点是否可重排。它与文件树的差别主要在所浏览的对象范围。面包屑 breadcrumbs 表达当前位置的祖先路径，可与显示多个分支的大纲共用。 [VS Code · Outline view](https://code.visualstudio.com/docs/editing/getting-started/userinterface#_outline-view) · [VS Code · Breadcrumbs](https://code.visualstudio.com/docs/editing/getting-started/userinterface#_breadcrumbs)

> 文档大纲按标题层级缩进，只有存在子标题的节点可展开。滚动时标记当前章节；用键盘浏览大纲时，焦点移动独立于当前章节，确认才跳转。折叠只影响大纲中可见的标题。

## 时间轴、播放头、定位条与掠览

- **时间轴 timeline。** 先定它是按事件时间排序的历史线，还是位置和时间有比例关系的编辑或分析轴。历史线靠时间戳、事件和分组表达先后；比例轴常有时间标尺、刻度、轨道、带起止的片段和点状标记。按需写明时间单位、比例尺、滚动与缩放作用范围，以及空档或重叠怎样读。 [VS Code · Timeline view](https://code.visualstudio.com/docs/editing/getting-started/userinterface#_timeline-view) · [Apple · Final Cut Pro playback](https://support.apple.com/guide/final-cut-pro/intro-to-playback-veradb8241c/mac)
- **定位条 scrubber 与播放头 playhead。** 前者在简报里可指拖动定位的整条控制，后者是标记当前播放位置的线或把手；标出指的是哪一件。写出范围、当前值、步长、拖动时是预览还是实时定位、松手是否从该点播放，以及键盘如何选择精确位置。如果还有入点、出点或循环范围，分别标记和操作。 [Apple · Final Cut Pro playback](https://support.apple.com/guide/final-cut-pro/intro-to-playback-veradb8241c/mac) · [W3C APG · Slider](https://www.w3.org/WAI/ARIA/apg/patterns/slider/)
- **掠览 skimming、预览游标 skimmer。** Final Cut Pro 用另一条跟随指针的游标预览经过的位置，播放头可留在原处。简报可借用两个位置分别标记的关系，自行交代确认、编辑或播放时采用哪个时间，以及无悬停输入下怎样预览。只有读进度的进度条 progress bar 可用不同外观，与接受时间定位的控件分别表达。 [Apple · Final Cut Pro playback](https://support.apple.com/guide/final-cut-pro/intro-to-playback-veradb8241c/mac)

> 回放时间轴用标尺和刻度表达实际经过时间，点状标记代表事件。悬停只显示候选时刻的预览，播放头继续标出当前时刻；点击或键盘确认才跳转。拖动播放头逐帧检查，松手后保留所选帧；循环范围用成对标记独立设置。

## 将选择、提交和收起分开描述

背景可操作只说明非模态，不自动决定点外部是否关闭，也不自动要求面板持续停留。按钮打开的面板内可以有搜索输入与值列表；内部是否采用可编辑组合框，要看它的值入口、输入和关联候选行为，不能把外部触发按钮或整个浮层直接套成同一角色。Web 组合框采用输入保留 DOM 焦点、方向键管理候选的模式时，候选通常不逐项进入 Tab 顺序；精确键盘契约按所选 APG 变体核对。

在交接里独立写出：输入是否只是筛选、高亮是否只是预览、什么动作提交值、提交后保持还是关闭、点外部如何处理、Esc 是否只关闭、焦点回到哪里。再用这组决定核对动效段，不能前面保持打开、后面又默认选值收起。对象切换、自由文本和未提交草稿若用户没有确定，明确写为当前建议或待确认的产品决定。

找图时，把对象与区别一起写进搜索词，例如 `nonmodal inline drawer`、`active document outline cursor tracking`、`timeline playhead vs skimmer`、`inspector mixed values property editor`。观察截图可核对结构和位置。行为要查文档、录屏或实物，尤其是键盘、触屏、关闭、取消和提交。
