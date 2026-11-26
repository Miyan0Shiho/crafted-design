# 当代界面语言与参考

核对日期为 2026-11-27。以下名称用于描述设计方法与检索，部分是公开使用的称呼，部分是按机制组织的描述性短语。一个案例可从多个角度阅读。案例作者的解释、网页静帧、作品动态、上线产品实操分别记录。下列机制主要由原作者文字、项目页说明及文档支持，不能由它们推断真实站点的所有交互。Aaino 正式站点本轮连接失败；THE SILENCE 公开演示未完成 3D 资源加载，未据此宣称空间交互可用。

## 优先补哪些表达关系

| 用户可能在找 | 首先试着说清楚 | 可以变化的对象 |
|---|---|---|
| 像软件一样扎实、有工具感 | 什么信息优先、哪些操作留在当下对象旁、需要密到什么程度 | 工作台导航、记录行、状态、自定义列、详情与批量操作 |
| 像出版物一样讲究 | 标题、图像、图注、留白怎样组织阅读和翻阅 | 期次、文章入口、长文、图册、档案索引 |
| 图像很抓人 | 图像怎么裁切、排序、并置，信息何时退到图外 | 封面、画廊、检索网格、作品详情 |
| 有生命、带点变化 | 什么驱动变化，形状有哪些恒定约束，怎样回到初始状态 | 插画、封面、图形字、状态反馈、滚动章节 |
| 很有网页感、像早期互联网 | 原生链接、文件目录、像素资源、窗口逻辑分别由谁承担 | 页面导航、作品索引、窗口、浏览器游戏 |
| 物质感、触感或空间层次 | 表面效果来自纸张与印刷、玻璃采样，还是实时 3D 视角 | 图像、章节扉页、悬浮控制、空间导览 |

## 可用的设计语言

### 1. 高密度工作台

- 相关表述包括 information-dense UI、utility-first interface、workbench UI。这里的 utility-first 描述功能表达，检索时加界面用途，避免命中 CSS 工具链。
- **关系** 日常操作依赖扫描、比较和定位。控制位置与列宽稳定，表格默认密度随目标调整，日常状态小而有区别，优先级用亮度、对齐和局部强调。导航淡出后仍可定位当前位置。
- **辨认** 工业功能感来自可检视的任务秩序。技术插图、黑灰色和等宽字体可加强气质，粗边、偏移影并不构成工作台。
- **给 AI** 让当前列表成为最亮的表面，导航用次一级对比，保留一眼可认的选中项目；时间与数字右对齐，状态和标题贴合阅读顺序；选中记录时沿用表头位置切换为批量操作栏，详情按需从该行展开。
- **检索** `information dense issue tracker dimmed sidebar`、`data table row expansion batch actions density`、`后台高密度表格 行内操作 对齐`。
- **参考** Linear 说明 2026 刷新如何让侧栏后退、统一页头并削减边框。Carbon 文档公开五种行高、排序、展开、选择与批量操作，列出完整 Storybook。项目文章与组件规范可支持层级和可选机制，实际交互仍查 demo。 [Linear 设计复盘](https://linear.app/now/behind-the-latest-design-refresh) · [Carbon 数据表](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines)

### 2. 浏览器原生与粗野表达

- 相关搜索词为 web brutalism、raw HTML、browser-native styling、hypertext index。David Bryant Copeland 发表的是一种强调直接使用 Web 能力的原则，Brutalist Websites 收录范围更宽。Neo-brutalist UI 属另一条常见检索路线。
- **关系** 目录、链接状态、边线、文字和媒介本身承担导航。可保留浏览器交互约定，并刻意控制少量增强。Neo-brutalist 组件常把外框与硬影用来表达界限、叠放和按压状态。
- **辨认** 若去掉配色之后仍能看到链接和原生输入组织，机制偏浏览器原生；若主要靠框线、偏移和强撞色塑造按钮与卡片，机制偏当代图形化组件语言。
- **给 AI** 用可选择的标题和持久可见的链接建立双层索引，将当前条目和访问过的链接区分开，正文保留直接滚动和站内锚点；所有跨区分割通过文字层级与细分隔线完成。
- **检索** `raw html text first website index`、`brutalist web design native controls`、`neo brutalism button solid offset shadow pressed`。
- **参考** Copeland 的原始论述、Brutalist Websites 主理人公开的策展定义，以及 Neo-brutalism Components 自身提供的组件例子。策展冠名可以定位作品，不能替代作者观点。 [Copeland 文章](https://brutalist-web.design/) · [Brutalist Websites](https://brutalistwebsites.com/) · [Neo-brutalism Components](https://www.neobrutalism.dev/)

### 3. 像素与早期互联网表达

- 相关搜索词为 pixel art、retro computing、early-web aesthetics、point-and-click。Y2K 是宽泛的时代/文化线索，在需要精确对照时应该说明指像素、浏览器窗口、金属拟物或其他机制。
- **关系** 点阵单位影响插图轮廓、图标细节和移动增量。窗口或可探索的场景建立浏览行为。正文、导航和交互说明可使用当代可读的独立层级。
- **辨认** 像素造型和互动谜题指向某种数字媒介记忆；低技术网页的抖动首先可能服务传输预算。二者可以共享局部纹理。
- **给 AI** 场景图和可点击热点沿同一像素网格绘制，选中热点时给明确轮廓；操作说明与阅读正文用清晰的现代字体，支持键盘选择和直接退出探索。
- **检索** `pixel art point and click web experience case study`、`retro computing browser window web interface`。
- **参考** Basement Studio 将 Basement Chronicles 写作像素化 point-and-click 专案，提供原站链接。其情景题材与画面权属均属于案例，借数字媒介和导航关系。 [Basement Chronicles 创作方](https://basement.studio/showcase/basement-chronicles-the-internet-needs-you)

### 4. 数字出版与印刷触觉

- 相关词包括 digital editorial、print-informed web design、typographic editorial、tactile art direction。策展期次、纸面层级和真实材质分别是结构、编排、图像素材三件事。
- **关系** 期次决定作品怎样聚合。标题、导语、图注、内页字号和图像展示形成反复出现的语法，插页或大图控制阅读节奏。声音、翻页或微动可以使用，需找到对应阅读动作。
- **辨认** 哑色、纸纹和衬线只是可见信号。若用户想要杂志感，先确定封面、不同篇目与档案如何连贯；若主要想要印刷触感，先描述纸纤维、网点、油墨覆盖与留白的位置。
- **给 AI** 以每期主题建立封面与篇目索引，长文让章节题、正文、图注维持同一字级关系。把纸纤维或套色纹理限制在选定的封面图和章节题图，保留长文与索引的稳定阅读底。
- **检索** `print to digital editorial design periodical issue index`、`print-inspired web art direction offset ink halftone`、`纸本到数字刊物 期次 图注 版式`。
- **参考** 项目制作方 Decimal 写明 Aaino 按相当于纸刊期号的 edit 发布，研究数字节奏与长期导航，滚动时简写标志的圆点跟进度变化。工作室录屏里可见固定的 A 与在其右侧由上到下变动的圆点，浏览内容依次经过宽幅照片、双语正文、图文分割和引文。录屏未覆盖当前线上站点行为。 [Decimal × W—E Studio Aaino](https://decimalstudios.com/projects/aaino) · [Studio Airport：Future Observatory Journal](https://www.studioairport.nl/project/future-observatory-journal/)

### 5. 摄影与图像主导

- 相关词包括 image-led design、photography-led portfolio、full-bleed photography、contact-sheet grid。可进一步区分摄影、插画、产品渲染和动态影像。
- **关系** 主视觉的焦点、裁切、幅面和相邻照片关系决定观看顺序。浏览一张作品和回到档案是两种尺度。文字由内容导航和图注服务观看，照片数量多时保留检索结构。
- **辨认** 与杂志感的共性是字图编排。图像主导意味着换掉照片或构图就改变整体秩序，出版型布局还依赖篇目结构和正文。
- **给 AI** 作品详情保留摄影的主体与边缘关系，用一张满幅照片建立开篇，信息行位于图片边界之外；索引回到接触印样式的缩略网格，并让地点与年份支持筛选。
- **检索** `photographer portfolio full bleed photography archive grid search`、`photography driven art direction layout contact sheet website`。
- **参考** Pentagram 说明 Adam Katz Sinding 网站将大幅摄影与可检索网格分配给不同观看任务，配合黑底白字。组合机制可迁移，采用自行制作或用户有权使用的照片。 [Adam Katz Sinding 工作室项目](https://www.pentagram.com/work/adam-katz-sinding)

### 6. 表现字体与可变字体

- 相关词包括 expressive typography、display typography、variable type、typographic identity。Kinetic typography 额外描述时间维度；variable font 是字体机制，能写得克制或很有表现力。
- **关系** 字宽、字重、视觉大小、字距、行折与字形共同主导构图。正文与控件重在稳定扫读。需要自适应或动画时按字体实际存在的变量轴说明映射关系。
- **辨认** 单纯换一种个性字体不决定页面结构。实际排版可区分巨大标题、不同字宽并用、沿网格的文字块、轴随状态改变。中文独立检验字形、断行与标点。
- **给 AI** 把窄字宽与正常字宽的并置集中在活动标题里，标题和活动元信息共享左边界；正文和表单保持稳定字宽与字距。中文名单独检验字面和断行，按小屏可读的两行重新分组。
- **检索** `expressive typographic website variable width axis headline`、`typographic identity multi width display type digital`、`中文 展览 网站 大字版式`。
- **参考** Pentagram 记录 The New School 同一字族算法组合三种字宽，并用于线上身份；设计原理可以参考 A Variable Fonts Primer 对宽度、字重、grade、光学尺寸的区分。New School 使用三种已绘字宽，材料不足以判定其为可变字体实现。 [The New School 项目](https://www.pentagram.com/work/the-new-school/story) · [A Variable Fonts Primer](https://variablefonts.io/about-variable-fonts/)

### 7. 生成式视觉系统

- 相关词包括 generative identity、parametric design system、data-driven motion graphics、procedural graphics。
- **关系** 定义输入、参数范围、形状语法与不变条件。可以由内容、音频、视口或人为变量生成。需要复现的输出保留输入、参数与种子；如果内容要求确定性，梳理固定和允许变化的部分。
- **辨认** 少量动图可构成动态身份。只有明确生成规则、产生的变量与范围，才有理由称为生成式视觉；数据驱动还需要输入确实代表相应数据。
- **给 AI** 让展品类别决定线条分支数，同一条目由固定参数生成可重复的封面图形。文字和导航维持共同网格，生成图形退在图片区；定义参数边界、静止帧及缺数据的固定样式。
- **检索** `generative visual identity interactive brand tool grid rules`、`data driven branding constraints presets reproducible design`。
- **参考** Variable 说明 Hebbia 团队如何用网页工具在约束、预设、流体布局与网格上生成品牌内容。这里借规则和生成器使用方式，无法从宣传帧推断产品运行策略。 [Hebbia Motion Tool](https://variable.io/hebbia-motion-tool/)

### 8. 运动主导的识别

- 相关词包括 kinetic identity、motion-first identity、kinetic type、particle typography。可以旁接 expressive motion、motion grammar。
- **关系** 先找动作动词，再把它绑定特定场景和对象，写明哪些事件触发、哪些部位先后变化、在哪一处停稳。用于品牌开场与用于操作反馈有不同的时长容忍。
- **辨认** 运动身份跨多个输出复用同一动作关系。一段页面动效可以只是解释位置、对象连续性或状态。
- **给 AI** 片头标题在固定基线聚合后停住才让副标题出现；页内切换只保留该动作的轻量版，正文和导航不等待动画结束。反向切换从当前进度接续并快速回稳。
- **检索** `motion-first identity kinetic typography system design studio`、`rhythm generative particle typography festival motion`。
- **参考** DIA 对 Mailchimp 的项目说明将动作性格与品牌/产品共同字体关联起来。DIA 对 Nuits Sonores 的说明把节奏映射到字形碎片振动、散开、聚合。这里可引用作者设计说明，具体时间参数和响应方式需观看原片或现场交互。 [DIA：Mailchimp](https://dia.tv/project/mailchimp/) · [DIA：Nuits Sonores](https://dia.tv/project/nuits-sonores/)

### 9. 沉浸空间与交互叙事

- 相关词包括 immersive web experience、browser-native 3D、WebGL exhibition、scroll-driven narrative、scrollytelling。共同点是观看顺序或空间位置参与理解，机制应拆开。
- **关系** 叙事型页面由段落驱动固定图层的状态，退回时能读回；空间导览由用户视角或相机路径组织可探索热点，提供通向内容的直接入口。
- **辨认** 大图叠一层视差可以表达层次，滚动叙事需要章节状态变化能承载信息。空间导览的核心是位置和视点，可选独立滚动。
- **给 AI** 正文继续自然滚动，图层在同一解释段落保持原位，进入下一步时只变动本段正在解释的数据或视点，向上回滚恢复前态；移动端允许把关键状态作为连续图文排版。
- **检索** `scrollytelling sticky visual step reverse reading case study`、`WebGL digital exhibition navigation accessibility case study`。
- **参考** The Pudding 的原作者方法文解释固定图层、自然滚动以及移动端保留或拆平章节的取舍。Undream Studio 的项目页陈述以夜景灯光、摄像机揭示、分层 3D 场景和几何转场引导观众，从载入到看展与票务。已看到原作者项目页的建筑夜景静图，在线体验停在加载和报错。 [The Pudding 滚动叙事实现](https://pudding.cool/process/how-to-implement-scrollytelling/) · [响应式滚动叙事](https://pudding.cool/process/responsive-scrollytelling/) · [Undream Studio THE SILENCE](https://www.undreamstudio.com/projects/the-silence-museum/)

### 10. 有机图像、仿生与插画导航

- 相关词包括 biomorphic forms、biomorphic typography、botanical linework、hand-drawn illustration、illustration-led navigation。生态主题只决定内容；仿生指形态或生成过程用了自然系统关系。
- **关系** 用分支、扩散、积聚、边缘生长或成组线条写清非规则轮廓。把有机图形放到内容图、入口或导览中，并用稳定网格承担标记与比较。
- **辨认** 线稿描述图像造型语言，植物主题描述对象，仿生描述形态生成机制，插画导航描述交互意义。三者可叠加。
- **给 AI** 每个章节用一幅对应实际内容的手绘场景作为入口，图中局部允许有枝状扩展与疏密变化；标题、图注、章节链接沿统一网格排布，插画和阅读顺序相对应。
- **参考** Pentagram 以菌丝生长模拟扩展字形，同时用档案式网格承担秩序，展览身份与推广素材可作跨媒介对照。小红书公开设计策展页提供清水恒平与 issue+design 的线索，在项目官网能核对旅程、工具、展览和不同内容入口。网页当下交互以及 AI 助手出现时间分别核对，不能用展页所标项目年份推断功能发布时间。 [Pentagram Mushrooms](https://www.pentagram.com/work/mushrooms-the-art-design-and-future-of-fungi/story) · [小红书公开展页](https://rpdc.xiaohongshu.com/msu/the-dementia-world-travel-guide/) · [issue+design 项目](https://issueplusdesign.jp/dementia_world/) · [展览署名](https://issueplusdesign.jp/dementia_world/exhibition/credit.html)
- **检索** `biomorphic growth typography archival grid`、`illustration-as-navigation digital storytelling designed for understanding`、`手绘 场景导览 叙事网站 网页设计`。

### 11. 低技术与约束可见

- 相关词包括 low-tech web、low-bandwidth design、dithered imagery、sustainable web design。节能是需要数据的主张，低带宽是可以设定和测量的工程目标。
- **关系** 页面和图片资源的传输预算影响内容呈现，默认用稳定的文字和小图；原图是按需替代。若真实运行条件和内容相关，可把电量、网络状态或资源模式变成可读的界面。
- **辨认** Pixel art 和 dithering 的纹理可以相似，dithering 是用离散色值近似连续影调的处理。使用抖动图不自动证明低功耗或环境收益。
- **给 AI** 默认以正文和压缩预览支持完整浏览，图片链接允许逐张查看原图；保留照片米粒般的抖动质地和真正可区分的明暗，图表在压缩后仍必须读得出刻度与颜色编码。
- **参考** Low-tech Magazine 的新版文章写明静态生成、可选的原图、图表和颜色信息的丢失，以及电量指示从随滚动改到顶部。 [Low-tech Magazine 技术与设计复盘](https://solar.lowtechmagazine.com/2023/06/rebuilding-a-solar-powered-website/) · [网站方法说明](https://solar.lowtechmagazine.com/about/the-solar-website)
- **检索** `low bandwidth site dithered images toggle originals`、`low-tech web dither illustration constraint visible`。

### 12. 表现性产品组件

- 相关词包括 expressive UI、expressive design、shape language、functional expressiveness。Material 3 Expressive 是特定系统和研究，对应策略可以跨项目描述。
- **关系** 色彩、不同容器形状、面积、相邻关系共同表达主操作和成组功能。主要操作形成鲜明轮廓，次要操作与正文建立清晰但有限的对比；动作延续形状或状态关系。
- **辨认** 形态种类多并不自动使界面易理解。查看面积与颜色是否持续对应轻重，形态变化能否表达选中、聚合或进入状态。Google 作者研究结论仅对应其已公开实验条件。
- **给 AI** 用较大的饱和形状标识此刻唯一主操作，次要工具放在轮廓一致的低对比容器；选中项改变填充，并保留文字或图形信号，避免颜色成为唯一信息。
- **检索** `expressive UI prominent actions grouping shape containment design case study`、`Material 3 Expressive toolbar loading shape motion`。
- **参考** Google Design 文章列出颜色、形状、尺寸、运动和容纳关系，并说明不同任务和版本测试。配合系统指南找组件状态。 [Google Material 3 Expressive 研究](https://design.google/library/expressive-material-design-google-research) · [Google Design 访谈](https://design.google/library/design-notes-material-3-expressive-liam-spradlin)

### 13. 光学层与半透明表面

- 相关词包括 translucent UI、material layering、frosted glass、glassmorphism。Apple 的 Liquid Glass、Windows 的 Acrylic 和 Mica 都是具体平台术语和做法。
- **关系** 明确被采样的内容、控件的持续可读性和与正文表面的关系。可以用透明、模糊、折射、边缘、投影，不同技术只在某些组合里出现。
- **辨认** 一张带浅色渐变的卡片没有足够信息证明材料互动。确认背景位置变动时对象如何维持层级，重叠和主题切换时哪些表面仍有知觉区别。
- **给 AI** 仅在始终浮在内容上的导航与控制条使用半透明材料，正文保持稳定实底。背景纹理随滚动换位，控制条仍用固定文字对比和可辨边缘；高对比与无透明模式切换为稳定实色。
- **检索** `translucent navigation functional layer optical interface`、`UI material background acrylic controls accessibility`、`floating controls glass foreground content`。
- **参考** 查 Apple 的材料指引用于理解层级和材料角色，查 Microsoft Acrylic 与 Mica 了解具体背景区别。规范支持各自系统规则，不能据此描述任意第三方页面的光学行为。 [Apple Materials](https://developer.apple.com/design/human-interface-guidelines/materials) · [Microsoft Acrylic](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic) · [Microsoft Mica](https://learn.microsoft.com/en-us/windows/apps/design/style/mica)

## 如何选和拼用参考

以主决定找主参考，用另一作品补一项关系。例如，某展览页以 Aaino 的期次和档案关系建立结构，以 issue+design 的图像叙事关系建立章节入口；形状可从另一个图像例子借分支规则。单独核对移动端章节、图注、操作步骤。保留各参考的作者与范围，不将三个作品的整个界面一起交给 AI。

检索式优先写「对象 + 关系或触发 + 场景 + 项目类型/证据」。例如 `museum digital archive full bleed photograph caption case study`、`fixed chart scroll step backwards mobile responsive demo`、`design system date picker error keyboard focus storybook`。用户只想要一句描述时，留下一个最接近的方向和可迁移的关系即可。
