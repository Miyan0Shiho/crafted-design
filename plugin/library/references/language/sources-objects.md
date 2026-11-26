# 组件家族与运动表达来源

核对日期为 2026-11-27（Asia/Shanghai）。[组件家族](component-families.md)和[运动表达](motion-palettes.md)的交接示例为编辑者编写。对照维度和手感组合是基于原文形成的描述建议。核对方式为阅读正文、相关平台小节、演讲逐字稿及文档中的图示说明。

## 组件

| 第一手来源 | 读到及采用的内容 | 适用范围 |
|---|---|---|
| [Apple HIG · Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers.md) | 读取最佳实践和平台小节。临时表面依附触发器，体量适合少量任务，关注指向、遮挡和关闭后的工作保存 | Apple 平台设计指引。正文的日期简报是带显式确认的自定义流程，草稿保留和应用行为需由项目明确 |
| [WHATWG HTML · The popover attribute](https://html.spec.whatwg.org/multipage/popover.html) | 读取属性介绍、不同模式及轻关闭章节。展示机制可应用在带有相应语义的元素上 | Web Living Standard。浏览器支持、焦点以及表面内的应用交互按具体目标环境核对 |
| [W3C APG · Modal Dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) | 读取模式介绍、键盘交互与初始和关闭后的焦点注释。采用底层不可交互、Tab 序列、回到仍可继续工作的入口 | Web 可访问性模式指导。非模态对话框和原生平台另有输入与焦点约定 |
| [Microsoft Fluent 2 · React Drawer](https://fluent2.microsoft.design/components/web/react/core/drawer/usage) | 读取 Inline、Overlay、Modality、Collapsing vs dismissing 和 anatomy。按布局和模态两个维度描述抽屉 | Fluent 2 的 React Web 指南，页面以预览形式呈现。Overlay 的默认模态、断点、尺寸及交互样式属于该系统 |
| [Apple HIG · Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets.md) | 读取 Anatomy 与 iOS/iPadOS、macOS、visionOS、watchOS 小节。采用模态差异、完成和取消、把手和停驻高度的概念 | Apple 平台设计指引。Detents 证据来自 iOS/iPadOS 段落，其中的中等停驻高度针对 iPhone；各平台呈现、窗口影响范围与退出方式依目标查核 |
| [W3C APG · Menu and Menubar](https://www.w3.org/WAI/ARIA/apg/patterns/menubar/) · [Disclosure Navigation](https://www.w3.org/WAI/ARIA/apg/patterns/disclosure/examples/disclosure-navigation/) | 读取应用式菜单的动作项、方向键、子菜单、上下文入口及 Esc，并对照带披露按钮的链接导航实例 | Web 的 ARIA 模式。页面团队口语里的“菜单”可能只是链接导航，需要根据实际行为判断 |
| [W3C APG · Combobox](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/) | 读取可编辑或只选择、候选值与自由值、手动或自动选中，以及弹出内容不同类型 | Web 模式。高亮、选择和提交具体怎样关联取决于所选变体；简报中的命令面板不套用固定角色 |
| [VS Code · User interface](https://code.visualstudio.com/docs/editing/getting-started/userinterface) · [Quick Picks](https://code.visualstudio.com/api/ux-guidelines/quick-picks) | 读取 Command Palette、Explorer、Outline view、Timeline view、Breadcrumbs 与 Quick Picks 的建议，得到查询命令与导航目标、活动编辑器大纲、时间排序历史和多步选择的产品实例 | VS Code 桌面工作台与扩展作者文档。快捷键、搜索模式、Esc 与返回等按该产品及目标平台查证。稿中示例的结果分组与取消去向是设计草案 |
| [W3C APG · Tabs](https://www.w3.org/WAI/ARIA/apg/patterns/tabs/) · [Apple HIG · Segmented Controls](https://developer.apple.com/design/human-interface-guidelines/segmented-controls.md) | 查看 tabs 的标签列表、内容关联、激活时机，并对照 Apple 的分段外形、单选及 macOS 多选和瞬时动作 | Tabs 说明针对 Web。Apple HIG 的例子展现原生组件用法，Web 上应根据选择、切换面板或命令的实际语义决定 |
| [Apple HIG · Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars.md) · [Panels](https://developer.apple.com/design/human-interface-guidelines/panels) | 读取侧栏导航和随选择变化的 inspector 说明，也核对固定 Info 窗口与 inspector 的分别 | Apple HIG 的侧栏默认位置属于平台约定，Panels 聚焦 macOS。侧边放置和随选择变化是两个决定 |
| [Godot · Inspector Dock](https://docs.godotengine.org/en/stable/tutorials/editor/inspector_dock.html) · [Inspector plugins](https://docs.godotengine.org/en/stable/tutorials/plugins/editor/inspector_plugins.html) | 读取编辑器选中对象、属性列表、折叠、恢复默认，以及用自定义属性编辑器控制某个类型的例子 | Godot 编辑器的官方文档。稿中混合值、确认时机、撤销是简报应说明的产品行为，具体示例为设计提案 |
| [W3C APG · Toolbar](https://www.w3.org/WAI/ARIA/apg/patterns/toolbar/) · [Tree View](https://www.w3.org/WAI/ARIA/apg/patterns/treeview/) | 读取组内焦点管理、工具栏与控件方向键的关系，树的分支和键盘操作，以及焦点与选择 | 两份都是 Web 模式指导。先看任务是否需要这类复合控件；具体实现的支持需在目标辅助技术上验证 |
| [Apple · Intro to playback in Final Cut Pro for Mac](https://support.apple.com/guide/final-cut-pro/intro-to-playback-veradb8241c/mac) · [W3C APG · Slider](https://www.w3.org/WAI/ARIA/apg/patterns/slider/) | 读取 playhead、scrubbing 和 skimmer 的区别，核对其播放或编辑可采用的默认位置。使用 slider 的范围值、键盘输入与可读值线索描述简明的定位控件 | Final Cut Pro for Mac 是有双游标的原生产品实例。APG Slider 针对值型输入，复杂时间轴中的轨道、片段、循环范围和快捷键需另定 |

## 动效

| 第一手来源 | 读到及采用的内容 | 适用范围 |
|---|---|---|
| [IBM Carbon · Motion](https://www.carbondesignsystem.com/building-blocks/foundations/motion/overview) | 读取 Style、Easing 及高频动作与少量表现型时刻的用法，借用按任务定义出现频率和力度的思路 | IBM Carbon 的产品运动语言。稿中的短程导向为独立写法，参数、曲线和选择范围由实际项目决定 |
| [Android Developers · Move views using a fling animation](https://developer.android.com/develop/ui/views/animations/fling-animation) | 读取手势初始速度、摩擦耗散、取值边界和停止条件，支持描述松手后怎样继续和减速 | Android Views / AndroidX DynamicAnimation；稿中用可见因果说明，未采用库的默认值、单位或算法 |
| [Apple WWDC23 · Animate with springs](https://developer.apple.com/videos/play/wwdc2023/10158/) | 阅读逐字稿中的 position / velocity continuity、改变目标、无回弹与回弹形态、可感知静止和收敛时间 | Apple 的动画演讲，以 SwiftUI/API 示例为主。另一个平台或库是否自动承接速度要另查；设计稿中只陈述希望呈现的结果 |
| [Motion for React · Drag](https://motion.dev/docs/react-drag) · [W3C · CSS Scroll Snap Level 1](https://www.w3.org/TR/css-scroll-snap-1/) | 查看越过拖动约束的弹性、释放后的 drag momentum，及 snap position、proximity / mandatory 与选位原则。对照约束时的阻力和找到合法停靠点的区别 | 前者是 Motion for React 的具体接口；后者定义 Web 滚动容器的对齐规则，精确动效和物理由浏览器决定。稿中的片段对齐线、进出距离和修饰键是交互草案 |
| [W3C · CSS Easing Functions Level 1 §2.3](https://www.w3.org/TR/css-easing-1/#step-easing-functions) | 读取时间区间内保持、在边界跳变以及跳变所在位置。技术上独立于内容值如何量化 | Web CSS 技术报告（核对时为 Candidate Recommendation Draft）。逐帧定位的边界依据内容帧和时间码定义 |
| [Apple HIG · SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols.md) · [W3C · Understanding Pause, Stop, Hide](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) | 核对 Apple 所称 Pulse 的透明度变化、Breathe 的透明度与大小变化，查看有循环时启动、停止和状态的写法。核对自动运动、与其他内容并行、持续时间和必要性在 SC 2.2.2 中的适用条件 | SF Symbols 名称和效果属于 Apple 及相应系统版本。W3C 页面为 WCAG 2.2 Web 条款说明。稿中的录制示例是自定义的局部亮度变化，可采用静态状态表示 |
